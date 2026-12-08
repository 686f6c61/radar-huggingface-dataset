# iamtatsuki05/ModernBERT-JP-1B-settings

## Resumen

ModernBERT-JP-1B-settings es un repositorio de configuracion, no un modelo con pesos entrenados, publicado por iamtatsuki05 dentro del proyecto MIREI. Define una arquitectura ModernBERT (encoder) dimensionada para igualar el numero de parametros de sarashina2.2-1b y reutiliza el tokenizador de ese modelo, con un vocabulario de 102.400 entradas. Su funcion es servir de plantilla para instanciar la variante iamtatsuki05/ModernBERT-JP-1B-init, que se inicializa con pesos aleatorios.

El modelo se enmarca en un trabajo de investigacion sobre representaciones de frases (sentence embeddings) que compara arquitecturas encoder y decoder bajo condiciones controladas, presentado en NLP2026 y en el preprint arXiv 2611.41554. La relevancia practica es acotada: no es un modelo listo para produccion, sino un artefacto de configuracion reproducible para experimentacion con ModernBERT en japones.

La arquitectura es ModernBERT con codificacion posicional RoPE, dimension de embedding de 1792 y longitud maxima de secuencia de 8192 tokens. La licencia es MIT y el pipeline declarado es fill-mask, aunque al no contener pesos no ofrece capacidades de inferencia por si mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, masked language model) |
| Parametros totales | no disponible (dimensionado para igualar sarashina2.2-1b; recuento exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (repositorio solo de configuracion, sin pesos) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | no disponible (no contiene pesos; el modelo derivado se instancia via `from_config`) |

Otros datos tecnicos: dimension de embedding 1792, tokenizador SentencePiece con vocabulario de 102.400 entradas, codificacion posicional RoPE, requisitos de transformers>=4.51.0, accelerate>=1.6.0, sentencepiece>=0.2.0 y flash-attn>=2.7.3. Tamano del repositorio: 0.0 GB.

## Arquitectura y entrenamiento

La arquitectura es ModernBERT, un transformer encoder con mejoras de eficiencia respecto a BERT clasico (atencion con soporte de FlashAttention, RoPE en lugar de embeddings posicionales absolutos y contexto extendido). En este repositorio solo se define la configuracion: no hay pesos entrenados ni proceso de entrenamiento documentado. El modelo derivado ModernBERT-JP-1B-init se crea con pesos inicializados aleatoriamente mediante `AutoModelForMaskedLM.from_config(config)`.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO, ya que el repositorio no contiene un modelo entrenado. La innovacion tecnica del trabajo asociado (MIREI) es metodologica: analizar el rendimiento de sentence embeddings comparando arquitecturas encoder y decoder bajo condiciones identicas, segun los articulos citados en la model card.

## Capacidades

- No ofrece capacidades de inferencia: al no contener pesos, no genera texto, no razona ni resuelve tareas.
- Define la configuracion de un masked language model (fill-mask) para japones, que solo adquiere capacidad predictiva tras el entrenamiento del modelo derivado.
- Sirve como base reproducible para inicializar ModernBERT-JP-1B-init con el tokenizador de sarashina2.2.
- Soporte de contexto de hasta 8192 tokens a nivel de configuracion.
- No incluye tool calling, function calling, capacidades de agente, vision ni audio.
- Capacidad multilingue: limitada al japones por diseno del tokenizador y del dataset previsto.

## Casos de uso

- Reproducibilidad de experimentos: permite reconstruir exactamente la configuracion de ModernBERT-JP-1B para replicar resultados del trabajo MIREI sin depender de pesos publicados.
- Inicializacion de modelos derivados: se usa con `AutoConfig.from_pretrained` para crear ModernBERT-JP-1B-init y arrancar un preentrenamiento desde cero con una arquitectura fija.
- Investigacion en sentence embeddings: sirve para comparar encoders ModernBERT frente a decoders bajo condiciones controladas de tamano y tokenizador, tal como plantea el preprint asociado.
- Desarrollo de modelos japoneses de enmascaramiento: base para tareas de fill-mask en japones una vez entrenado el modelo derivado, por ejemplo correccion o completado de texto.
- Estudios de tokenizacion: al fijar un vocabulario de 102.400 entradas compatible con sarashina2.2, permite analizar el impacto del tokenizador en el rendimiento de encoders.
- Benchmarking de arquitecturas: util para medir coste y calidad de ModernBERT a escala 1B en japones frente a alternativas encoder, con contexto de 8192 tokens.
- Docencia y prototipado: ejemplo minimo de como instanciar un modelo desde configuracion sin descargar pesos, util en cursos de NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos entrenados y la model card no reporta metricas de MMLU, HumanEval, GSM8K ni de tareas de sentence embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable, ya que el repositorio no contiene pesos; el modelo derivado inicializado aleatoriamente ocupa memoria segun el recuento real de parametros (escala 1B), aproximadamente 2 GB en fp16 y 4 GB en fp32, sin contar activaciones.
- GPU recomendadas: no disponible para este repositorio; para el modelo derivado a escala 1B bastaria una GPU consumer moderna con suficiente VRAM, aunque no hay datos publicados de latencia.
- Cabe en GPU consumer: previsiblemente si para el modelo derivado a escala 1B en cuantizacion de 16 bits, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: instanciacion via transformers con accelerate y flash-attn; no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBERT-JP-1B-settings | escala 1B (recuento no publicado) | 8192 | Configuracion encoder ModernBERT | MIT | Hugging Face (solo config) |
| sbintuitions/sarashina2.2-1b | 1B (referencia de escala) | no disponible | Decoder LLM japones | no disponible | Hugging Face (con pesos) |
| ModernBERT base (original) | ~149M | 8192 | Encoder ModernBERT | no disponible | Hugging Face |

La comparacion con sarashina2.2-1b es directa en escala y tokenizador, pero no en arquitectura (decoder frente a encoder) ni en disponibilidad de pesos. Frente al ModernBERT original, este repositorio escala la arquitectura a ~1B y la adapta al japones, aunque sin pesos entrenados.

## Limitaciones y advertencias

- No es un modelo funcional: carece de pesos y no puede realizar inferencia ni producir predicciones utiles.
- Los pesos del modelo derivado se inicializan aleatoriamente; cualquier uso requiere un preentrenamiento completo previo.
- Cobertura linguistica limitada al japones; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No hay datos publicados sobre sesgos, riesgo de alucinacion o calidad en tareas downstream, al no existir modelo entrenado.
- La licencia MIT permite uso comercial de la configuracion, pero el modelo derivado y sus pesos requeriran su propia evaluacion de licencia y calidad.
- El recuento exacto de parametros no se indica; la escala 1B es una referencia de diseno, no una cifra verificada.
- Dependencia de versiones concretas de transformers, accelerate y flash-attn, lo que puede complicar la reproducibilidad en entornos con versiones distintas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iamtatsuki05/ModernBERT-JP-1B-settings
- Modelo derivado: https://huggingface.co/iamtatsuki05/ModernBERT-JP-1B-init
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub del proyecto: https://github.com/iamtatsuki05/MIREI
- Preprint arXiv: https://arxiv.org/abs/2611.41554
- Modelo de referencia de escala: https://huggingface.co/sbintuitions/sarashina2.2-1b
- Licencia MIT: https://opensource.org/license/mit/
