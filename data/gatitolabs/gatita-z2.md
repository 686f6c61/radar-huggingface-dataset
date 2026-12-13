# gatitolabs/gatita-z2

## Resumen

Gatita-Z2 es un modelo de lenguaje compacto de 4.319.009.280 parámetros (aproximadamente 4,3B) desarrollado por Gatito Labs, orientado a razonamiento creativo, generación de código y diseño de frontend. Se distribuye bajo licencia Apache 2.0 y está pensado para ofrecer "máxima inteligencia por token": combina una arquitectura compatible con `llama` de 36 capas con una ventana de contexto nativa de 256K tokens y tres niveles de razonamiento controlables (`none`, `low`, `max`).

El modelo se presenta como una alternativa ligera que cabe en GPUs de consumo (3,55 GB en cuantización Q6_K) y que prioriza la eficiencia de tokens: según la model card, promedia 193 tokens por tarea frente a los 1.545 de Qwen 3.5 (4B). Está entrenado sobre una base derivada de `unsloth/gemma-4-31B-it-unsloth-bnb-4bit`, aunque el resultado final es un modelo de 4,3B con arquitectura tipo llama.

Su relevancia actual radica en la combinación de contexto largo, modos de razonamiento conmutables y un consumo de recursos muy bajo, lo que lo hace adecuado para despliegues locales, agentes ligeros y aplicaciones de frontend donde la latencia y el coste por token son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compatible con `llama`, 36 capas |
| Parametros totales | 4.319.009.280 (aprox. 4,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K nativo) |
| Tipos de cuantizacion | GGUF: Q4_K_M (2,67 GB), Q5_K_M (3,10 GB), Q6_K (3,55 GB), Q8_0 (4,59 GB) |
| Idiomas soportados | en, es, fr, de, zh, ja, ko, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,7 GB) y GGUF |

## Arquitectura y entrenamiento

Gatita-Z2 emplea una arquitectura transformer de 36 capas compatible con el ecosistema `llama`, lo que facilita su integración con herramientas como llama.cpp, Ollama y TGI. El modelo parte de `unsloth/gemma-4-31B-it-unsloth-bnb-4bit` como base según los metadatos del repositorio, aunque el resultado publicado es un modelo de 4,3B parámetros, lo que sugiere un proceso de destilación o recorte sobre esa base.

Entre las innovaciones destacadas por el autor figuran el uso de un scratchpad de razonamiento conciso con etiquetas think, tres niveles de razonamiento conmutables por turno (sistema `reasoning: none|low|max` o prefijos `/no_think`, `/think max`), y un entrenamiento orientado a "anti-slop" en UI y copywriting. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno natural.
- Razonamiento con tres modos: `none` (respuesta directa), `low` (equilibrado, por defecto) y `max` (razonamiento multi-borrador con verificación).
- Generación de código con soporte para tests unitarios ejecutables en Python.
- Razonamiento matemático y lógico.
- Diseño de frontend y copywriting con criterios "anti-slop".
- Cumplimiento de instrucciones multi-restricción (tipo IFEval).
- Capacidades multilingües en ocho idiomas (en, es, fr, de, zh, ja, ko, pt).
- Conocimiento actualizado de 2025–2026 según el autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente implícito en el modo `max`, sin detalles técnicos.

## Casos de uso

- Asistentes de código en local: con 3,55 GB en Q6_K y soporte para tests unitarios, puede integrarse en editores o pipelines de CI/CD para generar y validar fragmentos de Python en máquinas sin GPU dedicada.
- Generación de componentes de frontend: su entrenamiento específico en UI y anti-slop lo hace adecuado para producir HTML/CSS/JS y copy de interfaz coherente en herramientas de prototipado.
- Chat multi-turno con contexto largo: la ventana de 256K permite mantener conversaciones extensas o analizar documentos largos sin truncar, útil en atención al cliente o asistentes documentales.
- Agentes ligeros en el borde: su bajo consumo y modos de razonamiento conmutables permiten desplegarlo en portátiles o dispositivos con 4–6 GB de VRAM para tareas de automatización.
- Respuestas instantáneas de baja latencia: el modo `:none` (96 tokens por tarea) encaja en autocompletado, clasificación o respuestas directas donde la velocidad prima.
- Razonamiento profundo bajo demanda: el modo `:max` permite activar verificación multi-borrador en tareas críticas (matemáticas, lógica) sin cambiar de modelo.
- Aplicaciones multilingües: soporte para ocho idiomas facilita despliegues en regiones con requisitos de localización.

## Benchmarks y rendimiento

Evaluación determinista (`temperature = 0.0`, `num_predict = 2048`) sobre 32 tareas no vistas, según la model card:

