# carlahq/docling-jax

## Resumen

`carlahq/docling-jax` es un paquete de modelos empaquetados en formato safetensors pensado para ejecutar la cadena de procesamiento de documentos de `docling.rs` (`docling-wasm`) directamente en el navegador mediante `@carlahq/jax-runtime`, que se apoya en `@jax-js/jax` sobre WebGPU. El objetivo es prescindir de ONNX Runtime en el cliente y poder realizar analisis de layout, extraccion de tablas y OCR en el propio navegador del usuario.

El repositorio agrupa cuatro componentes: un detector de layout basado en RT-DETR (`rtdetr-heron`), el modelo de extraccion de tablas TableFormer en su variante precisa (`tableformer`), y los modulos de deteccion y reconocimiento de texto de PP-OCRv6 (`ppocrv6-det` y `ppocrv6-rec`), todos convertidos a `.safetensors`. El tamano total del repositorio es de 0,4 GB.

Es relevante porque demuestra una via de despliegue de OCR y analisis de documentos sin servidor, con procesamiento local en el navegador via WebGPU, lo que reduce la exposicion de documentos sensibles y elimina la dependencia de runtimes nativos como ONNX Runtime. No es un modelo de lenguaje generativo, sino un conjunto de modelos de vision para pipeline documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos de vision: RT-DETR (layout), TableFormer (extraccion de tablas), PP-OCRv6 det/rec (OCR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelos de vision) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizacion declarada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (componentes TableFormer con CDLA-Permissive-2.0 / Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El paquete no entrena un modelo propio: reempaqueta y convierte modelos upstream de la cadena Docling a `.safetensors` para su carga desde el runtime de JAX en WebGPU. El detector de layout `rtdetr-heron` proviene de `docling-project/docling-layout-heron` (revision `8f39ad3c...`), el modelo de tablas `tableformer` proviene de `docling-project/docling-models` en la variante `TableModel04_rs` accurate (revision `21993208...`), y los modulos OCR `ppocrv6-det` y `ppocrv6-rec` proceden de `RapidAI/RapidOCR` v3.9.2 (`PP-OCRv6_det_small` y `PP-OCRv6_rec_small`), convertidos a safetensors.

La innovacion principal es de despliegue, no de arquitectura: el bundle permite ejecutar `docling.rs` en el navegador a traves de `@carlahq/jax-runtime` sobre `@jax-js/jax` con WebGPU, evitando ONNX Runtime. El repositorio incluye ficheros de configuracion (`config.json`, `tm_config.json`), el diccionario OCR (`ppocrv6_dict.txt`), un fichero de sumas de verificacion (`SHA256SUMS`) y fixtures de referencia (`docling-models-golden.json`) para validar la salida. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni si los modelos upstream usaron RLHF o DPO, ya que no es aplicable a modelos de vision de este tipo.

## Capacidades

- Analisis de layout de documentos: deteccion de regiones (texto, tablas, imagenes, encabezados) mediante RT-DETR.
- Extraccion de tablas: reconstruccion de estructura de tablas con TableFormer en variante precisa.
- Deteccion de texto en imagenes: localizacion de lineas y palabras con PP-OCRv6 det.
- Reconocimiento de texto (OCR): transcripcion de texto detectado con PP-OCRv6 rec y diccionario asociado.
- Ejecucion en navegador: inferencia via WebGPU con `@jax-js/jax`, sin ONNX Runtime.
- Procesamiento local: los documentos no salen del dispositivo del usuario.
- No dispone de generacion de texto, razonamiento, tool calling, agentes ni capacidades multilingues declaradas.

## Casos de uso

- Extraccion de datos de facturas en el navegador: el pipeline combina layout, OCR y tablas para leer importes y lineas de detalle sin enviar el documento al servidor, reduciendo riesgos de privacidad.
- Digitalizacion de formularios escaneados: PP-OCRv6 det/rec localiza y transcribe campos, y el detector de layout identifica la estructura del formulario para mapear valores a campos.
- Conversion de tablas de PDF a estructuras explotables: TableFormer reconstruye filas y columnas que luego pueden exportarse a CSV o JSON en el cliente.
- Aplicaciones web sin backend de IA: integracion de `docling-wasm` en una SPA para procesar documentos subidos por el usuario sin desplegar servidores de inferencia.
- Herramientas de accesibilidad: extraccion de texto y estructura de imagenes o PDF escaneados para generar versiones legibles o etiquetas alternativas.
- Validacion de calidad documental offline: uso de los fixtures `docling-models-golden.json` para comprobar que la salida del pipeline coincide con la referencia en entornos de desarrollo o CI.
- Archivado y busqueda de documentos en cliente: indexacion local de documentos escaneados en aplicaciones de gestion documental que priorizan la soberania de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,4 GB en disco, lo que da una cota superior aproximada del peso de los pesos.
- GPU recomendadas: no disponible; el requisito clave es soporte de WebGPU en el navegador (Chrome, Edge, Safari recientes).
- Cabe en GPU de consumo: si, al ejecutarse en WebGPU sobre la GPU integrada o dedicada del equipo del usuario, siempre que el navegador exponga WebGPU.
- Opciones de despliegue: navegador via `@carlahq/jax-runtime` y `@jax-js/jax` con WebGPU; no se documentan vLLM, llama.cpp, Ollama ni TGI por tratarse de modelos de vision, no de LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| carlahq/docling-jax | Bundle vision (layout + tablas + OCR) | no disponible | no aplica | Apache-2.0 | Navegador WebGPU (JAX) |
| docling-project/docling-models | Modelos Docling originales | no disponible | no aplica | Apache-2.0 | Servidor (Python/ONNX) |
| RapidAI/RapidOCR (PP-OCRv6) | OCR | no disponible | no aplica | Apache-2.0 | Servidor / local (ONNX) |
| Tesseract / OCR clasico | OCR | no disponible | no aplica | Apache-2.0 | Local |

La diferencia principal frente a los modelos upstream es el formato y el runtime: `docling-jax` esta orientado a inferencia en navegador con JAX/WebGPU, mientras que los originales se usan en servidor con ONNX o Python. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona ni soporta tool calling o agentes.
- Idiomas soportados no declarados; el OCR PP-OCRv6 tiene cobertura conocida en chino e ingles, pero esta informacion no aparece en la model card y no debe asumirse.
- La ejecucion depende de WebGPU: navegadores o dispositivos sin WebGPU no podran ejecutar el bundle.
- Licencias mixtas: aunque el repo declara Apache-2.0, el componente TableFormer arrastra CDLA-Permissive-2.0; conviene revisar compatibilidad antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad ni evidencia publica de calidad.
- No hay benchmarks ni metricas de precision publicadas para este bundle concreto.
- El procesamiento en cliente consume recursos del dispositivo del usuario (CPU/GPU), lo que puede afectar a la experiencia en equipos modestos.

## Enlaces

- Hugging Face: https://huggingface.co/carlahq/docling-jax
- Upstream layout: docling-project/docling-layout-heron (revision 8f39ad3c0b4c58e9c2d2c84a38465abf757272d8)
- Upstream tablas: docling-project/docling-models (revision 2199320848bb9a8a519d22e4b528185a4f9a6f64)
- Upstream OCR: RapidAI/RapidOCR v3.9.2
- Runtime: @carlahq/jax-runtime y @jax-js/jax (WebGPU)
