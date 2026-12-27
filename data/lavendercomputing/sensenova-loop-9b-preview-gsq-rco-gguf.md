# lavendercomputing/SenseNova-Loop-9B-Preview-GSQ-RCO-GGUF

## Resumen

SenseNova-Loop-9B-Preview-GSQ-RCO-GGUF es una coleccion de cuantizaciones GGUF en ocho niveles (de IQ2_XXS a IQ3_M) del modelo multimodal sensenova/SenseNova-Loop-9B-Preview, publicada por el usuario lavendercomputing. El modelo base es un transformer con ejecucion en bucle (*looped transformer*) de 9.200 millones de parametros, orientado a tareas de imagen-texto a texto (pipeline image-text-to-text) y con soporte de contexto largo, cabezal MTP (*multi-token prediction*) y decodificacion especulativa.

La aportacion principal de este repositorio no es el modelo en si, sino la disponibilidad de pesos cuantizados en precision muy baja (2,30 a 3,75 bits por peso) que permiten ejecutar un modelo multimodal de ~9B en CPU o en GPU con poca memoria, manteniendo el plan de ejecucion en bucle, los tensores de enrutamiento mHC y el cabezal MTP en el bloque 56. El proyector visual se distribuye aparte en BF16 (0,86 GiB) y es comun a los ocho niveles.

Es relevante ahora porque el ecosistema GGUF de llama.cpp ha incorporado soporte local para la arquitectura SenseNova-Loop y para el proyector Qwen3VL, lo que abre la puerta a inferencia multimodal y a decodificacion especulativa MTP en hardware de consumo. El repositorio acumula 1.445 descargas y 11 likes, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer multimodal con enrutamiento mHC y cabezal MTP (bloque 56) |
| Parametros totales | 9.200.240.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (etiquetado como long-context) |
| Tipos de cuantizacion | GGUF IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M; proyector visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto + MTP en un archivo; mmproj BF16 separado) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de transformer con bucles de ejecucion repetidos (*looped transformer*), es decir, un plan de ejecucion que reutiliza bloques del modelo en varias pasadas. Incorpora tensores de enrutamiento mHC, un cabezal de prediccion multi-token (MTP) situado en el bloque 56 y un tower de vision con proyector tipo Qwen3VL. En las cuantizaciones GGUF se conservan el plan de ejecucion en bucle, los tensores mHC y el cabezal MTP; el tower de vision y la proyeccion de imagen residen en el archivo mmproj BF16 independiente.

El proceso de conversion y cuantizacion se realizo integramente en CPU a partir del checkpoint BF16 `sensenova/SenseNova-Loop-9B-Preview` (revision `90dab7a3bf91922f5775be8deb6a290c128cfb90`). Se genero primero un GGUF BF16 completo de texto + MTP, se construyo una matriz de importancia (*importance matrix*) con recoleccion NextN/MTP habilitada sobre el corpus local `quantization_calibration.txt`, y se aplico cuantizacion por tensor mediante un flujo de asignacion de presupuesto de bits de estilo GSQ-RCO. El autor advierte explicitamente de que "GSQ-RCO style" se refiere a un flujo local y no es una reproduccion bit-exacta de los algoritmos GSQ ni RCO originales. El conversor se basa en llama.cpp revision `fad174ecd8bf22746a626c58e67e193f095aaa46` con soporte local para SenseNova-Loop. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas no especificados en la ficha.
- Comprension de imagen y generacion de texto a partir de ella (image-text-to-text), usando el proyector mmproj BF16.
- Razonamiento de varios pasos y contexto largo (el modelo esta etiquetado como `long-context`, sin cifra concreta publicada).
- Decodificacion especulativa mediante el cabezal MTP integrado en el bloque 56, accesible en llama.cpp con `--spec-type draft-mtp`.
- Ejecucion de un plan de transformer en bucle y enrutamiento mHC preservados por la cuantizacion.
- Compatible con endpoints del Hub (tag `endpoints_compatible`) y pipelines de imagen-texto.
- No hay informacion disponible sobre tool calling, function calling ni modo de razonamiento explicito en la documentacion proporcionada.

## Casos de uso