| Modelo | Tamano | Overall | Core 4-Pillar | Coding (Exec) | Math & Logic | UI & Craft | Constraints | 2025–26 | Avg Tok/Task |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Gatita-Z2 (`:latest`, Q6_K) | 3,55 GB | 56,7% | 61,5% | 62,5% | 75,0% | 58,3% | 50,0% | 37,5% | 193 |
| Gatita-Z2 (`:max`, Q6_K) | 3,55 GB | 58,3% | 63,5% | 62,5% | 75,0% | 66,7% | 50,0% | 37,5% | 204 |
| Gatita-Z2 (`:none`, Q6_K) | 3,55 GB | 35,8% | 38,5% | 37,5% | 50,0% | 50,0% | 16,7% | 25,0% | 96 |
| Gatita-Z1 (8B) | 4,50 GB | 53,3% | 60,4% | 75,0% | 50,0% | 66,7% | 50,0% | 25,0% | 281 |
| Qwen 3.5 (4B) | 3,30 GB | 50,0% | 56,2% | 87,5% | 37,5% | 50,0% | 50,0% | 25,0% | 1.545 |
| Gemma 4 (E4B) | 9,60 GB | 49,2% | 61,5% | 37,5% | 75,0% | 83,3% | 50,0% | 0,0% | 963 |
| Mistral (7B) | 4,40 GB | 48,3% | 57,3% | 62,5% | 50,0% | 83,3% | 33,3% | 12,5% | 264 |
| Llama 3.2 (3B) | 2,00 GB | 45,8% | 57,3% | 75,0% | 62,5% | 58,3% | 33,3% | 0,0% | 159 |
| Qwen 3 (4B) | 2,50 GB | 30,8% | 35,4% | 12,5% | 62,5% | 16,7% | 50,0% | 12,5% | 1.657 |
| Nanbeige 4.1 (3B) | 2,50 GB | 12,5% | 15,6% | 0,0% | 62,5% | 0,0% | 0,0% | 0,0% | 1.911 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores proceden de la evaluación propia del autor.

## Requisitos de hardware

- VRAM estimada: 2,67 GB (Q4_K_M), 3,10 GB (Q5_K_M), 3,55 GB (Q6_K), 4,59 GB (Q8_0).
- GPU recomendadas: cualquier GPU consumer con 4–8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); en A100/H100 sobra capacidad y se puede servir con alta concurrencia.
- Cabe en GPU consumer: sí, desde 4 GB de VRAM en Q4_K_M.
- Opciones de despliegue: Ollama (`gatitolabs/gatita-z2`, `:none`, `:max`), llama.cpp con GGUF, transformers con safetensors, TGI (tag `text-generation-inference`).
- Latencia y throughput: no disponibles de forma oficial; el autor reporta 193 tokens por tarea de media, lo que sugiere alta eficiencia en generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (bench autor) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gatita-Z2 | 4,3B | 256K | 58,3% (`:max`) | Apache 2.0 | HF + Ollama |
| Qwen 3.5 (4B) | ~4B | no disponible | 50,0% | no disponible | HF |
| Llama 3.2 (3B) | 3B | 128K | 45,8% | Llama 3.2 Community | HF |
| Gemma 4 (E4B) | ~4B efectivos | no disponible | 49,2% | Gemma Terms | HF |

Los datos de rendimiento proceden de la evaluación propia del autor y no de benchmarks estándar independientes, por lo que deben interpretarse con cautela.

## Limitaciones y advertencias

- Los benchmarks son propios del autor, sobre 32 tareas y sin validación externa; no sustituyen a MMLU, HumanEval o GSM8K.
- No se detalla la composición del dataset de entrenamiento ni si hubo RLHF/DPO, lo que dificulta evaluar sesgos.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en conocimiento factual de 2025–2026.
- El modo `:none` reduce drásticamente el rendimiento (35,8% overall), por lo que no es adecuado para tareas complejas.
- El contexto de 256K es nativo según el autor, pero no se aportan mediciones de rendimiento en ventanas largas (needle-in-a-haystack, etc.).
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar la procedencia de la base `gemma-4-31B` por posibles obligaciones derivadas de los términos de Gemma.
- El modelo tiene pocas descargas (245) y likes (2), por lo que la comunidad y el soporte son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/gatitolabs/gatita-z2
- Gatito Labs: https://gatito.tech
- Gatita Ask: https://gatita.tech
- Gatita Search: https://search.gatita.tech
- Gatita News: https://news.gatita.tech
- Gatita API: https://gatita.tech/api
- Repositorio de assets de benchmarks: https://github.com/gatitotech/gatita
