# Jpluethe/Loyal-6GB-Snapdragon-X2-GGUF

## Resumen

Loyal-6GB-Snapdragon-X2-GGUF es una publicacion experimental de Jpluethe que reempaqueta el checkpoint ternario LoyalAI/loyal-6gb para su evaluacion en CPU ARM64 y en la NPU Hexagon v81 de los SoC Snapdragon X2. El modelo base contiene 26.895.998.464 parametros en pesos completos y es de tipo transformer denso con pesos ternarios (matrices TQ1_0), orientado a generacion de texto conversacional. Esta variante convierte las 400 matrices ternarias densas a cuantizacion Q2_0 en formato GGUF, lo que permite ejecutar el modelo con llama.cpp y runtimes compatibles en Linux ARM64 sin SDK de Qualcomm para la ruta de CPU.

El interes practico de esta ficha no es el rendimiento del modelo en si, sino la evidencia de despliegue local: en pruebas de generacion codiciosa con prompt corto ("The capital of France is") y 12 hilos de CPU se obtuvieron 13,72 tokens/s con los pesos TQ1_0 originales y 12,45 tokens/s con la variante Q2_0 emparejada con activaciones Q8_K, con diferencia maxima de logits de 0 en ambos casos frente a la referencia. El fichero repackeado ocupa 7,87 GB, mas que el checkpoint original de 6,16 GB, porque Q2_0 con bloques de 64 valores y escala FP16 es menos compacto que el formato ternario TQ1_0.

Es relevante ahora porque documenta una ruta reproducible de inferencia de un modelo de casi 27.000 millones de parametros en hardware ARM de portatil, con mediciones de latencia y verificacion de pesos, y porque el proyecto incluye un runtime parcheado con kernels NEON y una transformada de Hadamard explicita que los runners GGUF estandar pueden no implementar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con matriz de pesos ternarios (TQ1_0 en el original; repackeado a Q2_0 en esta variante) |
| Parametros totales | 26.895.998.464 segun metadatos del Hub; 24.326.963.200 pesos decodificados verificados tras el repackeado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_0 (esta publicacion, 400 matrices reempaquetadas en bloques de 64 valores con escala FP16); TQ1_0 original disponible en el modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con aviso de copyright 2026 Alibaba Cloud en el modelo base); codigo del proyecto en GitHub bajo MIT |
| Formato de pesos | GGUF (fichero Loyal-6GB-Snapdragon-X2-Q2_0.gguf, 7,87 GB; repositorio 7,9 GB) |

## Arquitectura y entrenamiento

El modelo base LoyalAI/loyal-6gb es un transformer denso con pesos ternarios: sus 400 matrices densas almacenan valores en el formato TQ1_0, con bloques de 256 valores que la variante Q2_0 subdivide en cuatro bloques de 64 valores conservando la escala FP16 original. Jpluethe verifico los 24.326.963.200 pesos decodificados durante el reempaquetado y no se realizo ningun entrenamiento ni fine-tuning sobre el checkpoint. La revision de origen citada es 5a1e0aa del repositorio LoyalAI/loyal-6gb.

La parte tecnica destacable de esta publicacion es la ruta de ejecucion, no el entrenamiento: el proyecto parchea el runtime para aplicar una transformada de Hadamard con paso posterior explicito, algo que un runner GGUF estandar puede omitir y que cambia los logits. Sobre CPU ARM64 se implementaron kernels NEON emparejados y una variante fusionada de la transformada de Hadamard. En la ruta Q2_0, cambiar el formato de activacion modifica los logits (diferencia maxima absoluta de 0,25153 con activaciones estandar), mientras que emparejar con activaciones Q8_K restaura la coincidencia exacta (diferencia 0). En la NPU Hexagon v81 fisica se probaron 800 productos escalares muestreados y todos pasaron; descargar la capa 0 a la NPU ralentizo la generacion y modifico los logits, por lo que la ruta NPU sigue siendo experimental.

