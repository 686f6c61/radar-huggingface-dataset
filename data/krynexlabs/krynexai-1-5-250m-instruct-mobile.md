# KrynexLabs/KrynexAI-1.5-250M-Instruct-Mobile

## Resumen

KrynexAI-1.5-250M-Instruct-Mobile es un modelo de lenguaje causal de tipo SLM (small language model) publicado por KrynexLabs. Se trata, según su propia model card, de una versión cuantizada y espejo del modelo SupraLabs/Supra2.1-Ultra, no de un entrenamiento nuevo: los pesos originales en safetensors pertenecen a SupraLabs y KrynexLabs añade artefactos GGUF (y ONNX en el futuro) para facilitar el despliegue. El modelo real contiene 229.688.064 parámetros según los safetensors, aunque el autor lo comercializa como "250M".

La arquitectura es un transformer tipo Llama con 32 capas, dimensión oculta 768, MLP SwiGLU con tamaño intermedio 1920, 12 cabezas de atención (dimensión 64) y 4 cabezas KV con GQA. Usa embeddings atados, vocabulario de 49.152 tokens, contexto de 2.048 tokens y precisión bfloat16. Está entrenado sobre unos 40.400 millones de tokens procedentes de FineWeb-Edu, DCLM-baseline y FineMath.

