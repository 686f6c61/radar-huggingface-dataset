# ggufvault/GLM-OCR-i1-GGUF

## Resumen

GLM-OCR-i1-GGUF es una cuantización en formato GGUF del modelo multimodal zai-org/GLM-OCR, publicada por el usuario ggufvault. El modelo base es un modelo de vision-lenguaje especializado en reconocimiento óptico de caracteres (OCR) y conversión de imagen a texto, con arquitectura `GlmOcrForConditionalGeneration` (tipo `glm_ocr`) y aproximadamente 1.330 millones de parámetros según la model card (los metadatos del Hub informan de 891.138.048 parámetros de pesos completos; la discrepancia no está aclarada en la información disponible).

La relevancia de esta publicación radica en que ofrece variantes cuantizadas con la metodología iMatrix de llama.cpp (IQ4_NL, IQ4_XS e IQ3_M) junto con el proyector multimodal `mmproj`, lo que permite ejecutar un modelo OCR multimodal en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI. El repositorio ocupa 1,7 GB e incluye la plantilla de chat GLM ChatML lista para `--jinja`.

El modelo soporta ocho idiomas (chino, inglés, francés, español, ruso, alemán, japonés y coreano) y se distribuye bajo licencia MIT, lo que facilita su integración en productos comerciales y pipelines de procesamiento documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GlmOcrForConditionalGeneration (glm_ocr), multimodal vision-lenguaje |
| Parametros totales | 1,33B segun la model card; 891.138.048 segun metadatos del Hub (no aclarado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo hermano |
| Idiomas soportados | zh, en, fr, es, ru, de, ja, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (con mmproj para el proyector visual) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `GlmOcrForConditionalGeneration`, un transformer multimodal de tipo vision-lenguaje que combina un codificador visual con un modelo de lenguaje y un proyector multimodal (`mmproj`). La plantilla de chat es GLM ChatML, con tokens especiales `[gMASK]`, `<sop>`, `<|system|>`, `<|user|>` y `<|assistant|>`, y marcadores de imagen `<|begin_of_image|>`, `<|image|>` y `<|end_of_image|>` (así como equivalentes para vídeo). La plantilla incluye soporte para herramientas mediante etiquetas XML `<tool_call>` y la opción de desactivar el modo de razonamiento con `/nothink`.

La cuantización se ha realizado con llama.cpp aplicando iMatrix, un esquema de cuantización ponderada que protege determinados tensores para preservar la calidad. La model card no detalla la composición del corpus de entrenamiento original del modelo base ni si se empleó RLHF o DPO. Para la calibración de las cuantizaciones se utilizó el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientado a chat multi-turno, llamadas a herramientas, razonamiento matemático y código.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes, con soporte de pipeline `image-text-to-text` e `image-to-text`.
- Generación de texto conversacional multi-turno con la plantilla GLM ChatML.
- Soporte de tool calling / function calling mediante el formato XML `<tool_call>` incluido en la plantilla de chat.
- Entrada multimodal de imagen y vídeo (marcadores `<|begin_of_video|>`, `<|video|>`, `<|end_of_video|>` en la plantilla).
- Capacidad multilingüe en ocho idiomas: chino, inglés, francés, español, ruso, alemán, japonés y coreano.
- Modo de razonamiento configurable (puede desactivarse mediante `/nothink`).
- Despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con soporte de `--jinja`.

## Casos de uso

- Digitalización de documentos en producción: el modelo convierte imágenes de facturas, recibos y formularios en texto estructurado, y su tamaño de ~1,3B permite ejecutarlo en servidores modestos o incluso en equipos de escritorio con GPU de consumo.
- Extracción de datos de documentos escaneados en pipelines por lotes: al ser compatible con llama.cpp y Ollama, puede integrarse en scripts de procesamiento masivo sin depender de APIs externas.
- Atención al cliente multilingüe con soporte de imágenes: los usuarios pueden enviar capturas de documentos o productos y el modelo responde en cualquiera de los ocho idiomas soportados.
- Automatización de agentes con acceso a herramientas: la plantilla GLM ChatML incluye tool calling en XML, lo que permite conectar el modelo a funciones externas (búsqueda, bases de datos, APIs) en flujos multi-paso.
- Asistentes de accesibilidad: lectura y descripción de imágenes o documentos para usuarios con discapacidad visual, ejecutándose localmente para preservar la privacidad de los datos.
- Digitalización de archivos históricos y bibliotecas: procesamiento de textos en chino, japonés, ruso y otros idiomas soportados sin enviar documentos sensibles a servicios en la nube.
- Análisis de documentos en entornos con requisitos de soberanía de datos: al ser MIT y ejecutable en local, encaja en administraciones públicas o entornos regulados que no permiten salida a internet.
- Comparación con sistemas OCR clásicos: el modelo puede combinarse con OCR tradicional para validación cruzada en tareas de extracción de alta precisión.

## Benchmarks y rendimiento

La model card del repositorio cuantizado incluye tres imágenes de referencia (docparse, realworld y speed) copiadas del modelo base zai-org/GLM-OCR, pero no presenta tablas numéricas de resultados en el texto disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~1,3B parámetros y cuantización IQ4 (4 bits) se estima del orden de 1-2 GB para los pesos, más la memoria del proyector visual (mmproj) y la caché KV, que depende del contexto (no especificado).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, así como en Apple Silicon.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en cuantizaciones IQ4; en IQ3_M el requisito sería aún menor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según la model card); también es compatible con el campo `endpoints_compatible` del Hub.
- Latencia y throughput estimados: no disponibles; la model card referencia una imagen de "speed" del modelo base sin cifras textuales.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio repositorio hermano `ggufvault/GLM-OCR-GGUF` ofrece cuantizaciones estándar K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) del mismo modelo base, con mayor precisión y mayor tamaño que las variantes iMatrix de este repositorio.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/GLM-OCR-i1-GGUF | ~1,33B (segun model card) | No disponible | MIT | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |
| ggufvault/GLM-OCR-GGUF | ~1,33B (mismo base) | No disponible | MIT | GGUF K-Quants (Q8_0 a Q4_K_M) |
| zai-org/GLM-OCR | ~1,33B (modelo base) | No disponible | MIT | Pesos originales transformers |

