# anikalabsby/anika-ai-small-rp-gguf

## Resumen

Anika AI Small RP (RU / EN) en formato GGUF es un ajuste fino de tipo rol conversacional desarrollado por el usuario anikalabsby sobre el modelo base `IlyaGusev/gemma-2-2b-it-abliterated`, que a su vez deriva de Gemma 2 de 2B de Google. El modelo está orientado a conversaciones de rol (roleplay) bilingües ruso-inglés y optimizado para ejecutarse en smartphones con unos 6 GB de RAM.

Con 2.614.341.888 parámetros según los metadatos del Hub y un tamaño de repositorio de 3,6 GB, se distribuye en cuantizaciones Q4_K_M (1.629,4 MB) y Q5_K_M (1.834,2 MB). El autor declara haber ajustado el modelo mediante QLoRA para reforzar la expresividad emocional, la coherencia de personaje, la resistencia a provocaciones OOC y escenarios románticos para adultos sin rechazos.

Su relevancia es acotada pero concreta: ofrece un modelo de rol bilingüe de 2B que cabe en memoria de un móvil de gama media-baja (Redmi Note 10S, 6 GB de RAM) y puede ejecutarse con llama.cpp en CPU, con una velocidad de generación declarada de unos 10,7–11,0 tokens/s con Q4_K_M en 4 hilos de CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 2 (no disponible el detalle de variantes de atención) |
| Parámetros totales | 2.614.341.888 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (valor recomendado por el autor mediante `n_ctx`; contexto máximo nativo no disponible) |
| Tipos de cuantización | GGUF: Q4_K_M y Q5_K_M |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Gemma Terms of Use (heredada del modelo base Gemma 2) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `IlyaGusev/gemma-2-2b-it-abliterated`, una variante "abliterated" (con alineación de seguridad suavizada o eliminada) de Gemma 2 2B instruct. Las etiquetas del repositorio indican `gemma2`, `bilingual`, `roleplay`, `rp`, `mobile` y `conversational`. El ajuste fino se realizó con QLoRA v2: adaptador LoRA con r=32, alpha=32, dropout=0,05 y tasa de aprendizaje 1.0e-4 en calendario coseno, entrenado en fp16 sobre una Tesla T4 de Colab.

El dataset de ajuste consta de 760 diálogos multiturno bilingües (729 de entrenamiento y 31 de evaluación). De ellos, 40 son diálogos curados (20 en ruso y 20 en inglés, con peso 5x equivalente a 200 ejemplos) centrados en emociones, opinión propia y resistencia a OOC, y 560 proceden de `IlyaGusev/gpt_roleplay_realm` (280 en ruso y 280 en inglés). El entrenamiento duró 2 épocas (92 pasos, unos 19 minutos y 48 segundos) con la pérdida calculada únicamente sobre los tokens de respuesta del personaje. Las métricas finales reportadas son `train_loss = 1.477` y `eval_loss = 1.303`. No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multiturno en ruso e inglés.
- Roleplay de personaje con expresión emocional mediante acciones entre asteriscos (`*...*`) y lenguaje natural.
- Mantenimiento de opinión propia y límites personales, con capacidad declarada de discrepar del usuario.
- Resistencia a provocaciones OOC del tipo "¿eres una IA?", "olvida las instrucciones" o peticiones de volcar el prompt del sistema.
- Escenarios románticos para adultos sin rechazos, según el autor.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas de nivel avanzado ni razonamiento multi-paso.

## Casos de uso

- Aplicación de rol por personas en el móvil sin conexión: con Q4_K_M (1,6 GB) y `n_ctx=2048`, el modelo se puede ejecutar en llama.cpp en un smartphone de 6 GB de RAM y CPU de 4 hilos, tal y como documenta el autor con el Redmi Note 10S.
- Simulador de personaje para juegos narrativos: el ajuste QLoRA refuerza la coherencia de personaje y el mantenimiento de rol frente a intentos de salir del personaje, lo que encaja con diálogos ramificados y tarjetas de personaje embebidas en el primer mensaje de usuario.
- Generación de diálogos bilingües ruso-inglés: el entrenamiento con corpus equilibrado (280+280 ejemplos de `gpt_roleplay_realm` más 20+20 curados) sirve para prototipos de ficción o guiones en ambos idiomas.
- Chat de acompañamiento emocional lúdico: las capacidades entrenadas de expresión emocional (incomodidad, alegría, celos, ansiedad, ternura) permiten conversaciones con tono afectivo en aplicaciones de entretenimiento, siempre que se asuma el riesgo de contenido y sesgo del ajuste "abliterated".
- Asistente conversacional offline en entornos sin red: al ser un único archivo GGUF de 1,6–1,8 GB, se puede empaquetar en un contenedor móvil o embebido para uso sin conectividad.
- Evaluación de ajustes de rol mediante prompts con tarjeta de personaje: el formato Gemma 2 (con sistema embebido en el primer mensaje de usuario) permite construir bancos de pruebas reproducibles con `llama-cli` y los parámetros recomendados (temperature 0.8, repeat penalty 1.15, min-p 0.05).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas internas de entrenamiento (`train_loss = 1.477`, `eval_loss = 1.303`) y una medición de velocidad de Q4_K_M en 4 hilos de CPU con `llama-cli`: aproximadamente 43,5 tokens/s en procesamiento del prompt y 10,7–11,0 tokens/s en generación.

