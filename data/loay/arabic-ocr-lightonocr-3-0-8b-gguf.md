# loay/Arabic-OCR-LightOnOCR-3-0.8B-GGUF

## Resumen
Arabic-OCR-LightOnOCR-3-0.8B-GGUF es la version cuantizada en formato GGUF del modelo loay/Arabic-OCR-LightOnOCR-3-0.8B, un VLM especializado en OCR de documentos en arabe publicado bajo licencia Apache-2.0. El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration con 853 millones de parametros y pipeline image-text-to-text, orientado a reconocimiento de texto, tablas y estructura de documentos arabes con salida en Markdown.

El modelo resuelve un problema concreto y poco cubierto por los OCR genericos: la precision en puntos y diacriticos del arabe en documentos de archivo y escaneos, donde las cuantizaciones agresivas degradan la calidad de forma severa. Por ese motivo, este repositorio GGUF incluye solo cuantizaciones de alta fidelidad (BF16, F16 y Q8_0) y empareja los pesos de texto con proyectores multimodales (mmproj) sin perdida, en lugar de ofrecer Q4 o Q5.

Su relevancia actual radica en que permite ejecutar OCR de documentos arabes con llama.cpp en CPU y en hardware modesto, con paridad verificada frente al modelo original (0,00% CER para BF16, 0,14% para F16 y 1,07% para Q8_0 en la prueba de dos paginas), manteniendo la licencia permisiva Apache-2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (modelo de lenguaje y vision multimodal) |
| Parametros totales | 853M (segun model card; recuento sin verificar, no inferir VRAM a partir de este dato) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion usada en las pruebas y en los comandos de ejemplo; la model card no especifica la longitud maxima nativa) |
| Tipos de cuantizacion | BF16, F16, Q8_0 (solo pesos de texto); mmproj en BF16 y F16 |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

Ficheros publicados:

| Fichero | Tamano | Precision | Uso recomendado |
|---|---:|---|---|
| Arabic-OCR-LightOnOCR-3-0.8B-BF16.gguf | 1,41 GB | BF16 | Precision exacta del origen (maxima fidelidad OCR) |
| Arabic-OCR-LightOnOCR-3-0.8B-F16.gguf | 1,41 GB | F16 | 16 bits para compatibilidad amplia |
| Arabic-OCR-LightOnOCR-3-0.8B-Q8_0.gguf | 774,2 MB | Q8_0 | Opcion por defecto recomendada |
| mmproj-Arabic-OCR-LightOnOCR-3-0.8B-BF16.gguf | 197,7 MB | BF16 (vision) | Proyector de vision sin perdida |
| mmproj-Arabic-OCR-LightOnOCR-3-0.8B-F16.gguf | 195,5 MB | F16 (vision) | Proyector de vision recomendado |

## Arquitectura y entrenamiento
El modelo base es un modelo de lenguaje y vision (VLM) de la familia Qwen3.5, con la arquitectura Qwen3_5ForConditionalGeneration y 853 millones de parametros, derivado del proyecto LightOnOCR-3. La conversion a GGUF se realizo con convert_hf_to_gguf.py de llama.cpp en su rama principal, y la inferencia multimodal se ejecuta mediante llama-mtmd-cli y llama-server con un proyector de vision separado (mmproj). El proyector se publica en F16 o BF16 para no introducir perdida en la senal visual.

En la model card no se detallan la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. La unica informacion de evaluacion del modelo padre procede de los conjuntos Misraj/Misraj-DocOCR (n=400) y Misraj/KITAB_pdf_to_markdown_reviewed (n=62), medidos con el script nuqta_score.py de los autores. Una innovacion practica del repositorio es la politica de cuantizacion: durante la conversion se probaron Q6_K y Q5_K_M y se descartaron porque su deriva de CER frente a BF16 superaba el 2,0% (28,63% y 55,96% respectivamente), lo que refleja la sensibilidad del OCR arabe a la cuantizacion en modelos por debajo de 1B.

