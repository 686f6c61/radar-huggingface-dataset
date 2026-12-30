# ggufvault/MiniCPM-OCR-1.0-GGUF

## Resumen
MiniCPM-OCR-1.0 es un modelo vision-language de 1,30 mil millones de parámetros (752.167.744 según los metadatos del Hub) desarrollado por OpenBMB y orientado específicamente al análisis de documentos: reconocimiento óptico de caracteres (OCR), parsing de documentos, reconocimiento de tablas y de fórmulas matemáticas. Hereda linaje de MiniCPM-V-4.6 y se distribuye bajo arquitectura `MiniCPMOcrForConditionalGeneration` (`minicpm_ocr`) con pipeline `image-text-to-text`.

Esta ficha documenta la versión cuantizada en formato GGUF publicada por ggufvault (`ggufvault/MiniCPM-OCR-1.0-GGUF`), que ofrece cuantizaciones estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M junto con el proyector multimodal (`mmproj`) para su uso en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio ocupa 3,4 GB y figura como compatible con endpoints.

Su relevancia actual radica en que combina un tamaño reducido (apto para GPU de consumo y ejecución local) con un enfoque declarado de alto rendimiento en throughput frente a calidad de parsing (páginas por segundo frente a puntuación media en cuatro benchmarks de parsing documental, según las gráficas de la model card). Es un modelo monolingüe en inglés y chino, con licencia Apache 2.0, lo que facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `MiniCPMOcrForConditionalGeneration` (`minicpm_ocr`); vision-language transformer multimodal con proyector `mmproj` |
| Parámetros totales | 1,30B (metadatos Hub: 752.167.744) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas); familia iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repositorio aparte `ggufvault/MiniCPM-OCR-1.0-i1-GGUF` |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base `openbmb/MiniCPM-OCR-1.0`) |

Datos adicionales de distribución: plantilla de chat ChatML (estilo Qwen, "thinking-ready"), tokens de parada `<|im_end|>` y `<|im_start|>`, y soporte de Jinja (`--jinja`) con plantilla embebida en `tokenizer.chat_template` (7.344 caracteres).

## Arquitectura y entrenamiento
La arquitectura es un modelo vision-language multimodal de tipo transformer, identificado en la model card como `MiniCPMOcrForConditionalGeneration` dentro del espacio `minicpm_ocr`, derivado de la línea MiniCPM-V-4.6. En el pipeline de llama.cpp se separan los pesos del modelo de lenguaje (GGUF cuantizado) y el proyector multimodal (`mmproj`), lo que permite procesar imágenes (y también vídeo, según la plantilla Jinja, que contempla marcadores `<|image_pad|>` y `<|video_pad|>`) como entrada junto a texto.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). La model card del cuantizador detalla únicamente el corpus de calibración para las cuantizaciones GGUF: `vlm_multimodal`, una mezcla de calibración "VLM Vision / OCR / GUI" compuesta por sondas de OCR/GUI/gráficas, Bartowski v5 y `teknium/OpenHermes-2.5`, destinada a cubrir prompts de layout OCR, análisis de gráficos, grounding por coordenadas y diálogo multimodal.

Las cuantizaciones de este repositorio son estáticas (K-quants), generadas con llama.cpp y `mmproj`; las cuantizaciones ponderadas con iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) se ofrecen por separado en `ggufvault/MiniCPM-OCR-1.0-i1-GGUF`.

## Capacidades
- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos, con soporte de prompts de layout.
- Parsing de documentos: extracción de texto y estructura de páginas.
- Reconocimiento de tablas y de fórmulas matemáticas (etiquetas `table-recognition` y `formula-recognition`).
- Análisis de gráficos e interpretación de charts, según el corpus de calibración VLM OCR/GUI/Chart.
- Grounding por coordenadas (OCR/GUI/Chart Probes), relevante para localización de elementos en imagen.
- Diálogo multimodal multi-turno con imagen y texto (pipeline `image-text-to-text`, `conversational`).
- Soporte de tool calling / function calling mediante plantilla ChatML con bloque `<tools>` y llamadas en `<tool_call>`.
- Modo "thinking" mediante plantilla ChatML "Thinking-Ready" y la variable `enable_thinking` en la plantilla Jinja (etiquetas think).
- Soporte de vídeo en la plantilla de chat mediante el marcador `<|video_pad|>`.
- Capacidades multilingües limitadas a inglés y chino.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI; compatible con endpoints.

