# hellosindh/Sindhi-OCR

## Resumen

Sindhi OCR es un sistema de reconocimiento óptico de caracteres (OCR) especializado en lengua sindhi, escrita en alfabeto árabe extendido. Lo desarrolla Hello Sindh, un proyecto centrado en herramientas digitales para esta lengua. El modelo resuelve un problema concreto: convertir fotografías y escaneos de libros, periódicos y documentos sindhi en texto editable, una tarea para la que los motores OCR genéricos rinden muy por debajo de lo aceptable.

El sistema se distribuye como un conjunto de cuatro modelos PyTorch ligeros (alrededor de 35 MB cada uno) que cubren el pipeline completo: detección de líneas, análisis de maquetación, segmentación de tablas y reconocimiento de texto línea a línea. La filosofía es "mobile first": inferencia totalmente offline en un teléfono o un portátil corriente, sin GPU ni conexión a internet.

Su relevancia radica en la cobertura de una lengua con escaso soporte tecnológico y en los resultados declarados frente a alternativas generalistas: una precisión media del 79,85 % en el benchmark propio, frente al 61,78 % de PaddleOCR, el 47,93 % de AMBILE Hamiz Ali OCR y el 43,77 % de Tesseract. La licencia MIT permite uso comercial y ajuste fino sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales PyTorch (detalle de arquitectura no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, procesa lineas e imagenes) |
| Tipos de cuantizacion | no disponible (pesos PyTorch nativos, ~35 MB por modelo) |
| Idiomas soportados | sindhi (sd) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El sistema se compone de cuatro modelos independientes que se encadenan en un pipeline de OCR: `linedet.pt` localiza las líneas de texto en una página, `layout.pt` identifica regiones de texto, títulos, imágenes y tablas, `table.pt` descompone tablas en filas y columnas, y `ocr_48px.pt` reconoce el contenido de cada línea (el sufijo sugiere una entrada normalizada a 48 píxeles de altura). El modelo de reconocimiento está diseñado para alfabeto árabe aplicado al sindhi, con las particularidades de ligaduras y formas contextuales que ello implica.

No se han publicado en la información disponible detalles sobre el número de parámetros, la arquitectura interna exacta (CNN, CRNN, transformer visual u otra), el volumen de datos de entrenamiento ni si se aplicaron técnicas de aumento de datos o ajuste con datos sintéticos. Tampoco se documenta el uso de RLHF ni de decodificación especulativa, algo por otra parte poco habitual en modelos OCR.

## Capacidades

- Reconocimiento de texto impreso en sindhi a partir de fotografías y escaneos, línea a línea.
- Detección automática de líneas de texto en páginas completas.
- Análisis de maquetación: distingue texto, títulos, imágenes y tablas.
- Segmentación de tablas en filas y columnas.
- Procesamiento de escritura manuscrita incluido en el benchmark declarado (con rendimiento inferior al de texto impreso, según la composición del benchmark).
- Inferencia offline en dispositivos móviles y portátiles sin GPU.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al sindhi; no se declara soporte de otras lenguas.

## Casos de uso

- Digitalización de fondos bibliográficos sindhi: escanear libros y generar texto editable para archivos digitales o bibliotecas, usando `linedet.pt` y `ocr_48px.pt` sobre cada página.
- Extracción de contenido de prensa histórica: procesar periódicos escaneados en sindhi para crear hemerotecas buscables, aprovechando el modelo de detección de líneas en maquetaciones densas.
- Aplicación móvil de lectura asistida: integración en la app Android del autor para que un usuario fotografíe un documento y obtenga el texto al instante sin conexión.
- Digitalización de documentos administrativos con tablas: usar `layout.pt` y `table.pt` para separar y extraer datos tabulares de formularios y registros sindhi.
- Investigación lingüística y corpus: generar corpus de texto sindhi a partir de material impreso para estudios de la lengua o entrenamiento de otros modelos.
- Archivística y preservación documental: conversión masiva de documentos en papel a formato digital con texto indexable, ejecutable en hardware modesto de una institución.
- Herramientas de accesibilidad: convertir texto impreso en sindhi a voz o a formato accesible para personas con dificultades de lectura.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el Sindhi OCR Benchmark (líneas de libros, líneas de periódico, manuscrito y páginas completas):

| Sistema | Precisión media |
|---|---|
| Sindhi OCR (hellosindh) | 79,85 % |
| PaddleOCR | 61,78 % |
| AMBILE Hamiz Ali OCR | 47,93 % |
| Tesseract | 43,77 % |

No se han publicado en la información disponible resultados desglosados por subconjunto (libros, prensa, manuscrito, páginas completas) ni métricas adicionales como CER o WER, aunque el autor indica que el desglose está en el repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario principal; los modelos (~35 MB cada uno) están pensados para ejecución en CPU.
- GPU recomendadas: no necesarias; cualquier GPU con soporte PyTorch puede acelerar la inferencia, pero no se documentan requisitos.
- Cabe en cualquier dispositivo consumer: teléfonos Android, portátiles y equipos de gama baja, según el autor.
- Opciones de despliegue: PyTorch nativo; aplicaciones Android y Windows publicadas por el autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Precisión declarada (benchmark sindhi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sindhi OCR | Pipeline OCR especializado (4 modelos) | Sindhi | 79,85 % | MIT | Hugging Face, GitHub, apps Android/Windows |
| PaddleOCR | Suite OCR generalista | Multilingüe | 61,78 % | Apache 2.0 (según proyecto) | GitHub, pip |
| Tesseract | OCR clásico | Multilingüe | 43,77 % | Apache 2.0 | GitHub, paquetes del sistema |
| AMBILE Hamiz Ali OCR | OCR específico para sindhi | Sindhi | 47,93 % | no disponible | no disponible |

Los datos de precisión corresponden al benchmark del propio autor; conviene interpretarlos con cautela hasta una verificación independiente.

## Limitaciones y advertencias

- El benchmark es propio del autor y no se ha validado de forma independiente; la ventaja frente a PaddleOCR y Tesseract podría variar en otros conjuntos de datos.
- La precisión media del 79,85 % implica un margen de error considerable para producción sin revisión humana, especialmente en manuscrito.
- Solo soporta sindhi; no debe emplearse con otras lenguas en alfabeto árabe (urdu, árabe, persa) sin ajuste fino.
- No se documentan sesgos específicos ni comportamiento ante tipografías inusuales, ruido, baja resolución o documentos deteriorados.
- Riesgo de alucinación de caracteres en regiones de baja calidad de imagen, inherente a los sistemas OCR.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantías ni soporte documentado.
- No se detallan requisitos de preprocesado (orientación, binarización) que podrían afectar a los resultados en despliegues propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hellosindh/Sindhi-OCR
- Repositorio GitHub (código, guía de ajuste fino y scripts de benchmark): https://github.com/Hellosindh/sindhi-ocr
- Benchmark en GitHub: https://github.com/Hellosindh/sindhi-ocr/tree/main/benchmark
- Dataset de benchmark: https://huggingface.co/datasets/hellosindh/Sindhi-OCR-Benchmark
- Aplicación Android: https://play.google.com/store/apps/details?id=com.hellosindh.sindhiocr
- Aplicación Windows: https://github.com/Hellosindh/sindhi-ocr/releases/latest
- Sitio web: https://ocr.hellosindh.com
- Sitio del autor: https://hellosindh.com
