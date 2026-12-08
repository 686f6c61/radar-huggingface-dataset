# 2002pcm/uniq01-open-door-a2-nero-ee-v2-step8000-ema

## Resumen

UNiQ-0.1 V2 es un checkpoint de política visión-lenguaje-acción (VLA) orientado a robótica móvil de manipulación, desarrollado por el usuario 2002pcm. Se trata de un ajuste fino del modelo base nvidia/Cosmos-Reason2-2B, especializado en la tarea concreta de apertura de puertas con un robot móvil equipado con base A2 y manipulador NERO. El modelo recibe imágenes de cabeza y muñeca, el estado de cuerpo completo y una instrucción en lenguaje natural, y predice secuencias de acciones motoras.

Técnicamente emplea flow matching con anclaje (Anchor flow matching) y decodificación mediante Sampling MPC. El checkpoint publicado corresponde a los pesos EMA del paso 8.000 de entrenamiento. Genera 40 acciones a 30 Hz que incluyen comandos de efector final, pinza y velocidad de la base, lo que lo sitúa como una política de control de bajo nivel más que como un modelo de propósito general.

Su relevancia es acotada: es un artefacto de investigación muy específico, con cero descargas y sin licencia declarada, pensado para reproducir un experimento concreto de manipulación móvil. No obstante, ilustra el patrón de reutilización de modelos VLA grandes (Cosmos-Reason2-2B) como columna vertebral de políticas robóticas especializadas mediante ajuste fino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action derivada de nvidia/Cosmos-Reason2-2B con flow matching |
| Parámetros totales | 491.039.371 (según safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible (las instrucciones son en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | nvidia/Cosmos-Reason2-2B |
| Salida | 40 acciones a 30 Hz (efector final, pinza, velocidad de base) |
| Pasos de denoising | 10 |
| Candidatos de muestreo | 8 |

## Arquitectura y entrenamiento

El modelo parte de nvidia/Cosmos-Reason2-2B, un modelo visión-lenguaje, y lo adapta como política de acción mediante flow matching con anclaje. La entrada combina observaciones visuales (cámara de cabeza y de muñeca), el estado de cuerpo completo del robot y una instrucción textual. La salida es un chunk de 40 acciones a 30 Hz que codifica comandos de efector final, apertura de pinza y velocidad de la base móvil, lo que permite controlar simultáneamente el manipulador y la plataforma.

El checkpoint publicado corresponde a los pesos EMA del paso 8.000. La inferencia utiliza 10 pasos de denoising y 8 candidatos seleccionados mediante Sampling MPC (control predictivo por muestreo). No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO; al tratarse de una política robótica, el ajuste se habría realizado presumiblemente por imitación sobre demostraciones, pero este extremo no está confirmado en la información disponible.

## Capacidades

- Predicción de acciones motoras de manipulación móvil: comandos de efector final, pinza y velocidad de base.
- Generación de chunks de 40 acciones a 30 Hz para control de frecuencia media.
- Procesamiento multimodal de entrada: imágenes de cabeza y muñeca más estado propioceptivo de cuerpo completo.
- Condicionamiento por instrucción en lenguaje natural para especificar la tarea (por ejemplo, abrir una puerta).
- Muestreo con múltiples candidatos (8) y selección mediante MPC para robustecer la ejecución.
- Ejecución de una tarea concreta de manipulación móvil (apertura de puertas) sobre la plataforma A2+NERO.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Apertura autónoma de puertas en robótica móvil de servicio: el modelo convierte instrucciones como "abre la puerta" en trayectorias de efector final, pinza y base, adecuado para robots que deben transitar entornos domésticos u oficinas.
- Investigación en políticas VLA: sirve como referencia reproducible de ajuste fino de Cosmos-Reason2-2B para control robótico, útil para comparar estrategias de flow matching frente a difusión o regresión directa.
- Evaluación de esquemas de muestreo: al exponer configuraciones de denoising steps y número de candidatos, permite estudiar el compromiso entre latencia y precisión de la política con Sampling MPC.
- Replay offline de demostraciones: el propio autor evalúa el modelo en replay sobre demostraciones retenidas, por lo que es útil como banco de pruebas para métricas de error de comando normalizado.
- Control de plataformas móviles manipuladoras: la inclusión de velocidad de base lo hace aplicable a robots con base móvil que deben coordinar desplazamiento y manipulación.
- Punto de partida para ajuste fino en tareas de manipulación similares: al estar construido sobre un VLM de 2B, puede reutilizarse como inicialización para otras tareas de manipulación móvil con datos propios.

## Benchmarks y rendimiento

El autor reporta una única métrica en la model card: con ocho candidatos y Sampling MPC, el error de comando normalizado fue de 0,05773, promediado sobre tres semillas de inferencia y las mismas cinco demostraciones retenidas, evaluando offline las primeras diez acciones de cada chunk.

| Métrica | Valor | Condiciones |
|---|---|---|
| Error de comando normalizado | 0,05773 | 8 candidatos, Sampling MPC, 3 semillas, 5 demostraciones retenidas, primeras 10 acciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 491 millones de parámetros, en bf16/fp16 los pesos ocupan aproximadamente 1 GB; el repositorio completo es de 2,0 GB, por lo que se estima un consumo de VRAM de entre 2 y 4 GB incluyendo activaciones y buffers de inferencia, aunque no se dispone de una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería ser suficiente; una RTX 4090, A100 o H100 sobran para este tamaño, y una RTX 3060/4060 de 8-12 GB sería adecuada.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño reducido del modelo.
- Opciones de despliegue: el autor proporciona un servidor de política (`scripts/eval/serve_policy.py`) que carga el snapshot y sirve inferencia; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican directamente a una política de acción.
- Latencia y throughput: no disponibles. La inferencia usa 10 pasos de denoising y 8 candidatos, lo que multiplica el coste por candidato; el control opera a 30 Hz para las acciones, pero no se documenta si la política se ejecuta en tiempo real a esa frecuencia.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. Como referencia, se compara con su modelo base y con la categoría general de políticas VLA:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UNiQ-0.1 V2 (este) | 491 M | no disponible | Manipulación móvil (apertura de puertas) | no disponible | Hugging Face, 0 descargas |
| nvidia/Cosmos-Reason2-2B | ~2 B (según nombre) | no disponible | Visión-lenguaje general | no disponible | Hugging Face (modelo base) |
| Políticas VLA de referencia (p. ej. RT-2, OpenVLA) | no disponible | no disponible | Manipulación general | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una tarea y plataforma concretas (apertura de puertas con A2+NERO), por lo que su generalización a otras tareas o robots no está demostrada.
- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- Idiomas no declarados: se desconoce qué idiomas admiten las instrucciones de lenguaje natural.
- Evaluación limitada: la única métrica reportada es un error de comando normalizado en replay offline sobre cinco demostraciones; no hay evaluación en robot real ni en entornos diversos, lo que limita la confianza en el rendimiento en producción.
- Riesgo de alucinación de acciones: como política generativa, puede producir comandos plausibles pero incorrectos ante observaciones fuera de distribución.
- Sesgos: no documentados; al entrenarse sobre un conjunto reducido de demostraciones, puede heredar sesgos de las trayectorias humanas y de las condiciones de iluminación o disposición de las puertas del dataset.
- Cero tracción comunitaria (0 descargas, 0 likes) y publicación reciente (diciembre de 2026), por lo que no existe validación independiente.
- Dependencia del servidor de política del autor: el despliegue requiere su script de inferencia y la configuración exacta (10 pasos, 8 candidatos) para reproducir los resultados reportados.
- Sin información sobre el contexto de entrada ni sobre la resolución de las imágenes, lo que complica la integración con otros pipelines.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2002pcm/uniq01-open-door-a2-nero-ee-v2-step8000-ema
- Modelo base: https://huggingface.co/nvidia/Cosmos-Reason2-2B
