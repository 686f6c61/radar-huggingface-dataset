# ggufvault/DT-OCR-1.0-GGUF

## Resumen

DT-OCR-1.0 es un modelo multimodal de tipo image-text-to-text especializado en OCR y parsing de documentos, desarrollado por inclusionAI. Esta ficha corresponde a la version cuantizada en GGUF publicada por ggufvault, que empaqueta los pesos originales en formatos K-quant de llama.cpp para su despliegue local. El modelo resuelve tareas de extraccion de texto, reconocimiento de tablas y de formulas matematicas a partir de imagenes de documentos.

Se trata de un modelo de aproximadamente 853 millones de parametros (752.393.024 parametros en los pesos indexados por el Hub) construido sobre la arquitectura Qwen3_5ForConditionalGeneration, con un componente de vision separado (mmproj) necesario para procesar imagenes. Su relevancia actual reside en que ofrece capacidades de OCR de documentos con un tamano reducido, ejecutable en GPU de consumo y en CPU mediante llama.cpp, Ollama o LM Studio, algo poco frecuente en modelos multimodales de document parsing.

La distribucion GGUF incluye cuatro niveles de cuantizacion estaticos (Q8_0, Q6_K, Q5_K_M y Q4_K_M), con plantilla de chat ChatML heredada del modelo base y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con componente de vision mmproj) |
| Parametros totales | ~853M segun la model card; 752.393.024 parametros de pesos completos en metadatos del Hub |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M en el repositorio i1-GGUF |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj para el codificador de vision |

## Arquitectura y entrenamiento

El modelo base inclusionAI/DT-OCR-1.0 emplea la arquitectura Qwen3_5ForConditionalGeneration, orientada a entrada imagen-texto y salida de texto conversacional. Incorpora un proyector multimodal (mmproj en la version GGUF) que convierte las caracteristicas visuales extraidas por el codificador de vision en tokens compatibles con el decoder de lenguaje. El modelo base usa plantilla de chat ChatML de la familia Qwen, con soporte de etiquetas think segun indica la documentacion del repositorio cuantizado.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplico RLHF o DPO en el modelo base. Lo que si se documenta es el corpus de calibracion usado por ggufvault para generar las cuantizaciones estaticas: la mezcla "GGUFVault v6 Hybrid", compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca, cubriendo chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Parsing de documentos estructurados (document-parsing).
- Reconocimiento de tablas (table-recognition).
- Reconocimiento de formulas matematicas (formula-recognition).
- Generacion de texto conversacional a partir de imagenes (pipeline image-text-to-text).
- Soporte de tool calling / function calling mediante plantilla ChatML con bloque de herramientas.
- soporte de razonamiento con etiquetas think (el modelo base es "thinking-ready" segun la plantilla de chat).
- Capacidades multilingues limitadas a ingles y chino.
- Procesamiento de multiples imagenes y de video a nivel de plantilla de chat (tokens `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`).

## Casos de uso

- Digitalizacion de facturas y documentos financieros: el modelo extrae texto y estructuras de tablas de imagenes de facturas, lo que permite alimentar pipelines de contabilidad sin reintroduccion manual.
- Conversion de articulos cientificos a Markdown o LaTeX: el reconocimiento de formulas permite transcribir expresiones matematicas de PDFs escaneados a texto reutilizable.
- Extraccion de tablas de informes: con la capacidad de table-recognition, se pueden convertir capturas de hojas de calculo o tablas impresas en estructuras de datos procesables.
- Asistente de accesibilidad para lectura de documentos: el modelo describe o transcribe el contenido de imagenes enviadas por usuarios, integrable en aplicaciones de chat con plantilla ChatML.
- Automatizacion de back-office con tool calling: al soportar function calling, el modelo puede leer un documento y emitir una llamada a herramienta con los campos extraidos (por ejemplo, crear un registro en un ERP).
- Despliegue local en estaciones de trabajo sin GPU de datacenter: con cuantizaciones Q4_K_M y Q5_K_M ejecutables en llama.cpp, Ollama o LM Studio, es viable integrar OCR en entornos con privacidad de datos.
- Procesamiento de documentos en ingles y chino: util para empresas con documentacion bilingue en esos dos idiomas.

## Benchmarks y rendimiento

La model card del repositorio cuantizado referencia imagenes comparativas del modelo base (OmniDocBench v1.6, Real5-OmniDocBench y comparativa de throughput/accuracy), pero los valores numericos no estan incluidos en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~853M de parametros y cuantizacion Q4_K_M, la huella de pesos ronda los 500 MB, y Q8_0 alrededor de 900 MB, a lo que hay que sumar el componente mmproj y las activaciones.
- GPU recomendadas: el modelo cabe en GPU de consumo (RTX 3060, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin aprovechamiento completo de su capacidad.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, y en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La model card menciona los formatos Q8_0, Q6_K, Q5_K_M y Q4_K_M, y el repositorio i1-GGUF para cuantizaciones con iMatrix.
- Latencia y throughput estimados: no disponible; la model card incluye una imagen de comparativa de throughput pero sin cifras en el texto disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con modelos de la misma categoria (OCR multimodal de ~1B de parametros). Los repositorios citados en la model card (OmniDocBench v1.6, Real5-OmniDocBench) sugieren comparativas frente a otros sistemas OCR, pero los resultados numericos no estan disponibles en el texto.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| inclusionAI/DT-OCR-1.0 (base) | ~853M | no disponible | Apache 2.0 | Hugging Face |
| ggufvault/DT-OCR-1.0-GGUF | ~853M (cuantizado) | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos OCR multimodales comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo ingles y chino estan soportados; el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto: la longitud de contexto no esta especificada en la informacion disponible, lo que dificulta planificar documentos muy largos.
- Cuantizacion: las versiones Q4_K_M y Q5_K_M pueden degradar la precision en tareas sensibles como el reconocimiento de formulas; se recomienda validar con Q8_0 si la precision es critica.
- Alucinacion: como todo modelo generativo, puede inventar texto en imagenes de baja calidad o en tablas mal definidas; conviene validar la salida en produccion.
- Tool calling: soportado via plantilla ChatML, pero el cumplimiento puede variar segun la cuantizacion y el runtime.
- Licencia Apache 2.0: permite uso comercial y modificaciones, con atribucion; no se indica restriccion adicional en el repositorio.
- Componente de vision: requiere cargar el archivo mmproj junto con los pesos; los runtimes deben soportar modelos multimodales GGUF.
- Estado del repositorio: creado y actualizado el mismo dia, sin descargas ni likes, y sin informacion sobre validacion de la cuantizacion por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DT-OCR-1.0-GGUF
- Modelo base: https://huggingface.co/inclusionAI/DT-OCR-1.0
- Repositorio i1-GGUF: https://huggingface.co/ggufvault/DT-OCR-1.0-i1-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen comparativa OmniDocBench v1.6: https://huggingface.co/inclusionAI/DT-OCR-1.0/resolve/main/docs/assets/omnidocbench-v1.6-comparison.png
- Imagen comparativa Real5-OmniDocBench: https://huggingface.co/inclusionAI/DT-OCR-1.0/resolve/main/docs/assets/real5-omnidocbench-comparison.png
- Imagen de throughput y accuracy: https://huggingface.co/inclusionAI/DT-OCR-1.0/resolve/main/docs/assets/throughput-comparison.png
