# finema-lab/FinemaOCR-V1-Pro-pre-release

## Resumen

FinemaOCR-V1-Pro-pre-release es una version previa ("pre-release") del modelo OCR de alta precision de Finema, empresa especializada en identidad digital y documentos, para texto en tailandes e ingles. Se trata de un pipeline de reconocimiento optico de caracteres que recibe una imagen de pagina completa y devuelve el texto en orden de lectura, con una caja delimitadora y una puntuacion de confianza por linea. Esta version se conserva sin cambios para referencia y reproducibilidad; el proyecto recomienda usar la version actual `finema-lab/FinemaOCR-V1-Pro` para trabajo nuevo.

El sistema combina un detector de texto PP-OCRv6 tiny (1,8 MB, sin modificar) con un reconocedor propio de 31,6 millones de parametros basado en CTC sobre 530 clases de caracteres. Frente a FinemaOCR-V1, el reconocedor multiplica por unas 19 veces su tamano, lo que reduce el error de caracteres en escritura manuscrita tailandesa real mas de un cuarto y en texto impreso aproximadamente un cuarto, a cambio de unas 17 veces mas tiempo de reconocimiento en CPU. Se distribuye en formato ONNX con lote y tamano dinamicos, por lo que funciona con ONNX Runtime tanto en CPU como en GPU.

Su relevancia practica radica en que el tailandes es una lengua con marcas de tono y diacriticos combinantes, donde los OCR genericos presentan tasas de error elevadas. Este modelo reporta un 3,23 % de CER sobre 3.108 lineas de documentos gubernamentales y legales tailandeses reales, con el codigo de inferencia de referencia incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de reconocimiento de texto con salida CTC; detector PP-OCRv6 tiny (PaddlePaddle) para localizacion de lineas |
| Parametros totales | 31,6 M (reconocedor `model.onnx`, 126 MB) + 1,8 MB del detector `det.onnx` |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto, entrada por linea); altura fija de 48 px y anchura maxima de 3200 px (multiplo de 16) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones oficiales; al ser ONNX, admite grafos cuantizados si se generan) |
| Idiomas soportados | Tailandes, ingles, digitos tailandeses y arabigos, simbolos comunes |
| Licencia | `finema-model-license` (categoria `other`) |
| Formato de pesos | ONNX (`model.onnx`, `det.onnx`), con configuracion en `config.json` y vocabulario en `charset.json` |

## Arquitectura y entrenamiento

El pipeline consta de dos componentes. El detector `det.onnx` es el modelo PP-OCRv6 tiny de PaddlePaddle, de 1,8 MB, usado sin modificaciones: predice un mapa de probabilidad de texto a partir de la pagina (escalada a 1280 px en el lado largo), convierte las regiones por encima de 0,3 en cajas rotadas, descarta las que puntuan por debajo de 0,6 y aplica un `unclip` de ratio 1,5 para cubrir la linea completa. Cada caja se recorta mediante deformacion de perspectiva y las cajas mucho mas altas que anchas se tratan como texto vertical y se rotan. El reconocedor consume recortes de una sola linea: entrada `float32 [batch, 3, 48, width]`, salida `float32 [batch, width/4, 530]` de probabilidades por fotograma. El preprocesado exige redimensionar a altura 48, redondear la anchura hacia arriba a multiplo de 16, convertir a escala de grises y aplanar el fondo (normalizando texto oscuro sobre fondo blanco) y reescalar a `[-1, 1]` en formato CHW.