## Limitaciones y advertencias

- No se detallan sesgos conocidos del modelo en la información disponible; al ser un modelo OCR, puede verse afectado por sesgos en la calidad de reconocimiento según idioma, alfabeto o tipo de documento.
- Riesgo de alucinación: como modelo generativo multimodal, puede producir texto plausible pero incorrecto en documentos degradados, manuscritos o tablas complejas; conviene validar la salida en aplicaciones críticas.
- La longitud de contexto no está especificada, lo que limita la planificación de cargas documentales largas sin pruebas previas.
- Aunque soporta ocho idiomas, el rendimiento puede variar entre ellos; la model card no detalla métricas por idioma.
- La discrepancia entre el número de parámetros de la model card (1,33B) y los metadatos del Hub (891M) debe tenerse en cuenta al estimar requisitos de memoria.
- Las cuantizaciones IQ3_M pueden degradar la precisión en tareas OCR sensibles; para producción conviene evaluar IQ4_XS, IQ4_NL o las K-Quants del repositorio hermano.
- Licencia MIT: permite uso comercial sin restricciones aparentes, pero debe verificarse la licencia del modelo base zai-org/GLM-OCR para confirmar compatibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad de las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/GLM-OCR-i1-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Repositorio de cuantizaciones K-Quants: https://huggingface.co/ggufvault/GLM-OCR-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imágenes de referencia de benchmarks (modelo base): https://raw.githubusercontent.com/zai-org/GLM-OCR/refs/heads/main/resources/docparse.png, realworld.png y speed.png
