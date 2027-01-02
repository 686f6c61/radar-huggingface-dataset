# flintglass/Gemma-4-26B-A4B-PrismSciPy

## Resumen

Gemma-4-26B-A4B-PrismSciPy (Wave 67) es un adaptador LoRA PEFT publicado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it, especializado en computación científica y métodos numéricos con la librería SciPy 1.x. El adaptador pesa 0,2 GB y se distribuye bajo licencia Apache-2.0, por lo que su uso comercial está permitido siempre que se respete también la licencia del modelo base.

El problema que aborda es la generación de código científico ejecutable: cada módulo candidato del corpus de entrenamiento (flintglass/PrismSciPy-Hard-Corpus) se comprobó por AST (importaciones reales de scipy, sin llamadas de red ni prohibidas) y se ejecutó en subprocesos aislados con SciPy 1.15.3 frente a pruebas visibles y pruebas ocultas de invariantes y casos límite en los submódulos optimize, linalg, sparse, signal, integrate, interpolate, stats, spatial, fft y ndimage.

Es relevante porque el modelo base, según los datos del autor, obtiene un 35,00 % de Pass@1 en el conjunto hard_test (n=500), mientras que el adaptador alcanza el 56,00 %, una mejora de 21 puntos, con una reducción del 31,6 % en tokens de salida medios (de 967,3 a 662,1). El autor indica que la selección de checkpoint se hizo únicamente sobre validación (best_epoch=1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer MoE; arquitectura del modelo base no detallada en la informacion disponible |
| Parametros totales | 26B en el modelo base (segun el nombre del checkpoint); parametros del adaptador no disponibles |
| Parametros activos | 4B en el modelo base (MoE, segun el nombre del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; libreria peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de tipo PEFT que se aplica sobre google/gemma-4-26b-a4b-it, un modelo MoE de 26B de parametros totales y 4B activos segun la nomenclatura del checkpoint. El modelo card no detalla la arquitectura interna del base (tipo de atencion, numero de capas, dimensiones), por lo que esos datos quedan como no disponibles.

El adaptador se entrenó exclusivamente con el dataset sintético flintglass/PrismSciPy-Hard-Corpus, generado por profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y verificado en ejecucion con SciPy 1.15.3 sobre dos conjuntos de pruebas numericas: pruebas visibles y pruebas ocultas de invariantes y casos limite. Todo candidato paso una comprobacion AST que exige importaciones reales de scipy y prohibe llamadas de red o funciones vetadas. La seleccion de checkpoint se realizo solo con validacion (best_epoch=1). No se mencionan detalles de hiperparametros, rangos LoRA, numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo Python para computacion cientifica con SciPy 1.x: optimize, linalg, sparse, signal, integrate, interpolate, stats, spatial, fft y ndimage.
- Resolucion de problemas numericos con verificacion por ejecucion: el entrenamiento exige que el codigo generado pase tests visibles y ocultos de invariantes y casos limite.
- Reduccion de verbosidad en la salida: los tokens medios de respuesta bajan de 967,3 a 662,1 frente al base en el conjunto de evaluacion del autor.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Generacion de scripts de ajuste de curvas y regresion: el adaptador produce codigo con scipy.optimize (curve_fit, least_squares) validado frente a pruebas de invariantes, adecuado para pipelines de analisis cientifico donde interesa reducir iteraciones manuales.
- Procesado de senales en produccion: para filtrado, espectro y deteccion de picos con scipy.signal y scipy.fft, el modelo fue entrenado especificamente en esos modulos y evaluado con pruebas ocultas de casos limite.
- Analisis de datos experimentales con estadistica: generacion de pruebas de hipotesis, intervalos y distribuciones con scipy.stats; el adaptador reduce el riesgo de APIs inexistentes o mal usadas al estar verificado por ejecucion en SciPy 1.15.3.
- Calculo numerico con matrices dispersas: construccion de sistemas y resolucion con scipy.sparse y scipy.sparse.linalg para simulaciones y problemas de grafos; el modelo base pasa de un 35,00 % a un 56,00 % de Pass@1 global en el banco del autor, lo que se traslada a mejora en estos modulos.
- Integracion numerica e interpolacion en simulaciones: uso de scipy.integrate y scipy.interpolate para resolver EDO y reconstruir superficies; adecuado cuando se dispone de tests unitarios propios que validen la salida.
- Procesado de imagen cientifica: operaciones morfologicas, filtros y etiquetado con scipy.ndimage y scipy.spatial, en contextos de microscopia o teledeteccion con validacion automatica.
- Asistente de codigo cientifico en notebooks: sugerencias de implementaciones completas y compactas (menos tokens de salida que el base) para equipos de investigacion que revisan el codigo antes de ejecutarlo.

## Benchmarks y rendimiento

Datos del autor en el conjunto hard_test (n=500, misma evaluacion para base y modelo entrenado):

| Modelo | All-SciPy Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 69,40 % | 99,4 % | 81,8 % | 69,4 % | 703,0 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 66,40 % | 100,0 % | 79,6 % | 66,4 % | 649,8 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 64,60 % | 98,6 % | 74,6 % | 64,6 % | 850,4 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 61,20 % | 94,4 % | 71,8 % | 61,2 % | 836,6 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 58,60 % | 98,2 % | 72,8 % | 58,6 % | 913,4 |
| flintglass/Gemma-4-26B-A4B-PrismSciPy | 56,00 % | 92,6 % | 70,4 % | 56,8 % | 662,1 |
| Base identico (google/gemma-4-26b-a4b-it) | 35,00 % | 51,4 % | 72,0 % | 61,4 % | 967,3 |

Mejora del adaptador frente al base: +21,00 puntos en All-SciPy Pass@1 y -31,6 % de tokens medios. En Visible/Hidden, el autor informa de 72,0 % / 61,4 % para el base frente al 70,4 % / 56,8 % del adaptador; la metrica agregada de Pass@1 es la que mejora. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar. Los datos de la tabla son de un banco sintetico propio, por lo que deben interpretarse junto a benchmarks externos de computacion cientifica.

## Requisitos de hardware

- VRAM para el modelo base de 26B (configuracion MoE con 4B activos) mas el adaptador de 0,2 GB: no disponible de forma explicita. Como referencia de magnitud, inferencia con pesos completos en bf16 requiere del orden de 52 GB, con cuantizacion 8 bits del orden de 26 GB y en 4 bits del orden de 14-16 GB; estas cifras son estimaciones segun tamano, no datos del autor.
- GPU recomendadas: no disponibles en la informacion. Por tamano, H100 o A100 de 80 GB permitirian bf16 comodo; GPUs de 24-32 GB (RTX 4090, L40S) quedarian limitadas a cuantizacion.
- En consumer GPU: probablemente solo con cuantizacion de 4 bits o inferior; no confirmado por el autor.
- Opciones de despliegue: el adaptador es PEFT (libreria peft), por lo que se carga sobre el base con transformers + peft; el modelo card no menciona vLLM, llama.cpp, Ollama ni TGI, y su soporte para este adaptador concreto es no disponible.
- Latencia y throughput: no disponibles. Como indicio indirecto, el adaptador genera un 31,6 % menos de tokens de salida de media que el base (662,1 frente a 967,3) en el banco del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-SciPy Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| flintglass/Gemma-4-26B-A4B-PrismSciPy | 26B totales / 4B activos, adaptador LoRA | no disponible | 56,00 % | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| google/gemma-4-26b-a4b-it (base) | 26B totales / 4B activos | no disponible | 35,00 % | no disponible en la informacion | Hugging Face |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | 58,60 % | no disponible en la informacion | Hugging Face (segun el model card) |
| Qwen3.8-27B | 27B | no disponible | 61,20 % | no disponible en la informacion | Hugging Face (segun el model card) |

En la comparativa, el adaptador se queda 2,6 puntos por debajo de Qwen3.6-35B-A3B y 5,2 puntos por debajo de Qwen3.8-27B, pero con un modelo de 4B activos y menor consumo de tokens de salida que ambos (662,1 frente a 913,4 y 836,6). No hay datos de contexto ni de licencias de los competidores en la informacion proporcionada.

## Limitaciones y advertencias

- El banco de evaluacion es sintetico y generado por profesores LLM, verificado con SciPy 1.15.3; el propio autor advierte de que los resultados deben interpretarse junto a benchmarks externos de computacion cientifica. No hay garantia de generalizacion a problemas reales fuera del corpus.
- Pasos visibles y ocultos: segun los datos del autor, el adaptador obtiene 70,4 % en visible y 56,8 % en oculto, frente a 72,0 % y 61,4 % del base; es decir, la mejora de Pass@1 agregado no se traslada automaticamente a todos los subconjuntos, y el rendimiento en casos ocultos es inferior al del base en esos porcentajes. Conviene validar con tests propios antes de adoptarlo.
- Higiene de codigo del 92,6 % frente al 100,0 % de DeepSeek-V3.2 y 99,4 % de Gemma-4-31B-IT; existe riesgo de salidas con imports prohibidos o llamadas de red que deben filtrarse en el despliegue.
- Riesgo de alucinacion de APIs de SciPy: el codigo generado debe ejecutarse en un entorno aislado con la version objetivo (SciPy 1.15.3) antes de pasar a produccion.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el material de entrenamiento se centra en codigo y problemas numericos en Python.
- Restricciones de licencia: el adaptador es Apache-2.0, pero depende del modelo base google/gemma-4-26b-a4b-it, cuya licencia no se indica en la informacion disponible; antes de uso comercial debe comprobarse la licencia del base.
- El artefacto es un adaptador LoRA, no un modelo autonomo: no puede desplegarse sin cargar el base.
- Creado y actualizado el 2027-01-01, con 0 descargas y 0 likes; no hay historial de mantenimiento ni evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSciPy
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSciPy-Hard-Corpus
- Otros enlaces (paper, blog, repositorio, demo): no disponible
