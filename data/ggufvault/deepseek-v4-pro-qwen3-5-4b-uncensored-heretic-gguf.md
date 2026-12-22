# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF es un repositorio de cuantizaciones GGUF (Q8_0, Q6_K, Q5_K_M y Q4_K_M) publicadas por el usuario ggufvault a partir del modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic`, cuya línea de ascendencia se remonta a `Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B`. Se trata de un modelo de generación de texto de 4,54 mil millones de parámetros (4.326.350.848 según los metadatos del Hub) con arquitectura `Qwen3_5ForConditionalGeneration`, orientado a razonamiento, matemáticas y conversación multilingüe.

El modelo combina en su linaje etiquetas de destilación de DeepSeek, ajuste supervisado (SFT) y entrenamiento con MTP, junto con una variante "uncensored/heretic" que, según su denominación, elimina o relaja las restricciones de contenido del modelo original. La relevancia práctica del repositorio es que ofrece pesos listos para ejecutar en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de infraestructura GPU de datacenter.

El repositorio ocupa 14,6 GB e incluye plantilla de chat ChatML compatible con modo razonamiento y con llamada a herramientas, además de una variante separada con cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M). La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only; la plantilla incluye marcadores de visión, pero no se confirma que el modelo sea multimodal) |
| Parámetros totales | 4,54 B (4.326.350.848 según metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también disponible el modelo base en formato transformers/safetensors) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, un transformer decoder-only de la familia Qwen 3.5 con 4,54 B de parámetros. La plantilla Jinja2 embebida en el GGUF incluye macros para contenido con imagen y vídeo (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), lo que sugiere que la familia base contempla entradas multimodales, aunque la información disponible no confirma que este checkpoint concreto procese imágenes.

El linaje del modelo combina varias etapas según las etiquetas de la model card: destilación desde DeepSeek, ajuste supervisado (SFT), entrenamiento con MTP (multi-token prediction) y un proceso posterior de "uncensoring/heretic" aplicado por xtools-at sobre el modelo de Jackrong. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de RLHF o DPO. La cuantización se realizó con llama.cpp mediante K-Quants estáticos calibrados con el corpus `bartowski_v6` (mezcla de chat, tool calling, CoT matemático y código; 40 chunks de 512 tokens, unos 20.480 tokens de calibración).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo razonamiento (thinking-ready) con etiquetas think en la plantilla de chat.
- Razonamiento matemático y resolución de problemas tipo CoT (la calibración incluye gsm8k).
- Generación de código (la calibración incluye instrucciones de código Python).
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON de argumentos.
- Capacidades multilingües declaradas en inglés, chino, coreano, japonés, español y ruso.
- Compatibilidad con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Variante "uncensored/heretic" que, según su nombre, relaja las restricciones de contenido del modelo original.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con 4,54 B de parámetros y cuantización Q4_K_M, el modelo cabe en GPU de consumo y permite chat multi-turno privado sin salida de datos a la nube.
- Razonamiento matemático asistido: la calibración con gsm8k y el modo thinking lo hacen adecuado para resolver problemas paso a paso en entornos educativos o de análisis interno.
- Generación y revisión de código en local: la plantilla soporta tool calling y la calibración incluye instrucciones de Python, por lo que puede integrarse en asistentes de editor o scripts de automatización de tareas de programación.
- Agentes con llamada a herramientas: el formato `<tool_call>` con argumentos JSON permite conectar el modelo a APIs externas en flujos de automatización de bajo coste.
- Atención al cliente multilingüe: el soporte declarado de seis idiomas (incluido español) permite desplegar respuestas en varios mercados con un único modelo pequeño.
- Experimentación en investigación sobre alineación y censura: al tratarse de una variante "heretic", resulta útil para estudiar diferencias de comportamiento respecto al modelo base en tareas de evaluación de seguridad.
- Prototipado rápido con Ollama o LM Studio: la disponibilidad de GGUF en varios niveles de cuantización permite probar el modelo en portátiles y estaciones sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (4,54 B de parámetros): aproximadamente 5,5 GB en Q8_0, 4,5 GB en Q6_K, 3,8 GB en Q5_K_M y 3,2 GB en Q4_K_M, más overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q4_K_M/Q5_K_M (RTX 3060 Ti, RTX 4060, RTX 4070); 12-16 GB para Q8_0 con contexto amplio (RTX 4080, RTX 4090); A100/H100 solo si se requiere alto throughput por lotes.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con cuantizaciones Q4_K_M y Q5_K_M; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (GGUF, este) | 4,54 B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base de la familia) | ~4 B | no disponible | Apache 2.0 (según familia Qwen) | safetensors y GGUF en Hugging Face |
| Llama 3.2 3B Instruct | 3,2 B | 128 K | Llama 3.2 Community License | safetensors y GGUF |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | MIT | safetensors y GGUF |

La comparativa se limita a datos públicos de cada modelo; no se dispone de resultados de benchmarks del modelo evaluado para comparar rendimiento numérico.

## Limitaciones y advertencias

- La variante "uncensored/heretic" relaja las restricciones de contenido; no es adecuada para aplicaciones con requisitos de moderación o cumplimiento normativo sin filtros adicionales.
- Riesgo de alucinación propio de modelos de 4 B de parámetros, especialmente en tareas de conocimiento factual y contextos largos.
- No se dispone de longitud de contexto declarada; el rendimiento en ventanas grandes no está verificado.
- El soporte multilingüe se declara por etiquetas, pero no hay evaluación publicada de calidad por idioma.
- La licencia Apache 2.0 se hereda del modelo base, pero el proceso de "uncensoring" puede introducir sesgos o comportamientos no documentados que conviene auditar antes de producción.
- El repositorio es una cuantización de terceros (ggufvault); la responsabilidad sobre el modelo original recae en xtools-at y Jackrong.
- La plantilla incluye marcadores de visión, pero no se confirma que el checkpoint procese imágenes; no asumir capacidades multimodales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Linaje upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Variante iMatrix: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
