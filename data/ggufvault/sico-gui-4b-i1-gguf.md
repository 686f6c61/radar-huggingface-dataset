# ggufvault/Sico-GUI-4B-i1-GGUF

## Resumen

Sico-GUI-4B-i1-GGUF es la versión cuantizada en formato GGUF del modelo microsoft/Sico-GUI-4B, preparada por ggufvault para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base es un vision-language model de ~4.200 millones de parámetros (4,54B según la model card) diseñado como agente de interfaz gráfica (GUI agent) para Android y computer-use, construido sobre la línea Qwen3.5-4B y con arquitectura Qwen3_5ForConditionalGeneration.

La cuantización utiliza el esquema no lineal IQ4_XS con protección de tensores de salida y embeddings en Q8_0, calibrado sobre el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, código y chain-of-thought). El modelo está orientado a agentes móviles que interpretan capturas de pantalla y emiten acciones sobre la interfaz, con soporte de function calling mediante plantilla ChatML. Su relevancia radica en que permite ejecutar un agente visual de ~4B en hardware consumer, algo crítico para prototipado de automatización de dispositivos sin depender de APIs en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parámetros totales | 4.205.751.296 (~4,2B); 4,54B según model card |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (con Q8_0 en salida/embeddings) |
| Idiomas soportados | en |
| Licencia | mit |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de Qwen3.5-4B adaptado por Microsoft para tareas de control de GUI. La plantilla de chat Jinja2 embebida en el GGUF gestiona contenido multimodal con tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`, además de `<|video_pad|>`, lo que indica capacidad de procesar imágenes y potencialmente vídeo como entrada.

El proceso de cuantización de ggufvault emplea cuantización no lineal IQ (IQ4_XS) con perfil tensor-protected (`kaggle_27b_q8`), calibrada sobre un corpus híbrido bartowski_v6 que combina Bartowski `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. La model card no detalla el proceso de entrenamiento del modelo base (número de tokens, RLHF/DPO, datos de trayectorias GUI), por lo que no hay información disponible sobre esas fases.

## Capacidades

- Generación de texto conversacional con plantilla ChatML compatible con etiquetas think.
- Interpretación de imágenes y capturas de pantalla (vision-language) mediante tokens de visión.
- Soporte de tool calling / function calling con formato `<tool_call>` JSON.
- Capacidad de agente GUI: genera acciones sobre interfaces Android y computer-use.
- Razonamiento multi-paso orientado a tareas de automatización.
- Capacidades matemáticas (calibrado con GSM8K) y de generación de código (calibrado con Python-Instructions).
- Multilingüe limitado: solo inglés.

## Casos de uso

- **Automatización de pruebas en Android**: usar el modelo como agente que observa una captura de pantalla y emite acciones (tap, swipe, text) para recorrer flujos de aplicación en pipelines de testing continuo en dispositivos reales o emuladores.
- **Asistente personal de control del móvil**: integrado en un runtime local (Ollama o llama.cpp), el modelo interpreta la pantalla y propone acciones para automatizar tareas repetitivas del usuario, sin enviar capturas a la nube.
- **Generación de scripts de UI testing**: a partir de capturas y descripciones en lenguaje natural, el modelo puede producir secuencias de acciones reutilizables como plantillas de pruebas.
- **Prototipado de agentes computer-use en local**: por su tamaño (~4B) y formato GGUF, resulta adecuado para experimentar con arquitecturas de agentes visuales en un portátil o estación con GPU consumer antes de escalar a modelos mayores.
- **Telemetría y soporte de campo**: en escenarios con conectividad limitada, un agente local basado en este modelo puede diagnosticar el estado de una aplicación y sugerir pasos de resolución al técnico.
- **Automatización de workflows RPA ligeros**: combinado con function calling, el modelo puede orquestar herramientas externas (abrir apps, ejecutar APIs) a partir de la observación de la pantalla, en entornos con requisitos de privacidad elevados.

## Benchmarks y rendimiento

Los únicos benchmarks publicados provienen del modelo base (cifras pre-cuantización copiadas de microsoft/Sico-GUI-4B), medidos como tasa de éxito en AndroidWorld:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Δ |
|:---|---:|---:|---:|
| Sico-GUI-0.8B | 12.4 | 29.0 | +16.7 |
| Sico-GUI-2B | 12.1 | 41.1 | +29.0 |
| **Sico-GUI-4B** | **37.4** | **54.3** | **+17.0** |
| Sico-GUI-9B | 45.4 | 61.5 | +16.1 |

No se han publicado resultados de benchmarks específicos de la versión cuantizada IQ4_XS (evaluación de degradación por cuantización, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en IQ4_XS para 4,2B: aproximadamente 2,5-3 GB para los pesos, más overhead de contexto KV; con contexto moderado recomendar 4-6 GB totales.
- Cabe en GPU consumer: RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 (holgadísimo) y portátiles con iGPU recientes mediante offload.
- Para I+D con mayor contexto o batch: A100 40 GB o H100 son más que suficientes; L4 (24 GB) o A10 sirven con holgura.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card no cita vLLM ni TGI para esta variante GGUF.
- Latencia y throughput concretos no disponibles; por el tamaño y cuantización, cabría esperar decenas de tokens/s en GPU consumer, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Rendimiento (AndroidWorld) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sico-GUI-4B-i1-GGUF (cuantización IQ4_XS) | ~4,2B | Qwen3_5ForConditionalGeneration | no disponible | 54.3 (base 4B) | MIT | Hugging Face (GGUF) |
| microsoft/Sico-GUI-4B (original) | 4.54B | Qwen3_5ForConditionalGeneration | no disponible | 54.3 | MIT | Hugging Face |
| Sico-GUI-2B | no disponible | no disponible | no disponible | 41.1 | no disponible | Hugging Face |
| Sico-GUI-9B | no disponible | no disponible | no disponible | 61.5 | no disponible | Hugging Face |

Alternativas externas (otros GUI agents como ejemplos open source) no se detallan en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés (language: en); no hay declaración de cobertura en castellano ni otros idiomas.
- Modelo especializado en GUI/Android; fuera de ese dominio su rendimiento conversacional general probablemente sea inferior al de modelos de propósito general del mismo tamaño.
- La cuantización IQ4_XS introduce pérdida de precisión respecto al base fp16; no hay evaluación de degradación publicada, especialmente crítica en tareas de percepción visual de precisión.
- No se han publicado datos sobre alucinación, sesgos ni comportamiento en producción; se recomienda evaluación empírica antes de uso crítico.
- Licencia MIT: permisiva, sin restricciones de uso comercial conocidas, pero conviene revisar la licencia del modelo base microsoft/Sico-GUI-4B por si impone condiciones adicionales.
- El repo tiene 0 likes y 1643 descargas a la fecha de creación: comunidad pequeña, soporte y mantenimiento no verificados.
- La longitud de contexto no está declarada en la información; los despliegues con prompts largos (capturas + historial) deben validarse empíricamente.
- La cuantización i1-GGUF (imatrix) puede no ser compatible con todos los runtimes; se recomienda llama.cpp actualizado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sico-GUI-4B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Línea Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante con cuantizaciones estáticas K-Quants: https://huggingface.co/ggufvault/Sico-GUI-4B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
