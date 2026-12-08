# iamtatsuki05/ModernBERT-JP-3B-init

## Resumen

ModernBERT-JP-3B-init es un checkpoint de ModernBERT inicializado de forma aleatoria (sin entrenamiento) publicado por el desarrollador independiente iamtatsuki05 dentro del proyecto MIREI. No es un modelo utilizable para inferencia real: su proposito es servir como punto de partida reproducible para preentrenamiento de un encoder en japones, con una arquitectura y un recuento de parametros alineados deliberadamente con el modelo decoder sbintuitions/sarashina2.2-3b para permitir comparaciones controladas entre arquitecturas encoder y decoder bajo condiciones identicas.

El modelo emplea la arquitectura ModernBERT (encoder transformer con RoPE, atencion alterna local/global y sesgos de atencion desactivados), con 3.309 millones de parametros totales (3.047 millones sin embeddings) y una longitud maxima de secuencia de 8.192 tokens. Utiliza el tokenizador de sarashina2.2 (SentencePiece, vocabulario de 102.400 tokens) y esta orientado exclusivamente al japones.

Su relevancia es metodologica mas que practica: forma parte de un estudio sobre como afectan las arquitecturas encoder y decoder a la calidad de los embeddings de frase, presentado en NLP2026 y disponible como preprint en arXiv. Cualquier uso del checkpoint tal cual devuelve representaciones aleatorias; solo tiene sentido como inicializacion para un pipeline de entrenamiento propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, RoPE, atencion local/global alterna) |
| Parametros totales | 3.309.839.360 (3.309 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (repo solo en safetensors; sin GGUF publicado) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 2.560 |
| Tokenizador | SentencePiece, vocabulario de 102.400 tokens (sarashina2.2) |
| Parametros sin embeddings | 3.047 M |
| Tarea de pipeline | fill-mask (masked LM) |
| Version minima de transformers | 4.51.0 |

## Arquitectura y entrenamiento

El checkpoint sigue la arquitectura ModernBERT, una revision del encoder BERT clasico que incorpora codificacion posicional rotatoria (RoPE), atencion alterna entre capas locales y globales para reducir coste computacional en secuencias largas, y eliminacion de los sesgos en las capas de atencion. La dimension de embedding es de 2.560 y la ventana maxima de 8.192 tokens, muy superior a los 512 tokens del BERT original. El tokenizador es el de la familia sarashina2.2 de SB Intuitions, lo que garantiza que la tokenizacion sea identica a la del modelo decoder de referencia.

No ha habido entrenamiento: los pesos son una inicializacion aleatoria generada a partir del repositorio de configuracion iamtatsuki05/ModernBERT-JP-3B-settings. Por tanto no existen datos de entrenamiento, tokens procesados, dataset, ni fases de RLHF o DPO que reportar. El interes tecnico reside en el diseno experimental: se fija el tamano (3.309 M frente a 3.093 M del Llama-JP-3B-init del mismo autor) y el tokenizador para aislar el efecto de la arquitectura en tareas de representacion de frases.

## Capacidades

- Generacion de texto: no disponible; es un modelo masked LM, no autoregresivo.
- Razonamiento y matematicas: no disponible en el estado actual (pesos aleatorios).
- Codigo: no disponible.
- Vision o audio: no soportado.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: solo japones.
- Capacidad especial: fill-mask (prediccion de tokens enmascarados) una vez entrenado; actualmente las predicciones son aleatorias.
- Uso como base de preentrenamiento: si, es su unica funcion prevista.

## Casos de uso

- Preentrenamiento de un encoder japones desde cero: el checkpoint sirve como inicializacion para un pipeline de masked language modeling con corpus japones, partiendo de una configuracion ya validada y con tokenizador compatible con sarashina2.2.
- Estudio comparativo encoder vs. decoder: permite entrenar un encoder con el mismo tokenizador y presupuesto de parametros que sarashina2.2-3b para medir diferencias en calidad de embeddings de frase, que es el objetivo declarado del proyecto MIREI.
- Investigacion en representaciones de frases: tras el entrenamiento, el modelo puede adaptarse a tareas de sentence embedding y evaluarse frente a variantes decoder en benchmarks japoneses.
- Experimentos de eficiencia en contexto largo: con 8.192 tokens y atencion local/global, es adecuado para estudiar el coste y la calidad de la atencion en documentos japoneses largos.
- Reproducibilidad de articulos: al estar publicado con licencia MIT y pesos safetensors, facilita replicar los resultados del paper arXiv:2611.41554 en entornos academicos.
- Base para fine-tuning supervisado: una vez preentrenado, podria adaptarse a clasificacion de texto, NER o reranking en japones, aunque esas capacidades no estan disponibles en el checkpoint actual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El checkpoint es una inicializacion aleatoria y no se han evaluado sus metricas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,6 GB solo para pesos (3.309 M x 2 bytes), mas activaciones y cache de atencion; en la practica, 8-10 GB para secuencias cortas y bastante mas con contexto de 8.192 tokens.
- GPU recomendadas: A100 40/80 GB o H100 para preentrenamiento; RTX 4090 (24 GB) suficiente para inferencia y fine-tuning ligero en bf16.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) y con cuantizacion en GPUs de 12-16 GB, aunque no hay GGUF oficial publicado.
- Opciones de despliegue: transformers >= 4.51.0 con accelerate >= 1.6.0 y flash-attn >= 2.7.3; vLLM y llama.cpp no estan validados para este checkpoint segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| ModernBERT-JP-3B-init (este) | ModernBERT encoder | 3.309 M | 8.192 | MIT | Inicializacion aleatoria |
| iamtatsuki05/Llama-JP-3B-init | Llama decoder | 3.093 M | no disponible | no disponible | Inicializacion aleatoria |
| sbintuitions/sarashina2.2-3b | Decoder transformer | ~3 B | no disponible | no disponible | Modelo entrenado |

La comparacion relevante es con las otras dos variantes del mismo proyecto experimental: mismo tokenizador y presupuesto de parametros, distinta arquitectura. Frente a modelos encoder japoneses entrenados (por ejemplo, variantes de BERT japones), la diferencia principal es que este checkpoint no ha visto datos y por tanto no ofrece calidad utilizable.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no ha sido entrenado; sus salidas carecen de significado y no debe usarse en produccion ni en evaluaciones de calidad.
- Sesgos: no evaluables en el estado actual; dependera del corpus que se use en el preentrenamiento.
- Alucinacion: no aplica como modelo generativo, pero las predicciones fill-mask son ruido hasta que se entrene.
- Idioma: exclusivamente japones; no soporta castellano ni otros idiomas.
- Contexto: 8.192 tokens como maximo; secuencias mas largas requieren truncado o estrategias de chunking.
- Licencia: MIT, permite uso comercial y modificacion, pero el usuario asume toda la responsabilidad sobre el modelo derivado que entrene.
- Caveat de produccion: requiere transformers >= 4.51.0 y flash-attn >= 2.7.3; sin estos requisitos la carga puede fallar o ser ineficiente.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/ModernBERT-JP-3B-init
- Repositorio de configuracion: https://huggingface.co/iamtatsuki05/ModernBERT-JP-3B-settings
- Variante decoder del mismo proyecto: https://huggingface.co/iamtatsuki05/Llama-JP-3B-init
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub del proyecto: https://github.com/iamtatsuki05/MIREI
- Tokenizador sarashina2.2: https://huggingface.co/collections/sbintuitions/sarashina22
- Modelo de referencia: https://huggingface.co/sbintuitions/sarashina2.2-3b
- Paper: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
