# ggufvault/Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B es un modelo multimodal de tipo visión-lenguaje desarrollado por Microsoft, orientado a la interacción con interfaces gráficas y a la actuación como agente en entornos móviles (GUI/mobile agent). Este repositorio concreto, publicado por el usuario ggufvault, ofrece versiones cuantizadas en formato GGUF de los pesos originales, pensadas para ejecución local con llama.cpp, Ollama, LM Studio y herramientas compatibles. Los archivos disponibles emplean cuantizaciones estáticas K-quant (Q6_K, Q5_K_M y Q4_K_M), acompañadas del proyector multimodal (`mmproj`) necesario para el procesamiento de imágenes.

El modelo base hereda de la arquitectura Qwen3.5-4B y se presenta como `Qwen3_5ForConditionalGeneration`, con aproximadamente 4.205 millones de parámetros según los metadatos del Hub (la model card indica 4,54B) y una ventana de contexto que no se detalla en la información disponible. Su relevancia actual radica en que permite desplegar capacidades de automatización de interfaces (Android, agentes de uso de ordenador) en hardware de consumo, gracias a la cuantización a 4-6 bits y a la licencia MIT, que facilita el uso comercial. Según los datos de la model card, la variante de 4B mejora la tasa de éxito en AndroidWorld de 37,4 (QFwen3.5 base) a 54,3 tras el ajuste específico para GUI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal visión-lenguaje) |
| Parámetros totales | 4.205.751.296 (según metadatos del Hub); 4,54B según la model card |
| Parámetros activos | No aplica (no es MoE; no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q6_K, Q5_K_M, Q4_K_M (K-quant estático); variantes IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (con proyector `mmproj` para visión) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de generación condicional de tipo Qwen3.5, que combina un backbone Transformer de lenguaje con un codificador multimodal de imágenes y vídeo. La plantilla de chat Jinja2 incluida en el GGUF confirma la presencia de tokens vision específicos (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), lo que indica soporte para entradas de imagen y vídeo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset original ni la aplicación de técnicas de alineación como RLHF o DPO en el modelo base; esos datos no están disponibles en la información proporcionada.

El repositorio GGUF documenta únicamente el proceso de cuantización: conversión estática K-quant con llama.cpp y calibración sobre el corpus "bartowski_v6" (mezcla de chat multi-turno, tool calling, matemáticas CoT y fragmentos de código, combinando `calibration_datav5.txt`, OpenHermes-2.5, GSM8K y Python Code Instructions). Del modelo base se menciona un ajuste específico para GUI que, según la tabla de la card, eleva la tasa de éxito en AndroidWorld en cada ronda de entrenamiento, aunque no se especifican los detalles del procedimiento de RL o fine-tuning.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen-texto) con `pipeline_tag: image-text-to-text`.
- Comprensión de capturas de pantalla e interfaces gráficas para decidir la siguiente acción del agente (GUI agent).
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` en plantilla ChatML.
- Plantilla "Thinking-Ready": admite etiquetas think como parte del flujo de razonamiento, según la model card.
- Procesamiento de vídeo (tokens `<|video_pad|>` presentes en la plantilla de chat).
- Capacidades de agente en entornos Android y computer-use.
- Idiomas: inglés únicamente; no hay soporte multilingüe declarado.

## Casos de uso

- Automatización de tareas en Android: el modelo puede recibir capturas de pantalla y generar acciones sobre la interfaz; encaja por su ajuste específico para AndroidWorld y su formato GGUF ejecutable en hardware local.
- Agente de escritorio (computer-use) en flujos de soporte: interpretar una captura y decidir clic, escritura o navegación con tool calling para invocar funciones del sistema.
- Asistente de accesibilidad por voz: integrado con un motor TTS, el modelo traduce pantallas a instrucciones en inglés para usuarios con discapacidad visual.
- QA sobre interfaces de aplicaciones en desarrollo: analizar capturas de pantalla de builds y verificar cumplimiento de flujos (por ejemplo, detectar elementos mal colocados o errores de localización).
- Prototipado en portátiles con GPU de consumo: la cuantización Q4_K_M permite ejecutar el modelo con Ollama o llama.cpp sin infraestructura cloud, útil para validar agentes rápido.
- Automatización de pruebas E2E móviles: combinar el modelo con emuladores Android en CI para planificar y ejecutar pasos sobre la UI a partir de capturas.
- Análisis de contenido visual con preguntas en inglés: aprovechar la entrada imagen-texto para describir pantallas o extraer datos de formularios en lotes locales.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card de microsoft/Sico-GUI-4B (referencia pre-cuantización) y miden tasa de éxito en AndroidWorld:

| Modelo | Qwen3.5 (base) | Sico-GUI | Δ |
|:---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se publican en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks del modelo base ni de las versiones cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,5-4,5 GB con Q4_K_M; 4,5-5,5 GB con Q5_K_M; 5,5-6,5 GB con Q6_K; y más de 10 GB para la suma del repositorio completo si se carga todo en memoria junto al `mmproj`. Estimaciones basadas en los 4,2B parámetros; el valor exacto no se documenta.
- GPU recomendadas: NVIDIA con ≥8 GB (RTX 3060 8GB, RTX 4060 Ti, RTX 4090); A100 y H100 también compatibles, sobredimensionadas para este tamaño.
- En GPU de consumo: cabe en tarjetas desde ~6 GB con Q4_K_M y desde ~8 GB con Q6_K; útil en portátiles gaming y mini-PC con VRAM compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos listados en la model card). El repositorio indica compatibilidad con endpoints Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AndroidWorld (success rate) | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|---|
| Sico-GUI-4B (este) | 4,2B | No disponible | 54,3 | MIT | Sí (Q4_K_M, Q5_K_M, Q6_K) |
| Sico-GUI-2B | No disponible | No disponible | 41,1 | No disponible | No disponible |
| Sico-GUI-9B | No disponible | No disponible | 61,5 | No disponible | No disponible |
| Qwen3.5-4B (base) | No disponible | No disponible | 37,4 | No disponible | No disponible |

No se dispone de datos de otros modelos de agentes GUI comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado en inglés según la metadata (`language: en`); el rendimiento en castellano u otros idiomas no está garantizado.
- No se han publicado datos de contexto máximo; si el agente requiere historiales largos de capturas, conviene validar el comportamiento.
- Riesgo de alucinación en descripciones de interfaces o decisiones de acción no presentes en la pantalla; en automatización real requiere verificación posterior.
- La cuantización Q4_K_M introduce pérdida de precisión; para tareas sensibles a detalles finos de UI conviene usar Q6_K y validar tasas de éxito.
- La model card original de Microsoft y los detalles de entrenamiento del ajuste GUI no están disponibles en los datos recibidos; posibles sesgos específicos de los datos de entrenamiento de AndroidWorld no documentados.
- Licencia MIT permitida para uso comercial, pero la responsabilidad de cumplir con las licencias de componentes subyacentes (Qwen3.5, dependencias de llama.cpp) recae en el usuario.
- Requiere el proyector multimodal (`mmproj`) junto al GGUF para procesar imágenes; sin él, solo funciona en modalidad texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Linaje Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variantes iQuant: https://huggingface.co/ggufvault/Sico-GUI-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
