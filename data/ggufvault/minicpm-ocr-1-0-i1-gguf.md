# ggufvault/MiniCPM-OCR-1.0-i1-GGUF

## Resumen

MiniCPM-OCR-1.0-i1-GGUF es la version cuantizada en formato GGUF del modelo openbmb/MiniCPM-OCR-1.0, publicado por el usuario ggufvault. Se trata de un modelo vision-lenguaje especializado en OCR y parsing de documentos, pensado para ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo resuelve la extraccion de texto estructurado de imagenes de documentos: reconocimiento de tablas, formulas, layout y grounding de coordenadas.

El modelo original tiene 1.300 millones de parametros y arquitectura MiniCPMOcrForConditionalGeneration (tipo minicpm_ocr), derivada de la linea MiniCPM-V-4.6 de OpenBMB. Esta cuantizacion i1-GGUF emplea iMatrix con calibracion multimodal especifica para OCR, vision y GUI, ofreciendo los perfiles IQ4_NL, IQ4_XS e IQ3_M. La licencia Apache 2.0 y el tamano reducido lo hacen relevante para despliegues locales de procesamiento documental sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPMOcrForConditionalGeneration (minicpm_ocr), vision-lenguaje |
| Parametros totales | 1,30 B (metadatos del Hub: 752.167.744 para el modelo base; la model card de la cuantizacion indica 1,30 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil i1-GGUF con iMatrix; los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se distribuyen en otro repositorio) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo mmproj para la parte visual) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura MiniCPMOcrForConditionalGeneration, un modelo vision-lenguaje de 1,30 B de parametros derivado de la familia MiniCPM-V-4.6 de OpenBMB. El pipeline es image-text-to-text: acepta imagenes y texto y genera texto, con soporte de plantilla de chat ChatML (compatible con modo thinking y con tool calling segun la plantilla Jinja embebida). La cuantizacion se ha realizado con llama.cpp y archivo mmproj, aplicando iMatrix ponderado con el perfil de proteccion de tensores vlm_mmproj_sota y el corpus de referencia vlm_multimodal.

El corpus de calibracion combina sondas de OCR/GUI/graficos para modelos VLM, Bartowski v5 y teknium/OpenHermes-2.5, orientado a prompts de layout OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto a partir de imagenes de documentos (image-text-to-text).
- OCR y parsing de documentos con reconocimiento de layout.
- Reconocimiento de tablas.
- Reconocimiento de formulas.
- Analisis de graficos y grounding de coordenadas.
- Tool calling y function calling segun la plantilla ChatML documentada.
- Plantilla de chat ChatML compatible con modo thinking (etiquetas think) y con `--jinja` en llama.cpp.
- Soporte multilingue limitado a ingles y chino (en, zh).
- Capacidad conversacional multi-turno mediante plantilla de chat.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo extrae campos estructurados (importes, fechas, lineas de tabla) de imagenes de documentos escaneados, y su soporte de reconocimiento de tablas lo hace adecuado para facturas con lineas detalladas.
- Conversion de PDFs cientificos a Markdown: el reconocimiento de formulas y layout permite reconstruir articulos con ecuaciones y estructura de secciones en un pipeline local con llama.cpp.
- Extraccion de tablas de informes financieros: el reconocimiento de tablas permite convertir capturas o escaneos de balances en datos estructurados para analisis posterior.
- Analisis de graficos y grounding de coordenadas: las capacidades de chart analysis y coordinate grounding permiten localizar elementos visuales en imagenes, util en automatizacion de interfaces o extraccion de datos de graficos.
- Procesamiento documental en local con Ollama o LM Studio: al ser un GGUF cuantizado de 1,30 B, puede desplegarse en estaciones de trabajo sin GPU de datacenter, integrandose en flujos de Open WebUI o Jan para consultas sobre documentos.
- Automatizacion de tareas de GUI: las sondas de calibracion incluyen GUI y grounding de coordenadas, lo que permite usarlo en agentes que interpretan capturas de pantalla y localizan controles.
- Pipeline de enriquecimiento de archivos escaneados en chino e ingles: los dos idiomas soportados cubren documentos bilingues frecuentes en entornos comerciales.

## Benchmarks y rendimiento

La model card de la cuantizacion incluye graficas de referencia copiadas de openbmb/MiniCPM-OCR-1.0 (pre-cuantizacion) sobre los benchmarks OmniDocBench v1.6, Real5-OmniDocBench, Wild-OmniDocBench, olmOCR-Bench, CHAOS-Bench y OCRBench v2, asi como graficas de throughput frente a calidad de parsing y un radar comparativo. No se proporcionan cifras numericas en texto en la informacion disponible; los resultados solo aparecen en las imagenes enlazadas, por lo que no se reproducen valores concretos.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 1,7 GB; con cuantizaciones IQ4/IQ3 de un modelo de 1,30 B, la inferencia deberia caber en menos de 2 GB de VRAM, aunque no se proporcionan cifras exactas por archivo en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU consumer reciente es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 2-4 GB de VRAM o superior; no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput: no se proporcionan cifras numericas; la model card enlaza graficas de paginas por segundo frente a calidad de parsing del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-OCR-1.0-i1-GGUF (este) | 1,30 B | no disponible | OCR / parsing documental multimodal | apache-2.0 | GGUF en HF, ejecutable en llama.cpp/Ollama/LM Studio |
| openbmb/MiniCPM-OCR-1.0 (base) | 1,30 B | no disponible | OCR / parsing documental multimodal | apache-2.0 | Pesos originales en HF (transformers) |
| ggufvault/MiniCPM-OCR-1.0-GGUF | 1,30 B | no disponible | OCR / parsing documental multimodal | apache-2.0 | GGUF con K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

No se dispone de datos en la informacion proporcionada sobre otros modelos OCR comparables (por ejemplo, de otras familias) ni de sus cifras de rendimiento.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion en OCR: como todo modelo generativo, puede inventar texto o caracteres en imagenes de baja calidad; conviene validar salidas en produccion.
- La cuantizacion IQ3_M puede degradar la precision del reconocimiento de formulas y tablas frente a los pesos originales; la model card no cuantifica la perdida.
- Los datos de benchmarks son del modelo base (pre-cuantizacion) y solo aparecen en graficas; no hay cifras verificables de la version cuantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.
- No se especifica la longitud de contexto, lo que dificulta planificar documentos muy largos.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion del modelo base y de la cuantizacion.
- El tamaño de parametros reportado difiere entre los metadatos del Hub (752.167.744) y la model card (1,30 B); conviene verificar el valor real antes de dimensionar despliegues.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM-OCR-1.0-i1-GGUF
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/MiniCPM-OCR-1.0-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Linea upstream MiniCPM-V-4.6: https://huggingface.co/openbmb/MiniCPM-V-4.6
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
