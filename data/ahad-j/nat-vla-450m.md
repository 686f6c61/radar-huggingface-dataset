# ahad-j/nat-vla-450m

## Resumen

NAT VLA 450M es un modelo vision-language-action (VLA) de 450 millones de parámetros desarrollado por ahad-j, diseñado para controlar brazos robóticos traduciendo observaciones visuales e instrucciones en lenguaje natural a secuencias de acciones motoras. Se construye sobre el backbone LFM2-VL-450M de LiquidAI (encoder visual SigLIP2 más un modelo de lenguaje LFM2) y se preentrena sobre una mezcla multi-robot amplia, con el objetivo de servir como punto de partida para fine-tuning en robots concretos mediante la librería LeRobot.

La innovación central es el uso de un tokenizador de acciones causal llamado NAT (Neural Action Tokenizer), que codifica los comandos motores como tokens discretos del vocabulario del modelo de lenguaje. Esto permite que el modelo genere acciones con decodificación autorregresiva y caché KV, y que emita fragmentos de acción de forma incremental (streaming), de modo que el robot empieza a moverse tras generar solo 4 tokens mientras el resto del chunk se sigue generando.

Es relevante ahora porque combina un tamaño contenido (apto para GPUs de consumo) con soporte nativo de chunking en tiempo real y múltiples morfologías de robot (brazos simples, bimanuales, Franka, SO-100/101, WidowX, Google Robot). El modelo tiene licencia LFM1.0 (no estándar, requiere revisión para uso comercial) y está publicado con 244 descargas y 4 likes en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action sobre LFM2-VL-450M (encoder SigLIP2 + LM LFM2) con tokenizador de acciones NAT |
| Parámetros totales | 540.222.460 (según safetensors); 477M entrenados + 63M del tokenizador NAT congelado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; dtype de inferencia por defecto bfloat16, tokenizador NAT en float32) |
| Idiomas soportados | no disponible (las instrucciones se dan en lenguaje natural, el prompt de ejemplo está en inglés) |
| Licencia | lfm1.0 (licencia "other", enlazada en LICENSE) |
| Formato de pesos | safetensors (repo de 4,3 GB, librería lerobot) |

## Arquitectura y entrenamiento

El modelo parte del backbone LFM2-VL-450M, que combina un encoder visual SigLIP2 con el modelo de lenguaje LFM2. Sobre él se añade un tokenizador de acciones NAT con 4 latentes por chunk, 6.400 códigos por escala y 25.600 tokens de acción en total. Las entradas son cada imagen de cámara a su resolución nativa, más un prompt que describe la tarea, el setup del robot, el estado actual (normalizado a [-1, 1] por sus percentiles 1 y 99 y discretizado en 256 bins por valor) y el modo de control esperado. La salida es un chunk de 32 pasos de acción codificado como tokens NAT: 14 tokens por grupo de hasta 7 columnas de acción, con las acciones normalizadas a [-1, 1] por mínimo y máximo de cada columna antes de tokenizar.

El entrenamiento usa entropía cruzada sobre los tokens de acción con un z-loss de 1e-4. Se entrenan el modelo de lenguaje, el encoder visual, el proyector y las filas de tokens añadidas, mientras que los embeddings de tokens originales de LFM2-VL permanecen congelados. El preentrenamiento consta de 95.315 pasos con batch 12 sobre una mezcla multi-robot que incluye DROID, Bridge, RT-1, BC-Z, Franka, YAM bimanual y datos de SO-100/101. En inferencia se usa decodificación greedy restringida a los tokens de acción con caché KV; los tokens se generan en un hilo en segundo plano y cada grupo de 8 acciones se devuelve en cuanto sus tokens están listos. El chunking en tiempo real (`rtc_steps`) permite generar el siguiente chunk mientras se ejecutan las últimas acciones del actual, encadenándolos sin saltos.

## Capacidades

- Generación de acciones robóticas como tokens discretos a partir de imágenes de cámara, estado del robot e instrucción en lenguaje natural.
- Comprensión visual y de lenguaje heredada del backbone LFM2-VL-450M (encoder SigLIP2).
- Salida de chunks de 32 pasos con hasta 7 columnas de acción por grupo de 14 tokens.
- Streaming de acciones: con `n_action_steps=8` solo se generan 4 tokens por chunk y el robot arranca antes de completar el chunk.
- Chunking en tiempo real (`rtc_steps=8`) para encadenar chunks sin pausas ni saltos.
- Soporte de múltiples morfologías y modos de control: brazo simple Franka, SO-100/101, WidowX, bimanual YAM, Google Robot, con control en pose articular absoluta o pose delta del efector final.
- Adaptación a nuevos robots mediante descripción propia del setup en el prompt.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; el modelo ejecuta control motor, no planificación de agentes.
- Capacidades multilingües: no disponible.

## Casos de uso

