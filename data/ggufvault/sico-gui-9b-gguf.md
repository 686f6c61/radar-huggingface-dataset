# ggufvault/Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal microsoft/Sico-GUI-9B, un vision-language model orientado a la automatización de interfaces gráficas (GUI agents) en dispositivos móviles y entornos de escritorio. El repo lo publica ggufvault y ofrece conversiones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para ejecutarse en runtimes locales como Ollama, LM Studio, Jan, Open WebUI o llama.cpp.

El modelo base deriva de la línea Qwen3.5 (arquitectura Qwen3_5ForConditionalGeneration, 9,41B parámetros según la model card, 8.953.803.264 parámetros según los metadatos del Hub) y está especializado en tareas de computer use: interpretar capturas de pantalla, localizar elementos de la interfaz y emitir acciones o llamadas a herramientas. Su relevancia actual radica en que permite desplegar un agente GUI multimodal de casi 9B en hardware de consumo mediante cuantización de 4 bits, sin depender de APIs en la nube.

La licencia es MIT y el idioma declarado es únicamente inglés. El repositorio ocupa 32,0 GB e incluye los archivos mmproj necesarios para el pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 9,41B (model card); 8.953.803.264 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); los iQuants (IQ4_NL, IQ4_XS, IQ3_M) estan en un repo separado |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (con mmproj para vision), compatible con transformers/llama.cpp |
| Modelo base | microsoft/Sico-GUI-9B (linaje: Qwen/Qwen3.5-9B) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Corpus de calibracion | bartowski_v6 Hybrid (chat + tool + code + CoT) |
| Tamano del repo | 32,0 GB |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, un transformer multimodal con encoder de visión que acepta entradas de imagen y vídeo (la plantilla Jinja define los tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`). El pipeline declarado es image-text-to-text y se distribuye con archivos mmproj para proyectar las representaciones visuales al espacio del modelo de lenguaje.

El modelo base, microsoft/Sico-GUI-9B, se presenta como un especializado en agentes GUI para Android y computer use, entrenado sobre la línea Qwen3.5-9B. La model card incluye gráficos de tasa de éxito en AndroidWorld por ronda de entrenamiento, lo que sugiere un entrenamiento iterativo o por rondas (loop1_7). Esta versión GGUF no reentrena pesos: aplica cuantización estática K-Quant mediante llama.cpp sobre el modelo original. La calibración usa el corpus bartowski_v6 Hybrid, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, una mezcla estratificada de chat multiturno, tool calling, razonamiento matemático y código.

## Capacidades

- Generación de texto e interacción conversacional multiturno con plantilla ChatML.
- Comprensión de imágenes (image-text-to-text) orientada a capturas de pantalla y elementos de interfaz.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON, según la plantilla documentada.
- Capacidades de agente GUI: localización de elementos, emisión de acciones para automatización de Android y computer use.
- Compatibilidad con modo thinking (la plantilla se describe como Thinking-Ready; no se detalla el formato de etiquetas think).
- Soporte de entrada de vídeo en la plantilla de chat, aunque el pipeline declarado es image-text-to-text.
- Capacidad multilingüe limitada al inglés según el campo language.
- Ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Casos de uso

- Automatización de pruebas en Android: el modelo puede recibir capturas de pantalla de la app y emitir acciones (toques, desplazamientos, texto) para validar flujos de usuario en pipelines de QA, aprovechando su especialización Sico-GUI y su rendimiento declarado de 61,5 en AndroidWorld.
- Agentes de computer use en escritorio: interpretación de la pantalla y generación de llamadas a herramientas que controlan el ratón y el teclado en entornos controlados, usando el formato `<tool_call>` de la plantilla.
- Asistente de accesibilidad local: descripción e interpretación de la interfaz en tiempo real en dispositivos con recursos limitados, ejecutando la cuantización Q4_K_M en local sin envío de capturas a la nube.
- Automatización RPA asistida por visión: sustitución de selectores frágiles por comprensión visual de la interfaz en flujos empresariales, integrándolo vía llama.cpp u Ollama como servicio local.
- Etiquetado y análisis de capturas de pantalla: clasificación y descripción estructurada de pantallas de aplicaciones para estudios de usabilidad o generación de datos de entrenamiento de agentes.
- Prototipado de agentes multimodales en LM Studio o Jan: evaluación rápida de flujos de razonamiento visual y tool calling sin infraestructura GPU dedicada, gracias a las variantes Q4_K_M y Q5_K_M.
- Integración en chats con imagen mediante plantilla ChatML en Open WebUI, para consultas sobre capturas con soporte de herramientas.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (cifras de referencia previas a la cuantización), tasa de éxito en AndroidWorld:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Δ |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| **Sico-GUI-9B** | **45,4** | **61,5** | **+16,1** |

No se han publicado resultados de benchmarks propios de las versiones cuantizadas GGUF en la información disponible. Tampoco se aportan cifras de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, aproximada por tamaño y cuantización): Q8_0 en torno a 9-10 GB; Q6_K en torno a 7-8 GB; Q5_K_M en torno a 6,5-7 GB; Q4_K_M en torno a 5-6 GB. Hay que sumar el mmproj de visión y el contexto KV, que dependen de la longitud de contexto efectiva (no disponible).
- GPU recomendadas: para Q8_0, GPU con 12-16 GB o superiores (RTX 4070 Ti Super, RTX 4080, RTX 4090, A100, H100). Para Q4_K_M y Q5_K_M, GPU de 8 GB en adelante.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB (Q4_K_M, Q5_K_M con contexto moderado) y de 12-16 GB con Q6_K/Q8_0; en Apple Silicon con memoria unificada de 16 GB o más.
- Opciones de despliegue: llama.cpp (los tags y la plantilla con --jinja están preparados), Ollama, LM Studio, Jan, Open WebUI; los archivos GGUF no se ejecutan con vLLM o TGI en su forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B-GGUF | 9,41B | no disponible | 61,5 en AndroidWorld (modelo base) | MIT | GGUF Q4-Q8 en este repo |
| microsoft/Sico-GUI-9B | 9,41B | no disponible | 61,5 en AndroidWorld | MIT | Pesos originales en HF |
| Sico-GUI-4B | ~4B | no disponible | 54,3 en AndroidWorld | MIT | Pesos originales en HF |
| Sico-GUI-2B | ~2B | no disponible | 41,1 en AndroidWorld | MIT | Pesos originales en HF |

No se dispone de datos de otros modelos comparables de agentes GUI (por ejemplo, alternativas de computer use) en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en la descripción de interfaces y en la selección de elementos: especialmente con cuantizaciones agresivas (Q4_K_M) en pantallas complejas.
- Las cuantizaciones estáticas Q4_K_M y Q5_K_M pueden degradar la precisión de localización visual respecto a los pesos originales; no hay benchmarks publicados de esta degradación.
- La longitud de contexto no está documentada, lo que dificulta planificar sesiones de agente con historial largo de capturas.
- Licencia MIT: permite uso comercial, pero el modelo base declara su propia licencia (MIT según la card); conviene verificar la atribución del modelo base microsoft/Sico-GUI-9B y de Qwen3.5-9B en producción.
- Diseñado para agentes GUI: puede no rendir a la altura de modelos generalistas en código, matemáticas o razonamiento fuera del dominio de interfaz, aunque la calibración incluyera datos de código y GSM8K.
- El repo de 32 GB contiene múltiples cuantizaciones; es necesario descargar solo la variante y su mmproj correspondiente para cada despliegue.
- No se especifican detalles de entrenamiento (número de tokens, RLHF/DPO), por lo que el comportamiento en dominios no vistos no puede caracterizarse.
- los iQuants (IQ4_NL, IQ4_XS, IQ3_M) están en un repositorio separado (ggufvault/Sico-GUI-9B-i1-GGUF) y no en este.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sico-GUI-9B-GGUF
- Autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Linaje Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de iQuants: https://huggingface.co/ggufvault/Sico-GUI-9B-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Gráfico de AndroidWorld (modelo base): https://huggingface.co/microsoft/Sico-GUI-9B/resolve/main/assets/tsr_loop1_7.png
- Recursos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets
