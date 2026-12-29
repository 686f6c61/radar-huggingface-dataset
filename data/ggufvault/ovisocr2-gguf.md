# ggufvault/OvisOCR2-GGUF

## Resumen

OvisOCR2 es un modelo multimodal de tipo imagen-texto a texto especializado en OCR y analisis de documentos, desarrollado por ATH-MaaS y distribuido en cuantizaciones GGUF por ggufvault. Resuelve el problema de convertir imagenes de documentos (texto, tablas, formulas, graficos y elementos de interfaz) en Markdown estructurado, con soporte de grounding por coordenadas y conversacion multimodal. Su relevancia actual radica en que ofrece precision de documento en un modelo de solo 853M de parametros, ejecutable en hardware de consumo mediante llama.cpp.

El repositorio `ggufvault/OvisOCR2-GGUF` contiene pesos cuantizados estaticamente (Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp, acompanados de proyector multimodal (`mmproj`) e integrables en Ollama, LM Studio, Jan, Open WebUI y vLLM. La arquitectura base es `Qwen3_5ForConditionalGeneration` y deriva de la estirpe Qwen3.5-0.8B.

La ficha se refiere concretamente a esta version cuantizada GGUF; las cifras de rendimiento pertenecen al modelo original sin cuantizar de ATH-MaaS y se incluyen como referencia previa a la cuantizacion. La licencia Apache 2.0 facilita el uso comercial y la distribucion en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto a texto) |
| Parametros totales | 752.393.024 segun metadatos del Hub; 853M segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q6_K, Q5_K_M, Q4_K_M (esta repo); IQ4_NL, IQ4_XS, IQ3_M en `ggufvault/OvisOCR2-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector `mmproj`) |
| Tamano del repo | 2.0 GB |
| Modelo base | ATH-MaaS/OvisOCR2 |
| Estirpe upstream | Qwen/Qwen3.5-0.8B |
| Plantilla de chat | ChatML (Qwen / lista para modo think), 7.755 caracteres, compatible `--jinja` |
| Tokens EOS | `<|im_end|>`, `<|im_start|>` (convencion ChatML) |
| Metodo de cuantizacion | GGUF estatico mediante llama.cpp |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que acopla un codificador de vision a un modelo de lenguaje de la familia Qwen3.5-0.8B. En la distribucion GGUF la parte vision se empaqueta en un archivo `mmproj` separado, necesario para procesar imagenes. La plantilla conversacional ChatML admite modo de razonamiento think y llamadas a herramientas mediante el bloque `<tool_call>`.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset y uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card si detalla el corpus de calibracion empleado para las cuantizaciones: un mix denominado `vlm_multimodal`, orientado a vision, OCR y GUI, compuesto por sondas de OCR, GUI y graficos, junto con Bartowski v5 y `teknium/OpenHermes-2.5`. El objetivo declarado de esa calibracion es preservar el comportamiento en prompts de layout OCR, analisis de graficos, grounding por coordenadas y dialogo multimodal.

## Capacidades

- OCR de documentos con salida en Markdown estructurado.
- Reconocimiento y reconstruccion de tablas.
- Conversion de formulas y expresiones matematicas contenidas en imagenes.
- Analisis de graficos y charts.
- Grounding por coordenadas, con generacion de posiciones para elementos de la imagen.
- Comprension de interfaces GUI y sondas especificas de interfaz.
- Generacion de texto y conversacion multimodal de tipo imagen-texto a texto.
- Soporte de tool calling y function calling mediante plantilla con seccion `# Tools` y bloques `<tool_call>`.
- Plantilla "Thinking-Ready", con soporte de modo de razonamiento (etiquetas think) segun la convencion de Qwen.
- Soporte multilingue: no disponible (el campo de idiomas no viene informado).

## Casos de uso

- Digitalizacion de archivo administrativo: el modelo convierte escaneos de actas, facturas y expedientes a Markdown con tablas y formulas, evitando pipelines de OCR fragmentados en varias herramientas.
- Extraccion de tablas financieras: al reconstruir tablas en Markdown, resulta adecuado para volcar balances y estados de cuentas a sistemas de contabilidad o ETL.
- Procesamiento de articulos cientificos: la conversion de formulas y estructura de secciones a Markdown permite indexar papers para motores de busqueda o RAG.
- Automatizacion de captura de formularios: con grounding por coordenadas, se pueden localizar campos concretos en un documento y mapearlos a una base de datos.
- Comprension de GUI para agentes: las sondas de GUI y el grounding facilitan generar acciones o describir pantallas en automatizaciones de escritorio y RPA.
- Analisis de informes con graficos: la capacidad de chart analysis permite responder preguntas sobre graficos de dashboards o informes PDF.
- Despliegue local en puesto de trabajo: al ser un modelo de 853M cuantizado a Q4_K_M, se puede ejecutar en portatil con Ollama o LM Studio para digitalizar documentos sin enviar datos a la nube.
- Asistente conversacional sobre imagenes: la plantilla ChatML y el dialogo multimodal permiten construir chatbots que reciben capturas o fotos y responden en multi-turno.