## Capacidades
- OCR de documentos arabes con salida en formato Markdown, incluyendo texto corrido, encabezados y estructura de documento.
- Reconocimiento de tablas (table-ocr) y documentos de archivo (archival).
- Procesamiento de entrada de imagen y texto (pipeline image-text-to-text) mediante proyecto multimodal.
- Inferencia conversacional (tag conversational) con soporte de prompt de usuario vacio para OCR de pagina completa.
- Funcionamiento con decodificacion codiciosa (temp 0, top-p 1.0), lo que estabiliza la reproducibilidad de la transcripcion.
- Cobertura de arabe con atencion especifica a puntos y diacriticos, e ingles como idioma secundario.
- Ejecucion local con llama.cpp en CPU (probado con 8 nucleos) y modos CLI y servidor HTTP.
- Capacidades multimodales limitadas a vision y texto; no se declaran audio, tool calling ni razonamiento multi-paso.

## Casos de uso
- Digitalizacion de archivos historicos en arabe: el modelo convierte escaneos de paginas completas en Markdown con un CER de 11,77% en el conjunto Misraj-DocOCR, adecuado para procesos de indizacion y posterior revision humana; la cuantizacion BF16 preserva puntos y diacriticos que los OCR genericos suelen perder.
- Conversion de PDFs a Markdown estructurado: en el conjunto KITAB_pdf_to_markdown_reviewed obtiene un TEDS de 62,50 y un chrF de 90,12, lo que permite alimentar repositorios de documentacion o LLMs posteriores con texto ya estructurado.
- Extraccion de tablas en documentos administrativos: la puntuacion TEDS de 57,04 en Misraj-DocOCR indica recuperacion razonable de estructura de tabla, util para pasar facturas, formularios y registros arabes a hojas de calculo o bases de datos.
- Despliegue en entornos sin GPU: con Q8_0 (774,2 MB) y el proyector F16 (195,5 MB) el modelo se ejecuta en CPU de 8 nucleos con un tiempo medio de 81,9 s por pagina con borde maximo de 1024 px, viable para volcados por lotes nocturnos.
- Servicio local de OCR via API: llama-server expone el modelo en el puerto 8080 con contexto de 8192 tokens, lo que permite integrarlo en un pipeline interno de gestion documental sin enviar documentos sensibles a servicios en la nube.
- Verificacion de calidad en cuantizaciones: el repositorio publica metricas de paridad CER frente a BF16, lo que permite a un equipo decidir entre Q8_0 (1,07% de CER medio) y F16 (0,14%) segun tolerancia de error y presupuesto de computo.
- Preservacion de diacriticos en textos religiosos o academicos: al incluir solo cuantizaciones de alta fidelidad y proyectores sin perdida, el modelo es adecuado para transcripciones donde la vocalizacion arabe es critica.

## Benchmarks y rendimiento

Rendimiento del modelo padre (bfloat16) con el script nuqta_score.py:

| Benchmark | Baseer CER | Plain Exact-Letter CER | chrF | TEDS | MARS | Token-Multiset F1 |
|---|---:|---:|---:|---:|---:|---:|
| Misraj/Misraj-DocOCR (n=400) | 11,77% | 9,34% | 90,93 | 57,04 | 73,98 | 91,10% |
| Misraj/KITAB_pdf_to_markdown_reviewed (n=62) | 13,17% | 10,27% | 90,12 | 62,50 | 76,31 | 91,28% |

Paridad de cuantizaciones frente a BF16 (Misraj/Misraj-DocOCR, 2 paginas, llama-mtmd-cli con -c 8192 -n 512 --temp 0 --top-p 1.0 -t 8, borde maximo de 1024 px):

| Cuantizacion | mmproj | CER medio vs BF16 | CER muestra 0 | CER muestra 1 | Caracteres arabes | Tiempo medio (CPU 8 nucleos) |
|---|---|---:|---:|---:|---:|---:|
| BF16 | BF16 | 0,00% | 0,00% | 0,00% | 597+573 | 152,8 s |
| F16 | F16 | 0,14% | 0,28% | 0,00% | 597+573 | 155,5 s |
| Q8_0 | F16 | 1,07% | 0,94% | 1,20% | 597+570 | 81,9 s |

