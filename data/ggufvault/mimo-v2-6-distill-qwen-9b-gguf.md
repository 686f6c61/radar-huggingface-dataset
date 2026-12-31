# ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF

## Resumen
MiMo-V2.6-Distill-Qwen-9B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por ggufvault. El modelo original lo desarrolla Xiaomi (MiMo) y se construye sobre la arquitectura Qwen3_5ForConditionalGeneration (linaje Qwen/Qwen3.5-9B), con 9,41B de parámetros según la model card y 8.953.803.264 parámetros de pesos completos según los metadatos del Hub. El pipeline es image-text-to-text, por lo que acepta imágenes y texto como entrada y produce texto.

La versión GGUF está pensada para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Incluye cuantizaciones estáticas K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) y una proyección multimodal (mmproj) para el soporte de visión. Su relevancia ahora radica en que permite ejecutar un modelo de ~9B con capacidades de visión, tool calling y razonamiento agéntico en hardware de consumo, con licencia MIT.

El modelo base se presenta como un destilado con supervised fine-tuning orientado a código, uso de herramientas y flujos agénticos, con plantilla ChatML compatible con modo de razonamiento (etiquetas think).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con codificador de visión; el linaje es Qwen3.5) |
| Parametros totales | 9,41B (model card); 8.953.803.264 pesos en metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estático: Q8_0, Q6_K, Q5_K_M, Q4_K_M; iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repo separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con mmproj para visión; repo base en safetensors/transformers |
| Tamano del repo | 30,9 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 3.915 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Defaults de muestreo | temperature=0.6, top_p=0.95, top_k=20 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
La arquitectura es Qwen3_5ForConditionalGeneration, un transformer multimodal derivado de Qwen3.5-9B que incorpora un módulo de visión y, según la plantilla Jinja2 de la model card, también marcadores para audio y vídeo (`<|mimo_audio_start|>`, `<|video_pad|>`). El modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B se describe con las etiquetas distillation, supervised-fine-tuning, agentic, code y tool-use, lo que indica un proceso de destilación seguido de ajuste supervisado orientado a tareas agénticas y de programación.

La cuantización GGUF la realiza ggufvault con llama.cpp y método estático K-quants. El corpus de calibración es "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Los parámetros de calibración son `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens). No se dispone de datos sobre número de tokens de entrenamiento del modelo base, composición detallada del dataset ni si se aplicó RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento, con soporte de modo de razonamiento mediante etiquetas think en la plantilla ChatML.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el módulo mmproj.
- Soporte de tool calling / function calling, con formato `<tool_call>` y `<tools>` documentado en la model card.
- Capacidades agénticas y de razonamiento multi-paso (etiqueta agentic).
- Generación de código y matemáticas (etiquetas code y CoT; calibración con GSM8K y código Python).
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- La plantilla contempla marcadores para audio y vídeo, aunque no se confirma su disponibilidad efectiva en este modelo.
- Compatible con endpoints (etiqueta endpoints_compatible) y con conversaciones multi-turno.

## Casos de uso
- Asistente de código local: el modelo puede generar y revisar código en un entorno de desarrollo integrado mediante llama.cpp u Ollama, aprovechando su ajuste supervisado sobre instrucciones de código Python y su soporte de tool calling para invocar linters o ejecutar pruebas.
- Automatización agéntica con herramientas: gracias al formato `<tool_call>` y a las etiquetas agentic, puede orquestar llamadas a APIs y funciones en flujos multi-paso, por ejemplo para consultar bases de datos o gestionar tickets.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, puede extraer información de capturas, diagramas o formularios escaneados y resumirlos o responder preguntas sobre ellos.
- Atención al cliente con contexto multimodal: puede gestionar conversaciones multi-turno en las que el usuario adjunta imágenes (por ejemplo, capturas de error) y el modelo responde con pasos de resolución.
- Tutoría de matemáticas: su calibración con GSM8K y el modo de razonamiento permiten explicar problemas paso a paso en un asistente educativo local.
- Despliegue en estación de trabajo sin conexión: al estar en GGUF y con licencia MIT, es adecuado para entornos con requisitos de privacidad donde no se puede enviar datos a la nube, ejecutándose en LM Studio, Jan u Open WebUI.
- Prototipado de agentes de visión: investigadores pueden evaluar flujos de percepción visual y razonamiento en un modelo de ~9B antes de escalar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (según cuantización, aproximada por tamaño de pesos de 9,41B): Q8_0 en torno a 10-11 GB, Q6_K en torno a 8-9 GB, Q5_K_M en torno a 7-8 GB, Q4_K_M en torno a 6-7 GB; hay que sumar la memoria del mmproj para visión y el contexto KV.
- GPU recomendadas: para Q8_0, GPU con 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090); para Q4_K_M, GPU de 8 GB (RTX 3060 Ti, RTX 4060) puede ser suficiente en modo texto.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con cuantizaciones Q4_K_M o Q5_K_M; para Q8_0 se recomienda 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo base es compatible con transformers y endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-GGUF | 9,41B | no disponible | Sí (mmproj) | MIT | GGUF en HF |
| Qwen/Qwen3.5-9B (linaje declarado) | ~9B | no disponible | no disponible | no disponible | HF |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (base) | 9,41B | no disponible | Sí | MIT | HF |

No se dispone de datos de rendimiento comparativo ni de contexto para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación publicada en esta ficha.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados, lo que impide garantizar un rendimiento multilingüe.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; no obstante, conviene revisar las condiciones del modelo base XiaomiMiMo y del linaje Qwen.
- Caveats para producción: las cuantizaciones K-quants introducen pérdida de precisión frente al modelo en safetensors; la calibración se realizó con ~20.480 tokens, por lo que el impacto en dominios específicos no está medido.
- El soporte de audio y vídeo aparece en la plantilla, pero no se confirma su funcionamiento efectivo en este GGUF.
- El repo pesa 30,9 GB por incluir múltiples cuantizaciones; descargar solo el archivo necesario.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Linaje Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio iQuants: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