- Descripcion de imagenes en local: usar `llama-mtmd-cli` con el GGUF IQ3_S y el mmproj BF16 para generar descripciones de fotografias sin depender de la nube, con menos de 5 GiB de RAM para el modelo y 0,86 GiB para el proyector.
- Asistente multimodal en portatil o estacion de trabajo sin GPU: gracias a la cuantizacion IQ2/IQ3 y a `-ngl 0`, el modelo corre en CPU y puede integrarse en herramientas de escritorio de anotacion de imagenes.
- Etiquetado y clasificacion de imagenes a escala en CPU: procesar lotes de imagenes con el mismo mmproj y uno de los niveles IQ2 para tareas de clasificacion, captioning o moderacion con coste de memoria bajo.
- Prototipado de decodificacion especulativa: emplear `--spec-type draft-mtp` para medir el porcentaje de aceptacion de borradores MTP en llama.cpp y comparar niveles de cuantizacion; la prueba publicada en IQ3_S acepto 31 de 139 tokens borrador (22,3 %).
- Evaluacion de cuantizaciones para investigacion: comparar los ocho niveles (2,30 a 3,75 BPW) sobre los mismos prompts para estudiar la degradacion de calidad en modelos multimodales cuantizados.
- Integracion en entornos con restricciones de licencia: al ser Apache 2.0, el modelo puede incorporarse en productos comerciales o en pipelines internos sujetos a revision de licencia.
- Demostraciones offline de vision-lenguaje: ejecutar `llama-mtmd-cli` con `--image picture.jpg` en entornos sin conectividad, utiles para pruebas de campo o formacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas cuantitativas publicadas son de validacion funcional: los ocho niveles superaron las comprobaciones estructurales de GGUF y las pruebas basicas de generacion de texto; la prueba de contexto borrador MTP en IQ3_S acepto 31 de 139 tokens (22,3 %); y la prueba de imagen en IQ3_S cargo el proyector BF16 y leyo el titular "MEN WALK ON MOON" de la imagen de prueba.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 2,95 GiB (IQ2_XXS) y 4,73 GiB (IQ3_M) para el modelo principal, mas 0,86 GiB del proyector BF16 cuando se usa entrada de imagen. El repo completo ocupa 33,6 GB, pero solo se descarga el nivel elegido.
- GPU recomendadas: no hay recomendaciones publicadas; con estos tamanos cabe en cualquier GPU consumer con 6-8 GB (por ejemplo RTX 3060, 4060 Ti, 4070), asi como en A100, H100 o RTX 4090 para despliegues de mayor concurrencia.
- Cabe en GPU consumer: si, todos los niveles caben en GPUs de 6 GB o superiores; en GPUs de 4 GB solo los niveles IQ2.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli) con soporte de arquitectura SenseNova-Loop y proyector Qwen3VL; el autor no menciona otras herramientas como vLLM, Ollama, TGI o LM Studio.
- Latencia y throughput: no disponibles. Los ejemplos del autor usan `-ngl 0` (ejecucion en CPU), pero no publican cifras de velocidad. La decodificacion especulativa MTP puede aumentar el throughput, si bien no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-Preview-GSQ-RCO-GGUF | 9,2B | no disponible (long-context) | Apache 2.0 | GGUF IQ2-IQ3 + mmproj BF16 | Multimodal, MTP, looped transformer; cuantizaciones 2,30-3,75 BPW |
| sensenova/SenseNova-Loop-9B-Preview (base) | 9,2B | no disponible | Apache 2.0 | BF16 safetensors | Modelo original sin cuantizar; referencia para comparar calidad |
| Qwen3VL (proyector compatible) | no disponible | no disponible | no disponible | no disponible | Solo se cita como arquitectura del proyector, no como alternativa de modelo |

No se dispone de datos publicados para comparar calidad con otros modelos multimodales de tamano similar (por ejemplo, de la familia Qwen-VL o Llama 3.2 Vision); no disponible.

## Limitaciones y advertencias

- Las cuantizaciones de 2 a 3,75 BPW introducen degradacion de calidad no medida; el autor no publica comparativas de perplexity ni benchmarks frente al BF16.
- Los valores BPW son objetivos del asignador, no garantias de BPW real ni de tamano exacto de archivo.
- "GSQ-RCO style" no es una reproduccion bit-exacta de los algoritmos GSQ/RCO originales, por lo que no debe citarse como implementacion de referencia de esos metodos.
- Se requiere una compilacion especifica de llama.cpp con soporte de SenseNova-Loop y del proyector Qwen3VL; sin ella, ni la imagen ni la decodificacion MTP funcionaran.
- Los idiomas soportados no estan documentados, por lo que no se garantiza el rendimiento en castellano ni en otros idiomas no ingleses.
- La longitud de contexto no se cuantifica; el conjunto de pruebas descrito es limitado (una imagen con titular y prompts cortos), insuficiente para evaluar robustez o alucinacion en produccion.
- Aunque la licencia es Apache 2.0, el autor remite a la model card del modelo base para los detalles de uso previsto y licencia; conviene revisarla antes de un despliegue comercial.
- El tag `region:us` y la fecha de actualizacion de la ficha indican que es un repositorio reciente y activo, con solo 11 likes y un historial corto de validacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lavendercomputing/SenseNova-Loop-9B-Preview-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B-Preview
- Paper GSQ: https://huggingface.co/papers/2604.18556
- Paper RCO: https://huggingface.co/papers/2605.00649
