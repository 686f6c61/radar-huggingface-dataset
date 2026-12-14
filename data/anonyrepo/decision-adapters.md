# AnonyRepo/decision-adapters

## Resumen

decision-adapters es un conjunto de adaptadores LoRA (r=16, alpha=32) más una cabeza de puntero (pointer head) entrenados sobre el modelo base Qwen/Qwen3.5-4B-Base. Lo publica el usuario AnonyRepo como parte de una colección denominada "decision" y su función no es la generación de texto libre, sino la selección de la siguiente acción a partir de una lista de candidatas que le proporciona un harness externo. Es decir, se trata de un componente para agentes o sistemas de decisión secuencial, no de un navegador ni de un agente autónomo por sí mismo.

El repositorio incluye varias variantes entrenadas con distintas semillas: el modelo de decisión principal (3 semillas), una línea base entrenada con datos públicos (2 semillas) y una ablación sin la corrección "nofix" (2 semillas). Cada subdirectorio contiene los pesos del adaptador, la cabeza de puntero en formato PyTorch, la configuración del adaptador, métricas de desarrollo e hiperparámetros de entrenamiento.

La relevancia de esta publicación es acotada: se trata de un artefacto de investigación anonimizado, con cero descargas y cero likes en el momento de la consulta, licencia "other" sin texto visible y ausencia de model card sustantiva más allá de la descripción de estructura. No se redistribuye el modelo base, que debe descargarse por separado desde su propia página.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen3.5-4B-Base) + pointer head |
| Parametros totales | no disponible (adaptadores LoRA r=16, alpha=32; el base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base, sin especificar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (texto de licencia no visible; el base tiene su propia licencia) |
| Formato de pesos | safetensors (adapter_model.safetensors) + head.pt (PyTorch) |

## Arquitectura y entrenamiento

El componente es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre Qwen/Qwen3.5-4B-Base, un transformer decoder-only de 4.000 millones de parámetros. Sobre la representación del modelo se añade una "pointer head" implementada en PyTorch (head.pt) que, según la descripción, selecciona la siguiente acción de una lista de candidatas proporcionada por un harness. No se detalla si la cabeza opera sobre logits de tokens, sobre embeddings de candidatas o mediante atención sobre la lista, ni se especifica la función de pérdida.

El entrenamiento se organiza en tres variantes con múltiples semillas: el modelo de decisión (decision-4b-seed0, seed1, seed2), una línea base entrenada con datos públicos (baseline-seed0, seed1) y una ablación sin la corrección "nofix" (ablation-nofix-seed0, seed1). Cada subdirectorio incluye metrics.json con métricas de desarrollo y training_config.json con hiperparámetros y recuentos de registros, pero estos ficheros no se han publicado en la información disponible. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o aprendizaje por refuerzo.

## Capacidades

- Selección de la siguiente acción a partir de una lista de candidatas proporcionada externamente por un harness.
- Integración como componente de decisión en pipelines de agentes, no como generador de texto autónomo.
- Entrenamiento multi-semilla, lo que permite estimar varianza entre ejecuciones.
- Variante de línea base entrenada con datos públicos para comparación controlada.
- Variante de ablación para análisis de la contribución de la corrección "nofix".
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio, modo thinking ni multilingüismo.

## Casos de uso

- Investigación en selección de acciones para agentes: el adaptador elige entre candidatas propuestas por un entorno simulado, lo que permite estudiar el comportamiento de políticas entrenadas sobre un LLM pequeño.
- Evaluación comparativa de líneas base: la variante baseline-seed permite contrastar el modelo de decisión frente a un entrenamiento con datos públicos en las mismas condiciones.
- Análisis de ablación: la variante ablation-nofix-seed sirve para medir el impacto de la corrección "nofix" en el rendimiento de decisión.
- Reproducibilidad de experimentos: al incluir tres semillas del modelo principal, facilita la estimación de intervalos de confianza en métricas de decisión.
- Prototipado de harness de decisión: sirve como pieza intercambiable en un sistema que ya gestione la lista de candidatas y el bucle de interacción.
- Estudio de eficiencia de PEFT: al ser un LoRA de rango 16 sobre un base de 4B, permite analizar el coste/beneficio de adaptar modelos pequeños en lugar de entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye ficheros metrics.json por variante, pero su contenido no se ha facilitado.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; un base de 4B en fp16 requiere aproximadamente 8 GB solo para pesos, más el adaptador LoRA (0,9 GB de repositorio) y la cabeza de puntero.
- GPU recomendadas: no disponible; por tamaño del base, cabría en GPUs consumer de 16 GB o más (RTX 4080, RTX 4090) en fp16, y en 8-12 GB con cuantización de 8 o 4 bits del base.
- Cabe en GPU consumer: probablemente sí, en función de la cuantización aplicada al base; no confirmado por el autor.
- Opciones de despliegue: PEFT con transformers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la presencia de una cabeza de puntero personalizada complica el uso con servidores de inferencia estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decision-adapters (este) | LoRA sobre base 4B | no disponible | Adaptador de decisión + pointer head | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | LLM decoder-only | la del autor del base | Público |
| Alternativas de adaptadores de decisión | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores de decisión con pointer head sobre LLM) en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no es un agente autónomo ni un navegador: requiere un harness externo que le proporcione la lista de acciones candidatas.
- La licencia es "other" y el texto no está visible en la información disponible; es imprescindible consultar el fichero de licencia antes de cualquier uso comercial.
- El modelo base Qwen/Qwen3.5-4B-Base no se redistribuye y está sujeto a su propia licencia, que puede imponer restricciones adicionales.
- Publicación anonimizada: no hay autor identificable, ni paper, ni documentación de metodología, lo que dificulta la reproducibilidad y la evaluación independiente.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.
- No se documentan sesgos, riesgo de alucinación ni comportamiento en dominios fuera del de decisión; al ser un adaptador especializado, su uso fuera de ese contexto no está respaldado.
- No hay información sobre idiomas soportados ni sobre el contexto máximo efectivo tras el adaptador.
- Los ficheros metrics.json y training_config.json existen en el repositorio pero su contenido no se ha publicado en la información disponible, por lo que no se pueden verificar los resultados declarados.

## Enlaces

- Hugging Face: https://huggingface.co/AnonyRepo/decision-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Código: no disponible (la model card referencia un marcador anonimizado `<ANON_CODE_URL>` sin URL real)