La decodificacion es CTC voraz: argmax por fotograma, fusion de identificadores repetidos, eliminacion del blanco (id 0) y mapeo por `charset.json["chars"]`. La confianza es la probabilidad media de los caracteres conservados; valores por debajo de 0,8 suelen indicar un recorte defectuoso o texto ilegible. El orden de lectura se reconstruye ordenando de arriba abajo y agrupando en filas las lineas cuyos centros distan menos de media altura de linea. La model card menciona una tasa de error de marcas de tono como metrica adicional, pero el texto proporcionado se corta antes de definirla. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- OCR de pagina completa: deteccion de lineas, recorte, reconocimiento y salida en orden de lectura.
- OCR de lineas sueltas: el reconocedor puede invocarse aisladamente sobre recortes ya preparados, saltando la deteccion.
- Salida estructurada por linea: texto, caja de cuatro esquinas (horario desde la esquina superior izquierda) y puntuacion de confianza.
- Filtrado por confianza: el parametro `page.min_confidence` descarta lineas leidas por debajo de un umbral (sellos, firmas, ruido).
- Manejo de texto vertical: las cajas mucho mas altas que anchas se rotan automaticamente.
- Normalizacion de fondo: el paso `flatten()` elimina el fondo estimado por columnas para trabajar con texto oscuro sobre blanco independientemente de los colores originales.
- Soporte de lotes con anchuras dinamicas y relleno a la derecha con ceros.
- Idiomas: tailandes, ingles, digitos tailandeses y arabigos y simbolos comunes.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento.

## Casos de uso

- Digitalizacion de documentos gubernamentales y legales tailandeses: el modelo reporta un 3,23 % de CER sobre 3.108 lineas de scans reales de este dominio, lo que lo hace adecuado para pipelines de archivado y extraccion masiva de expedientes.
- Procesamiento de formularios impresos: las cifras de 0,59 % de CER sobre 48.039 lineas sinteticas con formularios y fotos indican buen comportamiento en layouts estructurados con texto impreso.
- Lectura de manuscrito tailandes: aunque el CER en escritura real es de 34,2 %, la confianza por linea permite marcar automaticamente las lineas dudosas para revision humana.
- Extraccion de campos en KYC y verificacion de identidad: Finema opera en identidad digital, y la salida con caja, confianza y orden de lectura encaja con la extraccion de nombre, direccion o numero de documento.
- OCR de bajo coste en CPU: el reconocedor procesa 3.108 recortes de linea en 142 s en una CPU de escritorio de 8 nucleos con lote 16 (46 ms por linea), suficiente para procesos por lotes sin GPU.
- Despliegue en edge o servidor sin Python pesado: al ser ONNX con lote y tamano dinamicos, se integra en servicios con ONNX Runtime en CPU o GPU y en aplicaciones que ya usan ese runtime.
- Ingesta documental multilingue tailandes-ingles: soporta ambos idiomas en el mismo pipeline, util para contratos y facturas mixtos.
- Filtrado de ruido en escaneos: `page.min_confidence` permite descartar firmas, sellos y manchas antes de pasar el texto a etapas posteriores.

## Benchmarks y rendimiento

### Lineas de texto

| Conjunto de prueba | Lineas | CER | Coincidencia exacta de linea |
|---|---:|---:|---:|
| Scans reales: documentos gubernamentales y legales tailandeses (held out, nunca usados en entrenamiento ni en seleccion de checkpoint) | 3.108 | 3,23 % | 56,4 % |
| Recortes reales de linea con etiquetas verificadas a mano: impreso y manuscrito (held out) | 584 | 18,0 % | 42,0 % |
| Conjunto sintetico held out (impreso, formularios, fotos, manuscrito) | 48.039 | 0,59 % | 92,5 % |

CER calculado como distancia de edicion de caracteres dividida por la longitud de referencia, sobre texto normalizado NFC, decodificacion voraz y sin modelo de lenguaje. Las cifras de scans reales se reprodujeron con el `inference.py` del repositorio.

### Comparativa con FinemaOCR-V1

