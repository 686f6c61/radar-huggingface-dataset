# ggufvault/MiniCPM-OCR-1.0-GGUF

## Resumen

MiniCPM-OCR-1.0-GGUF es la version cuantizada en formato GGUF del modelo multimodal openbmb/MiniCPM-OCR-1.0, una variante especializada en reconocimiento optico de caracteres (OCR) y parsing de documentos desarrollada por OpenBMB. La cuantizacion ha sido generada por ggufvault mediante llama.cpp, con el objetivo de permitir inferencia local en CPU y GPU de consumo.

El modelo resuelve el problema del parsing de documentos complejos: extraccion de texto, reconocimiento de tablas, formulas matematicas y analisis de layout, tareas donde los modelos OCR tradicionales tienen dificultades cuando la estructura del documento es irregular o contiene elementos heterogeneos. Con una arquitectura vision-language de 1,30B de parametros y soporte de entrada image-text-to-text, se plantea como una alternativa ligera frente a modelos OCR de mayor tamano.

La relevancia actual radica en su combinacion de tamano reducido (1,30B), licencia Apache 2.0 y disponibilidad en multiple cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M) con mmproj incluido, lo que permite desplegarlo en entornos sin GPUs de datacenter mediante Ollama, llama.cpp o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer condicional (`MiniCPMOcrForConditionalGeneration`, heredada de la linea MiniCPM-V-4.6) |
| Parametros totales | 1,30B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF estaticos); versiones iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluido en este repo) |

## Arquitectura y entrenamiento

La arquitectura corresponde a `MiniCPMOcrForConditionalGeneration` (tipo `minicpm_ocr`), un modelo vision-language de tipo condicional derivado de la linea MiniCPM-V-4.6. El modelo procesa imagenes como tokens (marcador `<|image_pad|>`) junto con texto, permitiendo tareas de image-text-to-text. No se dispone de datos detallados sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La cuantizacion ha sido realizada por ggufvault utilizando llama.cpp con cuantizaciones K-Quants estaticas. El corpus de calibracion empleado es `vlm_multimodal`, que combina pruebas de VLM/OCR/GUI con Bartowski v5 y `teknium/OpenHermes-2.5`, orientado a prompts de layout OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal. El repositorio incluye el mmproj (proyector multimodal) necesario para operar en llama.cpp. La plantilla de chat es ChatML (compatible con Qwen y con etiquetas think), con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Parsing de documentos estructurados (layout, secciones, bloques de texto).
- Reconocimiento de tablas (table recognition).
- Reconocimiento de formulas matematicas (formula recognition).
- Analisis de graficos y grounding de coordenadas.
- Generacion de texto multimodal image-text-to-text.
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>`.
- Plantilla de chat ChatML compatible con Qwen y con modo thinking (etiquetas think).
- Capacidades conversacionales multi-turno.
- Multilingue en ingles y chino.

## Casos de uso

- Digitalizacion masiva de facturas y albaranes: el modelo extrae texto y estructura de documentos escaneados con tablas y campos dispersos, por lo que puede integrarse en un pipeline de ingestion para sistemas ERP o contables sin requerir OCR tradicional por zonas.
- Parsing de papers cientificos: al soportar reconocimiento de formulas y tablas, permite extraer automaticamente ecuaciones, resultados y tabulaciones de PDFs convertidos a imagen en repositorios academicos o bases de conocimiento internas.
- Extraccion de datos de informes financieros: los estados contables presentan tablas densas con celdas combinadas, un escenario donde el grounding de layout de MiniCPM-OCR facilita la conversion a CSV o JSON sin postprocesado manual intensivo.
- Automatizacion de formularios en atencion al cliente: el modelo puede leer capturas de documentos aportadas por usuarios (DNI, contratos, justificantes) y devolver campos estructurados, adecuado porque combina vision y generacion de texto en un unico modelo de 1,30B.
- Gestion documental en entornos sin GPU: al disponer de cuantizaciones Q4_K_M y Q5_K_M en GGUF con mmproj, puede desplegarse en Ollama o llama.cpp sobre CPU para digitalizar archivos de forma local, con implicaciones de privacidad para documentacion sensible.
- Analisis de graficos en informes de negocio: el modelo realiza chart analysis y grounding de coordenadas, lo que permite extraer series de datos de graficos en presentaciones o reportes sin un pipeline OCR especifico de graficos.
- Procesado de recortes de prensa o documentos multilingues (ingles/chino): idoneo para corpus que mezclan ambos idiomas, como archivos historicos de comercio internacional o documentacion de proveedores asiaticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card referencia tres figuras del modelo base openbmb/MiniCPM-OCR-1.0 (graficos de rendimiento throughput frente a calidad de parsing, radar comparativo y resultados detallados en OmniDocBench v1.6, Real5-OmniDocBench, Wild-OmniDocBench, olmOCR-Bench, CHAOS-Bench y OCRBench v2), pero no incluye las cifras textuales. Los resultados corresponden a las cifras de referencia del modelo base antes de la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en Q4_K_M, 1,8 GB en Q5_K_M, 2,1 GB en Q6_K y 2,7 GB en Q8_0, calculados a partir de 1,30B de parametros mas el mmproj (no confirmado por el autor).
- GPUs recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060 Ti); para mayor throughput, RTX 4090 o A100/H100.
- Cabe en GPU de consumo: si, en practicamente toda GPU moderna con 4 GB o mas; tambien en CPU mediante llama.cpp, aunque con latencia mayor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el mmproj debe cargarse junto al modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se detallan modelos comparables con parametros, contexto, rendimiento, licencia y disponibilidad verificables. Como referencia del propio ecosistema, la model card cita el modelo base openbmb/MiniCPM-OCR-1.0 (1,30B, Apache 2.0) y la linea MiniCPM-V-4.6, pero sin datos comparativos cuantitativos.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; es previsible un rendimiento inferior en castellano u otros idiomas aunque no se ha documentado formalmente.
- La model card no informa sobre longitud de contexto maxima; en documentos muy extensos o paginas de alta densidad puede requerirse segmentacion previa.
- Los benchmarks publicados en la model card son graficos sin cifras textuales y corresponden al modelo base antes de la cuantizacion; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente la precision OCR, especialmente en formulas y tablas complejas.
- Riesgo de alucinacion inherente a modelos generativos: en OCR, el modelo puede completar texto inexistente o interpretar erroneamente caracteres en imagenes de baja resolucion; conviene validar en dominios criticos.
- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en corpus ingles y chino, puede mostrar sesgos ligados a esos dominios documentales.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se conserven los avisos de atribucion correspondientes.
- El estado del repositorio indica 0 descargas y 0 likes; no hay evidencia de validacion comunitaria ni de reportes de fallos en produccion.
- La fecha de creacion del repositorio es 2026-12-24; la cuantizacion es reciente y no ha sido ampliamente probada por terceros.
- La plantilla de chat requiere soporte Jinja (`--jinja`) en llama.cpp para funcionar correctamente; desplegar sin esa opcion puede romper el formato de prompt.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/ggufvault/MiniCPM-OCR-1.0-GGUF
- Repositorio iQuant (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/MiniCPM-OCR-1.0-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Linea upstream MiniCPM-V-4.6: https://huggingface.co/openbmb/MiniCPM-V-4.6
- Repositorio OpenBMB MiniCPM-OCR en GitHub: https://github.com/OpenBMB/MiniCPM-OCR
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
