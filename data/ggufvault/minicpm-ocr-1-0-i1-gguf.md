# ggufvault/MiniCPM-OCR-1.0-i1-GGUF

## Resumen

MiniCPM-OCR-1.0-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal MiniCPM-OCR-1.0, desarrollado originalmente por OpenBMB y cuantizado por ggufvault. Se trata de un modelo de vision-lenguaje especializado en reconocimiento optico de caracteres (OCR) y analisis de documentos, capaz de extraer texto, tablas, formulas y estructura de layout a partir de imagenes de paginas y documentos. El modelo base deriva de la linea MiniCPM-V-4.6 y esta disenado para tareas de document parsing en entornos locales.

Con 1.300 millones de parametros (752 millones reportados en metadatos del Hub), el modelo es lo suficientemente compacto para ejecutarse en hardware de consumo, lo que lo convierte en una alternativa practica a servicios de OCR en la nube para procesamiento masivo de documentos. Esta version i1-GGUF emplea cuantizacion con iMatrix (perfiles IQ4_NL, IQ4_XS e IQ3_M) calibrada sobre un corpus multimodal especifico de vision/OCR/GUI, lo que preserva mejor la calidad en tareas de reconocimiento visual respecto a cuantizaciones estaticas convencionales.

Su relevancia actual radica en la combinacion de licencia Apache 2.0 (permisiva para uso comercial), soporte nativo en llama.cpp, Ollama, LM Studio y Open WebUI, y un pipeline especifico de image-text-to-text optimizado para OCR. Esto permite desplegar soluciones de digitalizacion de documentos, extraccion de datos de facturas y analisis de graficos sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPMOcrForConditionalGeneration (`minicpm_ocr`), vision-lenguaje |
| Parametros totales | 1.300 millones (752.167.744 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); tambien disponible Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo estandar |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para el encoder visual) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `MiniCPMOcrForConditionalGeneration` (identificador `minicpm_ocr`), una arquitectura de vision-lenguaje derivada de la familia MiniCPM-V-4.6 de OpenBMB. Incluye un encoder visual separable (mmproj) que procesa imagenes y las proyecta al espacio del modelo de lenguaje. La plantilla de chat utilizada es ChatML (estilo Qwen, compatible con modo thinking y con soporte de tool calling), con tokens EOS `<|im_end|>` y `<|im_start|>`.

La cuantizacion i1-GGUF se realizo con llama.cpp empleando iMatrix con proteccion de tensores (perfil `vlm_mmproj_sota`). El corpus de calibracion es `vlm_multimodal`, una mezcla de sondas VLM OCR/GUI/graficos, Bartowski v5 y OpenHermes-2.5 de teknium, orientada especificamente a prompts de layout OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal. Los detalles exactos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original y si se emplearon tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Reconocimiento optico de caracteres (OCR) en imagenes de documentos, con soporte para parsing de layout.
- Reconocimiento de tablas y extraccion de su estructura.
- Reconocimiento de formulas matematicas en documentos.
- Analisis de graficos y charts.
- Grounding de coordenadas (localizacion espacial de elementos en la imagen).
- Dialogo multimodal conversacional (pipeline image-text-to-text).
- Soporte de tool calling / function calling segun la plantilla ChatML incluida.
- Modo thinking opcional mediante la plantilla de chat (etiquetas think).
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Digitalizacion masiva de archivos escaneados: el modelo procesa cada pagina como imagen y devuelve texto estructurado, siendo adecuado para lotes grandes al ejecutarse localmente sin coste por pagina en APIs.
- Extraccion de datos de facturas y recibos: reconoce tablas y campos estructurados, permitiendo alimentar pipelines de contabilidad con datos ya parseados.
- Conversion de PDF academicos a Markdown: la capacidad de reconocimiento de formulas y layout facilita la conversion de papers con ecuaciones a formatos reutilizables.
- Analisis de informes con graficos: el modelo puede interpretar charts e informar de tendencias y valores, util en tareas de business intelligence sobre documentos en imagen.
- Automatizacion de entrada de datos en formularios: el grounding de coordenadas permite mapear campos de un formulario escaneado a una base de datos estructurada.
- Procesamiento de documentos en entornos con requisitos de privacidad: al ejecutarse en local via llama.cpp u Ollama, los documentos sensibles (contratos, expedientes) no salen de la infraestructura propia.
- Soporte en aplicaciones de accesibilidad: lectura automatizada de documentos en imagen para lectores de pantalla o asistentes de voz en ingles y chino.