| Metrica | FinemaOCR-V1 | FinemaOCR-V1-Pro |
|---|---:|---:|
| Scans reales, CER (3.108 lineas) | 3,53 % | 3,23 % |
| Scans reales, tasa de error de marcas de tono | 9,45 % | 9,05 % |
| Recortes verificados, impreso (353 lineas), CER | 3,6 % | 2,7 % |
| Recortes verificados, impreso, tasa de error de marcas de tono | 10,2 % | 5,5 % |
| Recortes verificados, manuscrito tailandes real (231 lineas), CER | 47,2 % | 34,2 % |
| Tamano del reconocedor | 1,64 M parametros, 6,6 MB | 31,6 M parametros, 126 MB |
| Tiempo en CPU, 3.108 recortes de linea (CPU de escritorio de 8 nucleos, lote 16, ONNX Runtime) | 8 s (2,7 ms/linea) | 142 s (46 ms/linea) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el reconocedor pesa 126 MB en ONNX y el detector 1,8 MB, por lo que el peso de los parametros cabe en menos de 1 GB incluso en float32. La memoria real depende del lote y de la anchura de las lineas (hasta 3200 px).
- GPU recomendadas: no se documentan GPU concretas. Cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) acelera la inferencia; para cargas por lotes en produccion son razonables A100, H100 o L4.
- GPU de consumo: si, el modelo cabe holgadamente en cualquier GPU de consumo (por ejemplo RTX 4090, RTX 3060) porque el peso total ronda los 128 MB; el cuello de botella sera el detector y el preprocesado con OpenCV.
- CPU: el dato publicado es 46 ms por linea con lote 16 en una CPU de escritorio de 8 nucleos mediante ONNX Runtime; para 3.108 lineas, 142 s.
- Opciones de despliegue: ONNX Runtime en CPU o GPU; el repositorio incluye `inference.py` como implementacion de referencia autocontenida (deteccion, recorte, orden de lectura, reconocimiento y decodificacion CTC voraz) y uso por linea de comandos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Dependencias declaradas: `onnxruntime`, `opencv-python-headless`, `numpy` y `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | CER en tailandes real | Notas |
|---|---|---|---|---|---|---|
| FinemaOCR-V1-Pro-pre-release | 31,6 M + detector 1,8 MB | Tailandes, ingles | ONNX | `finema-model-license` | 3,23 % en scans reales | Version previa; misma precision que la version Pro actual disponible desde 2026-12-27 |
| FinemaOCR-V1-Pro | No disponible | Tailandes, ingles | ONNX | `finema-model-license` | No disponible | Version actual recomendada, con reconocedor mas preciso y mismas interfaces |
| FinemaOCR-V1 | 1,64 M + detector 1,8 MB | Tailandes, ingles | ONNX | `finema-model-license` | 3,53 % en scans reales | 17 veces mas rapido en CPU y 19 veces mas pequeno; menor precision en manuscrito |

No se dispone de datos de otros OCR comparables (por ejemplo Tesseract o PaddleOCR) en la informacion proporcionada, por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- La model card indica que la version actual `FinemaOCR-V1-Pro` (actualizada el 2026-12-27) incorpora un reconocedor mas preciso con los mismos archivos, codigo e interfaz; esta pre-release deberia usarse solo para reproducir resultados anteriores.
- El modelo esta entrenado u orientado a tailandes e ingles; no hay evidencia de soporte para otras lenguas o alfabetos.
- El reconocimiento de manuscrito real sigue siendo el punto debil: CER del 34,2 % en 231 lineas verificadas de escritura tailandesa real.
- El CER sobre scans reales es del 3,23 % y la coincidencia exacta de linea solo del 56,4 %, por lo que no debe usarse sin verificacion en escenarios donde un solo caracter cambie el valor del documento.
- El preprocesado es estricto: si no se reproduce exactamente el redimensionado a altura 48, el redondeo de anchura a multiplo de 16 y el aplanado del fondo, la precision cae.
- El pipeline no tiene modelo de lenguaje ni correccion contextual: los errores CTC no se corrigen con semantica.
- Riesgo de alucinacion en lineas con recortes defectuosos o texto ilegible; la confianza por linea (umbral aproximado de 0,8) debe usarse para descartar.
- Licencia `finema-model-license` (categoria `other`): no se detallan en la informacion disponible las condiciones de uso comercial, redistribucion ni atribucion; es imprescindible revisar el texto de la licencia antes de usar en produccion.
- En la informacion disponible no se documentan sesgos, composicion del dataset de entrenamiento ni evaluaciones fuera del dominio tailandes e ingles.
- Un tiempo de 46 ms por linea en CPU implica que cargas de millones de lineas requieren planificacion por lotes o GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finema-lab/FinemaOCR-V1-Pro-pre-release
- Version actual recomendada: https://huggingface.co/finema-lab/FinemaOCR-V1-Pro
- Version rapida: https://huggingface.co/finema-lab/FinemaOCR-V1
- Sitio de Finema: https://finema.co
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