Su relevancia actual radica en el segmento edge/on-device: con menos de 230 millones de parámetros y pesos en bfloat16 de aproximadamente 0,46 GB, puede ejecutarse en dispositivos móviles, navegadores o CPUs modestas. La licencia Apache-2.0 y la disponibilidad de GGUF lo hacen atractivo para prototipos locales, aunque sus resultados en benchmarks son propios de un modelo de este tamaño y deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (decoder-only) |
| Parametros totales | 229.688.064 (denominado 250M por el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF (disponible); ONNX anunciado como proximo; bfloat16 en safetensors |
| Idiomas soportados | Ingles, frances, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama clasica: 32 capas decoder-only con atención multi-cabeza de 12 cabezas (dimensión por cabeza 64) y 4 cabezas KV mediante Grouped-Query Attention, lo que reduce el coste de memoria de la cache KV. El MLP usa SwiGLU con tamaño intermedio 1920, activación SiLU, embeddings atados entre entrada y salida, vocabulario de 49.152 tokens y RoPE con theta 10.000. La precisión de los pesos es bfloat16.

Según la model card, el entrenamiento original (atribuido a SupraLabs sobre Supra2.1-Ultra) consumió aproximadamente 40.400 millones de tokens y se realizó en una única GPU A100 SXM. Los datasets citados son HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0 y HuggingFaceTB/finemath. No se detalla en la información disponible la composición exacta por porcentajes, el uso de RLHF/DPO, ni innovaciones técnicas adicionales más allá del ajuste instructivo implícito en el nombre. KrynexLabs no aporta entrenamiento nuevo: su contribución es la cuantización y el espejo del repositorio original.

## Capacidades

- Generación de texto conversacional en inglés, francés y chino.
- Ajuste instructivo (sufijo "Instruct" en el nombre), orientado a diálogo multi-turno.
- Razonamiento básico y respuesta a preguntas de conocimiento general.
- Aritmética simple y tareas de sentido común de baja complejidad (ver benchmarks).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes ni razonamiento multi-paso.
- No dispone de visión, audio ni modo "thinking" declarado.
- Capacidad multilingüe limitada a los tres idiomas listados; sin garantías fuera de ellos.

## Casos de uso

- Asistentes conversacionales en el dispositivo: con 229M de parámetros y pesos bfloat16 de unos 0,46 GB, el modelo cabe en un móvil o en un navegador y puede gestionar diálogos cortos sin conexión, usando sus 2.048 tokens de contexto para turnos recientes.
- Autocompletado y sugerencias de texto en aplicaciones de escritorio: su baja latencia en CPU y su tamaño reducido permiten integrarlo como servicio local de generación de borradores o respuestas rápidas.
- Clasificación y etiquetado de texto ligero: puede usarse para categorizar correos, tickets o reseñas en inglés, francés o chino dentro de pipelines que no requieran alta precisión.
- Filtrado y moderación de contenido preliminar: como primera capa de cribado en dispositivos edge antes de escalar a un modelo mayor en la nube.
- Educación y demos interactivas: útil para enseñar conceptos de LLM, cuantización y despliegue local por su tamaño manejable y licencia permisiva.
- Prototipado rápido de productos de chat: permite validar flujos de conversación y UX antes de invertir en modelos de mayor escala, gracias a la licencia Apache-2.0 y a los artefactos GGUF listos para usar.
- Traducción asistida entre inglés, francés y chino en contextos de frases cortas, con revisión humana obligatoria por las limitaciones del modelo.

## Benchmarks y rendimiento

Datos publicados en la model card (0-shot):

| Benchmark | Shots | acc | acc_norm | Random |
|---|---|---|---|---|
| HellaSwag | 0 | 31,64 | 37,18 | 25,0 |
| PIQA | 0 | 65,78 | 64,91 | 50,0 |
| ARC-Easy | 0 | 57,11 | 50,46 | 25,0 |
| ARC-Challenge | 0 | 25,00 | 26,28 | 25,0 |
| Arithmark-v3 | 0 | 38,00 | 38,20 | No disponible |
| Open SLM Leaderboard II | - | 20,64 | - | - |

Los resultados son coherentes con un modelo de ~230M de parámetros: ARC-Challenge queda en el nivel del azar y HellaSwag mejora solo ligeramente la línea base. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 0,46 GB solo para pesos; con cache KV para 2.048 tokens y overhead de runtime, alrededor de 0,6-1 GB.
- VRAM estimada en cuantización GGUF de 4 bits: aproximadamente 0,15-0,3 GB, apto para dispositivos con memoria muy limitada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada; el modelo está pensado para CPU, móvil y edge.
- Cabe en GPU consumer, en iGPU y en CPU: es uno de sus principales atractivos.
- Opciones de despliegue: transformers (código de ejemplo en la model card), llama.cpp/Ollama mediante GGUF, text-generation-inference (tag declarado) y endpoints compatibles; ONNX anunciado.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera generación en tiempo real en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KrynexAI-1.5-250M-Instruct-Mobile | 229,7M | 2.048 | Apache-2.0 | HF (safetensors + GGUF) | Cuantizacion de Supra2.1-Ultra |
| SmolLM2-135M-Instruct | 135M | 8.192 | Apache-2.0 | HF | Menor, contexto mayor |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | Apache-2.0 | HF | Mayor, contexto y rendimiento superiores |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 | Apache-2.0 | HF | Mayor, mas costoso en edge |

No se dispone de comparaciones directas de benchmarks entre estos modelos en la información proporcionada; los datos de la tabla reflejan solo especificaciones publicas.

## Limitaciones y advertencias

- Rendimiento limitado por tamaño: ARC-Challenge al nivel del azar y HellaSwag cercano a la línea base indican escasa capacidad de razonamiento complejo.
- Riesgo alto de alucinación en preguntas factuales; no debe usarse como fuente de verdad sin verificación.
- Contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Cobertura multilingüe limitada a inglés, francés y chino; el rendimiento fuera de estos idiomas no está garantizado.
- No es un modelo nuevo: es una cuantización y espejo de SupraLabs/Supra2.1-Ultra; los pesos originales pertenecen a SupraLabs y la atribución debe mantenerse.
- La model card no documenta evaluación de sesgos, filtros de seguridad ni datos de alineación; en producción requiere capas de moderación propias.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base original.
- El nombre comercial "250M" no coincide con los 229,7M reales de los safetensors; tenerlo en cuenta para estimaciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.5-250M-Instruct-Mobile
- Modelo base original: https://huggingface.co/SupraLabs/Supra2.1-Ultra
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