## Benchmarks y rendimiento

La model card referencia resultados graficos (no tabulados con numeros explicitos) en los siguientes benchmarks de OCR, procedentes del modelo base openbmb/MiniCPM-OCR-1.0:

- OmniDocBench v1.6
- Real5-OmniDocBench
- Wild-OmniDocBench
- olmOCR-Bench
- CHAOS-Bench
- OCRBench v2

Tambien se presenta un grafico de throughput versus calidad de parsing (paginas por segundo frente a puntuacion media en cuatro benchmarks de document parsing). Los valores numericos exactos de estos benchmarks no estan disponibles en la informacion proporcionada, unicamente las imagenes de referencia.

## Requisitos de hardware

- VRAM estimada: entre 0,7 GB y 1 GB para IQ3_M, y entre 1 GB y 1,5 GB para IQ4_XS/IQ4_NL, sumando el encoder visual (mmproj). El repo completo ocupa 1,7 GB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente. Se puede ejecutar en RTX 3060, RTX 4060, RTX 4090 (con amplio margen) e incluso GPUs integradas con memoria compartida.
- Compatibilidad con GPU de consumo: si, cabe en GPUs consumer muy modestas e incluso en CPU con llama.cpp, dado el tamano de 1.300 millones de parametros.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| MiniCPM-OCR-1.0-i1-GGUF (este) | 1.300M | no disponible | OCR y document parsing multimodal | Apache 2.0 |
| openbmb/MiniCPM-OCR-1.0 (base) | 1.300M | no disponible | OCR y document parsing multimodal | Apache 2.0 |
| openbmb/MiniCPM-V-4.6 (linea upstream) | no disponible | no disponible | Vision-lenguaje general | no disponible en la informacion |
| ggufvault/MiniCPM-OCR-1.0-GGUF | 1.300M | no disponible | Mismo modelo con cuantizacion estandar Q8_0/Q6_K/Q5_K_M/Q4_K_M | Apache 2.0 |

No se dispone en la informacion proporcionada de datos detallados de benchmarks comparativos numericos frente a otros modelos de OCR como olmOCR, GOT-OCR o modelos comerciales.

## Limitaciones y advertencias

- La informacion declara soporte unicamente de ingles y chino; el rendimiento en espanol u otros idiomas no esta documentado y probablemente sea inferior.
- Los resultados de benchmarks se presentan solo como imagenes, sin valores numericos verificables; no se puede cuantificar la perdida de precision tras la cuantizacion IQ4/IQ3.
- Las cuantizaciones IQ3_M pueden degradar el reconocimiento de formulas y tablas complejas en comparacion con el modelo base en precision completa; se recomienda IQ4_XS o IQ4_NL para documentos con elementos densos.
- Riesgo de alucinacion en OCR: los modelos de vision-lenguaje tienden a completar texto ausente o ilegible; en documentos de alta importancia conviene validar la salida.
- La plantilla de chat restrictiva respecto a contenido en mensajes de sistema (no admite imagenes en system) puede requerir ajuste en pipelines que inyecten imagenes de esa forma.
- Aunque la licencia del modelo base es Apache 2.0, las cuantizaciones son obra derivada y conviene retener la atribucion; el autor ggufvault no garantiza rendimiento en tareas distintas a OCR.
- No se dispone de informacion sobre longitud de contexto; los documentos largos pueden requerir segmentacion en paginas o recortes.

## Enlaces

- Repositorio de este modelo cuantizado: https://huggingface.co/ggufvault/MiniCPM-OCR-1.0-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Repo del modelo base en la linea V: https://huggingface.co/openbmb/MiniCPM-V-4.6
- Cuantizaciones estandar K-Quants del mismo modelo: https://huggingface.co/ggufvault/MiniCPM-OCR-1.0-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- Imagen de eficiencia/rendimiento: https://raw.githubusercontent.com/OpenBMB/MiniCPM-OCR/main/assets/minicpm-ocr/efficiency-performance-en.png
- Imagen radar de benchmarks: https://raw.githubusercontent.com/OpenBMB/MiniCPM-OCR/main/assets/minicpm-ocr/benchmark-radar.png
- Imagen benchmarks detallados: https://raw.githubusercontent.com/OpenBMB/MiniCPM-OCR/main/assets/minicpm-ocr/ocr-benchmarks.png