- Fine-tuning en un brazo SO-100/101 de bajo coste: el modelo ya ha visto datos de SO-100/101 en el preentrenamiento, por lo que un `lerobot-train` con `--policy.type=nat_vla` y un dataset propio permite obtener una política de manipulación con relativamente pocos pasos (el ejemplo usa 50.000 pasos y batch 64).
- Manipulación bimanual con brazos YAM: el modelo incluye datos bimanuales YAM en la mezcla y admite hasta 7 columnas de acción por grupo, suficiente para controlar dos brazos con pose articular absoluta.
- Control en tiempo real de un robot móvil o brazo en producción: gracias al streaming y a `rtc_steps`, el robot no espera a que se genere el chunk completo; adecuado para tareas de pick-and-place continuas donde la latencia importa.
- Investigación en tokenización de acciones: al ser un VLA de 450M con tokenizador NAT abierto, sirve como banco de pruebas para estudiar decodificación autorregresiva de acciones frente a políticas de regresión continua.
- Despliegue en hardware de consumo: con 477M parámetros entrenados en bfloat16, el modelo cabe en GPUs consumer (ver sección de hardware), lo que permite iterar localmente sin clúster.
- Prototipado rápido de nuevas morfologías: el prompt incluye descripción libre del setup y del modo de control, de modo que un robot nuevo puede describirse sin reentrenar el tokenizador.
- Evaluación comparativa de políticas VLA: al estar integrado en LeRobot con `lerobot-rollout --inference.type=rtc`, se puede comparar contra otras políticas del ecosistema LeRobot en el mismo pipeline de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 4,3 GB en el repo; en bfloat16 los 540M parámetros suponen aproximadamente 1,1 GB, más el tokenizador NAT en float32 y las activaciones y caché KV del encoder visual. Se estima un consumo de 2-4 GB en bfloat16, aunque no se dispone de cifra oficial.
- GPU recomendadas: no disponible de forma oficial; por tamaño, una RTX 4090, RTX 3090 o A100/H100 son sobradas. Una GPU consumer de 8 GB debería bastar para inferencia en bfloat16.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090). No confirmado por el autor.
- Opciones de despliegue: LeRobot con la política `nat_vla` (`pip install "lerobot[nat_vla,training] @ git+https://github.com/ahadjawaid/lerobot-1.git@nat-vla"`), `lerobot-train` para fine-tuning, `lerobot-rollout --inference.type=rtc` para evaluación y servidor de políticas con `rtc_guided`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no se publican cifras. El diseño busca que el robot empiece a moverse tras 4 tokens generados con `n_action_steps=8`, y que con `rtc_steps=8` el siguiente chunk se genere mientras se ejecutan las últimas 8 acciones del actual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de acción | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NAT VLA 450M | 540M (477M entrenados + 63M tokenizador) | no disponible | Tokens NAT autorregresivos, chunk de 32 pasos | lfm1.0 | Hugging Face + LeRobot |
| LFM2-VL-450M (base) | ~450M | no disponible | Solo visión-lenguaje, sin acciones | lfm1.0 | Hugging Face |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Regresión / difusión continua | no disponible | LeRobot |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otras políticas VLA en la información proporcionada; la comparación se limita a características estructurales.

## Limitaciones y advertencias

- Licencia LFM1.0 (etiquetada como "other"): no es una licencia open source estándar; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- El modelo está pensado para fine-tuning, no para uso directo: el preentrenamiento es multi-robot y el rendimiento en un robot concreto depende del ajuste fino con datos propios.
- El dataset de fine-tuning debe incluir `meta/stats.json` con `q01` y `q99` para `observation.state` y `min` y `max` para `action`; sin estas estadísticas la normalización falla.
- El streaming de acciones solo aplica a acciones de hasta 7 columnas; con más columnas el chunk se entrega completo, lo que aumenta la latencia.
- Riesgo de alucinación y de acciones erróneas: al ser un modelo generativo autorregresivo, puede producir secuencias de acción inválidas o inseguras; se recomienda supervisión y límites de seguridad en el robot.
- Sesgos conocidos: no disponible; la mezcla de datos (DROID, Bridge, RT-1, BC-Z, Franka, YAM, SO-100/101) puede introducir sesgos hacia esas morfologías, entornos y distribuciones de tareas.
- Idiomas soportados no documentados; el prompt de ejemplo está en inglés y no se garantiza el comportamiento con instrucciones en castellano.
- Longitud de contexto no documentada; el prompt incluye estado, tarea y setup, pero no se especifica el límite de tokens.
- No se han publicado benchmarks ni métricas de éxito en tareas, lo que dificulta evaluar su rendimiento frente a alternativas.
- El modelo tiene pocas descargas (244) y likes (4); es un proyecto de investigación reciente, sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahad-j/nat-vla-450m
- Modelo base LFM2-VL-450M: https://huggingface.co/LiquidAI/LFM2-VL-450M
- Tokenizador NAT: https://huggingface.co/ahad-j/nat-tokenizer-h32-l4-c6400
- Colección NAT: https://huggingface.co/collections/ahad-j/nat-6afb97cbe6ada5d298c2c148
- Paper NAT: https://arxiv.org/abs/2611.28873
- Repositorio LeRobot con política nat_vla: https://github.com/ahadjawaid/lerobot-1.git (rama nat-vla)
