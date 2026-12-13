# eightman999/j-eucalyptus-v5-1.5b-ja

## Resumen

J-Eucalyptus v5 Base (Wisteria) 1.5B es un modelo de lenguaje decoder-only entrenado principalmente en japones por el autor independiente eightman999, publicado bajo licencia Apache 2.0. Se trata de un checkpoint de preentrenamiento (base model), no de un modelo de chat: corresponde al estado final de la etapa de anillado (annealing) Stage 2 de la serie v5, y sirve como base sobre la que se aplicara un ajuste de instrucciones (Stage 3 SFT) que dara lugar al futuro v5.0.

La arquitectura es una variante hibrida de la familia Qwen3Next: combina atencion lineal Gated DeltaNet con atencion completa en una proporcion 3:1, incorpora una capa MoE con 8 expertos (top-2, con experto compartido) y anade un bloque de bucle propietario que replica las capas 12 a 15 y las aplica de forma iterativa con R=2. El modelo tiene 1.462.546.208 parametros (aproximadamente 1,46B) en bf16, 24 capas y un vocabulario de 61.184 tokens SentencePiece unigram.

Su relevancia es fundamentalmente de investigacion: documenta con transparencia el estado intermedio de un pipeline de preentrenamiento en japones, con metricas de loss por dominio y una evaluacion cualitativa que expone los defectos tipicos de un base model (repeticiones, fragmentos no japoneses, ausencia total de seguimiento de instrucciones). No es adecuado para uso en produccion ni para conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Qwen3Next: Gated DeltaNet (atencion lineal) 3 : atencion completa 1, con MoE y bloque de bucle |
| Parametros totales | 1.462.546.208 (1,46B, bf16, 444 tensores) |
| Parametros activos | 8 expertos, top-2, con experto compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 4.096 tokens en entrenamiento; limite de posicion 8.192 tokens |
| Tipos de cuantizacion | no disponible (solo pesos bf16 publicados) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) y checkpoint PyTorch nativo (s2mc-weights.pt) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only hibrida: 24 capas con hidden size 1024, 16 cabezas de atencion y 4 cabezas KV (head_dim 256), combinando capas de atencion lineal Gated DeltaNet con capas de atencion completa en patron 3:1. Sobre esta base se anade una capa MoE de 8 expertos con enrutamiento top-2 y un experto compartido, y un bloque de bucle no estandar que duplica las capas 12 a 15 y las aplica R=2 veces. Esta extension no existe en la implementacion estandar de Qwen3Next, por lo que `AutoModelForCausalLM` no carga el modelo correctamente; es necesario usar el script `load_v5_base.py` incluido en el repositorio, que replica la definicion exacta del harness de entrenamiento. Las embeddings de entrada y salida estan atadas (tied).

El entrenamiento cubre aproximadamente 5,75B tokens en la etapa Stage 2 CPT, mas tres tramos de anillado Stage 2m de unos 786,6M tokens cada uno, con decaimiento de learning rate hasta cero en el paso 48.012. El corpus combina fuentes japonesas y multilingues: Wikipedia japonesa, llm-jp-corpus v3/v4, actas parlamentarias (kokkai), Aozora Bunko, Kanripo, FineWeb-2 y FineWeb-2-edu, HPLT2.0, PG19, codigo de GitHub (codeparrot), novelas web (Syosetu, Kakuyomu, Hameln, pixiv), dialogos (RealPersonaChat, JMultiWOZ, ReazonSpeech, OpenSubtitles) y datasets de instrucciones y function calling (Magicoder, OpenR1-Math, glaive-function-calling, hermes-function-calling, entre otros). El tokenizador es SentencePiece unigram (split2) con 46 tokens especiales congelados; solo se distribuye el fichero `.model`, sin `tokenizer.json`, porque las conversiones probadas fragmentaban el japones a nivel de byte.

## Capacidades

- Generacion de texto autoregresiva en japones, con capacidad de continuacion de texto narrativo y tecnico.
- Continuacion de codigo y texto tipo tutorial (el prompt de Python fue el mejor valorado en las pruebas cualitativas del autor).
- Capacidad matematica basica medida por loss en el panel de dominios (math: 3,2888).
- Capacidad de dialogo latente (loss de 4,9673 en el dominio dialogue), aunque sin ajuste de instrucciones.
- No soporta tool calling ni function calling de forma fiable: los datos de entrenamiento incluyen corpus de function calling, pero el modelo no ha pasado por SFT y no sigue instrucciones.
- No soporta modo thinking, vision ni audio.
- Multilingue limitado: el ingles muestra una loss baja (1,2185) por presencia en el corpus, pero no se garantiza calidad de generacion.
- No es un modelo de chat: no responde a instrucciones ni mantiene conversaciones coherentes.

## Casos de uso