## Benchmarks y rendimiento

La model card referencia figuras de rendimiento del modelo base (pre-cuantizacion) en tres conjuntos de evaluacion: OmniDocBench v1.6, PureDocBench y un grafico general de rendimiento. No se incluyen valores numericos textuales en la informacion proporcionada, por lo que no es posible reproducir la tabla de resultados sin inventar cifras.

| Benchmark | Resultado OvisOCR2 | Notas |
|---|---|---|
| OmniDocBench v1.6 | no disponible (solo figura) | Figura publicada en la model card del modelo base |
| PureDocBench | no disponible (solo figura) | Figura publicada en la model card del modelo base |
| Rendimiento general | no disponible (solo figura) | Figura publicada en la model card del modelo base |

No se han publicado resultados de benchmarks en texto para esta cuantizacion GGUF en la informacion disponible; las figuras corresponden al modelo sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 2.0 GB; cada archivo cuantizado pesa menos, de modo que Q4_K_M cabe comodamente en menos de 1 GB de VRAM adicional al proyector `mmproj` y a los estados de atencion (estimacion orientativa, no disponible como cifra oficial).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente por tamano; tambien es viable en CPU.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (el repo incluye la etiqueta `endpoints_compatible` y tag `vllm`).
- Requisito adicional: es imprescindible cargar el archivo `mmproj` junto con el GGUF principal para habilitar la entrada de imagen.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| OvisOCR2-GGUF (este) | 752M / 853M | no disponible | OCR y parsing de documentos | Apache 2.0 | GGUF (Q4/Q5/Q6) | Hugging Face |
| ATH-MaaS/OvisOCR2 | 752M / 853M | no disponible | OCR y parsing de documentos | Apache 2.0 | pesos completos | Hugging Face |
| Qwen/Qwen3.5-0.8B | ~0.8B | no disponible | LLM general (base de la estirpe) | no disponible en la informacion | no disponible | Hugging Face |
| OvisOCR2-i1-GGUF | 752M / 853M | no disponible | OCR y parsing de documentos | Apache 2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | Hugging Face |

La comparativa se limita a variantes del mismo modelo y a su estirpe Qwen3.5; no se dispone de datos de otros modelos OCR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los sesgos conocidos del modelo base no estan documentados en la informacion disponible.
- Riesgo de alucinacion en OCR: como modelo generativo, puede producir texto ausente en la imagen; conviene validar salidas en documentos legales o financieros.
- La cuantizacion Q4_K_M degrada la precision respecto a Q6_K y al modelo sin cuantizar, especialmente en tablas densas y formulas.
- La longitud de contexto no esta publicada; no se debe asumir una ventana concreta para documentos muy largos.
- El soporte de idiomas no esta declarado; no hay garantia de calidad en idiomas distintos del entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y el estado de la licencia del modelo base.
- Requiere cargar el proyector `mmproj`: olvidarlo deshabilita la capacidad de vision.
- Las cifras de parametros discrepan entre el Hub (752.393.024) y la model card (853M); conviene verificar la configuracion real antes de dimensionar recursos.
- El repositorio tiene 0 descargas en el momento de la consulta: la cuantizacion es muy reciente y carece de validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/OvisOCR2-GGUF
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR2
- Cuantizaciones iMatrix alternativas: https://huggingface.co/ggufvault/OvisOCR2-i1-GGUF
- Estirpe upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figuras de rendimiento del modelo base: https://huggingface.co/ATH-MaaS/OvisOCR2/resolve/main/performance.png
- OmniDocBench v1.6: https://huggingface.co/ATH-MaaS/OvisOCR2/resolve/main/performance_omnidocbench_v16.png
- PureDocBench: https://huggingface.co/ATH-MaaS/OvisOCR2/resolve/main/performance_puredocbench.png
