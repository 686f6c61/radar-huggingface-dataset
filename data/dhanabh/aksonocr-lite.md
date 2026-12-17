# Dhanabh/AksonOCR-Lite

## Resumen

AksonOCR-Lite es un sistema de OCR para documentos en tailandes desarrollado por Dhanabh y publicado bajo licencia Apache 2.0. Combina un reconocedor de texto CTC basado en clusters de grafemas con un analizador de layout de 25 clases (procedente de PP-DocLayoutV3) y un reconocedor de tablas que genera HTML con spans de fila y columna. El resultado es un pipeline completo que convierte PDFs e imagenes en Markdown, texto plano o JSON con bloques de layout, orden de lectura, cajas de lineas de texto y tablas.

El modelo tiene 81 millones de parametros y se distribuye en formato ONNX, ejecutandose sobre ONNX Runtime en CPU o GPU sin necesidad de PyTorch ni Paddle. Su propuesta de valor es la eficiencia: aproximadamente 1,5 segundos por pagina en CPU y unas 3 veces mas rapido por pagina que VLMs de OCR de 2000 millones de parametros en GPU, con una precision media superior a esos VLMs segun los benchmarks publicados por el autor (MDPBench, ThaiOCRBench y SEA-DocBench).

Es relevante ahora porque la mayoria de soluciones OCR de alta calidad para idiomas del sudeste asiatico dependen de modelos vision-language de gran tamano que requieren GPU. AksonOCR-Lite demuestra que un modelo especializado de 81M puede superar en precision a esos VLMs en tailandes, manteniendo un coste de despliegue muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR: reconocedor de texto CTC con clusters de grafemas + analizador de layout (25 clases, basado en PP-DocLayoutV3) + reconocedor de tablas (TATR grid) |
| Parametros totales | 81 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos ONNX; el autor no detalla variantes cuantizadas) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repositorio de 0,6 GB; ~330 MB de pesos por defecto, ~620 MB con dewarping) |

## Arquitectura y entrenamiento

AksonOCR-Lite no es un modelo unico sino un pipeline de tres componentes especializados. El reconocedor de texto es un modelo CTC que predice clusters de grafemas completos en lugar de caracteres individuales, lo que permite que las vocales apiladas y los tonos del tailandes salgan en el orden correcto. El analizador de layout, derivado de PP-DocLayoutV3, clasifica bloques en 25 clases (titulos, parrafos, tablas, figuras, cabeceras, pies de pagina, etc.) y determina el orden de lectura. El modulo de tablas, basado en TATR grid, convierte las tablas detectadas en HTML con spans de fila y columna.

El pipeline incluye correccion de orientacion de pagina, deteccion de lineas invertidas y dewarping opcional para paginas fotografiadas o curvadas. Todo se ejecuta sobre ONNX Runtime, con soporte para CPU (x86-64 y ARM64) y GPU NVIDIA opcional mediante onnxruntime-gpu con CUDA 12 y cuDNN 9.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el reconocedor esta entrenado especificamente para tailandes con ingles, pero no detalla la procedencia de los datos.

## Capacidades

- Reconocimiento de texto en tailandes e ingles con prediccion de clusters de grafemas (vocales apiladas y tonos en orden correcto).
- Conversion de PDFs e imagenes a Markdown, texto plano o JSON.
- Analisis de layout con 25 clases y orden de lectura.
- Reconocimiento de tablas con salida HTML (spans de fila y columna).
- Deteccion de lineas de texto con cajas, poligonos y puntuaciones de confianza.
- Correccion de orientacion de pagina y deteccion de lineas invertidas.
- Dewarping opcional para paginas fotografiadas o curvadas.
- Ejecucion en CPU sin GPU; GPU NVIDIA opcional.
- API de Python (`aksonocr_lite`) y linea de comandos (`aksonocr`).
- Modo offline con pesos personalizados mediante la variable `AKSONOCR_WEIGHTS`.

## Casos de uso

