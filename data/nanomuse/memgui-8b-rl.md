# nanoMuse/MemGUI-8B-RL

## Resumen

MemGUI-8B-RL es un modelo de vision-lenguaje (VLM) de 8.767 millones de parametros disenado como politica de agente GUI para tareas largas en Android. Lo desarrolla nanoMuse y se inicializa a partir de MemGUI-8B-SFT, un Qwen3-VL-8B-Instruct ajustado sobre el conjunto MemGUI-3K. El modelo usa la interfaz Context-as-Action (ConAct) de MemGUI-Agent: en cada paso elige entre ejecutar una accion GUI o realizar una operacion de memoria, y ademas decide que pasos plegar (fold) en un resumen.

La relevancia del modelo reside en que aborda el problema del contexto en agentes GUI de horizonte extenso mediante gestion activa de la memoria: el propio modelo decide cuando resumir y que pasos condensar, en lugar de depender de una ventana de contexto pasiva. El ajuste final se realiza con FARPO (Folding-Aware Reward-Decoupled Policy Optimization), un metodo de aprendizaje por refuerzo con recompensas desacopladas por tipo de accion.

Se distribuye bajo licencia Apache 2.0, con pesos en BF16 en cuatro shards de safetensors (17,5 GB totales) y soporte para la libreria transformers con arquitectura Qwen3-VL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision-lenguaje (familia Qwen3-VL, tipo qwen3_vl) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards, ~17,5 GB en BF16) |

## Arquitectura y entrenamiento

El modelo es una politica VLM de la familia Qwen3-VL-8B construida en tres fases. Primero, un Qwen3-VL-8B-Instruct ajustado por SFT sobre el conjunto MemGUI-3K da lugar a MemGUI-8B-SFT. Sobre esa base se aplica el ajuste por refuerzo FARPO, que muestrea cinco respuestas por prompt y estandariza por separado las recompensas de formato, tipo de accion, parametro de accion y plegado (fold) dentro de cada grupo, ponderandolas con pesos 0.1, 0.4, 0.4 y 0.1 respectivamente. El muestreador de entrenamiento conserva todos los plegados de rango validos y muestrea plegados de un solo paso en una proporcion 9:1 entre rangos y pasos.

El mecanismo central es la interfaz ConAct, en la que la salida del modelo puede ser una accion GUI o una edicion de contexto (operacion de memoria o plegado de pasos en resumen). El checkpoint publicado corresponde al paso de optimizador 100. FARPO solo puntua las fronteras (boundaries) de los plegados, no la exactitud factual de los resumenes generados.

## Capacidades

- Comprension de capturas de pantalla (image-text-to-text) para decidir acciones de GUI en Android.
- Generacion de acciones GUI y de operaciones de memoria en una misma interfaz (ConAct).
- Decision activa de plegado de pasos en resumenes para gestionar el contexto de horizonte largo.
- Razonamiento multi-paso orientado a agentes de GUI con historial plegado, memoria de interfaz y pasos recientes como entrada.
- Ejecucion como politica de un bucle de agente controlado por un runtime que aplica las ediciones de contexto y ejecuta las acciones elegidas.
- Capacidades multilingues: no disponible.
- Modo thinking o tool calling generico: no disponible como caracteristica anunciada.

## Casos de uso

- Automatizacion de tareas largas en Android: el modelo actua como politica que decide en cada paso una accion GUI o una operacion de memoria, adecuado para flujos de many steps donde condensar pasos evita desbordar el contexto.
- Agentes moviles de benchmarking en investigacion: uso como baseline para MemGUI-Bench y MobileWorld con el runtime de MemGUI-Agent, ya que el modelo libera logs de evaluacion y protocolo.
- Gestion proactiva de memoria en asistentes moviles: aprovechar que el propio modelo decide que pasos plegar para resumir procedimientos sin intervencion manual del desarrollador.
- Investigacion en RL para agentes: el checkpoint y la receta FARPO (recompensas desacopladas por tipo de accion) son una referencia para experimentos de aprendizaje por refuerzo con recompensas multiplicadas.
- Evaluacion out-of-distribution de generalizacion GUI: el modelo esta evaluado en el subconjunto MobileWorld GUI-only, util como candidato para validar generalizacion a entornos no vistos.
- Prototipado de agentes de interfaz conversacionales: la interfaz ConAct permite mezclar acciones y memoria, util para experimentar con planificacion de procedimientos que requieren recordar pasos previos.
- Integracion en pipelines de investigacion con transformers: el modelo carga con Qwen3VLForConditionalGeneration y AutoProcessor, lo que facilita su uso en scripts de rollout y evaluacion automatica.

