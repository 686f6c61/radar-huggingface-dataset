# aura-7b/aura-7b

## Resumen

Aura-7B es una distribución rebranded del modelo base Qwen2.5-7B de Alibaba Qwen, publicada por el usuario "aura-7b" bajo el paraguas del proyecto Aura by Froge. No se trata de un modelo fundacional nuevo: el repositorio empaqueta el checkpoint base pretrained de Qwen2.5-7B con documentación propia de Aura. El autor lo declara explícitamente en la model card, de modo que la autoría de los pesos corresponde a Qwen y no a Froge.

El modelo es un transformer causal decoder-only de 7.615.616.512 parámetros totales (6.530 millones no-embedding), con 28 capas, hidden size de 3.584 y atención con 28 cabezas de consulta frente a 4 cabezas clave/valor (GQA). El vocabulario alcanza 152.064 tokens y la configuración admite hasta 131.072 posiciones, aunque el contexto usable real depende del runtime y de la memoria disponible.

Es relevante ahora porque permite disponer de los pesos base de Qwen2.5-7B bajo licencia Apache 2.0 en un repositorio con instrucciones de despliegue local (Transformers, Ollama) y una ruta de fine-tuning mediante adaptadores LoRA que, según el autor, se distribuyen por separado y no están incluidos aquí. Conviene tener presente que el checkpoint alojado es el modelo base, no un asistente conversacional afinado por instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (qwen2), transformer decoder-only causal |
| Parámetros totales | 7.615.616.512 (7,61 mil millones); 6,53 mil millones no-embedding |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 posiciones configuradas; contexto usable según runtime y memoria |
| Tipos de cuantización | no disponible (el checkpoint local está en bfloat16; el ecosistema Qwen2.5 admite GGUF/AWQ/GPTQ vía terceros, no confirmado en este repo) |
| Idiomas soportados | inglés (declarado); tags mencionan en, hi, zh y multilingual, sin detalle oficial |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (cuatro shards, 15.231.271.888 bytes, ~14,19 GiB) en bfloat16 |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B: un transformer causal decoder-only con 28 capas, hidden size de 3.584, tamaño intermedio de 18.944, activación SiLU y atención con grouped-query attention (28 cabezas Q y 4 cabezas KV). El vocabulario de 152.064 tokens y la ventana configurada de 131.072 posiciones provienen del `config.json` local y de la model card upstream de Qwen2.5-7B.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni sobre fases de RLHF, DPO o SFT en la información proporcionada. El autor indica que los adaptadores LoRA de Aura se entrenan por separado en notebooks de Colab y se guardan en Google Drive, pero no se incluyen en este repositorio ni se aplican en los ejemplos. El modelo `aura:7b` de Ollama es un wrapper de nombre y system prompt sobre `qwen2.5:7b`, y el Modelfile actual no carga el adaptador. No se documentan innovaciones técnicas adicionales más allá de las propias de Qwen2.5.

## Capacidades

- Generación de texto autoregresiva y continuación de texto; es un modelo base, no un asistente instruido.
- Razonamiento, código y matemáticas: los tags del repositorio los declaran, heredados de las capacidades de Qwen2.5-7B.
- Soporte multilingüe parcial: inglés declarado; los tags citan hindi, chino y "multilingual" sin especificación oficial.
- Tool calling / function calling: no confirmado en la información disponible para este checkpoint base.
- Soporte de agentes y razonamiento multi-paso: no confirmado; requiere post-entrenamiento o adaptadores no incluidos.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Conversación multi-turno: limitada, al no ser un modelo instruction-tuned; el autor advierte que puede no seguir instrucciones de estilo chat de forma fiable.

## Casos de uso