- Digitalizacion de documentos administrativos tailandeses: el modelo convierte facturas, cartas oficiales y formularios en Markdown o JSON con bloques de layout y orden de lectura, lo que permite indexar el contenido en sistemas de gestion documental sin GPU.
- Extraccion de tablas financieras: el modulo TATR grid genera HTML con spans de fila y columna, adecuado para estados de cuenta y balances que despues se parsean a hojas de calculo o bases de datos.
- Procesamiento por lotes en servidores sin GPU: con 1,5 segundos por pagina en CPU y un pico de RAM de 1,3 GB, es viable procesar volumenes grandes de PDFs en infraestructura convencional.
- Digitalizacion de documentos fotografiados: el dewarping y la correccion de orientacion permiten procesar fotos de paginas curvadas o giradas, como las que se toman con movil en campo.
- Pipeline de OCR para buscadores y RAG: la salida JSON con bloques, lineas y confidencias facilita la fragmentacion y el indexado de documentos tailandeses en sistemas de recuperacion.
- Validacion de calidad de digitalizacion: las puntuaciones de confianza por linea permiten marcar automaticamente paginas o lineas que requieren revision humana.
- Procesamiento de documentos mixtos tailandes-ingles: el reconocedor cubre ambos idiomas, util en contratos, manuales y documentacion tecnica bilingue.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| MDPBench-th (con `--dewarp`) | 85,6 |
| MDPBench-th (por defecto) | 79,5 |
| ThaiOCRBench Document parsing | 0,640 |
| SEA-DocBench-th text NED | 0,058 |
| Velocidad en CPU | ~1,5 s por pagina |

El autor indica que, en la media de MDPBench-th, ThaiOCRBench Document parsing y SEA-DocBench-th, el modelo supera a 12 sistemas OCR tailandeses comparados, incluidos VLMs de 2000 millones de parametros. No se proporcionan en la informacion disponible los resultados individuales de esos sistemas comparados ni tablas detalladas por benchmark mas alla de las cifras citadas.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, el consumo es bajo al tratarse de un modelo de 81M de parametros (no se especifica cifra exacta de VRAM).
- GPU recomendadas: NVIDIA con CUDA 12 y cuDNN 9 para la build `onnxruntime-gpu`; el autor indica que la GPU solo aporta ventaja con dewarping y lotes grandes.
- Cabe en cualquier CPU x86-64 o ARM64; no requiere GPU.
- RAM: ~1,3 GB de pico por pagina; ~2,8 GB con `--dewarp`.
- Disco: ~330 MB de pesos por defecto; ~290 MB adicionales para dewarping; repositorio total de 0,6 GB.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), linea de comandos `aksonocr`, API de Python `aksonocr_lite`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline OCR ONNX).
- Latencia: ~1,5 s por pagina en CPU; el autor indica que el camino CPU suele ser igual de rapido que GPU para paginas individuales.
- Sistemas operativos: Linux y macOS (Apple Silicon); Windows sin probar.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| AksonOCR-Lite | 81M | OCR especializado tailandes/ingles, ONNX, CPU | Apache 2.0 | Hugging Face + GitHub |
| VLMs de OCR de ~2B (mencionados por el autor) | ~2000M | Vision-language generalista | Variable | Variable |
| PP-DocLayoutV3 | No disponible | Analisis de layout (componente usado por AksonOCR-Lite) | No disponible | No disponible |

El autor compara AksonOCR-Lite con 12 sistemas OCR tailandeses y con tres VLMs de OCR de 2000 millones de parametros, indicando que AksonOCR-Lite es mas preciso en la media de los tres benchmarks y unas 3 veces mas rapido por pagina que esos VLMs en GPU. No se dispone de los nombres ni de las cifras individuales de esos sistemas comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura linguistica limitada a tailandes e ingles; no soporta otros idiomas del sudeste asiatico.
- Es un pipeline OCR, no un modelo generativo: no razona ni responde preguntas sobre el contenido.
- Windows no esta probado oficialmente (solo Linux y macOS con Apple Silicon).
- La instalacion via PyPI (`pip install aksonocr-lite`) estaba "proxima" segun la model card; hasta entonces requiere instalar desde GitHub.
- La primera ejecucion requiere conexion a red para descargar los pesos desde Hugging Face, salvo que se configure `AKSONOCR_WEIGHTS` para modo offline.
- El dewarping incrementa el uso de RAM (~2,8 GB) y el espacio en disco (~620 MB de pesos).
- Riesgo de errores en documentos muy degradados, manuscritos o layouts atipicos; las puntuaciones de confianza por linea permiten detectar casos dudosos, pero no se documentan tasas de error por tipo de documento.
- No se dispone de informacion sobre sesgos del modelo ni sobre el dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Dhanabh/AksonOCR-Lite
- GitHub: https://github.com/Remtir/AksonOCR-Lite
- Demo en vivo: https://aksonocr.com/lite-demo
- Benchmarks (referenciado en la model card): BENCHMARKS.md dentro del repositorio de GitHub
