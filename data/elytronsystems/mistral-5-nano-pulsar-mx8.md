# ElytronSystems/Mistral-5-Nano-pulsar-mx8

## Resumen

Mistral-5-Nano-pulsar-mx8 es un contenedor de inferencia listo para servir del modelo Mistral 5 Nano (NemoChonk 95B-A7B, en version preview), empaquetado por ElytronSystems para el motor pulsar sobre DGX Spark (GB10). El modelo base es un Mixture-of-Experts de 95.000 millones de parametros totales con aproximadamente 7.000 millones activos por token, desarrollado por Mistral AI, e incluye torre de vision y un modulo MTP (multi-token prediction) para decodificacion especulativa.

La particularidad de este repositorio es su esquema de cuantizacion mixta: los expertos enrutados se mantienen en MXFP4 con los valores originales del checkpoint, mientras que la atencion dispersa, el experto compartido, la FFN densa y las proyecciones MTP usan MXFP8 a las escalas que el checkpoint ya trae para su forma FP8. Las proyecciones recurrentes (GDP) y la cabeza de salida se han cuantizado a MXFP8 desde BF16 por el autor del contenedor. Todo ello ocupa 59,2 GB, lo que permite ejecutar el modelo completo en una sola DGX Spark sin descargas adicionales.

Es relevante ahora porque demuestra que un MoE de casi 100.000 millones de parametros puede servirse en hardware de escritorio con aceleracion FP4/FP8, con ventanas de contexto de hasta 1.048.576 tokens y velocidades de decodificacion de decenas de tokens por segundo en un unico dispositivo. No obstante, es un build no oficial, en estado preview y ligado exclusivamente al motor pulsar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion dispersa, proyecciones recurrentes GDP, torre de vision y modulo MTP para decodificacion especulativa |
| Parametros totales | 56.501.124.831 (metadatos de pesos en el Hub); el modelo base se denomina 95B-A7B |
| Parametros activos | no disponible (el nombre del modelo base indica ~7B activos) |
| Longitud de contexto | 1.048.576 tokens (segun el ejemplo de lanzamiento con `--ctx 1048576`) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (atencion dispersa, experto compartido, FFN densa, MTP, proyecciones GDP y cabeza de salida), BF16/F32 (norms, routers, embedding, torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada, con clausulas adicionales) |
| Formato de pesos | safetensors, contenedor pulsar de 8 bits |
| Tamano del repositorio | 59,2 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Libreria de inferencia | pulsar (v0.5.7 o superior) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts que combina atencion dispersa, un experto compartido, una FFN densa y proyecciones recurrentes denominadas GDP. Incorpora ademas una torre de vision para entrada de imagenes y un modulo MTP (multi-token prediction) que actua como borrador para decodificacion especulativa, activado por defecto en pulsar. El checkpoint original se distribuye en forma FP8 y BF16; este contenedor reorganiza y cuantiza selectivamente esos tensores.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por fases de RLHF o DPO. El autor del contenedor no ha reentrenado el modelo: unicamente ha cuantizado las proyecciones GDP y la cabeza de salida desde BF16 a MXFP8, manteniendo los expertos enrutados en MXFP4 con los valores propios del checkpoint y el resto de componentes en los formatos originales. La fidelidad de la cuantizacion se verifico token a token contra la implementacion de referencia del modelo, obteniendo un KL medio de 0,0108 en respuestas (2.304 posiciones, peor posicion 0,290) y de 0,0130 en prompts (65 posiciones, peor posicion 0,069).

## Capacidades

- Generacion de texto y razonamiento conversacional, con soporte de modo de razonamiento (etiquetas think) segun la model card.
- Procesamiento de imagenes y texto (pipeline image-text-to-text) mediante la torre de vision incluida.
- Llamada a herramientas y function calling a traves de las APIs compatibles con OpenAI y Anthropic que expone pulsar-server.
- Ejecucion de agentes y razonamiento multi-paso, apoyado en el contexto de hasta 1.048.576 tokens.
- Decodificacion especulativa con el modulo MTP, activada por defecto, para acelerar la generacion.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en los metadatos).
- Gestion de cache KV en disco (`--kv-disk-dir`, `--kv-disk-space-mb`) para contextos muy largos.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno extensas gracias a su ventana de 1.048.576 tokens y al modo de razonamiento, sirviendo respuestas a traves de la API compatible con OpenAI en un unico DGX Spark.
- Analisis de documentos e imagenes: al aceptar entrada de imagenes y texto, resulta adecuado para extraer informacion de capturas, formularios o diagramas junto con texto largo, como informes de decenas de miles de tokens.
- Generacion de codigo asistida con herramientas: el soporte de tool calling sobre la API de Anthropic y OpenAI permite integrarlo en asistentes de programacion que invocan compiladores, linters o repositorios.
- Agentes autonomos de varios pasos: el contexto de un millon de tokens y el razonamiento multi-paso permiten mantener el estado de tareas largas sin truncar el historial.
- Procesamiento por lotes en local: con 8 respuestas simultaneas a unos 185 tokens/s y 16 a unos 244 tokens/s en una sola Spark, es viable clasificar, resumir o anotar lotes de documentos sin depender de la nube.
- Prototipado de investigacion en MoE cuantizado: el contenedor permite estudiar el comportamiento de expertos MXFP4 y MXFP8 en un entorno reproducible con sumas SHA256 de todos los archivos.
- Asistentes con memoria persistente: la cache KV en disco de hasta 65.536 MB posibilita reanudar sesiones con prompts de 28.000 a 35.000 tokens, que se procesan a 3.800-4.000 tokens/s en frio.