## Capacidades

- Generacion de texto autoregresiva en modelo base de tipo conversacional, segun el pipeline declarado (text-generation) y la etiqueta conversational.
- Ejecucion en CPU ARM64 con llama.cpp y con el runtime parcheado del proyecto, con soporte de cuantizacion ternaria TQ1_0 y Q2_0.
- Compatibilidad con endpoints (etiqueta endpoints_compatible del Hub), pensada para servir el modelo mediante infraestructura de inferencia.
- Verificacion de integridad del fichero GGUF mediante digest SHA-256 incluido en el repositorio.
- Soporte experimental de offload de capas a la NPU Hexagon v81 de Snapdragon X2 (medicion de kernels, no produccion).
- Soporte de tool calling, function calling, agentes, vision, audio, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de kernels ternarios en ARM64: el fichero Q2_0 sirve para desarrollar kernels de dos bits, comparar cuantizadores de activacion y reproducir el experimento emparejado con Q8_K, tal como describe el autor.
- Inferencia local en portatil ARM Linux: con los pesos TQ1_0 originales, 12 hilos de CPU y el runtime parcheado, se pueden obtener respuestas de texto a unos 13,72 tokens/s en generacion codiciosa, suficiente para asistentes de escritura o completado interactivo de baja exigencia.
- Evaluacion de calidad numerica de cuantizaciones: el proyecto reporta diferencias maximas de logits y coincidencia de los diez tokens codiciosos entre configuraciones, lo que permite comparar variantes de cuantizacion con una referencia exacta.
- Desarrollo de backends para NPU Hexagon: las pruebas de 800 productos escalares en la NPU v81 permiten validar kernels DSP antes de integrarlos en un runtime completo.
- Reproduccion de experimentos academicos o de ingenieria: el repositorio incluye conversor (convert.cpp), manifiesto SHA-256, aviso de modificacion y documento de benchmarks, lo que facilita replicar las mediciones en otro Snapdragon X2 o en CPU ARM64 generica.
- Servicio de generacion de texto en entornos sin GPU: al ser un GGUF compatible con endpoints y con llama.cpp, puede desplegarse en nodos ARM64 de bajo consumo donde no haya acelerador dedicado.
- Validacion de transformadas numericas en motores de inferencia: la necesidad de la transformada de Hadamard con paso posterior explicitamente documentada sirve como caso de prueba para runners que implementen formatos ternarios.

## Benchmarks y rendimiento

El proyecto publica mediciones de decodificacion en CPU ARM64 con prompt corto de cinco tokens ("The capital of France is"), generacion codiciosa y 12 hilos:

| Configuracion | Tokens/s en decodificacion | Diferencia maxima absoluta de logits |
|---|---:|---:|
| TQ1_0 original, 12 hilos | 13,72 | Referencia |
| NEON emparejado | 12,21 | 0 |
| Hadamard fusionada | 13,85 | 0 |
| Ambas optimizaciones | 12,53 | 0 |
| Q2_0, activaciones estandar | 9,64 | 0,25153 |
| Q2_0, activaciones Q8_K emparejadas | 12,45 | 0 |