## Casos de uso
- Digitalización de facturas y albaranes: el modelo procesa una imagen de documento y devuelve texto y estructuras de tabla; su tamaño de 1,30B permite ejecutarlo en una GPU de consumo o incluso en portátil con cuantización Q4_K_M para automatizar extracción de campos en pymes sin subir datos a la nube.
- Parsing de documentación científica: combinación de reconocimiento de texto y de fórmulas, útil para convertir PDFs/escaneos con ecuaciones a texto estructurado y reutilizable en pipelines de investigación.
- Extracción de tablas de informes financieros: las capacidades de `table-recognition` permiten convertir tablas escaneadas en representaciones legibles, posteriormente validadas por reglas de negocio.
- Automatización GUI: el grounding por coordenadas sobre capturas de pantalla permite a agentes localizar botones, campos y controles, integrando el modelo con bucle de agente para automatización de tareas en interfaz.
- Análisis de gráficos en informes: la calibración específica en charts permite generar descripciones textuales de gráficas incluidas en informes o artículos, integrable en sistemas de resumen documental.
- Chat multimodal de soporte documental: la plantilla ChatML y el pipeline conversacional permiten conversaciones multi-turno sobre imágenes de documentos en inglés o chino, por ejemplo para asistencia al cliente con capturas de recibos.
- Integración en pipelines con tool calling: el formato de bloque `<tools>` y `<tool_call>` permite conectar el modelo a funciones externas (búsqueda de datos, llamada a APIs de archivística) en despliegues mediante llama.cpp/Open WebUI.
- Despliegue en el edge para privacidad: con Q8_0 o Q6_K se puede servir localmente en LM Studio u Ollama sin tráfico saliente, adecuado para documentos confidenciales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card incluye gráficas del modelo base `openbmb/MiniCPM-OCR-1.0` (figuras pre-cuantización) que muestran throughput frente a calidad en cuatro benchmarks de parsing documental y una comparativa radar sobre seis benchmarks (OmniDocBench v1.6, Real5-OmniDocBench, Wild-OmniDocBench, olmOCR-Bench, CHAOS-Bench y OCRBench v2), pero los valores numéricos no se han transcrito en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia de usuario, un modelo de ~1,30B con cuantización Q4_K_M suele caber en unos 1-2 GB de memoria más el proyector multimodal, pero este cálculo no está verificado en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada.
- GPU de consumo: no disponible la lista específica; el repositorio está orientado a ejecución local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI), lo que sugiere aptitud para hardware de consumo, pero sin confirmación en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; transformers para el modelo base; endpoints compatibles.
- Latencia y throughput estimados: no disponible. La model card del base presenta gráficas de throughput (páginas por segundo, escala logarítmica) sin valores numéricos transcritos.

## Comparativa con modelos similares
No disponible: no se han proporcionado datos de modelos comparables en la información disponible, salvo las referencias gráficas del modelo base frente a otros modelos OCR open source en la model card, sin cifras transcritas.

## Limitaciones y advertencias
- Idiomas: solo inglés y chino; no se declara soporte para español ni otros idiomas, lo que limita su uso directo en documentos en castellano.
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: el modelo es un VLM conversacional, por lo que puede generar texto plausible no presente en la imagen; no se han publicado tasas de error en la información disponible.
- Longitud de contexto: no disponible, lo que impide asegurar el manejo de documentos muy largos o conversaciones extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y condiciones estándar; no obstante, debe revisarse la licencia del modelo base `openbmb/MiniCPM-OCR-1.0` por si añade términos adicionales.
- Cuantización: las cuantizaciones estáticas (Q8_0 a Q4_K_M) pueden degradar la precisión en tareas de OCR fino o grounding por coordenadas; este impacto no está cuantificado en la información disponible.
- Metadatos inconsistentes: la model card indica 1,30B de parámetros mientras los metadatos del Hub indican 752.167.744; conviene verificar el tamaño real antes de dimensionar hardware.
- Proyector multimodal: el repositorio GGUF requiere el archivo `mmproj` para el procesamiento de imagen; no debe desplegarse solo el GGUF del LM.
- Plantilla "thinking": el modo thinking puede aumentar la longitud de salida y el coste; la plantilla Jinja lo desactiva por defecto (`enable_thinking = false`).

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM-OCR-1.0-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Linaje MiniCPM-V-4.6: https://huggingface.co/openbmb/MiniCPM-V-4.6
- Cuantizaciones iMatrix alternativas: https://huggingface.co/ggufvault/MiniCPM-OCR-1.0-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- Gráfica de eficiencia/rendimiento: https://raw.githubusercontent.com/OpenBMB/MiniCPM-OCR/main/assets/minicpm-ocr/efficiency-performance-en.png
- Gráfica radar de benchmarks: https://raw.githubusercontent.com/OpenBMB/MiniCPM-OCR/main/assets/minicpm-ocr/benchmark-radar.png
- Gráfica de benchmarks OCR: https://raw.githubusercontent.com/OpenBMB/MiniCPM-OCR/main/assets/minicpm-ocr/ocr-benchmarks.png
