# aurel92/NemoChonk-Flash-422B-A24B-EXL3-Duo-Basalt

## Resumen

NemoChonk-Flash-422B-A24B-EXL3-Duo-Basalt es un paquete de pesos cuantizados en formato EXL3 y dividido en dos mitades por capas, publicado por el usuario aurel92 sobre el modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash). No es un modelo nuevo entrenado desde cero, sino una redistribución optimizada para inferencia distribuida en dos nodos mediante el motor anaelith y las aplicaciones Olares Anaelith Flash Duo Master y Worker.

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 422.000 millones de parametros totales y 24.000 millones activos, con capacidad multimodal image-text-to-text segun el pipeline declarado. La relevancia de esta publicacion radica en que demuestra una via practica para servir un modelo MoE de ese tamano en hardware de consumo (dos portatiles con RTX 5090 de 24 GB cada uno y 96 GB de DDR5, unidos por Thunderbolt 5), alcanzando entre 48,5 y 50,7 tokens/s en generacion de codigo y tiempos de lectura de contexto de 239.000 tokens en 148 segundos.

El paquete separa los pesos en dos ficheros: master (79,8 GiB, capas MoE 0-16, mas API, embedding y codificador de imagen) y worker (92,4 GiB, capas MoE 17-35, mas cabeza de salida, muestreo y drafter MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y torre de vision |
| Parametros totales | 422B (segun nombre del modelo base) |
| Parametros activos | 24B (segun nombre del modelo base) |
| Longitud de contexto | 262K tokens (mencionado en las mediciones del autor) |
| Tipos de cuantizacion | EXL3 mul1 a 3 bits para expertos enrutados; MXFP8 para matrices densas; MXFP4 para expertos del drafter MTP |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | EXL3 en ficheros `.basalt` (dos node packs: master y worker) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 36 capas de expertos enrutados (0-35), repartidas entre los dos ficheros del paquete. La cuantizacion combina dos esquemas: los expertos enrutados provienen de la cuantizacion EXL3 de Mia-AiLab (revision 049e2ade) a 3 bits con trellises reordenadas para el motor; el resto de componentes (matrices densas, torre de vision, normas) proviene del modelo original de Mistral en MXFP8, con un redondeo desde BF16, y los expertos del drafter MTP en MXFP4 tal como se publicaron.

El paquete incluye un drafter MTP (multi-token prediction) en la mitad worker, lo que habilita decodificacion especulativa para acelerar la generacion. La construccion se realizo con la herramienta `tools/convert/flash_node_pack.py --experts-exl3 ... --cut 17` del repositorio anaelith, que lee ambos repositorios por rangos HTTP. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y codigo, con rendimiento medido de 48,5 a 50,7 tokens/s en respuestas de codigo de 6.000 tokens.
- Edicion de codigo y texto a velocidades de 203 a 279 tokens/s (probablemente gracias a la decodificacion especulativa del drafter MTP).
- Procesamiento de contexto largo: lectura de 30.000 tokens en 23 s, 60.000 en 40 s y 239.000 en 148 s sobre una ventana de 262K.
- Capacidad multimodal image-text-to-text segun el pipeline declarado (torre de vision incluida en el fichero master).
- Decodificacion especulativa mediante drafter MTP incluido en el fichero worker.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia distribuida en dos nodos de consumo: el paquete esta disenado para ejecutarse repartido entre dos maquinas con RTX 5090 de 24 GB y 96 GB de DDR5 cada una, unidas por Thunderbolt 5, lo que permite servir un MoE de 422B sin infraestructura de centro de datos.
- Analisis de repositorios y bases de codigo extensas: con 262K de contexto y lectura de 239.000 tokens en 148 s, el modelo puede ingerir codebases completas o documentacion tecnica extensa en una sola pasada.
- Edicion asistida de codigo en IDE: las velocidades de 203 a 279 tokens/s en ediciones de codigo y texto lo hacen adecuado para tareas interactivas de refactorizacion o generacion de parches.
- Generacion de respuestas largas de codigo: los 48,5-50,7 tokens/s en respuestas de 6.000 tokens permiten producir funciones o modulos completos en tiempos razonables.
- Despliegue con Olares: las apps Anaelith Flash Duo Master y Worker ofrecen un flujo de despliegue gestionado para entornos domesticos o de laboratorio.
- Procesamiento multimodal de documentos: la torre de vision incluida en el fichero master habilita tareas image-text-to-text, como descripcion de imagenes o extraccion de informacion de capturas y diagramas.
- Experimentacion con cuantizacion EXL3 y decodificacion especulativa: el paquete sirve como referencia reproducible para investigar tecnicas de compresion y paralelismo por capas en modelos MoE grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas proporcionadas son de rendimiento de inferencia, medidas el 2026-12-19 en dos Olares Ones (RTX 5090 Laptop 24 GB, 96 GB DDR5 cada uno) unidos por Thunderbolt 5, con enrutamiento rapido:

| Metrica | Valor |
|---|---|
| Generacion de codigo (6.000 tokens) | 48,5 - 50,7 tokens/s |
| Edicion de codigo y texto | 203 - 279 tokens/s |
| Lectura de 30K tokens | 23 s |
| Lectura de 60K tokens | 40 s |
| Lectura de 239K tokens (contexto 262K) | 148 s |

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 79,8 GiB (master) y 92,4 GiB (worker) en disco; con 24 GB de VRAM por nodo, el resto de los pesos se descarga a los 96 GB de DDR5 de cada maquina.
- Configuracion de referencia: dos Olares Ones, cada uno con RTX 5090 Laptop de 24 GB y 96 GB DDR5, unidos por Thunderbolt 5.
- No cabe en una unica GPU de consumo; requiere la configuracion de dos nodos o GPUs de mayor capacidad.
- Opciones de despliegue: motor anaelith (rama `one-101-m5node` o posterior) y las apps Olares Anaelith Flash Duo Master y Worker. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Restriccion operativa: ambas maquinas deben ejecutar el mismo par de ficheros, identificado por la variable `BASALT_NODE_PACK_ID`.
- Latencia y throughput: ver tabla de benchmarks (48,5-50,7 tokens/s en generacion, 203-279 tokens/s en ediciones, 239K tokens leidos en 148 s).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks del modelo base ni de alternativas, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-EXL3-Duo-Basalt | 422B totales / 24B activos | 262K | mistral-5-ecosystem-open-weight-license | EXL3 `.basalt` (dos node packs) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | pesos originales de Mistral |
| Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw | 422B totales / 24B activos | no disponible | misma licencia | EXL3 a 3.0 bpw |

## Limitaciones y advertencias

- Es una cuantizacion de terceros (aurel92 sobre EXL3 de Mia-AiLab), no un modelo oficial de Mistral; la calidad puede degradarse respecto al modelo en BF16, especialmente en tareas sensibles a precision numerica.
- El formato `.basalt` y el motor anaelith son especificos de este ecosistema; no hay evidencia de compatibilidad con herramientas estandar como vLLM, llama.cpp u Ollama.
- Requiere ejecucion sincronizada de dos nodos con el mismo par de ficheros; un desajuste entre master y worker impedira la inferencia.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar en produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados en la documentacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-19; se trata de una publicacion muy reciente sin validacion comunitaria.
- Las metricas de rendimiento provienen del autor y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/aurel92/NemoChonk-Flash-422B-A24B-EXL3-Duo-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Cuantizacion EXL3 de referencia: https://huggingface.co/Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw
- Repositorio anaelith: https://github.com/aamsellem/anaelith
- Documentacion de arquitectura de dos nodos: https://github.com/aamsellem/anaelith/blob/one-101-m5node/docs/architecture/two-node.md