- Investigacion sobre preentrenamiento en japones: sirve como punto de partida reproducible para estudiar el efecto del anillado, la mezcla de dominios y las arquitecturas hibridas con atencion lineal, dado que el autor publica losses por dominio y el checkpoint intermedio.
- Base para ajuste fino supervisado (SFT): es el uso previsto por el autor; permite entrenar un modelo de instrucciones propio sobre una base de 1,46B con contexto de 4.096 tokens.
- Experimentacion con arquitecturas hibridas y bucles: util para validar implementaciones de Gated DeltaNet, MoE y bloques recurrentes, ya que incluye el script de carga y las claves exactas del state dict.
- Generacion de texto narrativo en japones como continuacion de prompt: adecuado para experimentos de continuacion de relatos, asumiendo repeticiones y posibles fragmentos no japoneses.
- Estudio de tokenizadores SentencePiece en japones: el repositorio documenta el problema de fragmentacion byte a byte al convertir a `tokenizer.json`, lo que lo hace util como caso de prueba para pipelines de tokenizacion.
- Reproduccion de evaluaciones de loss por dominio: permite replicar el panel de 24 dominios del autor y comparar con otras mezclas de datos.
- Fine-tuning con datos propios de codigo o texto tecnico japones: la loss baja en code_ghclean_v2 (1,5424) sugiere una base razonable para dominios de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica un panel de loss por dominio sobre holdout propio, no comparable con benchmarks publicos:

| Metrica | Valor |
|---|---|
| agg128 (agregado, 24 dominios) | 4,8727 (objetivo 4,82, no alcanzado) |
| english | 1,2185 |
| code_ghclean_v2 | 1,5424 |
| math | 3,2888 |
| japanese_pd | 4,6776 |
| dialogue | 4,9673 |
| kokkai | 4,8116 (objetivo 4,70, no alcanzado) |
| kokkai_new | 4,2480 |
| aozora | 5,0567 |
| fineweb | 4,4709 |
| kanripo | 5,8460 |
| novel_ryoko | 4,9832 (objetivo 4,95, no alcanzado) |

De los 18 objetivos de recuperacion definidos en el diseno, se alcanzaron 11. En la comprobacion cualitativa con 5 prompts fijos (temp 0,8, top-p 0,95, seed 1234) el modelo mostro EOS prematuro en prompts narrativos, bucles de repeticion en prompts factuales, fragmentos en ingles en prompts de cuentos y seguimiento de instrucciones nulo en el prompt de reescritura.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3 GB solo para pesos, mas overhead de activaciones y cache; en la practica, unos 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: unos 1,5-2 GB; en 4 bits, alrededor de 1 GB, aunque no se distribuyen pesos cuantizados oficialmente.
- GPU recomendadas: el autor evaluo en una Tesla V100; cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 3070) deberia poder ejecutar el modelo en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: el modelo no es compatible con `AutoModelForCausalLM` de transformers ni con vLLM, llama.cpp u Ollama de forma directa, porque el bloque de bucle es una extension propietaria. El unico metodo soportado es el script `load_v5_base.py` incluido, que hace un forward completo sin cache.
- Latencia y throughput: no disponibles; el autor indica que la generacion es lenta por usar forward completo sin cache de clave-valor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| J-Eucalyptus v5 Base 1.5B | 1,46B | 4.096 (limite 8.192) | Apache 2.0 | Base model japones, arquitectura hibrida con bucle, sin benchmarks publicos |
| Qwen3 1.7B | 1,7B | 32.768 (ampliable) | Apache 2.0 | Arquitectura densa estandar, soporte nativo en transformers y vLLM, benchmarks publicos |
| Llm-jp-3 1.8B | 1,8B | 4.096-8.192 | Apache 2.0 | Base model japones de llm-jp, con evaluaciones publicas en llm-jp-eval |
| Sarashina2 1.4B | 1,4B | 4.096 | Apache 2.0 | Base model japones de SB Intuitions, compatible con transformers |

La comparacion con Qwen3 1.7B, llm-jp-3 1.8B y Sarashina2 1.4B es orientativa: no hay datos de benchmarks comparables en la informacion disponible, y J-Eucalyptus v5 se distingue por su arquitectura no estandar (atencion lineal, MoE y bucle) y por su incompatibilidad con los runners habituales.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no responde a preguntas, no ejecuta ordenes y no mantiene conversaciones.
- Genera repeticiones en bucle, se desvia del tema y puede insertar fragmentos en ingles u otros idiomas no japoneses.
- Riesgo alto de alucinacion y de afirmaciones factuales incorrectas; el autor no garantiza la exactitud del contenido generado.
- El corpus de entrenamiento incluye documentos web con contenido para adultos, por lo que el modelo puede producir texto de ese tipo.
- Incompatibilidad con `AutoModelForCausalLM`, vLLM, llama.cpp y Ollama: requiere el script propietario `load_v5_base.py`.
- No se distribuye `tokenizer.json`; la conversion automatica puede fragmentar el japones a nivel de byte.
- Contexto efectivo limitado a 4.096 tokens en entrenamiento, aunque el limite de posicion sea 8.192.
- La licencia Apache 2.0 permite uso comercial, pero el estado del modelo (base sin SFT) lo hace inadecuado para produccion sin un ajuste posterior.
- No se han publicado benchmarks estandar, por lo que no es posible comparar su calidad con modelos establecidos.

## Enlaces

- Hugging Face: https://huggingface.co/eightman999/j-eucalyptus-v5-1.5b-ja
- Repositorio del autor en Hugging Face: https://huggingface.co/eightman999
- Script de carga incluido en el repo: https://huggingface.co/eightman999/j-eucalyptus-v5-1.5b-ja/blob/main/load_v5_base.py
- Configuracion del modelo: https://huggingface.co/eightman999/j-eucalyptus-v5-1.5b-ja/blob/main/config.json
- Licencia Apache 2.0: https://huggingface.co/eightman999/j-eucalyptus-v5-1.5b-ja/blob/main/LICENSE