Los diez tokens generados de forma codiciosa coincidieron en estas pruebas cortas de CPU. El autor advierte que las diferencias entre los tiempos mas rapidos son pequenas respecto a la variacion entre ejecuciones y que los prompts mas largos tardan mas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el proyecto mide ejecucion en CPU ARM64 y NPU integrada, no en GPU.
- Tamano en disco o memoria: fichero Q2_0 de 7,87 GB; repositorio completo de 7,9 GB; el checkpoint ternario original ocupa 6,16 GB.
- GPU recomendadas: no disponible; el enfoque declarado es CPU ARM64 y SoC Snapdragon X2.
- Hardware probado: ASUS Zenbook A16 con ARM64 Linux, CPU Snapdragon X2 y NPU Hexagon v81 fisica.
- Configuracion recomendada por el autor para inferencia ordinaria: pesos TQ1_0 originales, 12 hilos de CPU y runtime Loyal parcheado, con 13,72 tokens/s en la prueba de prompt corto.
- Opciones de despliegue: runtime parcheado desde el repositorio https://github.com/JLuethe/snapdragon-x2-loyal-6gb; llama.cpp y runners GGUF compatibles (con la salvedad de que un runner estandar puede carecer de la transformada de Hadamard con paso posterior); ruta CPU sin SDK de Qualcomm; ruta NPU experimental.
- Latencia y throughput: 9,64 a 13,85 tokens/s en decodificacion segun configuracion, medidos con prompt de cinco tokens y generacion codiciosa; los prompts largos incrementan el tiempo total.
- Cabe en GPU de consumo: no disponible, no se han publicado mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Loyal-6GB-Snapdragon-X2-GGUF (este) | 26.895.998.464 en el Hub; 24.326.963.200 verificados | No disponible | Q2_0 sobre pesos ternarios | Apache 2.0 | Despliegue ARM64 y NPU Snapdragon X2 |
| LoyalAI/loyal-6gb (modelo base) | 26.895.998.464 | No disponible | TQ1_0 ternario, checkpoint de 6,16 GB | Apache 2.0 | Checkpoint original de referencia |
| Otros modelos ternarios del ecosistema | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada con datos concretos es frente al modelo base: misma arquitectura y mismos pesos, con la variante Q2_0 un 27,7 % mas grande en disco (7,87 GB frente a 6,16 GB) y un rendimiento de 12,45 tokens/s emparejando activaciones Q8_K, frente a 13,72 tokens/s del TQ1_0 original. No se han proporcionado datos de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- El fichero es una modificacion del autor del repositorio, no una publicacion oficial de LoyalAI; el proyecto se declara comunitario y sin respaldo implicito.
- El formato Q2_0 con activaciones estandar altera los logits (diferencia maxima absoluta de 0,25153) pese a que los diez tokens codiciosos coincidan en pruebas cortas.
- Un runner GGUF estandar puede no aplicar la transformada de Hadamard con paso posterior, con lo que los resultados no serian comparables.
- Las mediciones de rendimiento se limitan a prompts de cinco tokens y generacion codiciosa; no hay datos de prompts largos, muestreo probabilistico ni cargas concurrentes.
- La ruta NPU Hexagon v81 es experimental: descargar la capa 0 a la NPU ralentizo la generacion y modifico los logits.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar comportamiento multilingue especifico.
- Riesgo de alucinacion y sesgos conocidos no documentados en la informacion disponible.
- Licencia Apache 2.0 con aviso de copyright 2026 Alibaba Cloud sobre el modelo base; el codigo del proyecto en GitHub es MIT. Conviene revisar el aviso de modificacion (MODIFICATIONS.md) antes de redistribuir el fichero.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jpluethe/Loyal-6GB-Snapdragon-X2-GGUF
- Modelo base en Hugging Face: https://huggingface.co/LoyalAI/loyal-6gb
- Revision de origen del modelo base: https://huggingface.co/LoyalAI/loyal-6gb/tree/5a1e0aadca6e25468146e0ef18e1f191102de693
- Codigo del proyecto (ruta CPU y DSP): https://github.com/JLuethe/snapdragon-x2-loyal-6gb
- Mediciones y limitaciones: https://github.com/JLuethe/snapdragon-x2-loyal-6gb/blob/main/BENCHMARKS.md
- Conversor a Q2_0: https://github.com/JLuethe/snapdragon-x2-loyal-6gb/blob/main/convert.cpp
- Requisitos de compilacion: https://github.com/JLuethe/snapdragon-x2-loyal-6gb#readme
- Digest SHA-256: SHA256SUMS en el repositorio de Hugging Face
- Aviso de modificacion: MODIFICATIONS.md en el repositorio de Hugging Face
