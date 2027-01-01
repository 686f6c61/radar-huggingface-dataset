# ggufvault/OvisOCR2-i1-GGUF

## Resumen

OvisOCR2-i1-GGUF es una cuantizacion en formato GGUF del modelo multimodal ATH-MaaS/OvisOCR2, publicada por el usuario ggufvault el 29 de diciembre de 2026. El modelo base es un modelo de vision y lenguaje de 853 millones de parametros (752.393.024 segun los metadatos del Hub) derivado de la familia Qwen3.5-0.8B, con arquitectura `Qwen3_5ForConditionalGeneration`, especializado en OCR y analisis de documentos.

El modelo resuelve la extraccion de texto estructurado a partir de imagenes de documentos: convierte paginas en Markdown, preserva el formato de tablas y transcribe formulas, ademas de soportar analisis de graficos y localizacion por coordenadas (grounding). Su relevancia actual radica en que permite ejecutar OCR multimodal de calidad en local sobre hardware modesto, gracias a la cuantizacion IQ4_XS con imatrix y al soporte de llama.cpp, Ollama, LM Studio y vLLM.

La ficha describe la variante cuantizada i1-GGUF; los detalles de entrenamiento y los datos del modelo original corresponden a la model card de ATH-MaaS/OvisOCR2 cuando se indican, y al resto de datos disponibles en el repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, vision-lenguaje) |
| Parametros totales | 853M (752.393.024 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (perfil i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repositorio hermano ggufvault/OvisOCR2-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivos de pesos + mmproj para la torre de vision) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal de la familia Qwen3.5 que combina una torre de vision con un decodificador de lenguaje. La inferencia en GGUF requiere dos componentes: los pesos cuantizados del modelo y el archivo `mmproj`, que contiene el proyector multimodal. La plantilla de chat es ChatML de Qwen, lista para modo thinking, con tokens de parada `<|im_end|>` e `<|im_start|>`.

Esta variante i1-GGUF ha sido cuantizada con llama.cpp aplicando imatrix (calibracion ponderada de variables) con el corpus `vlm_multimodal`, una mezcla orientada a vision, OCR y GUI compuesta por sondas de OCR/GUI/graficos, Bartowski v5 y teknium/OpenHermes-2.5. El perfil de cuantizacion es `kaggle_27b_q8` con proteccion de tensores. No hay informacion disponible sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset de entrenamiento original ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Extraccion de texto de imagenes y documentos (OCR) con salida en formato Markdown.
- Reconstruccion de tablas y transcripcion de formulas matematicas presentes en documentos.
- Analisis de graficos y figuras.
- Grounding por coordenadas: localizacion de elementos en la imagen.
- Dialogo multimodal conversacional (pipeline image-text-to-text).
- Soporte de tool calling / function calling segun la plantilla ChatML documentada.
- Plantilla compatible con modo thinking (etiquetas think), heredada de Qwen.
- Soporte de multiples imagenes en un mismo mensaje, con conteo de imagenes en la plantilla Jinja2.
- Compatibilidad con endpoints y despliegue en vLLM, llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Digitalizacion de facturas y tickets: el modelo recibe la imagen del documento y devuelve campos y tablas en Markdown, lo que facilita su posterior parseo estructurado en pipelines de facturacion; es adecuado por su especializacion en tablas y su tamano reducido para ejecucion local.
- Conversion de articulos cientificos a Markdown: transcribe texto, formulas y figuras de paginas escaneadas, permitiendo indexar contenido academico en bases de conocimiento internas sin depender de servicios en la nube.
- Gestion documental en empresas con requisitos de privacidad: al ser un modelo GGUF de menos de 1.000 millones de parametros, puede desplegarse en servidores on-premise con llama.cpp u Ollama, evitando enviar documentos confidenciales a terceros.
- Extraccion de datos de graficos e informes: interpreta graficos de barras y lineas para generar descripciones y valores, util en cuadros de mando o reportes financieros convertidos a texto.
- Asistentes de lectura de documentos con grounding: usando las capacidades de coordenadas, se puede construir una interfaz que resalte en la imagen original la region correspondiente a cada fragmento extraido, mejora la verificabilidad de la extraccion.
- Preprocesado para RAG multi-modal: el modelo actua como primera etapa que convierte imagenes en Markdown limpio que despues se trocea e indexa en un sistema de busqueda aumentada, reduciendo el coste frente a usar modelos de vision mas grandes.
- Automatizacion de tareas GUI o de escritorio: el soporte de grounding y del corpus de calibracion orientado a GUI permite localizar botones y campos en capturas de pantalla para agentes automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta la composicion del corpus de calibracion usado para la cuantizacion (sondas de OCR/GUI/graficos, Bartowski v5 y teknium/OpenHermes-2.5) y el perfil `kaggle_27b_q8`, sin cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4_XS de un modelo de ~853M de parametros, el peso de los pesos ronda los 0,5 GB; anadiendo el mmproj y el contexto, la huella total suele situarse entre 1 y 2 GB, aunque no hay cifras oficiales en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, incluida NVIDIA RTX 3060 o superiores, RTX 4090, A100 o H100; el modelo es lo bastante pequeno para funcionar tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer reciente con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (segun los tags y la model card); la libreria declarada es transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OvisOCR2-i1-GGUF (este) | ~853M | no disponible | OCR, documentos, tablas, formulas | apache-2.0 | GGUF via ggufvault |
| ATH-MaaS/OvisOCR2 (base) | ~853M | no disponible | OCR, documentos, tablas, formulas | apache-2.0 | Hugging Face (pesos originales) |
| ggufvault/OvisOCR2-GGUF | ~853M | no disponible | OCR, documentos | apache-2.0 | GGUF K-quants estaticos (Q8_0 a Q4_K_M) |

No se dispone en la informacion proporcionada de datos sobre modelos comparables de otros autores (por ejemplo, otros OCR multimodales de tamano similar), por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo.
- Riesgo de alucinacion: como todo modelo generativo de su escala (~853M), puede inventar texto en imagenes poco legibles o degradadas; conviene validar la salida en documentos criticos.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto ni idiomas soportados; la practica recomendada es no asumir cobertura multilingue amplia sin pruebas.
- La cuantizacion IQ4_XS introduce perdida de precision respecto a los pesos originales; para tareas de OCR exigentes puede ser preferible una cuantizacion mayor (Q6_K o Q8_0 del repositorio hermano).
- Uso comercial: la licencia apache-2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar la licencia del modelo base ATH-MaaS/OvisOCR2 y del linaje Qwen3.5-0.8B.
- El proceso de inferencia con GGUF multimodal requiere descargar correctamente el archivo mmproj; si se omite, el modelo no procesara imagenes.
- Es una cuantizacion comunitaria (ggufvault) y no una publicacion oficial del autor del modelo base; no hay historial de evaluacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/OvisOCR2-i1-GGUF
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR2
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de cuantizaciones estaticas: https://huggingface.co/ggufvault/OvisOCR2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
