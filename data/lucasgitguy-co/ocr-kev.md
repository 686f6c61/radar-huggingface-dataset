# Lucasgitguy-co/OCR-KEV

## Resumen

OCR-KEV es un adaptador PEFT (LoRA) publicado por Lucasgitguy-co sobre el modelo base jaredpalmer/kev-0.8b, un transformer pequeño de aproximadamente 0,8 mil millones de parámetros. No se trata de un modelo de lenguaje generalista, sino de una cabeza de clasificación de documentos entrenada para asignar cada página escaneada a una de 16 categorías documentales (carta, formulario, correo, manuscrito, anuncio, informe científico, publicación científica, especificación, carpeta de archivo, artículo de prensa, presupuesto, factura, presentación, cuestionario, currículum y memorándum). Forma parte de un pipeline local de OCR y búsqueda de texto completo llamado también OCR-KEV, donde otro modelo (Xiaomi-OCR-0-Mirage) transcribe cada página y el índice se almacena en SQLite FTS5.

El interés del proyecto reside en su enfoque de privacidad y despliegue local: todo el procesamiento ocurre en la máquina del usuario, sin llamadas a servicios externos, y el pipeline se empaqueta como un archivo ejecutable autocontenido (.pyz) que descarga y verifica los modelos mediante SHA-256. El adaptador se entrenó durante 2 épocas sobre 128 páginas del conjunto público RVL-CDIP, transcritas por el propio OCR del sistema, y se evaluó sobre 32 páginas reservadas, con una precisión top-1 que pasó del 25,0 % del Kev original al 43,8 % tras el ajuste fino.

La relevancia actual es limitada pero concreta: cubre el caso de digitalización y clasificación de archivos escaneados en entornos donde no se puede enviar documentación sensible a la nube. No obstante, el tamaño reducido del conjunto de evaluación (32 páginas) y la precisión moderada del adaptador aconsejan tratarlo como una pieza de un sistema mayor y no como un clasificador de producción de alta fiabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer jaredpalmer/kev-0.8b con cabeza de clasificación documental |
| Parametros totales | Aproximadamente 0,8 mil millones (modelo base Kev-0.8B); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; existe variante GGUF en OCR-KEV-GGUF |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (el codigo del pipeline es MIT; los modelos conservan sus licencias propias) |
| Formato de pesos | safetensors (adaptador PEFT); variantes GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

El adaptador se construye sobre Kev-0.8B, un transformer de aproximadamente 0,8 mil millones de parámetros, y se distribuye como checkpoint PEFT con pesos en safetensors. La cabeza de clasificación se ajustó durante 2 épocas en la plataforma Modal (script cloud.py) para resolver una tarea de clasificación de 16 clases sobre texto OCR. El conjunto de entrenamiento fueron 128 páginas del sample público RVL-CDIP (revisión cc19162), transcritas por el mismo modelo de OCR que usa el pipeline en producción, lo que introduce coherencia entre entrenamiento e inferencia pero también hereda los errores de transcripción del OCR.

La evaluación se realizó sobre 32 páginas reservadas, con una precisión top-1 del 43,8 % frente al 25,0 % del Kev original, es decir, una mejora de 18,8 puntos porcentuales. El autor advierte explícitamente que 32 páginas constituyen una comprobación pequeña y que la cifra debe tomarse como orientativa. No se documentan en la información disponible detalles sobre la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones de decodificación; el pipeline global sí incorpora OCR con aceleración Metal o CUDA y ejecución de Kev en CPU en macOS.

## Capacidades

- Clasificación de documentos escaneados en 16 tipos predefinidos: carta, formulario, correo, manuscrito, anuncio, informe científico, publicación científica, especificación, carpeta de archivo, artículo de prensa, presupuesto, factura, presentación, cuestionario, currículum y memorándum.
- Integración en un pipeline de OCR local que transcribe PDFs e imágenes y mantiene un índice de texto completo en SQLite FTS5.
- Búsqueda local por texto completo con filtrado por tipo documental (por ejemplo, `search "invoice total" --kind invoice`).
- Almacenamiento opcional de cajas de línea (line boxes) mediante el paquete cactus-compute, con telemetría desactivada.
- Renderizado de páginas PDF con pdftoppm si está instalado o con pypdfium2 en su defecto.
- Ejecución completamente local, sin dependencia de servicios en la nube, adecuada para documentación sensible.
- Distribución como archivo autocontenido (.pyz) con verificación SHA-256 de todos los ficheros descargados.
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas, visión nativa, tool calling ni agentes multi-paso; el adaptador está especializado en clasificación.

## Casos de uso

