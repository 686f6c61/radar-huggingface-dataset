# Lucasgitguy-co/OCR-KEV

## Resumen

OCR-KEV es un adaptador PEFT sobre el modelo base Kev-0.8B (jaredpalmer/kev-0.8b) desarrollado por Lucasgitguy-co. Su funcion es clasificar documentos escaneados en una de 16 categorias (carta, formulario, correo electronico, manuscrito, anuncio, informe cientifico, publicacion cientifica, especificacion, carpeta de archivos, articulo de prensa, presupuesto, factura, presentacion, cuestionario, curriculum y memorando) a partir del texto extraido por OCR.

Forma parte de un pipeline local de procesamiento documental: otro modelo (Xiaomi-OCR-0-Mirage) transcribe cada pagina y Kev-0.8B, afinado como cabeza de clasificacion, asigna el tipo de documento. El indice de busqueda de texto completo se implementa en SQLite FTS5. Todo el flujo se ejecuta en la maquina del usuario sin depender de servicios en la nube.

El modelo es relevante por su enfoque de privacidad y despliegue local: el repositorio incluye variantes en formato original, GGUF y MLX, lo que permite ejecutarlo en equipos con distintas aceleraciones (Metal, CUDA, CPU). Con 0,8 mil millones de parametros y una precisión top-1 de 43,8% en 32 paginas de validacion, es una solucion ligera y de bajo coste para organizar archivos escaneados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT sobre transformer Kev-0.8B |
| Parametros totales | ~0,8 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, MLX (variantes publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (modelo); codigo MIT |
| Formato de pesos | Safetensors (PEFT), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT entrenado sobre Kev-0.8B, un transformer de 0,8 mil millones de parametros. La cabeza de clasificacion de tipos documentales se afinó durante 2 epocas en la plataforma Modal. Los datos de entrenamiento consistieron en 128 paginas procedentes del conjunto publico RVL-CDIP (revision cc19162), transcritas con el mismo modelo OCR (Xiaomi-OCR-0-Mirage) que se usa en inferencia, lo que mantiene coherencia entre entrenamiento y despliegue.

En 32 paginas retenidas, la precision top-1 paso del 25,0% con el Kev original al 43,8% tras el ajuste fino. El autor advierte que 32 paginas son una muestra pequena y que el numero debe tomarse como orientacion aproximada. El repositorio incluye scripts de calibracion y entrenamiento, asi como la herramienta lvw-calibrate.

## Capacidades

- Clasificacion de documentos en 16 tipos predefinidos (carta, formulario, correo, manuscrito, anuncio, informe cientifico, publicacion cientifica, especificacion, carpeta, articulo de prensa, presupuesto, factura, presentacion, cuestionario, curriculum y memorando).
- Procesamiento de PDF e imagenes mediante OCR local previo (Xiaomi-OCR-0-Mirage).
- Indexacion de texto completo con SQLite FTS5 para busqueda local.
- Deteccion opcional de cajas de linea (line boxes) con cactus-compute, con telemetria desactivada (CACTUS_TELEMETRY=0).
- Ejecucion en Metal o CUDA para OCR y en CPU para Kev en macOS.
- Soporte de tool calling o agentes: no disponible.
- Capacidades multilingues: limitado a ingles.
- Modo de razonamiento o thinking: no disponible.

## Casos de uso

- Digitalizacion de archivos administrativos: un despacho o gestoria puede dejar carpetas de PDFs escaneados y el pipeline clasifica facturas, presupuestos, formularios y cartas automaticamente, manteniendo los datos en local.
- Busqueda interna en repositorios documentales: el indice SQLite FTS5 permite consultas como `search "invoice total" --kind invoice` sobre miles de paginas sin salida a internet.
- Cumplimiento de privacidad en sectores regulados: como todo el procesamiento ocurre en la maquina del usuario, es adecuado para entornos legales, medicos o financieros donde no se permite enviar documentos a APIs externas.
- Organizacion de expedientes de recursos humanos: clasificacion automatica de curriculums, cartas y formularios en carpetas por tipo antes de su archivado.
- Investigacion academica: agregacion de publicaciones cientificas e informes dentro de un corpus local para posterior busqueda y filtrado por tipo documental.
- Preparacion de pipelines de ingestion para sistemas RAG: el clasificador etiqueta los documentos antes de trocearlos e indexarlos en un vector store, lo que permite aplicar politicas de chunking y metadatos por tipo.
- Prototipado rapido de aplicaciones documentales: el empaquetado en `.pyz` y las variantes GGUF/MLX permiten desplegar el flujo completo en portatiles sin infraestructura adicional.

## Benchmarks y rendimiento

| Metrica | Kev-0.8B original | OCR-KEV (fine-tune) |
|---|---|---|
| Precision top-1 (32 paginas retenidas) | 25,0% | 43,8% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 0,8 mil millones de parametros, la inferencia en FP16 ronda 1,6–2 GB de memoria, y las variantes GGUF/MLX reducen ese consumo.
- GPU recomendadas: el autor menciona Metal (Apple Silicon) y CUDA; no se indican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, gracias a las variantes GGUF y MLX, aunque no hay lista oficial de tarjetas validadas.
- Opciones de despliegue: empaquetado `.pyz` con `uv` como gestor de entorno; el runtime fija PyTorch, transformers y peft. Existen variantes GGUF y MLX, lo que abre la puerta a llama.cpp u otros motores compatibles con esos formatos.
- Latencia y throughput: no disponible. Kev se ejecuta en CPU en macOS; el OCR usa Metal o CUDA cuando estan disponibles. El entrenamiento se realizo en Modal.
- Espacio en disco: unos 8 GB libres para construir y desplegar el paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OCR-KEV (Lucasgitguy-co) | ~0,8B (adaptador PEFT sobre Kev-0.8B) | no disponible | Apache 2.0 | HF: OCR-KEV, GGUF y MLX |
| Kev-0.8B (jaredpalmer) | 0,8B | no disponible | no disponible | HF: jaredpalmer/kev-0.8b |
| Xiaomi-OCR-0-Mirage | no disponible | no disponible | no disponible | HF: Lucasgitguy-co/Xiaomi-OCR-0-Mirage |
| Clasificadores RVL-CDIP clasicos (p. ej. LayoutLM) | ~100-300M tipico | 512 tokens tipico | variable | investigacion / HF |

Comparativa limitada: el autor no publica resultados frente a LayoutLM ni otros clasificadores de RVL-CDIP, y no se dispone de datos de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se basa en solo 32 paginas retenidas; 43,8% de precision top-1 indica margen amplio de mejora y riesgo de error en produccion.
- El modelo esta entrenado unicamente en ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Solo cubre 16 tipos documentales; documentos fuera de esa taxonomia probablemente se clasifiquen mal.
- Riesgo de alucinacion: al ser un modelo de lenguaje de 0,8B, puede producir etiquetas incorrectas o poco fiables ante texto ruidoso o OCR deficiente.
- Licencias: el modelo se distribuye como Apache 2.0, pero el modelo base (Kev-0.8B) y el OCR (Xiaomi-OCR-0-Mirage) tienen licencias propias; verificar el NOTICE antes de uso comercial.
- Dependencias de entorno: requiere Python 3.12+, `uv`, `huggingface_hub`, `pdftoppm` o `pypdfium2`, y opcionalmente `cactus-compute`; el despliegue depende de ficheros fijados y de comprobaciones SHA-256 del `manifest.json`.
- `CACTUS_TELEMETRY=0` debe estar activo para no enviar telemetria al usar boxes.
- No es un modelo generativo de proposito general: su uso fuera de clasificacion documental no esta documentado.

## Enlaces

- Hugging Face (original): https://huggingface.co/Lucasgitguy-co/OCR-KEV
- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/OCR-KEV-GGUF
- Repositorio MLX: https://huggingface.co/Lucasgitguy-co/OCR-KEV-MLX
- Modelo OCR asociado: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage
- Modelo base Kev-0.8B: https://huggingface.co/jaredpalmer/kev-0.8b
- Dataset RVL-CDIP de ejemplo: https://huggingface.co/datasets/nielsr/rvl_cdip_10_examples_per_class
- Codigo fuente y scripts: https://github.com/Gitguy268/ocr-kev
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
