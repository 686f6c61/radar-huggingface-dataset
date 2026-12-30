# karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.25bpw-tp4

## Resumen
DeepSeek-V4.1-Flash-1214-FITQ-3.25bpw-tp4 es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario karwin7664. El modelo base es un modelo de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. Esta version reduce los pesos a una tasa efectiva de 3,25 bits por peso (bpw), lo que comprime el modelo hasta un repositorio de 284,2 GB y permite desplegarlo en un presupuesto de 4 GPU de 64 GiB cada una (256 GiB totales) con KV en bf16.

La relevancia de esta ficha radica en que el modelo base V4.1-Flash-1214 es un modelo de gran tamano orientado a inferencia rapida, y esta cuantizacion busca hacerlo ejecutable en hardware profesional de rango medio-alto sin necesidad de un cluster de 8 GPU. La conversión se realizo con el formato FITQ 1.0, disenado para ser portable entre arquitecturas CUDA sm_70+, sm_80+ y Metal, y fue verificada con `fitq verify PASS`. Un detalle critico es que el repositorio omite las tablas Engram n-gram del host (~203 GB), por lo que la inferencia real requiere descargar esos shards desde el modelo base upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer: datos de arquitectura del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (contexto objetivo de la cuantizacion) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 3,25 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.fitq` (formato propio FITQ 1.0); no safetensors ni GGUF |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde al modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, cuyos detalles estructurales (numero de capas, dimensiones, tipo de atencion, mezcla de expertos) no se detallan en la informacion proporcionada. La model card si identifica que el modelo base emplea tablas Engram (n-gram lookup embeddings) en `layers.1.engram.embed.weight` y `layers.14.engram.embed.weight`, con un tamano aproximado de 203 GB en precision FP8. Esta caracteristica es una innovacion relevante del modelo base, dado que muy pocos transformers abiertos incorporan tablas de n-gramas externas.

El proceso de cuantizacion se realizo con FITQ 1.0 (Fewest-Instruction Trellis Quantization) en el FITQ Model Factory sobre EPYC2. La calibracion y captura de activaciones se hizo con las tablas Engram originales aplicadas de forma integra, segun indica el autor, de modo que la conversion no degrada esa parte del modelo. El flag de calidad usado fue `--quality fast`. No se proporcionan datos sobre la composicion del dataset de entrenamiento del modelo base, el numero de tokens consumidos ni si se aplico RLHF o DPO.

## Capacidades

- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`): el modelo puede procesar imagenes junto con instrucciones textuales y generar texto.
- Generacion de texto conversacional en contexto de 128k tokens.
- Uso de tablas Engram n-gram como memoria externa, lo que puede beneficiar tareas de recuperacion exacta de patrones y consistencia factual en dominios concretos.
- Capacidad de ejecucion portable entre CUDA sm_70+, sm_80+ y Metal segun el formato FITQ 1.0.
- Capacidades de codigo, razonamiento, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Descripcion y analisis de imagenes en pipelines de documentacion tecnica: el modelo acepta imagen y texto, por lo que puede generar descripciones o extraer informacion textual de capturas y diagramas; el contexto de 128k permite incorporar multiples imagenes o documentos en una sola peticion.
- Inferencia local en estaciones de trabajo con 4 GPU de 64 GiB: la cuantizacion a 3,25 bpw y el presupuesto de 256 GiB permiten desplegar un modelo de tamano Flash sin recurrir a clusters de 8 H100, lo que resulta adecuado para prototipado y evaluacion interna.
- Flujos RAG con memoria n-gram: las tablas Engram del modelo base pueden explotarse para tareas donde la coincidencia exacta de n-gramas importa (entidades, codigos de producto, referencias legales), combinadas con contexto largo de 128k.
- Asistencia conversacional de largo contexto en el ambito de investigacion: el contexto de 128k hace viable mantener conversaciones extensas o procesar articulos tecnicos completos con multiples turnos sin particionar el contexto en exceso.
- Entorno de pruebas de quantizacion: este checkpoint es util como referencia de evaluacion del ecosistema FITQ y de los motores CUDAXceed, para medir la perdida de calidad de 3,25 bpw frente al modelo base en tareas concretas de vision-texto.
- Integracion en pipelines de inferencia con CUDAXceed: los motores de la familia Xceed (AmpereXceed, HopperXceed, AdaXceed, etc.) cubren distintas generaciones de GPU, lo que facilita ejecutar el mismo checkpoint en hardware heterogeneo dentro de un equipo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Presupuesto de VRAM objetivo: 4 GPU de 64 GiB (256 GiB en total) con KV en bf16, segun la informacion de conversion.
- Tamano en disco del repositorio: 284,2 GB para los pesos cuantizados `model.fitq`.
- Requisito adicional critico: las tablas Engram n-gram del host (~203 GB en FP8) no estan incluidas y deben descargarse de los shards 47 y 48 del modelo base upstream; sin ellas la inferencia no es correcta. Esto anade ~203 GB de almacenamiento y de memoria host o acelerada, dependiendo del motor.
- GPUs compatibles segun la tabla de ecosistemas Xceed: Ampere (A100, CMP 170HX, RTX 30), Volta (V100, Titan V), Hopper (H100 SXM5/PCIe/NVL, H200, GH200), Ada (RTX 40, L40S, RTX 6000 Ada), Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark) y Turing (Quadro RTX 6000/8000, 2080 Ti, T4) en modo portable.
- Consumer GPU: no cabe en una unica GPU de consumo; el presupuesto de 4x64 GiB indica un escenario multi-GPU profesional.
- Despliegue: motores de la familia CUDAXceed (repo principal y forks por arquitectura) y las herramientas fitq-Volta y fitq-engram-assembler para el ensamblado de tablas Engram. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FITQ-3.25bpw-tp4 | FITQ 1.0 | 284,2 GB (~203 GB Engram aparte) | 128k | 3,25 bpw | MIT | HF, 69 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | original upstream | no disponible en la informacion | no disponible | sin cuantizar (incluye ~203 GB Engram en FP8) | MIT | HF upstream |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | MIT | no disponible |

