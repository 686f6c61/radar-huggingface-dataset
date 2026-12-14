# Joakimpalm-Zen/Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-GGUF

## Resumen

Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-GGUF es una reconstruccion cuantizada en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Joakimpalm-Zen como artefacto de investigacion para su propio motor de inferencia, Xyntetik Runner. El modelo emplea una arquitectura Mixture of Experts (MoE) con 55.518.065.792 parametros totales y un regimen de precision selectiva por capas: las proyecciones gate y up enrutadas se cuantizan en IQ2_S o IQ3_XXS segun la capa, las proyecciones down enrutadas en IQ3_XXS o IQ3_S, las proyecciones compartidas en Q5_K y la atencion en Q6_K. La tabla de embeddings por capa se almacena aparte en Q8_0 y se lee desde memoria del host.

Su relevancia practica es que, segun el autor, permite ejecutar las 40 capas del modelo en una GPU CUDA de 16 GB manteniendo la tabla de embeddings en RAM del sistema, algo inalcanzable con las cuantizaciones GGUF convencionales del mismo modelo. El precio es una perdida de fidelidad medible frente al modelo padre: con KV en F16 se midieron 0,12783 de KL media y un 94,25 % de acuerdo top-1 cualificado, por debajo de los objetivos declarados de 0,05 de KL y 97 % de acuerdo. El autor lo declara explicitamente como un artefacto de investigacion, no como un reemplazo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, 40 capas, con atencion QSA y cache KV paginada |
| Parametros totales | 55.518.065.792 (segun metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 33.215 posiciones con KV F16; hasta 1.048.576 con KV FP4 y cap configurado |
| Tipos de cuantizacion | IQ2_S, IQ3_XXS, IQ3_S, Q5_K, Q6_K, Q8_0 (embeddings), KV en F16 o FP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros, 14.805.024.160 y 21.771.435.840 bytes, 36,58 GB en total) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B en su revision `e45bb9529f2e6c3f4c2c91984926a3e1619f296d`, de la que se usa unicamente el backbone de texto: la vision y el MTP estan ausentes. La cuantizacion se aplico sobre los pesos BF16 originales con retroalimentacion de error por bloques en las proyecciones gate y up enrutadas, seguida de una pasada de recuperacion de escalas mediante destilacion de predicciones y estados ocultos BF16 sobre entradas de entrenamiento separadas. El plan de tensores cubre 882 tensores en orden de dimensiones GGUF.

La ultima pasada de recuperacion simulo el redondeo FP4 de la cache en tres de cada cuatro ventanas de entrenamiento, seleccionando el paso 16 por KL de desarrollo. Respecto a la base previa a la recuperacion, la version v7U modifica 123.844.085 campos de escala FP16 conservando los codigos enteros empaquetados, y ajusta 20 tensores F32 de norma de query y key con dos ventanas de calibracion distintas; el ajuste se hace de forma simetrica dentro de cada par rotatorio para mantener invariante el producto escalar sin redondear. El autor advierte que el redondeo FP4 puede alterar la atencion.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, sin evaluacion propia publicada.
- Soporte de contexto largo: hasta 33.215 posiciones con KV F16 y hasta 1.048.576 con KV FP4 y el cap `RUNNER_QWEN4_CTX_CAP`.
- Atencion QSA con cache K/V paginada (`QSA K/V paged` en el log de carga).
- Tabla de embeddings por capa (Engram) en Q8_0 residente en memoria del host.
- Sin capacidades de vision ni de prediccion multi-token (MTP): el GGUF solo incluye el backbone de texto.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia en GPU de consumo de 16 GB: el caso de uso declarado por el autor es ejecutar las 40 capas completas en una GeForce RTX 5060 Ti de 16 GB con la tabla de embeddings en RAM del host, lo que permite servir el modelo en equipos sin GPUs de datacenter.
- Experimentacion en cuantizacion selectiva: el artefacto sirve como banco de pruebas reproducible para estudiar el compromiso entre precision por capa (IQ2_S frente a IQ3_XXS) y fidelidad medida en KL, con plan de tensores, resultados por posicion y checksums publicados.
- Desarrollo de motores de inferencia: la combinacion de cache KV paginada, cap de contexto configurable y fallback de GPU controlable (`RUNNER_GPU_FALLBACK=fail`) permite validar estrategias de colocacion de memoria en motores propios.
- Contexto largo en un solo equipo: con KV en FP4 y el cap de 1.048.576 posiciones se puede procesar documentacion extensa, aunque el autor advierte que solo quedan 44 MiB de margen dentro del presupuesto de colocacion tras la reserva de 512 MiB.
- Investigacion sobre destilacion de escalas: la pasada de recuperacion que ajusta escalas FP16 y normas de query/key sin tocar los codigos enteros es replicable como metodo para otras cuantizaciones extremas.
- Evaluacion comparativa de cuantizaciones: el autor compara v7U con Unsloth UD-IQ2_S bajo el mismo runner, por lo que el fichero es util como referencia en estudios de calidad de cuantizacion.
- Uso en produccion: no recomendado por el propio autor, que lo etiqueta como artefacto de investigacion y reporta que no alcanza los objetivos de fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son las metricas de fidelidad frente al modelo padre medidas por el autor con Runner 1.25.0:

| Metrica | Valor medido (v7U, KV F16) | Objetivo declarado |
|---|---|---|
| KL media frente al padre | 0,12783 | <= 0,05 |
| Acuerdo top-1 cualificado | 94,25 % | >= 97 % |

El autor indica explicitamente que v7U no alcanza los objetivos de fidelidad y que la destilacion cambio el modelo.

## Requisitos de hardware

- VRAM: 16 GB de GPU CUDA para las 40 capas, segun la medicion del autor en una GeForce RTX 5060 Ti de 16 GB con driver 595.112.07 sobre Linux x86-64.
- RAM del host: necesaria para la tabla de embeddings Q8_0 (Engram), la cache paginada y los buffers del runtime; el autor no especifica la cantidad minima.
- Disco: 36,58 GB para los dos ficheros GGUF, que deben descargarse y mantenerse juntos.
- GPU recomendadas: GeForce RTX 5060 Ti 16 GB es la unica configuracion validada. No hay datos para A100, H100 ni otras GPUs.
- Opciones de despliegue: unicamente Xyntetik Runner 1.25.0 (binario Linux x86-64). CPU, Metal y otros motores como llama.cpp, Ollama, vLLM o TGI no estan probados para este fichero.
- Latencia y throughput: no disponibles.
- Margen de memoria: en la configuracion de 1M de contexto con KV FP4 quedan 44 MiB dentro del presupuesto de colocacion tras la reserva de 512 MiB del runner; un escritorio mas cargado puede alterar la colocacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-GGUF (este) | 55.518.065.792 totales | 33.215 (F16) / 1.048.576 (FP4) | KL 0,12783; 94,25 % acuerdo top-1 | Apache 2.0 | GGUF, solo Xyntetik Runner |
| Qwen/Qwen4-35B-A3B (padre) | 55.518.065.792 totales | no disponible | referencia float32 del autor | Apache 2.0 | Hugging Face, pesos BF16 |
| Unsloth UD-IQ2_S (Qwen4-35B-A3B) | no disponible | no disponible | comparado por el autor con Runner 1.25.0; resultados no incluidos en la informacion | no disponible | GGUF, Hugging Face |

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo declara como tal y reporta que no cumple los objetivos de fidelidad (KL 0,12783 frente a 0,05; 94,25 % de acuerdo frente a 97 %). La destilacion cambio el modelo respecto al padre.
- Requiere dos ficheros: el segundo contiene la tabla de embeddings Q8_0; descargar solo el primero deja el modelo incompleto.
- Compatibilidad restringida: solo validado con Xyntetik Runner 1.25.0 en Linux x86-64 y CUDA. CPU, Metal y otros motores no estan probados.
- Sin vision ni MTP: el GGUF solo incluye el backbone de texto del modelo padre.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la desviacion de KL frente al padre es un indicador indirecto de degradacion.
- Sesgos: no disponibles.
- Idiomas: no disponibles.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales conocidas, pero el estado de investigacion y la falta de validacion en produccion desaconsejan su uso comercial directo.
- Colocacion de memoria fragil en contexto de 1M: solo 44 MiB de margen tras la reserva de 512 MiB; el autor recomienda reducir el contexto si las 40 capas dejan de caber.
- El redondeo FP4 de la cache puede alterar la atencion aunque las normas de query y key se ajusten de forma invariante por pares rotatorios.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de comunidad que valide el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Xyntetik Runner: https://github.com/Joakimpalm-Zen/xyntetik-runner
- Release Runner 1.25.0: https://github.com/Joakimpalm-Zen/xyntetik-runner/releases/tag/v1.25.0
- Documentacion de soporte de modelos del runner: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/model-support.md
- Resultados de la comunidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/community-results.md
- Coleccion del experimento: https://huggingface.co/collections/Joakimpalm-Zen/xyntetik-research-model-surgery-and-scale-recovery-6aa98bab0ecb9723f310c770
- Otros ficheros del autor: https://huggingface.co/Joakimpalm-Zen
- Comparativa Unsloth UD-IQ2_S: https://huggingface.co/unsloth/Qw (enlace truncado en la model card)
