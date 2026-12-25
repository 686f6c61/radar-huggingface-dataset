# DevQuasar/tencent.HunyuanOCR-1.5-RKNN

## Resumen

DevQuasar/tencent.HunyuanOCR-1.5-RKNN es una conversion a formato RKNN3 del modelo OCR de Tencent, HunyuanOCR-1.5 (publicado como `tencent/HunyuanOCR`), preparada para ejecutarse sobre aceleradores NPU Rockchip RK1828 (familia RK182x). El modelo original es un sistema de reconocimiento optico de caracteres que combina un codificador de vision con un decodificador de lenguaje y que, ademas de transcribir texto, devuelve las coordenadas de cada linea detectada en la imagen.

La aportacion de esta variante es de despliegue: los pesos de vision y del LLM se han compilado con RKNN3 Toolkit 1.1.0 en cuantizacion W4A16 (GRQ) con resolucion fija de 1024x1024 y una longitud de contexto de 4096 tokens, de modo que el modelo cabe en una unica tarjeta RK1828 con 8 nucleos NPU. El repositorio pesa aproximadamente 1,0 GB e incluye los ficheros `.rknn`, los pesos cuantizados, la tabla de embeddings en FP16, el tokenizador en GGUF, las posiciones precalculadas de vision y un envoltorio HTTP compatible con OpenAI.

Es relevante ahora porque permite llevar un OCR conversacional con coordenadas a hardware de borde (SBC con NPU Rockchip) sin GPU dedicada, aunque con las restricciones propias de una cuantizacion agresiva y de un runtime especifico. El repositorio se publico el 24 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM OCR (codificador de vision + LLM de texto) compilada a RKNN3; modelo base `tencent/HunyuanOCR` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | W4A16 con GRQ (vision y LLM); KV cache en FP16; embeddings en FP16 |
| Idiomas soportados | no disponibles (la model card no los detalla) |
| Licencia | other: Tencent Hunyuan Community License Agreement |
| Formato de pesos | RKNN (`.rknn`), `.weight` cuantizado, `.embed.bin` (FP16), tokenizador `.tokenizer.gguf`, `pos_embed_1024x1024.bin` |
| Resolucion de vision | 1024x1024 fija |
| Toolkit de compilacion | RKNN3 Toolkit 1.1.0 |
| Plataforma objetivo | Rockchip RK1828 (RK182x), 8 nucleos NPU por tarjeta |
| Runtime probado | RKNN3 runtime 1.2.0 (con `RKNN3_SKIP_PROTO_CHECK=1` para modelos 1.1.0) |

## Arquitectura y entrenamiento

El modelo base, HunyuanOCR-1.5, es un modelo de vision-lenguaje orientado a OCR: un codificador de vision procesa la imagen y la envia a un LLM que genera una respuesta de texto en la que intercala las coordenadas de cada linea reconocida. La ficha del repositorio no detalla el numero de parametros, la composicion del dataset ni si hubo etapas de RLHF o DPO; tampoco se indica el numero de tokens de entrenamiento. La unica innovacion tecnica documentada es la ruta de ejecucion: la vision se procesa por parches con embeddings posicionales precalculados (`pos_embed_1024x1024.bin`), y el LLM requiere una ruta personalizada del runtime RKNN3 (`xd_rope_id_input`), lo que impide cargarlo directamente con `rkllm3-server`.

En esta variante de DevQuasar, ambos bloques (vision y LLM) se han compilado a RKNN3 para una unica tarjeta RK1828, con cuantizacion W4A16 mediante GRQ y una longitud maxima de contexto de 4096 tokens. La cuantizacion es con perdidas, por lo que la transcripcion puede diferir ligeramente respecto al modelo original.

## Capacidades

- Reconocimiento de texto en imagenes con devolucion de coordenadas por linea en formato estructurado.
- Transcripcion de documentos, etiquetas y capturas, incluida la conversion de la salida con coordenadas a texto plano por lineas en el envoltorio `ocr_server.py`.
- Deteccion de imagenes sin texto: responde con la cadena `图片中没有文字。`, que el envoltorio traduce a cadena vacia.
- Generacion en modo conversacional de un unico turno orientado a una instruccion OCR; no es un VLM de chat general.
- Exposicion como servicio HTTP compatible con OpenAI (`/v1/chat/completions` con una parte de imagen y `/v1/ocr`), pensado para integrarse en pipelines.
- No soporta descripcion de escenas, etiquetado categorico ni metadatos estructurados; la model card recomienda combinarlo con un VLM para esos usos.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no descrito).
- Capacidades multilingues: no disponibles (no documentadas).

## Casos de uso

- Digitalizacion de facturas y albaranes en hardware de borde: el modelo devuelve las lineas de texto con coordenadas, lo que permite reconstruir la disposicion del documento sin enviar imagenes a la nube; encaja en una RK1828 por su contexto de 4096 tokens y su resolucion fija de 1024x1024.
- Lectura de etiquetas y placas en dispositivos industriales: un equipo con NPU Rockchip puede transcribir codigos y numeros de serie en local usando `POST /v1/ocr` del envoltorio, evitando conectividad externa.
- Pipelines de ingestion documental con salida OpenAI: al exponer `/v1/chat/completions`, el servicio se puede conectar a clientes y orquestadores existentes que ya hablan el protocolo OpenAI, sustituyendo llamadas a APIs en la nube por inferencia local.
- Extraccion de texto de capturas de pantalla en aplicaciones de accesibilidad: el OCR con coordenadas permite alinear cada linea con su region de la imagen, util para lectores de pantalla o herramientas de automatizacion de interfaz.
- Indexado y busqueda de archivo fisico escaneado: transcripcion por lotes con `hy_ocr_worker` invocado por peticion permite procesar documentos y alimentar un indice de texto junto con las cajas detectadas.
- Validacion de calidad OCR en entornos con restricciones de red: al ejecutarse con una tarjeta RK1828 y no requerir GPU, sirve para pruebas de reconocimiento en plantas o laboratorios aislados.
- Prototipado de servicios OCR compatibles con OpenAI: el envoltorio en Python de la biblioteca estandar facilita validar flujos de integracion antes de invertir en hardware mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la cuantizacion W4A16 es con perdidas y que la salida OCR puede diferir ligeramente del modelo original; no aporta cifras de precision, latencia ni throughput.

