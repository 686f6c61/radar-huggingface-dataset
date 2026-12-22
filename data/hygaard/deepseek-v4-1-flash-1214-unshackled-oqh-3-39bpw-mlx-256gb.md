# Hygaard/DeepSeek-V4.1-Flash-1214-Unshackled-oQh-3.39bpw-MLX-256GB

## Resumen

DeepSeek-V4.1-Flash-1214-Unshackled-oQh-3.39bpw-MLX-256GB es una cuantización de 3,39 bits por peso (BPW) del checkpoint FP8 DERISKED de Blackfrost-Research, que a su vez parte de DeepSeek-V4.1-Flash-1214 de DeepSeek. La publica el usuario Hygaard en Hugging Face como modelo MLX de 28 archivos de pesos orientado a Apple Silicon, con el objetivo explícito de servir cuatro peticiones simultáneas de 1M de tokens en un Mac de 256 GB de memoria unificada.

El modelo es un transformer MoE (mixture of experts) con mecanismo MTP (multi-token prediction) y una componente Engram que se mantiene en FP8 y se descarga a SSD. El checkpoint resultante ocupa 412,68 GiB, de los cuales 188,83 GiB corresponden a las tablas Engram y sus escalas. La cuantización reduce el peso fuera de Engram a 3,39 BPW (223,85 GiB para 566.591.466.194 parámetros), partiendo de un modelo base de 258,7 mil millones de parámetros en el Hub.

Su relevancia práctica es acotada pero clara: permite ejecutar un MoE de más de 250B parámetros con ventana de 1M de tokens en hardware Apple Silicon de gama alta, algo que normalmente exige clústeres de GPU. La etiqueta "abliterated" indica que el checkpoint ha sido modificado para eliminar mecanismos de rechazo, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP y componente Engram (según tags y model card) |
| Parametros totales | 258.739.520.546 (metadatos del Hub); 566.591.466.194 en el conteo de pesos cuantizados fuera de Engram citado en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M de tokens (medido en benchmarks del autor) |
| Tipos de cuantizacion | oQh 3,39 BPW (MLX); Engram en FP8 con offload a SSD |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 28 archivos de pesos |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) y predicción multi-token (MTP), al que se añade una componente Engram que el autor mantiene en FP8 con descarga a SSD para no ocupar memoria unificada. El checkpoint deriva de Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8, que aplicó *Domain Weight Modification* (DWM) sobre DeepSeek-V4.1-Flash-1214 original, y posteriormente fue convertido a oQh v2 a 3,39 BPW excluyendo Engram. La cuantización se ejecuta con oMLX 0.8.7.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La model card sí documenta la fidelidad de la cuantización: sobre 33.746 predicciones de siguiente token en 126 ejemplos, el modelo cuantizado coincide con el checkpoint Blackfrost FP8 en el 91,84% de los casos (96,74% en código) y en el 100% de las 11.937 posiciones donde Blackfrost asignaba al menos un 90% de probabilidad a su primera opción. La divergencia KL completa es de 0,03334 nats frente a Blackfrost y 0,03749 nats frente a DeepSeek original; la diferencia entre ambos checkpoints fuente es de 0,01240 nats.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M de tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), lo que incluye entrada multimodal de imagen.
- Razonamiento de código: los benchmarks internos del autor usan prompts de Python y miden fidelidad de predicción del 96,74% en código.
- Decodificación concurrente: soporta varias peticiones en paralelo con prefijo compartido en caché, con tasas combinadas medidas de hasta 175,3 tokens/s en 16K y 4 flujos.
- Predicción multi-token (MTP) por arquitectura.
- Capacidad de "abliteración": el checkpoint ha sido modificado para suprimir mecanismos de rechazo (no es una capacidad funcional, sino un cambio de comportamiento).
- Tool calling, function calling y razonamiento agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos en un Mac: con 1M de tokens de contexto, el modelo puede ingerir un codebase entero y responder preguntas sobre él en una sola pasada, sin trocear el contexto. La tasa de decodificación medida a 1M es de 142,8 tokens/s con una petición.
- Servidor local multi-usuario en Apple Silicon: el caso de uso declarado por el autor es atender cuatro peticiones concurrentes de 1M de tokens en 256 GB de memoria unificada con prefijo compartido, logrando 137,26 tokens/s combinados. Es adecuado para equipos pequeños que quieran un endpoint propio sin GPU.
- Procesamiento de documentos largos con imagen: al ser un pipeline image-text-to-text, puede recibir páginas escaneadas o capturas junto con texto y razonar sobre el conjunto, útil para extracción de información de informes extensos.
- Asistencia de programación con contexto de proyecto: la fidelidad de cuantización en código (96,74%) y la ventana de 1M permiten mantener archivos relacionados en contexto; la decodificación a 32K-128K ronda 105-114 tokens/s por petición.
- Evaluación de modelos y experimentos de alineación: al ser una variante "abliterated" derivada de un checkpoint DERISKED, sirve para estudiar el efecto de la eliminación de rechazos sobre el comportamiento, comparando contra el modelo base con las métricas KL que publica el autor.
- Investigación sobre cuantización extrema en MoE: el repo documenta el proceso oQh a 3,39 BPW con Engram en FP8 y offload a SSD, lo que lo convierte en una referencia reproducible para estudiar el compromiso entre tamaño y fidelidad en modelos de más de 250B parámetros.
- Despliegue offline en portátil de gama alta: con 412,68 GiB de pesos, un Mac Studio o MacBook Pro con 256 GB o más puede ejecutar el modelo sin conexión, útil en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son medidas de throughput del autor en un M5 Ultra con oMLX 0.8.7:

| Contexto | Flujos | Prefill por petición (tok/s) | Prefill combinado (tok/s) | Decode por petición (tok/s) | Decode combinado (tok/s) |
|---|---:|---:|---:|---:|---:|
| 4K | 1 | 1.642 | 1.642 | 108,9 | 108,9 |
| 16K | 4 | 549 | 1.785 | 39,4 | 175,3 |
| 64K | 1 | 3.182 | 3.182 | 105,7 | 105,7 |
| 128K | 4 | 652 | 2.513 | 38,1 | 169,7 |
| 256K | 4 | 640 | 2.505 | 35,0 | 156,1 |
| 512K | 1 | 2.687 | 2.687 | 168,1 | 168,1 |
| 512K | 4 | 516 | 2.002 | 28,1 | 164,2 |
| 1M | 1 | 1.248 | 1.248 | 142,8 | 142,8 |
| 1M | 2 | 553 | 1.102 | 63,7 | 134,6 |
| 1M | 4 | 274 | 1.048 | 33,4 | 137,3 |

Las cifras de 1M × 4 usan prefijo compartido en caché (1.040.378 tokens cacheados, solo los últimos 6 tokens sin caché); el resto de prefill se midió sin caché. El pico de memoria de oMLX con cuatro peticiones a 1M fue de 243,69 GiB.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 443,1 GB en disco y los pesos suman 412,68 GiB; el pico medido con cuatro peticiones de 1M fue de 243,69 GiB, por lo que se requiere un equipo con al menos 256 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta con 256 GB o más (el autor midió en un M5 Ultra). No hay datos de ejecución en NVIDIA.
- Cabe en GPU de consumo: no. Ni siquiera en RTX 4090 (24 GB) ni en configuraciones multi-GPU convencionales sin offload agresivo.
- Opciones de despliegue: MLX mediante oMLX 0.8.7 (con soporte de oQh v2 y SSD Engram offload). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: prefill de 1.248 tok/s por petición a 1M y decode de 142,8 tok/s con un flujo; con cuatro flujos a 1M, 274 tok/s de prefill por petición y 137,3 tok/s combinados de decode.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hygaard/DeepSeek-V4.1-Flash-1214-Unshackled-oQh-3.39bpw-MLX-256GB | 258,7B (metadatos Hub) | 1M | MIT | Hugging Face, formato MLX | Cuantizado a 3,39 BPW, abliterated |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | no disponible | no disponible | no disponible | Hugging Face, FP8 | Checkpoint base con DWM |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | Hugging Face | Modelo original de DeepSeek |

No se dispone de datos suficientes para comparar rendimiento académico ni contexto de los modelos alternativos. La única comparación cuantitativa disponible es la divergencia KL entre checkpoints (0,03334 nats frente a Blackfrost FP8 y 0,03749 nats frente a DeepSeek FP8).

## Limitaciones y advertencias

- El checkpoint está "abliterated": se han modificado los pesos para eliminar mecanismos de rechazo, lo que puede producir respuestas inapropiadas o inseguras en dominios sensibles. No es apto para producción orientada al público sin filtros adicionales.
- La cuantización a 3,39 BPW introduce divergencia respecto al modelo original: la coincidencia top-1 baja al 91,55% frente a DeepSeek FP8. En tareas sensibles a la precisión (matemáticas, código crítico) conviene validar.
- El modelo está pensado y medido exclusivamente para Apple Silicon con MLX; no hay datos de ejecución en CUDA ni de compatibilidad con vLLM o llama.cpp.
- Requiere 256 GB de memoria unificada para el caso de uso declarado (cuatro peticiones de 1M). En equipos con menos memoria el modelo no cabe o exige offload extremo.
- No se especifican idiomas soportados ni datos de sesgo; la model card no documenta evaluación multilingüe.
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad ni de seguimiento de instrucciones en la información disponible.
- La licencia MIT permite uso comercial, pero el comportamiento abliterated puede chocar con políticas de contenido de plataformas y con requisitos regulatorios.
- El repo pesa 443,1 GB, lo que implica tiempos de descarga y almacenamiento considerables.
- Solo 78 descargas y 0 likes en el momento de la consulta: comunidad pequeña, sin validación externa del rendimiento declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-Unshackled-oQh-3.39bpw-MLX-256GB
- Checkpoint base (Blackfrost DERISKED FP8): https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8/tree/aa4197369d1c97db667bf5ae2f0cdd40b8489311
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Runtime oMLX 0.8.7: https://github.com/jundot/omlx/releases/tag/v0.8.7
- Gráfica de throughput por longitud de contexto: https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-Unshackled-oQh-3.39bpw-MLX-256GB/resolve/main/charts/lines.png
- Gráfica de tasas por petición y combinadas: https://huggingface.co/Hygaard/DeepSeek-V4.1-Flash-1214-Unshackled-oQh-3.39bpw-MLX-256GB/resolve/main/charts/bars.png
