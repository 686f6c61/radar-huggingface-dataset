# kishor1123/GPT-S3.2-3M-Fusion

## Resumen

GPT-S3.2-3M-Fusion es un modelo de generacion de texto en ingles de 2.973.666 parametros desarrollado por el usuario kishor1123, derivado del checkpoint base AxiomicLabs/GPT-S3.2-3M. Se trata de un fine-tune de peso modificado que conserva la arquitectura original (8 capas transformer, dimension oculta de 144 y vocabulario de 4.096 tokens) y el tokenizador, pero con un ajuste orientado a mejorar las puntuaciones en tareas de opcion multiple y en aritmetica basica sin opciones de respuesta.

El modelo es relevante por su escala extrema (por debajo de 3 millones de parametros) y porque demuestra mejoras medibles sobre el checkpoint original: la media no ponderada de ARC-Easy, ARC-Challenge, PIQA y HellaSwag pasa de 37,69% a 42,18%, y en generacion aritmetica de sumas y restas de dos digitos pasa de un 0,1% de acierto a un 72,0% en el conjunto de 1.000 problemas. Estas mejoras tan elevadas en un modelo tan pequeno son un caso interesante para investigacion sobre capacitacion en modelos diminutos.

El modelo usa la arquitectura personalizada `gpts3_hybrid` incluida en el propio repositorio, requiere `trust_remote_code` y se distribuye bajo licencia Apache 2.0. Por su tamano y su ventana de contexto de 1.024 tokens, esta pensado para experimentacion, prototipado educativo y benchmarks de bajo coste, no para produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gpts3_hybrid` (transformer con codigo personalizado, 8 capas, hidden dimension 144, embeddings atados) |
| Parametros totales | 2.973.666 |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP32; el repo no incluye variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo de pesos de 11.913.328 bytes, precision FP32) |
| Vocabulario | 4.096 tokens |
| Tamano del repositorio | 0,0 GB (metadatos de Hub) |
| Modelo base | AxiomicLabs/GPT-S3.2-3M (commit b747f4a4b25e03ab2c39e32771cd262d399e20bc) |
| Libreria | transformers (requiere `trust_remote_code`) |
| Entorno de referencia | PyTorch 2.8.0 y Transformers 4.57.1 |
| SHA-256 de los pesos | cbe8a79c10f1d23f008e8d3db165abb5de6e9165f782e9a17693be9761085ee5 |

## Arquitectura y entrenamiento

La arquitectura declarada es `gpts3_hybrid`, implementada en codigo Python personalizado dentro del repositorio de Hugging Face. Segun los metadatos de la model card, consta de 8 capas transformer con una dimension oculta de 144, embeddings atados entre entrada y salida, un vocabulario de 4.096 tokens y una longitud de contexto de 1.024 tokens. Los pesos se almacenan en FP32 (archivo de 11,9 MB). No se proporciona informacion sobre si la "hibridacion" implica atencion lineal, capas SSM o cualquier otro mecanismo concreto; el autor no detalla la composicion interna.

El entrenamiento del fine-tune no esta documentado: no se indica el numero de tokens, la composicion del dataset, la existencia de RLHF o DPO ni los hiperparametros. Si se indica que los archivos Python, configuracion y tokenizador del modelo original permanecen sin cambios y que solo los pesos han sido modificados. El autor advierte que los resultados de benchmark y aritmetica informaron la seleccion del checkpoint, por lo que la generalizacion a ejemplos nuevos no esta establecida.

## Capacidades

- Generacion de texto autoregresiva en ingles con prompts de completado.
- Razonamiento basico de opcion multiple en tareas tipo ARC, PIQA y HellaSwag (rendimiento bajo pero mejorado respecto al original).
- Aritmetica elemental de sumas y restas de dos digitos en formato de ecuacion (`72 + 25 = `), con hasta 6 tokens generados en decodificacion greedy.
- Decodificacion greedy determinista y soporte de cache de claves/valores (`use_cache=True`).
- Capacidad multilingue: no disponible (solo ingles declarado).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio, modo thinking, etiquetas think: no disponible.

## Casos de uso

- Benchmarking de modelos diminutos: util como referencia controlada para medir cuanto mejora un fine-tune de menos de 3 millones de parametros en tareas de opcion multiple, con comparativa directa frente al checkpoint original.
- Investigacion educativa sobre LLM: permite ejecutar un modelo completo en CPU en milisegundos, lo que facilita demostraciones de tokenizacion, embeddings atados, cache de KV y decodificacion greedy.
- Pruebas de generacion aritmetica en formato de ecuacion: el modelo acierta 72,0% en 1.000 sumas y restas de dos digitos con hasta 6 tokens, por lo que sirve para estudiar el efecto del fine-tuning sobre tareas aritmeticas limitadas.
- Evaluacion diferencial de checkpoints: al compartir arquitectura y tokenizador con el modelo original, se puede usar para comparar el efecto de un ajuste sin cambiar la infraestructura de evaluacion.
- Prototipos de autocompletado de texto en ingles con requisitos minimos de memoria (cabe en cualquier GPU y en CPU), adecuado para validar pipelines de inferencia antes de escalar a modelos mayores.
- Test de integracion en pipelines de Transformers con `trust_remote_code`: sirve para validar que un entorno de desarrollo (PyTorch 2.8.0, Transformers 4.57.1) carga correctamente modelos con codigo personalizado.

## Benchmarks y rendimiento

| Benchmark | Preguntas | GPT-S3.2-3M original | Fusion | Cambio (pp) |
|---|---:|---:|---:|---:|
| ARC-Easy | 2.376 | 37,75% | 45,83% | +8,08 |
| ARC-Challenge | 1.172 | 23,12% | 27,99% | +4,86 |
| PIQA | 1.838 | 61,43% | 63,87% | +2,45 |
| HellaSwag | 10.042 | 28,45% | 31,02% | +2,57 |
| ArithMark-2 | 2.500 | 28,20% | 61,00% | +32,80 |
| ArithMark-3 | 1.000 | 35,50% | 54,10% | +18,60 |

Media no ponderada de ARC-Easy, ARC-Challenge, PIQA y HellaSwag: 37,69% en el original y 42,18% en Fusion. Las cuatro primeras tareas puntuan continuaciones por verosimilitud por caracter; ArithMark-2 y ArithMark-3 usan log-verosimilitud sumada. ARC usa conjuntos de test, PIQA y HellaSwag usan validacion. Todas las medidas son locales, con prompts zero-shot identicos y puntuacion en FP32.

Generacion aritmetica sin opciones (hasta 6 tokens, decoding greedy):

| Problemas | Original | Fusion | Fusion suma | Fusion resta |
|---:|---:|---:|---:|---:|
| 1.000 | 1/1000 (0,1%) | 720/1000 (72,0%) | 367/500 | 353/500 |
| 200 | 0/200 (0,0%) | 140/200 (70,0%) | 71/100 | 69/100 |

Modelado de lenguaje en WikiText-2 raw test: perplejidad de 46,446 en el original y 48,365 en Fusion (menor es mejor), evaluando 428.773 tokens siguientes en bloques independientes de hasta 256 tokens.

## Requisitos de hardware

- VRAM estimada: inferior a 50 MB en FP32 para los 2.973.666 parametros (archivo de pesos de 11,9 MB). No hay variantes cuantizadas publicadas; una cuantizacion a FP16 o INT8 reduciria aun mas el uso de memoria, pero no esta documentada.
- GPU recomendadas: cualquiera; el modelo cabe sobradamente en RTX 4090, RTX 3090, A100, H100 y GPUs integradas. El coste computacional es despreciable.
- Consumer GPU: si, cabe en cualquier GPU de consumo, incluidas tarjetas de muy baja gama y ejecucion en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (la unica via documentada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI por el uso de codigo personalizado.
- Latencia y throughput: no disponible. El autor solo indica que la generacion con y sin cache (`use_cache`) produjo agregados identicos en Fusion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados clave | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| GPT-S3.2-3M-Fusion | 2.973.666 | 1.024 | ARC-Easy 45,83%; PIQA 63,87%; suma/resta 72% | Apache 2.0 | Hugging Face |
| AxiomicLabs/GPT-S3.2-3M | ~2,97 M | 1.024 | ARC-Easy 37,75%; PIQA 61,43%; suma/resta 0,1% | no disponible | Hugging Face |

No se han identificado otros modelos comparables de esta escala y arquitectura en la informacion disponible; la comparativa principal es contra su propio modelo base.

## Limitaciones y advertencias

- Riesgo elevado de texto repetitivo o inexacto: el autor advierte explicitamente de que el modelo comete errores aritmeticos y puede generar texto repetitivo o incorrecto.
- Sesgos: no hay informacion sobre datos de entrenamiento ni sobre sesgos conocidos.
- Ventana de contexto muy corta (1.024 tokens) y solo ingles declarado, lo que limita el uso a tareas muy acotadas.
- Los resultados de benchmark y aritmetica se usaron para seleccionar el checkpoint, por lo que son indicativos y no pruebas de generalizacion; se requiere una evaluacion independiente en ejemplos nuevos.
- La perplejidad en WikiText-2 empeora ligeramente respecto al modelo original (48,365 frente a 46,446), lo que sugiere un compromiso entre tareas.
- Requiere `trust_remote_code`: es necesario revisar los archivos Python incluidos en el repositorio antes de habilitar la carga automatica de codigo.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion a Axiomic Labs (modelo, tokenizador e implementacion originales).
- Tamano del repositorio en el Hub de 0,0 GB y ausencia de variantes cuantizadas, lo que puede limitar su uso fuera de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kishor1123/GPT-S3.2-3M-Fusion
- Modelo base: https://huggingface.co/AxiomicLabs/GPT-S3.2-3M
- Commit de referencia del modelo base: https://huggingface.co/AxiomicLabs/GPT-S3.2-3M/tree/b747f4a4b25e03ab2c39e32771cd262d399e20bc
- Resultados de benchmark (CSV): https://huggingface.co/kishor1123/GPT-S3.2-3M-Fusion/resolve/main/benchmark_results.csv
- Licencia Apache 2.0: https://huggingface.co/kishor1123/GPT-S3.2-3M-Fusion/blob/main/LICENSE