## Benchmarks y rendimiento

El autor indica explicitamente que no ha ejecutado benchmarks publicos sobre este contenedor, por lo que las puntuaciones publicadas por Mistral no deben atribuirse a esta cuantizacion. Los unicos datos de rendimiento proporcionados son de velocidad y fidelidad en una DGX Spark con pulsar v0.5.7:

| Metrica | Valor |
|---|---|
| Respuestas, una peticion a la vez (seis prompts de 512 tokens) | 53-66 tokens/s, media 58,6 |
| Prompts en frio de 28.000-35.000 tokens | 3.800-4.000 tokens/s |
| 8 respuestas simultaneas (total, tras v0.5.7, commit `15cca7f8`) | ~185 tokens/s |
| 16 respuestas simultaneas (total, mismo commit) | ~244 tokens/s |
| KL medio en respuestas (2.304 posiciones) | 0,0108 (peor posicion 0,290) |
| KL medio en prompts (65 posiciones) | 0,0130 (peor posicion 0,069) |

## Requisitos de hardware

- VRAM/almacenamiento: el contenedor ocupa 59,2 GB y esta disenado para caber en una sola DGX Spark (GB10); no se indican requisitos para otras GPU.
- GPU recomendadas: DGX Spark (GB10) es el unico hardware validado por el autor. No hay datos de ejecucion en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el motor pulsar y el formato MXFP4/MXFP8 estan orientados a la GB10, por lo que no se documenta compatibilidad con GPU consumer.
- Opciones de despliegue: exclusivamente pulsar v0.5.7 o superior mediante `pulsar-server`; el autor advierte que no carga en vLLM ni en transformers.
- Latencia y throughput: 58,6 tokens/s de media en decodificacion individual, 3.800-4.000 tokens/s de prefill en prompts de 28.000-35.000 tokens y hasta ~244 tokens/s agregados con 16 respuestas concurrentes.
- Cache KV: opcional en disco con `--kv-disk-dir` y `--kv-disk-space-mb 65536`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-pulsar-mx8 (este) | 56,5B en pesos (base 95B-A7B) | 1.048.576 | Mistral 5 Ecosystem Open-Weight | HF, solo motor pulsar |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B-A7B | no disponible | Mistral 5 Ecosystem Open-Weight | HF, checkpoint oficial FP8/BF16 |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el checkpoint oficial del que deriva: misma arquitectura, misma licencia y mismas capacidades, pero el contenedor de ElytronSystems reduce el peso a 59,2 GB mediante MXFP4/MXFP8 y anade el empaquetado para pulsar, a costa de perder compatibilidad con vLLM y transformers. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado preview: Mistral etiqueta el modelo base como preview y el soporte en pulsar (v0.5.7) es nuevo; solo se ha probado en una DGX Spark.
- Build no oficial: no esta afiliado ni respaldado por Mistral ni por NVIDIA.
- Compatibilidad restringida: solo carga en pulsar; no funciona en vLLM ni en transformers.
- Sin benchmarks publicos: las puntuaciones de Mistral no son aplicables a esta cuantizacion; la unica validacion es la comparacion KL token a token.
- Licencia: la Mistral 5 Ecosystem Open-Weight License exige una licencia separada de Mistral para negocios de Model-as-a-Service y para empresas (con sus afiliadas) con ingresos superiores a 1.000 millones de dolares; debe leerse la seccion 2 antes de uso comercial.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican las advertencias de la model card original de Mistral, conservada como `MISTRAL_MODEL_CARD.md`.
- Dependencia de hardware: el rendimiento y la viabilidad estan ligados a la GB10; no hay datos para otras GPU.
- Integridad: `SHA256SUMS` cubre todos los archivos excepto el propio fichero y `.gitattributes`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ElytronSystems/Mistral-5-Nano-pulsar-mx8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor pulsar: https://github.com/tylerwagler/pulsar
- Licencia: LICENSE.md dentro del repositorio
- Model card original de Mistral: MISTRAL_MODEL_CARD.md dentro del repositorio