- Fine-tuning supervisado sobre dominio propio: al ser un checkpoint base Apache 2.0, sirve como punto de partida para SFT o LoRA en tareas verticales (legal, sanitario, atención al cliente), aprovechando sus 7,61 mil millones de parámetros y su tokenizer de 152.064 tokens.
- Generación y continuación de texto técnico: útil para completar documentación, redactar borradores o generar descripciones largas, dado que el modelo está entrenado para predecir el siguiente token y no para obedecer instrucciones.
- Investigación en evaluación de modelos base: permite reproducir experimentos de perplexity, ablaciones de contexto largo (hasta 131.072 posiciones configuradas) o comparativas frente a Qwen2.5-7B upstream sin depender de un servicio externo.
- Destilación y generación de datos sintéticos: se puede emplear para producir corpus de entrenamiento a gran escala en inglés, filtrando después la calidad, ya que el coste por token en local es bajo frente a APIs propietarias.
- Despliegue local con Ollama o llama.cpp: el autor documenta una ruta con `qwen2.5:7b` en Ollama y pesos SafeTensors para Transformers, adecuada para prototipos en estaciones de trabajo sin GPU de datacenter.
- Base para adaptadores LoRA específicos: el flujo descrito en la model card (entrenamiento en Colab, guardado del adaptador en Drive) encaja con equipos pequeños que quieran especializar el modelo sin reentrenar los 7,61 mil millones de parámetros.
- Evaluación de licencias y compliance: al ser Apache 2.0 con atribución a Qwen, es apto para productos comerciales que requieran una licencia permisiva, siempre que se respete el aviso de licencia upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas propias; los únicos datos numéricos son los de configuración (7,61 mil millones de parámetros, 28 capas, 131.072 posiciones, 14,19 GiB en bfloat16).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 14,19 GiB solo para pesos, más overhead de activaciones y caché KV; con contexto largo la memoria crece de forma significativa.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8 GB de pesos, más overhead; en 4 bits, en torno a 4-5 GB de pesos, más overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bfloat16 con contexto amplio; RTX 4090 (24 GB) para bfloat16 con contexto moderado o cuantización.
- GPU de consumo: cabe en RTX 4090 y, con cuantización agresiva, en GPUs de 8-12 GB; el autor no publica cifras de latencia ni throughput.
- Opciones de despliegue: Transformers con `device_map="auto"` y `torch_dtype="auto"` (documentado), Ollama mediante `qwen2.5:7b` (wrapper, no los pesos locales), y potencialmente vLLM, TGI o llama.cpp, aunque no se documentan en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aura-7B | 7,61 mil millones | 131.072 configurados | Apache 2.0 | Hugging Face (96 descargas) | Rebranding del base Qwen2.5-7B; sin adaptadores incluidos |
| Qwen2.5-7B (upstream) | 7,61 mil millones | 131.072 | Apache 2.0 | Hugging Face, ecosistema amplio | Fuente original de los pesos; model card y tokenizer verificados |
| Qwen2.5-7B-Instruct | 7,61 mil millones | 131.072 | Apache 2.0 | Hugging Face | Variante instruction-tuned, apta para chat y tool calling |
| Llama 3.1 8B | 8,03 mil millones | 131.072 | Llama 3.1 Community License | Hugging Face | Licencia con restricciones de uso comercial y de marca |

No se dispone de datos de rendimiento comparativo en la información proporcionada para cuantificar diferencias de calidad entre estas opciones.

## Limitaciones y advertencias

- El repositorio es un rebranding: no aporta pesos nuevos ni entrenamiento propio; la autoría y la licencia efectiva remiten a Qwen/Qwen2.5-7B.
- Es un modelo base, no un asistente: puede no seguir instrucciones de chat de forma fiable y no incluye los adaptadores LoRA de Aura.
- El `tokenizer.json` local falló el parseo JSON según el propio autor; debe sustituirse por una revisión verificada del upstream antes de usarlo en producción.
- Los shards SafeTensors locales no son un modelo de Ollama; `aura:7b` en Ollama descarga su propio `qwen2.5:7b` y no carga estos pesos ni el adaptador.
- Riesgo de alucinación inherente a un modelo base sin alineamiento; no se documentan evaluaciones de sesgo ni de seguridad.
- Idiomas: solo el inglés está declarado formalmente; el resto de tags (hindi, chino, multilingual) no están respaldados por documentación detallada.
- Contexto: aunque la configuración admite 131.072 posiciones, el uso real depende de memoria y runtime; no hay garantías de calidad en ventanas extremas.
- Licencia Apache 2.0 permisiva para uso comercial, pero debe conservarse la atribución y el enlace a la licencia upstream de Qwen.
- Repositorio con muy baja tracción (96 descargas, 1 like) y creado en noviembre de 2026: no hay garantía de mantenimiento ni de integridad futura de los archivos.
- No se documentan cifras de latencia, throughput ni benchmarks; cualquier estimación de rendimiento en producción debe medirse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aura-7b/aura-7b
- Modelo upstream Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Licencia upstream: https://huggingface.co/Qwen/Qwen2.5-7B/blob/main/LICENSE
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2407.10671
- Model card PDF de Aura by Froge (en el propio repositorio): ./Aura_by_Froge_Model_Card.pdf
- Modelfile de Ollama (en el propio repositorio): ./Modelfile
