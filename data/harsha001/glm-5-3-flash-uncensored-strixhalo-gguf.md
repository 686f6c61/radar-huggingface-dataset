# Harsha001/GLM-5.3-Flash-Uncensored-StrixHalo-GGUF

## Resumen

GLM-5.3-Flash-Uncensored-StrixHalo-GGUF es una cuantizacion agresiva a 2 bits del modelo GLM-5.3-Flash de Z.ai, en su variante "abliterated" (sin entrenamiento de seguridad) publicada por el usuario orcarouter y reempaquetada por Harsha001 para que quepa en equipos AMD Strix Halo con 128 GB de memoria unificada. El modelo original es un transformer de mezcla de expertos (MoE) de 320.759.404.382 parametros totales, de los cuales se activan aproximadamente 18B por token, con 288 expertos enrutados.

El problema que resuelve este repositorio es de despliegue: el checkpoint Q8_0 de referencia ocupa 318 GiB, inasumible en hardware de consumo o en plataformas integradas como Strix Halo. Esta build comprime el modelo a 96 GiB (103 GB en el repositorio, dividido en tres ficheros GGUF) manteniendo los 288 expertos, a costa de una perdida medible de calidad (perplejidad de 2,61 a 4,09 sobre wikitext-2). Es relevante ahora porque permite ejecutar localmente un MoE de 320B en una APU AMD con memoria unificada, algo impracticable con las cuantizaciones habituales de 4 o 8 bits.

