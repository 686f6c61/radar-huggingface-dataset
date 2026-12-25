# Fendrix-Studio/Stera-AI-Lite

## Resumen

Stera AI Lite (V16.0.2) es un modelo multimodal de lenguaje y visión publicado por Fendrix Studio, organización sin ánimo de lucro radicada en Francia, como un ajuste del modelo base Qwen/Qwen3-VL-4B-Instruct. Se distribuye principalmente en formato GGUF cuantizado (Q4_K_M) junto con un proyector de visión en F16, lo que facilita su ejecución local en equipos de consumo sin necesidad de infraestructura de servidor.

El modelo está orientado a generación de texto conversacional, código y comprensión de imágenes, con soporte declarado de tool calling y capacidades de agente. La versión actual se actualizó el 25 de diciembre de 2026 y acumula unas 4.250 descargas en el Hub, lo que indica una adopción moderada dentro de proyectos de inferencia local.

Es relevante porque ofrece un modelo vision-language de tamaño reducido (los pesos suman aproximadamente 1.720 millones de parámetros) bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales y despliegue en hardware modesto mediante llama.cpp, LM Studio u Ollama. La información técnica disponible en la model card es limitada en cuanto a datos de entrenamiento, longitud de contexto y benchmarks verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), derivada de Qwen/Qwen3-VL-4B-Instruct |
| Parametros totales | 1.720.574.976 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y F16 (proyector de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model-Stera_Lite_V16-Q4_K_M.gguf y mmproj-Stera_Lite_V16-f16.gguf) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal basado en Qwen3-VL-4B-Instruct, con un modelo de lenguaje principal y un proyector de visión separado (mmproj) que integra las representaciones de imagen en el espacio del lenguaje. El modelo se distribuye en dos ficheros GGUF: el modelo principal cuantizado en Q4_K_M y el proyector en F16, un esquema habitual en llama.cpp para modelos vision-language.

No se han publicado detalles sobre el proceso de entrenamiento: ni volumen de tokens, ni composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se especifica qué modificaciones concretas se aplicaron sobre el modelo base. La model card menciona una versión V16.0.2 con actualización del 25 de diciembre de 2026, pero sin información sobre hiperparámetros, número de pasos o metodología de evaluación.

## Capacidades

- Generación de texto conversacional multirrondo.
- Comprensión de imágenes y razonamiento visual mediante el proyector mmproj.
- Generación y comprensión de código.
- Soporte declarado de tool calling y function calling (etiqueta `endpoints_compatible` y capacidades de agente en la ficha).
- Capacidades de agente y razonamiento multi-paso (etiqueta `code` y descripción orientada a tareas agénticas).
- Formato de conversación compatible con endpoints tipo OpenAI (según el tag `endpoints_compatible`).
- No se ha documentado un modo de razonamiento explícito con etiquetas think, ni capacidades de audio.

## Casos de uso

- Asistente visual local: el modelo puede analizar capturas de pantalla, fotografías o diagramas e integrar el resultado en una conversación de texto, ejecutándose íntegramente en un portátil con GPU de gama media gracias a la cuantización Q4_K_M.
- Automatización de tareas agénticas en local: al estar etiquetado como compatible con endpoints y agente, puede integrarse en flujos que requieran encadenar tool calls y decisiones multi-paso sin depender de APIs externas.
- Generación de código en entornos con requisitos de privacidad: al poder ejecutarse localmente bajo Apache 2.0, encaja en pipelines de desarrollo donde el código no puede salir de la organización.
- Prototipado rápido de aplicaciones vision-language: los dos ficheros GGUF permiten probar el modelo en LM Studio o llama.cpp en minutos, útil para validar ideas antes de escalar a modelos mayores.
- Análisis de documentos escaneados y formularios: la combinación de visión y lenguaje permite extraer información de imágenes con texto incrustado y devolverla en formato estructurado.
- Chat conversacional multilingüe a nivel de consumidor: con ~1,7 mil millones de parámetros y cuantización 4-bit, puede ejecutarse en hardware de consumo para asistentes personales sin requisitos de red.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento "estimado" (no verificado formalmente) frente a modelos mucho mayores:

| Metrica | Stera-AI-Lite (2B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---|---|---|---|
| Agentic coding (DeepSWE 1.1) | 15.4 | 31.5 | 54.4 | 57.2 |
| Agentic coding (SWE-bench Pro) | 18.6 | 55.8 | 56.0 | 58.1 |
| Multilingual software engineering (SWE-bench Multilingual) | 24.1 | 75.8 | -- | 79.4 |
| Repo-level code generation (NL2Repo-Bench) | 16.3 | 41.1 | 54.2 | 50.8 |
| Long-horizon office work (CoWorkBench) | 22.7 | 65.1 | 45.1 | 71.3 |
| Professional job tasks (JobBench) | 16.2 | 27.6 | 41.3 | 39.8 |
| Frontier agentic tasks (Agents' Last Exam) | 14.5 | 33.6 | -- | 38.5 |
| Real-world tool use (Toolathlon Verified) | 25.9 | 50.6 | 70.3 | 73.1 |

Nota importante: los propios datos los califica el autor como "estimated comparative performance", por lo que deben tomarse como orientativos y no como resultados reproducibles en condiciones estándar. No hay datos publicados de MMLU, HumanEval, GSM8K ni de benchmarks de visión.

## Requisitos de hardware

- VRAM estimada en inferencia: alrededor de 1,0-1,3 GB para el modelo Q4_K_M y aproximadamente 300-600 MB adicionales para el proyector de visión F16, más overhead del contexto KV cache; en total, entre 2 y 4 GB según longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM permite carga cómoda (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en GPU de datacenter (A100, H100) se ejecuta con holgura, aunque sería sobredimensionada para este tamaño.
- Cabe en GPU de consumo: sí, incluso en portátiles con 6-8 GB de VRAM; también es viable en Apple Silicon (M1/M2/M3) mediante Metal.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), LM Studio (indicado por el autor), Ollama (compatible con GGUF y mmproj), y servidores compatibles con endpoints OpenAI como vLLM o TGI si se reempaqueta a safetensors (no disponible en el repo).
- Latencia y throughput estimados: no disponible; no se han publicado mediciones en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Stera AI Lite V16 | ~1,7B | No disponible | Si | Apache 2.0 | GGUF |
| Qwen3-VL-4B-Instruct | ~4B | No disponible en esta ficha | Si | Apache 2.0 (según base) | safetensors/GGUF |
| Gemma 3 4B | ~4B | 128K (según documentación pública del modelo original) | Si | Gemma Terms | safetensors/GGUF |
| Llava 1.5 7B | ~7B | 4K | Si | Apache 2.0 | safetensors/GGUF |

Nota: los datos de contexto y licencias de modelos comparables proceden del conocimiento general sobre dichos modelos y pueden variar según la versión concreta. Stera AI Lite es notablemente más pequeño que la mayoría de vision-language públicos y hereda el linaje de Qwen3-VL-4B-Instruct, pero el hecho de reducir parámetros sugiere una compresión/ajuste que debe verificarse empíricamente.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni análisis de seguridad; se recomienda evaluación propia antes de producción.
- Riesgo de alucinación presentes en modelos de tamaño pequeño (≈1,7B), particularmente en tareas agénticas y razonamiento multi-paso.
- No se especifica la longitud de contexto soportada ni la lista de idiomas; el soporte multilingüe debe verificarse por el usuario.
- Los benchmarks publicados son "estimados" por el autor, no verificados de forma independiente; las brechas frente a modelos de 32B o superiores son consistentemente grandes.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones heredadas del modelo base (Qwen3-VL-4B-Instruct) para confirmar compatibilidad con el uso previsto.
- El equipo desarrollador se describe como formado por personas menores de 17 años y organización sin ánimo de lucro; el soporte a largo plazo y la cadencia de actualizaciones no están garantizados.
- No se incluye información sobre cuantizaciones superiores (Q8, F16) ni sobre rendimiento en precisión completa.
- La aplicación "Stera AI" mencionada está marcada como "coming soon"; los métodos de despliegue actuales se limitan a LM Studio y llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Sitio de Fendrix Studio: https://fendrixstudio.netlify.app/
- Aplicación Stera AI (próximamente): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Vídeo demo Stera OS: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/Stera%20OS.mp4