Cuantizaciones descartadas durante la conversion: Q6_K con 28,63% de CER medio (56,88% en la muestra 1) y Q5_K_M con 55,96% de CER medio, ambas por superar el umbral de deriva del 2,0%.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 5,5 GB en total, pero una ejecucion usa un fichero de pesos (0,77 GB en Q8_0, 1,41 GB en F16/BF16) mas un proyector mmproj (195,5-197,7 MB); con la cache KV para 8192 tokens el consumo es de unos pocos GB, aunque la model card no publica cifras exactas de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada; el unico dato de rendimiento publicado es en CPU de 8 nucleos (81,9 s por pagina con Q8_0 a 1024 px).
- Compatibilidad con GPU de consumo: por el tamano de los ficheros (1,6-1,7 GB en Q8_0 con proyector) entra teoricamente en cualquier GPU con 4 GB o mas de memoria, si bien no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: llama.cpp mediante llama-mtmd-cli (CLI) y llama-server (API HTTP); no se documentan vLLM, TGI, Ollama ni otras herramientas.
- Latencia y throughput: 152,8 s (BF16), 155,5 s (F16) y 81,9 s (Q8_0) por pagina en CPU de 8 nucleos con borde maximo de 1024 px; para alta resolucion se recomienda borde maximo de 2048 px. No hay datos de throughput en GPU.
- Requisito critico: siempre hay que cargar el fichero mmproj junto a los pesos de texto; sin el, la entrada de imagen no funciona.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad | Datos comparativos |
|---|---|---|---|---|---|---|
| Arabic-OCR-LightOnOCR-3-0.8B-GGUF (este) | 853M | 8192 tokens (configuracion de ejemplo) | OCR arabes VLM, GGUF | Apache-2.0 | Hugging Face, formato GGUF | CER 11,77% en Misraj-DocOCR; paridad Q8_0 1,07% |
| Arabic-OCR-LightOnOCR-3-0.8B (modelo base) | 853M | no disponible | OCR arabes VLM, pesos fuente bfloat16 | Apache-2.0 | Hugging Face | Mismas metricas de referencia (bfloat16) |
| Otros OCR arabes de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no incluye una comparativa con modelos de terceros; solo referencia las tablas completas del modelo padre en su propia ficha.

## Limitaciones y advertencias
- Solo se publican cuantizaciones BF16, F16 y Q8_0; no hay Q4, Q5 ni Q6 viables, porque la deriva de CER supera el 2,0% (hasta 55,96% en Q5_K_M) al afectar a puntos y diacriticos del arabe.
- El modelo esta especializado en OCR de documentos en arabe e ingles; no se declaran capacidades de razonamiento general, codigo, tool calling ni agentes.
- La longitud de contexto maxima nativa no esta documentada; los 8192 tokens corresponden a la configuracion usada en pruebas y ejemplos.
- Sin el fichero mmproj cargado, la entrada de imagen no funciona; es un error de despliegue frecuente dado que el proyector es un fichero separado.
- Se recomienda decodificacion codiciosa (temp 0, top-p 1.0) y prompt vacio para OCR de pagina completa; otros ajustes pueden degradar la transcripcion.
- El tamano de 853M parametros aparece marcado como recuento sin verificar en los metadatos del repositorio, por lo que no debe usarse para estimar VRAM o rendimiento.
- La evaluacion publicada se limita a dos conjuntos (n=400 y n=62) y a una prueba de paridad de dos paginas; no hay datos de sesgo, tasas de alucinacion en documentos degradados ni rendimiento con otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo padre y de los conjuntos de evaluacion citados.
- El repositorio tiene 2641 descargas y 1 like en el momento de la consulta; es un proyecto reciente (creado el 29 de diciembre de 2026) sin validacion independiente conocida.

## Enlaces
- Repositorio Hugging Face (GGUF): https://huggingface.co/loay/Arabic-OCR-LightOnOCR-3-0.8B-GGUF
- Modelo base: https://huggingface.co/loay/Arabic-OCR-LightOnOCR-3-0.8B
- Coleccion de modelos de vision, layout y OCR del autor: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Conjunto de evaluacion Misraj/Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Conjunto de evaluacion Misraj/KITAB_pdf_to_markdown_reviewed: https://huggingface.co/datasets/Misraj/KITAB_pdf_to_markdown_reviewed