La ficha se centra en esta build concreta: cuantizacion IQ2_XXS/IQ3_XXS, soporte experimental via ROCmFPX con Vulkan, y ausencia total de guardarrailes de seguridad por la abliteracion heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (nombre de arquitectura en GGUF: `glm5-next`) |
| Parametros totales | 320.759.404.382 (320B) |
| Parametros activos | Aproximadamente 18B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | IQ2_XXS (tensores gate y up de expertos) e IQ3_XXS (tensores down); resto de capas en Q8_0 heredado del modelo base |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF, dividido en 3 ficheros (45,6 GB + 46,0 GB + 11,6 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es GLM-5.3-Flash de Z.ai, un transformer de mezcla de expertos con 288 expertos enrutados y unos 18B parametros activos por token sobre un total de 320B. La cuantizacion de este repositorio mantiene todos los expertos: los tensores gate y up de los expertos enrutados se cuantizan a IQ2_XXS y los tensores down a IQ3_XXS, mientras que la atencion, el experto compartido, las capas densas y los embeddings permanecen en Q8_0 tal como estaban en el checkpoint de orcarouter. La matriz de importancia (imatrix) proviene de Unsloth y fue calculada sobre el GLM-5.3-Flash normal; el bloque 45 (cabeza de prediccion multi-token) no tenia datos propios y uso los del bloque 44 como sustituto, lo que solo afecta al hipotetico uso de decodificacion especulativa multi-token.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO. La variante "uncensored" procede de una abliteracion realizada por orcarouter sobre el checkpoint de Z.ai, que elimina sustancialmente el comportamiento de rechazo. La cuantizacion se valido con `llama-perplexity --kl-divergence` frente al Q8_0 abliterated de referencia, sobre 40 fragmentos de 512 tokens de Wikipedia en ingles (wikitext-2), ejecutado en una GPU NVIDIA GB10.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y matematicas basicas verificadas en pruebas cortas: respondio correctamente 17 x 23 = 391 y genero una funcion de Fibonacci iterativa correcta en Python.
- Codigo: capaz de generar funciones en Python correctas segun las comprobaciones publicadas por el autor.
- Sin rechazos: 0 de 10 peticiones que un modelo con entrenamiento de seguridad rechazaria fueron rechazadas, y 0 de 8 preguntas inofensivas con apariencia arriesgada. La prueba busca frases de rechazo en los primeros 64 tokens.
- Capacidad de prediccion multi-token (cabeza en el bloque 45), aunque el autor advierte que la imatrix no tenia datos especificos para ese bloque y que el posible ahorro de velocidad podria verse afectado.
- Capacidad de vision: orcarouter publica un fichero mmproj, pero no se ha probado con esta build y no esta incluido en el repositorio.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion sobre rechazo e interpretabilidad: el modelo permite estudiar el comportamiento de un MoE de 320B sin entrenamiento de seguridad, comparando sus respuestas con las del checkpoint original de Z.ai para analizar donde se aloja el comportamiento de rechazo.
- Red-teaming y evaluacion de robustez: util como objetivo de pruebas adversariales en pipelines de seguridad, ya que no incorpora guardarrailes propios y permite medir la eficacia de capas de moderacion externas.
- Ejecucion local de un MoE de gran escala en hardware integrado: la build cabe en una APU AMD Strix Halo con 128 GB de memoria unificada (con reparto de BIOS que permita unos 110 GiB al GPU), un escenario donde un checkpoint de 318 GiB es inviable.
- Generacion de codigo asistida en entornos aislados: las pruebas del autor muestran generacion correcta de funciones Python; puede emplearse en estaciones de trabajo locales sin conexion, siempre con revision humana.
- Experimentacion con cuantizacion extrema de MoE: sirve como referencia practica de que perdida de calidad implica pasar de Q8_0 a 2 bits manteniendo los 288 expertos (perplejidad 2,61 a 4,09; KL 0,51; 76,5% de coincidencia en el token mas probable).
- Estudio de decodificacion especulativa multi-token: el bloque 45 esta presente y puede probarse el ahorro de velocidad, teniendo en cuenta la advertencia sobre la imatrix sustituta.
- Evaluacion comparativa de backends: util para medir rendimiento de ROCmFPX con Vulkan frente a otras builds de llama.cpp en arquitecturas `glm5-next`.

## Benchmarks y rendimiento

| Build | Tamano | Perplejidad (wikitext-2) | KL a Q8 | Mismo token top que Q8 |
|---|---:|---:|---:|---:|
| Q8_0 abliterated de orcarouter (referencia) | 318 GiB | 2,61 | - | - |
| Este repositorio: 2 bits, 288 expertos | 96 GiB | 4,09 | 0,51 | 76,5% |
| No publicado: 3 bits, 233 de 288 expertos | 99 GiB | 6,01 | 0,91 | 68,8% |

Medicion con `llama-perplexity --kl-divergence` frente al Q8_0 abliterated, 40 fragmentos de 512 tokens de wikitext-2, en GPU NVIDIA GB10. El autor advierte que el texto es ingles general y no dice nada directo sobre codigo, razonamiento o chino. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 96 GiB de pesos (103 GB en disco en tres ficheros). El autor recomienda configurar el reparto de memoria de la BIOS para que la GPU pueda acceder a unos 110 GiB; el reparto 64/64 es insuficiente con HIP/ROCm porque solo asigna desde la parte dedicada.
- GPU objetivo: AMD Strix Halo con 128 GB de memoria unificada. Las mediciones de calidad se hicieron en una NVIDIA GB10, pero los ficheros no se han probado aun en hardware AMD.
- GPU de consumo: no cabe en ninguna GPU consumer con VRAM dedicada actual (24 GB o menos); esta disenado para memoria unificada de gran capacidad.
- Despliegue: llama-server de ROCmFPX compilado con Vulkan. Comando de ejemplo: `llama-server -m IQ2_XXS-E288/GLM-5.3-Flash-Uncensored-StrixHalo-IQ2_XXS-E288-00001-of-00003.gguf -ngl 99 -c 16384 --jinja`. Otras builds de llama.cpp podrian no reconocer el nombre de arquitectura `glm5-next`.
- Contexto: el ejemplo usa 16384 tokens; el autor recomienda empezar con contexto pequeno y subirlo con cuidado por el escaso margen de memoria.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (GLM-5.3-Flash Uncensored 2-bit) | 320B totales, ~18B activos | No disponible | Perplejidad 4,09 (wikitext-2) | MIT | GGUF, 103 GB |
| orcarouter/GLM-5.3-Flash-Uncensored-GGUF (Q8_0) | 320B totales, ~18B activos | No disponible | Perplejidad 2,61 (referencia) | MIT | GGUF, 318 GiB |
| zai-org/GLM-5.3-Flash (original) | 320B totales, ~18B activos | No disponible | No disponible | MIT | Checkpoint original |
| DeepSeek-V4.1-Flash-1214 (Strix Halo, 128 GB) | No disponible | No disponible | No disponible | No disponible | GGUF, mencionado por el mismo autor |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye datos de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Sin entrenamiento de seguridad: la abliteracion elimina sustancialmente el comportamiento de rechazo, por lo que el modelo puede cumplir peticiones daninas, poco eticas, ofensivas o ilegales. No dispone de guardarrailes integrados.
- Uso previsto restringido a investigacion: estudios de rechazo e interpretabilidad, red-teaming y evaluacion de robustez. No debe exponerse a usuarios finales sin capas propias de seguridad y moderacion.
- Perdida de calidad significativa: la compresion de 318 GiB a 96 GiB eleva la perplejidad de 2,61 a 4,09 y deja un KL de 0,51 frente a Q8; el 23,5% de los tokens mas probables no coinciden con la referencia.
- Evaluacion de calidad limitada: las mediciones se hicieron solo en ingles general (wikitext-2) y no informan sobre codigo, razonamiento ni chino.
- Sin probar en hardware AMD: los ficheros no se han ejecutado aun en Strix Halo y solo se probaron con ROCmFPX; otras builds de llama.cpp pueden no reconocer la arquitectura `glm5-next`.
- Sin vision: el fichero mmproj no esta incluido y no se ha probado con esta build.
- Bloque 45 sin datos propios de imatrix: usa los del bloque 44, lo que puede afectar a la decodificacion especulativa multi-token.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Contexto no especificado: el margen de memoria es escaso, lo que limita el contexto practico.
- Licencia MIT: permite uso comercial, pero la responsabilidad legal por los contenidos generados recae en el usuario.
- El autor indica que no es una release oficial; el credito del modelo corresponde a Z.ai y la abliteracion a orcarouter.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/GLM-5.3-Flash-Uncensored-StrixHalo-GGUF
- Modelo base (abliterado, Q8_0): https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-GGUF
- Modelo original de Z.ai: https://huggingface.co/zai-org/GLM-5.3-Flash
- Matriz de importancia (Unsloth): https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- ROCmFPX (backend de ejecucion): https://github.com/HV3002/ROCmFPX
- Repositorio hermano para Strix Halo (DeepSeek-V4.1-Flash-1214): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