## Benchmarks y rendimiento

| Politica | MemGUI-Bench Pass@1 | MemGUI-Bench Pass@3 | IRR | MobileWorld GUI-only (OOD) |
|---|---:|---:|---:|---:|
| MemGUI-8B-SFT | 23,4% | 35,9% | 30,2% | 17,9% |
| MemGUI-8B-RL | 30,5% | 48,4% | 39,0% | 19,7% |

El modelo RL resuelve 62 de 128 tareas de MemGUI-Bench en tres intentos. IRR mide la retencion de informacion en tareas intensivas en memoria. En MobileWorld (OOD, GUI-only) resuelve 23 de 117 tareas en un intento. La fila SFT es el baseline publicado de MemGUI-Agent. En las 38 tareas mas dificiles de MemGUI-Bench, el modelo resuelve 11 en tres intentos frente a 13 del SFT. Las evaluaciones se realizan en entornos de test Android.

## Requisitos de hardware

- VRAM estimada: para pesos BF16 completos (~17,5 GB) se necesitan al menos ~20 GB de VRAM de inferencia; con cuantizacion no publicada no hay cifras oficiales.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o mas para BF16; el modelo se carga con dtype=torch.bfloat16 y device_map=auto.
- Consumer GPU: cabe en RTX 4090 (24 GB) en BF16 para los pesos, con margen limitado para contexto; no hay cifras oficiales de cuantizacion para GPUs menores.
- Despliegue: libreria transformers con soporte Qwen3-VL, PyTorch y Accelerate. No se anuncian procedimientos especificos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemGUI-8B-RL | 8,77B | No disponible | MemGUI-Bench 30,5% Pass@1 / 48,4% Pass@3; IRR 39,0%; MobileWorld 19,7% | Apache 2.0 | Hugging Face, safetensors |
| MemGUI-8B-SFT | 8,77B | No disponible | MemGUI-Bench 23,4% Pass@1 / 35,9% Pass@3; IRR 30,2%; MobileWorld 17,9% | No disponible | Hugging Face |
| lgy0404/MemGUI-8B-SFT (base) | No disponible | No disponible | Baseline de MemGUI-Agent | No disponible | Hugging Face |

No se dispone de datos de otros agentes GUI comparables en la informacion proporcionada para completar la comparativa.

## Limitaciones y advertencias

- FARPO puntua las fronteras de los plegados, no la exactitud factual de los resumenes; el agente puede perder el hilo de un procedimiento.
- En las 38 tareas mas dificiles de MemGUI-Bench, MemGUI-8B-RL resuelve 11 en tres intentos frente a 13 de MemGUI-8B-SFT: el RL no mejora en esas tareas.
- Las evaluaciones reportadas usan entornos de test Android; no hay evidencia de rendimiento en otras plataformas.
- No se publican datos de idiomas soportados ni de longitudes de contexto.
- No se publican tipos de cuantizacion ni requisitos de hardware oficiales.
- El checkpoint corresponde al paso de optimizador 100; no se indica si es el mejor checkpoint.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y cumplimiento de los terminos de la licencia; no se indican restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nanoMuse/MemGUI-8B-RL
- Paper: https://nano-muse.github.io/MemGUI-RL/paper.pdf
- Proyecto: https://nano-muse.github.io/MemGUI-RL/
- Codigo: https://github.com/nano-muse/MemGUI-RL
- Plantillas de prompt ConAct: https://github.com/nano-muse/MemGUI-RL/tree/main/examples/format_prompt
- Dataset de entrenamiento: https://huggingface.co/datasets/nanoMuse/MemGUI-3K-Verl
- Logs de evaluacion: https://huggingface.co/datasets/nanoMuse/MemGUI-RL-Eval
- MemGUI-Agent runtime: https://github.com/kwai/MemGUI-Agent
- Modelo base SFT: https://huggingface.co/lgy0404/MemGUI-8B-SFT
- Dataset SFT: https://huggingface.co/datasets/lgy0404/MemGUI-3K
