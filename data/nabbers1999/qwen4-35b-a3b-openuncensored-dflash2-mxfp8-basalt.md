# Nabbers1999/Qwen4-35B-A3B-OpenUncensored-Dflash2-MXFP8-Basalt

## Resumen

Nabbers1999/Qwen4-35B-A3B-OpenUncensored-Dflash2-MXFP8-Basalt es un paquete de pesos cuantizados en MXFP8, distribuido en formato Basalt, que combina dos modelos base: OpenUncensored/Qwen4-35B-A3B-Uncensored (una variante "abliterated" del Qwen4-35B-A3B) y RadixArk/Qwen4-35B-A3B-Dflash2 (un modelo con decodificacion especulativa tipo drafter). El resultado es un modelo multimodal de tipo image-text-to-text con arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B.

El modelo resuelve dos necesidades concretas: por un lado, ofrecer una version sin los filtros de rechazo habituales del modelo original (uncensored/abliterated); por otro, reducir el coste de inferencia mediante cuantizacion MXFP8 y decodificacion especulativa con el drafter MTP (multi-token prediction) incluido en Qwen 4. Es relevante ahora porque demuestra el ecosistema de cuantizacion de precisión de 8 bits en bloque (MXFP8) aplicado a modelos MoE grandes con soporte de vision, y porque el formato Basalt permite cargar pesos cuantizados sin recompilar el modelo.

La ficha se basa exclusivamente en los metadatos y la model card disponibles; no hay informacion publicada sobre datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con soporte multimodal image-text-to-text; incluye drafter MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (pesos en punto flotante de 8 bits con escalado por bloque); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt (libreria `basalt`); tamano del repo 61,9 GB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 35B de parametros totales y 3B activos por token, lo que permite un throughput alto con un coste computacional por token equivalente a un modelo denso de ~3B. La model card indica que se trata de una cuantizacion MXFP8 de dos modelos: la variante abliterada OpenUncensored/Qwen4-35B-A3B-Uncensored y el modelo RadixArk/Qwen4-35B-A3B-Dflash2, que aporta el drafter de decodificacion especulativa. El paquete incluye tambien el drafter MTP (multi-token prediction) nativo de Qwen 4, activable con la opcion `"drafter": "mtp"` en Basalt.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o similares. La innovacion tecnica destacable es la combinacion de cuantizacion MXFP8 (8 bits con escalado por bloque, pensada para mantener precision en modelos MoE) con decodificacion especulativa mediante drafter MTP, que acelera la generacion autoregresiva sin cambiar la arquitectura del modelo principal. El pipeline image-text-to-text confirma capacidad multimodal de entrada de imagen y texto.

## Capacidades

- Generacion de texto en modo multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no hay evaluaciones publicadas en esta ficha.
- Decodificacion especulativa: soporte de drafter MTP para acelerar la generacion.
- Modo "uncensored"/abliterated: el modelo base ha sido modificado para reducir los rechazos de contenido, lo que amplia el rango de respuestas generadas.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): vision confirmada por el pipeline; audio y thinking mode no disponibles.

## Casos de uso

- Analisis de imagenes con texto asociado: el pipeline image-text-to-text permite enviar capturas de pantalla, diagramas o fotografias junto con una pregunta en texto y obtener una descripcion o extraccion de datos; util en herramientas de accesibilidad y documentacion tecnica.
- Generacion de codigo en pipelines internos: con 3B de parametros activos y cuantizacion MXFP8, el modelo puede ejecutarse en GPUs de gama alta para autocompletado y generacion de codigo en entornos de desarrollo, siempre que se valide el comportamiento de la variante abliterada.
- Asistente de investigacion sin filtros editoriales: la variante uncensored es adecuada para entornos de investigacion donde se necesita explorar respuestas sin rechazos, con la advertencia de que requiere revision humana.
- Inferencia de bajo coste con decodificacion especulativa: el drafter MTP reduce la latencia en generacion larga, util en servicios de chat con muchos usuarios concurrentes.
- Procesamiento de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos combinando vision y texto en una sola pasada.
- Experimentacion con cuantizacion MXFP8: el paquete Basalt sirve como referencia para evaluar la calidad de pesos MXFP8 frente a BF16 en modelos MoE de 35B.
- Despliegue en servidores con VRAM limitada: al ocupar 61,9 GB en disco en MXFP8, el modelo cabe en configuraciones de 1-2 GPUs de 80 GB, lo que facilita su uso en infraestructura existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 61,9 GB en MXFP8; se necesita al menos ~64 GB de VRAM para cargar los pesos completos, mas overhead de activaciones y cache KV.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones de 2x RTX 4090 (48 GB) no son suficientes para los pesos completos; se requeriria cuantizacion adicional o descarga por capas.
- Cabe en consumer GPU: no en una sola RTX 4090 (24 GB) con MXFP8 completo; seria necesario un formato mas agresivo (p. ej. 4 bits) no incluido en este repo.
- Opciones de despliegue: libreria Basalt (formato nativo del repo); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible; la decodificacion especulativa con drafter MTP deberia reducir la latencia frente a generacion autoregresiva estandar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nabbers1999/Qwen4-35B-A3B-OpenUncensored-Dflash2-MXFP8-Basalt | 35B totales / 3B activos | no disponible | apache-2.0 | Basalt (MXFP8) | Variante uncensored + drafter MTP |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B | no disponible | no disponible | no disponible | Modelo base abliterated |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B | no disponible | no disponible | no disponible | Modelo base con drafter Dflash2 |
| Qwen4-35B-A3B (original) | 35B / 3B | no disponible | no disponible | no disponible | Modelo de referencia sin modificaciones |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La variante abliterated/uncensored elimina o reduce los mecanismos de rechazo del modelo original; puede generar contenido inapropiado, sesgado o danino sin aviso, por lo que requiere filtros externos en produccion.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion en esta cuantizacion MXFP8.
- La cuantizacion MXFP8 puede introducir perdida de precision frente a BF16, especialmente en tareas de razonamiento numerico; no hay datos comparativos publicados.
- No se dispone de informacion sobre sesgos conocidos ni sobre idiomas soportados.
- Licencia apache-2.0: permite uso comercial, pero la modificacion abliterated puede tener implicaciones legales o de responsabilidad que el usuario debe evaluar.
- El despliegue requiere la libreria Basalt; no hay confirmacion de compatibilidad con vLLM, llama.cpp u otros motores habituales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Nabbers1999/Qwen4-35B-A3B-OpenUncensored-Dflash2-MXFP8-Basalt
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