## Limitaciones y advertencias

- Las tablas Engram del host (~203 GB) estan excluidas del repositorio (`--table omit`); el modelo no puede ejecutarse correctamente solo con los pesos descargados de este repo.
- El modelo depende de un ecosistema propietario de inferencia (CUDAXceed y forks de la familia Xceed); no se confirma soporte en motores estandar como vLLM, llama.cpp, Ollama o TGI.
- Calidad de cuantizacion: se uso `--quality fast` a 3,25 bpw; no hay datos comparativos de perdida de calidad frente al modelo base en tareas de vision-texto o texto.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base en la informacion proporcionada; la evaluacion debe hacerse contando con el modelo original.
- Trazabilidad: el autor de este checkpoint es un usuario individual (karwin7664), no el laboratorio que desarrollo el modelo base; revisar `SHA256SUMS.txt` para validar integridad.
- Requiere licencia MIT heredada del modelo base; el texto completo esta en el archivo LICENSE del repositorio.
- La cuantizacion elimina las tablas Engram del repo y las carga aparte, lo que complica la portabilidad real del despliegue entre maquinas.
- Los benchmarks de todas las familias FITQ del autor se remiten a las discusiones del repo CUDAXceed, sin resultados publicados en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.25bpw-tp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Hub de motores CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y setup GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discussiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil X del autor: https://x.com/CudaXceed
- Forks de motores por arquitectura: AmpereXceed (https://github.com/wjsghk7664/AmpereXceed), VoltaXceed (https://github.com/wjsghk7664/VoltaXceed), HopperXceed (https://github.com/wjsghk7664/HopperXceed), AdaXceed (https://github.com/wjsghk7664/AdaXceed), BlackwellXceed (https://github.com/wjsghk7664/BlackwellXceed), TuringXceed (https://github.com/wjsghk7664/TuringXceed)
- Herramientas de cuantizacion: fitq-Volta (https://github.com/wjsghk7664/fitq-Volta), fitq-engram-assembler (https://github.com/wjsghk7664/fitq-engram-assembler)
- Chequeo de integridad: archivo `SHA256SUMS.txt` en el repositorio