- Digitalización de archivos administrativos: el pipeline indexa una carpeta de escaneos y clasifica cada documento por tipo, lo que permite separar facturas, formularios y currículums para su posterior procesamiento o archivo.
- Búsqueda interna sobre documentación escaneada: gracias al índice SQLite FTS5, un equipo puede localizar frases concretas ("invoice total") dentro de miles de páginas sin subir los documentos a ningún servicio externo.
- Cumplimiento y privacidad en sectores regulados: despachos jurídicos, clínicas o gestorías pueden procesar documentación confidencial en su propia máquina, ya que todo el OCR y la clasificación se ejecutan localmente.
- Preparación de expedientes para revisión humana: la clasificación automática por tipo permite enrutar cada documento al departamento correspondiente (por ejemplo, facturas a contabilidad, currículums a recursos humanos) antes de la revisión manual.
- Archivado histórico y bibliotecas: digitalización de fondos con separación entre publicaciones científicas, artículos de prensa e informes, facilitando la catalogación posterior.
- Automatización de bandejas de entrada documentales: el modo de vigilancia de carpeta (`--inbox`) permite indexar y clasificar continuamente los documentos que llegan a un directorio compartido.
- Prototipado e investigación en clasificación documental: el adaptador y los scripts de entrenamiento publicados en GitHub sirven como punto de partida para ajustar un clasificador propio sobre RVL-CDIP u otros corpus.

## Benchmarks y rendimiento

| Metrica | Kev original | OCR-KEV (fine-tune) |
|---|---|---|
| Precision top-1 en 32 paginas reservadas | 25,0 % | 43,8 % |

La única métrica publicada es la precisión top-1 sobre 32 páginas de validación del conjunto RVL-CDIP, con una mejora de 18,8 puntos porcentuales. El autor señala que la muestra es pequeña y que el resultado debe interpretarse como orientativo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- El pipeline completo requiere aproximadamente 8 GB de disco libre para los modelos y el runtime.
- Python 3.12 o superior y el gestor de paquetes uv para construir y ejecutar el archivo .pyz.
- El OCR utiliza aceleración Metal o CUDA cuando está disponible; Kev se ejecuta en CPU en macOS.
- VRAM estimada para el adaptador: no disponible en la información proporcionada; al tratarse de un modelo de 0,8 mil millones de parámetros, es previsible que quepa en GPUs de consumo, pero no se documentan cifras.
- GPU recomendadas: no disponibles.
- Opciones de despliegue: ejecutable autocontenido .pyz con runtime fijado (PyTorch, transformers, peft); existen variantes GGUF y MLX en repositorios separados, lo que sugiere compatibilidad con llama.cpp y con el stack MLX de Apple, aunque no se detallan los comandos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCR-KEV | ~0,8 B (base Kev-0.8B) | No disponible | Clasificacion documental (16 clases) | Apache 2.0 | Hugging Face, GGUF, MLX, GitHub |
| Kev-0.8B original | ~0,8 B | No disponible | Modelo base sin ajuste documental | No disponible | Hugging Face |
| Clasificadores especializados sobre RVL-CDIP (p. ej. LayoutLM) | Variable | No disponible | Clasificacion documental con layout | Variable | Hugging Face |

La comparación directa con alternativas queda limitada porque la información proporcionada no incluye datos de rendimiento de otros clasificadores sobre el mismo subconjunto de evaluación. El Kev original es el punto de referencia natural y obtiene un 25,0 % de precisión top-1 frente al 43,8 % del adaptador. Para el resto de alternativas, no disponible.

## Limitaciones y advertencias

- Precisión top-1 del 43,8 % sobre solo 32 páginas: insuficiente para uso autónomo en producción sin revisión humana o sin un conjunto de validación mayor.
- El adaptador se entrenó con solo 128 páginas, lo que limita la cobertura de variabilidad real en tipografías, idiomas, calidades de escaneo y maquetaciones.
- Los errores del modelo de OCR se propagan a la clasificación, ya que el entrenamiento y la inferencia usan el mismo transcriptor.
- No se documentan los idiomas soportados; el conjunto RVL-CDIP es mayoritariamente en inglés, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinación y de clasificaciones erróneas en documentos ambiguos o con múltiples tipos combinados (por ejemplo, una factura dentro de un informe).
- Sesgos conocidos: no documentados, pero previsibles por el desequilibrio de clases del sample de RVL-CDIP utilizado.
- La licencia del adaptador es Apache 2.0, pero el pipeline incluye modelos de terceros con licencias propias (recogidas en NOTICE); es necesario revisarlas antes de un uso comercial.
- El código del pipeline es MIT, distinto de la licencia del modelo; conviene distinguir ambos planos en la distribución.
- Dependencia de herramientas externas (pdftoppm, pypdfium2, cactus-compute) y de descargas desde Hugging Face y GitHub durante la construcción del ejecutable.
- La fecha de creación del repositorio (2026-12-06) y el escaso historial (0 descargas, 0 likes) indican un proyecto muy reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/OCR-KEV
- Modelo base Kev-0.8B: https://huggingface.co/jaredpalmer/kev-0.8b
- Modelo OCR del pipeline: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/OCR-KEV-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/OCR-KEV-MLX
- Repositorio de código, entrenamiento y evaluación: https://github.com/Gitguy268/ocr-kev
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Dataset RVL-CDIP sample: https://huggingface.co/datasets/nielsr/rvl_cdip_10_examples_per_class