## Requisitos de hardware

- Una tarjeta Rockchip RK1828 (familia RK182x) obligatoria; el worker utiliza los 8 nucleos NPU de la tarjeta.
- Toda la inferencia (vision y LLM) se ejecuta en la misma tarjeta, con resolucion de vision fija de 1024x1024.
- VRAM en GPU: no disponible; el modelo esta compilado para NPU y no se distribuye en formatos para GPU (no hay safetensors ni GGUF del modelo completo).
- GPU recomendadas: no aplica; el despliegue previsto es sobre NPU Rockchip, no sobre A100, H100 ni RTX 4090.
- Opciones de despliegue: demo C++ `examples/HY_OCR_1_5` del RKNN3 model-zoo (con `MAX_CONTEXT_LEN 4096` y `MAX_NEW_TOKENS 2048`), el envoltorio `ocr_server.py` y el worker `hy_ocr_worker`; no es cargable por `rkllm3-server` directamente.
- Variables de entorno relevantes: `RKNN3_DEVICE_ID`, `RKNN3_SKIP_PROTO_CHECK=1` e `HY_OCR_RESIZE_MODE=hybrid`.
- Latencia y throughput: no disponibles. El envoltorio lanza un proceso worker por peticion de forma predeterminada (memoria diferida), lo que anade sobrecarga de arranque por consulta.
- El repositorio ocupa aproximadamente 1,0 GB, por lo que hay que conservar todos los ficheros en el mismo directorio para que el runtime localice `pos_embed_1024x1024.bin`.

## Comparativa con modelos similares

| Modelo | Plataforma | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DevQuasar/tencent.HunyuanOCR-1.5-RKNN | NPU Rockchip RK1828 | no disponible | 4096 | W4A16 (GRQ) | Tencent Hunyuan Community License | Repositorio HF, 0 descargas |
| tencent/HunyuanOCR (base) | GPU/servidor | no disponible | no disponible | no disponible | Tencent Hunyuan Community License | Modelo original en HF |
| Alternativas OCR de borde (Tesseract, PaddleOCR) | CPU/NPU | no disponible | no aplica | no aplica | Apache 2.0 (Tesseract); Apache 2.0 (PaddleOCR) | Ampliamente disponibles |
| VLM generales para OCR (p. ej. Qwen2.5-VL) | GPU | no disponible | no disponible | GGUF, AWQ, etc. | Apache 2.0 en la mayoria de variantes | Ampliamente disponibles |

La comparacion cuantitativa de rendimiento no esta disponible: ni la ficha del repositorio ni la model card ofrecen metricas frente a Tesseract, PaddleOCR ni VLMs generales.

## Limitaciones y advertencias

- Es exclusivamente OCR: no describe escenas ni genera metadatos estructurados (categorias, etiquetas); para eso hay que emparejarlo con un VLM.
- La cuantizacion W4A16 es con perdidas; el texto reconocido puede diferir ligeramente del modelo original y conviene verificar la salida en documentos criticos.
- Las etiquetas muy densas o de bajo contraste pueden leerse mal o repetirse.
- La resolucion de vision esta fijada a 1024x1024 y el contexto a 4096 tokens, lo que limita documentos muy largos o imagenes de gran detalle.
- La licencia Tencent Hunyuan Community License Agreement incluye restricciones territoriales (no aplicable en la Union Europea, el Reino Unido ni Corea del Sur) y requisitos de aviso; revisar `LICENSE` y `Notice` antes de cualquier uso comercial, especialmente desde Espana.
- La conversion RKNN fue producida por RKNNAI y replicada por DevQuasar con atribucion; los pesos de esta variante no los publica Tencent.
- Requiere una tarjeta RK1828 y un runtime RKNN3 concreto (probado con runtime 1.2.0 y `RKNN3_SKIP_PROTO_CHECK=1` para modelos 1.1.0); no funciona con `rkllm3-server`.
- El idioma de la respuesta de ausencia de texto es chino (`图片中没有文字。`), y la model card no documenta la lista de idiomas soportados.
- El envoltorio lanza un worker por peticion, lo que puede penalizar la latencia en cargas de alta concurrencia.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion en texto: no cuantificado; la model card solo advierte de posibles errores y repeticiones en texto denso o de bajo contraste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DevQuasar/tencent.HunyuanOCR-1.5-RKNN
- Modelo base: https://huggingface.co/tencent/HunyuanOCR
- Fuente de la conversion RKNN: RKNNAI/RK182X-OCR-HunyuanOCR-1.5 (referenciado en la model card; repositorio no enlazado)
- Sitio del autor de la conversion: https://devquasar.com
- Logotipo y recursos del autor: https://raw.githubusercontent.com/csabakecskemeti/devquasar/main/dq_logo_black-transparent.png
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
- RKNN3 model-zoo, demo `examples/HY_OCR_1_5`: no disponible como URL en la informacion proporcionada