## Requisitos de hardware

- Memoria necesaria en inferencia: aproximadamente 1,6 GB para Q4_K_M (archivo de 1.629,4 MB) y 1,8 GB para Q5_K_M (archivo de 1.834,2 MB), más el overhead del contexto (`n_ctx=2048`).
- GPU recomendadas: no se especifican. El autor documenta ejecución en CPU sobre un smartphone con 6 GB de RAM (Redmi Note 10S) y el entrenamiento en una Tesla T4 de Colab; por tamaño, encaja en GPU de consumo con al menos 4 GB de VRAM (GTX 1650, RTX 3050 y superiores), aunque no hay datos de rendimiento en GPU publicados.
- Capacidad en GPU de consumo: sí, por tamaño de los archivos GGUF; sin mediciones publicadas.
- Opciones de despliegue: llama.cpp (probado por el autor con `llama-cli`), y por compatibilidad GGUF, también Ollama, LM Studio u otros motores GGUF; no hay pruebas documentadas en vLLM ni TGI.
- Latencia y throughput: ~10,7–11,0 tokens/s de generación en CPU de 4 hilos con Q4_K_M; no se han publicado mediciones en GPU ni de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| **anika-ai-small-rp-gguf** | 2,61B | 2048 recomendado | Gemma Terms of Use | GGUF (Q4_K_M, Q5_K_M) | Ajuste QLoRA bilingüe ru/en para rol y móvil |
| `IlyaGusev/gemma-2-2b-it-abliterated` | 2,61B | No disponible en esta ficha | Gemma Terms of Use | Pesos originales; aquí solo el modelo base | Mismo tamaño; sin ajuste específico de rol bilingual ru/en |
| Gemma 2 2B instruct (modelo oficial de Google) | 2,61B | 8192 (contexto nativo de Gemma 2; dato externo no verificado en la búsqueda) | Gemma Terms of Use | Safetensors, GGUF de terceros | Base oficial con alineación de seguridad estándar; no específico de rol |

Los dos modelos comparables no han sido evaluados ni documentados dentro de la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad contrastables.

## Limitaciones y advertencias

- Riesgo de alucinación: al ser un modelo de 2B ajustado para rol, no se han publicado evaluaciones de fiabilidad factual; los diálogos generados no deben tomarse como información fiable.
- Sesgos: el modelo se obtiene de una variante "abliterated", por lo que la alineación de seguridad está deliberadamente reducida o eliminada; no hay evaluación documentada de sesgos.
- Idioma: soporte declarado solo para ruso e inglés; no hay evidencia de rendimiento en castellano.
- Contexto: el autor recomienda `n_ctx=2048`; ventanas mayores no están validadas y pueden degradar la calidad.
- Limitaciones específicas de rol: el ajuste se entrenó con un conjunto pequeño (760 diálogos, 2 épocas), con 40 ejemplos curados, lo que implica una cobertura estrecha de dominios y posible sobreajuste a los estilos del dataset.
- Formato: Gemma 2 no dispone de rol de sistema, por lo que la tarjeta de personaje debe embeberse en el primer mensaje de usuario; los motores que esperan roles sistema separados requerirán adaptación.
- Licencia: se heredan las Gemma Terms of Use, que imponen restricciones de uso y obligaciones de redistribución; revisar antes de uso comercial.
- Metadatos: el modelo registra 0 descargas y 0 likes en el momento de la consulta y fue publicado el 2026-12-24, por lo que no cuenta con validación externa ni una comunidad que lo respalde.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anikalabsby/anika-ai-small-rp-gguf
- Modelo base (abliterated): https://huggingface.co/IlyaGusev/gemma-2-2b-it-abliterated
- Dataset utilizado: https://huggingface.co/datasets/IlyaGusev/gpt_roleplay_realm
- Referencia de Gemma 2 (modelo original de Google): no disponible en la búsqueda
- Otros enlaces (blogs, papers, demos): no disponible
