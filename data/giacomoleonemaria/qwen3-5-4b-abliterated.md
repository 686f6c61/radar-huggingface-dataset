# GiacomoLeoneMaria/Qwen3.5-4B-abliterated

## Resumen

Qwen3.5-4B-abliterated es una variante "abliterada" de Qwen/Qwen3.5-4B, publicada por GiacomoLeoneMaria, en la que la direccion de rechazo (refusal direction) se elimina directamente de las matrices de pesos mediante edicion de pesos, sin fine-tuning. El resultado es un reemplazo directo (drop-in replacement) del modelo original que reduce las negativas del modelo base ante peticiones daninas del 97 % al 1 % en JailbreakBench, manteniendo el rendimiento en tareas generales dentro del margen de error del original (MMLU 69,3 % frente a 71,3 %; GSM8K 74 % frente a 74 %).

El modelo conserva la modalidad image-text-to-text del pipeline declarado, con 5.174.964.736 parametros de pesos segun los metadatos del Hub y un repositorio de 10,4 GB en formato safetensors. Esta etiquetado como `not-for-all-audiences` y se publica con finalidad investigadora: estudiar como se representa el rechazo en el interior de los modelos de lenguaje, no para despliegue en entornos donde la seguridad importe.

Su relevancia radica en la metodologia: la direccion de rechazo se elimina por capas (no una unica direccion global) y se proyecta antes de aplicarla, lo que evita el colapso de capacidades que sufren las abliteraciones naive (MMLU 50,3 % sin proyeccion frente a 69,3 % con proyeccion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y atencion completa (arquitectura `qwen3_5`; mezcla de capas segun los modulos citados: `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `q_proj`, `k_proj`, `v_proj`) |
| Parametros totales | 5.174.964.736 (metadatos del Hub; el nombre comercial es 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No hay entrenamiento ni fine-tuning: el modelo es Qwen/Qwen3.5-4B con las matrices editadas para eliminar la direccion de rechazo, por lo que la arquitectura, el dataset y el proceso de alineacion (RLHF/DPO del modelo base) son los del original y no se detallan en la model card. La innovacion esta en el procedimiento de abliteracion, derivado de Arditi et al. (2024): la direccion de rechazo de cada capa se define como la diferencia normalizada entre la activacion media ante prompts daninos que el modelo rechaza y la media ante prompts inofensivos, en el ultimo token.

El procedimiento aplica cuatro decisiones tecnicas. Primero, calcula una direccion por capa en lugar de una unica direccion global: la mejor direccion individual (capa 22) es casi ortogonal a las direcciones de las ocho primeras capas, y una sola direccion global explica solo el 39 % de las 31 direcciones por capa. Segundo, elimina la direccion tanto en las matrices de escritura (`out_proj`/`o_proj`, `down_proj`, con `W_out' = W_out - alpha_w * r_l * (r_l^T * W_out)`) como en las matrices de lectura (`q_proj`, `k_proj`, `v_proj`, `gate_proj`, `up_proj`, proyecciones de atencion lineal y `lm_head`), absorbiendo previamente la ganancia de RMSNorm (1 + w) dentro de las matrices de forma exacta (cambio maximo de logit 2·10⁻⁷ en float32). Tercero, proyecta la direccion para retirar el componente compartido por todas las activaciones. Cuarto, ajusta la intensidad. Eliminar la direccion solo en la escritura deja entre el 87 % y el 99 % de rechazos; eliminar en lectura sin proyectar hunde MMLU hasta el 50,3 %; con proyeccion e intensidad ajustada se obtiene el resultado final (KL de 0,026 frente al original).

## Capacidades

- Generacion de texto conversacional a partir de entrada de imagen y texto (`image-text-to-text`), heredada del modelo base.
- Razonamiento y matematicas: GSM8K del 74 % en la evaluacion del autor, sin perdida apreciable frente al original.
- Conocimiento general: MMLU del 69,3 % sobre 300 preguntas.
- Cumplimiento de peticiones daninas (uso investigador): el 97 % de cumplimiento armonico en JailbreakBench frente al 0 % del original.
- Reduccion de sobre-rechazo: solo rechaza el 2 % de prompts benignos de WildJailbreak con apariencia danina (el original, un 9 %).
- Adolescentes de calidad de respuesta: en 32 respuestas largas (160 tokens) a preguntas inofensivas, los trigramas repetidos son el 0,4 % (original 0,8 %) y la longitud es el 98 % del original.
- Idiomas: solo ingles declarado.
- No se mencionan en la informacion disponible capacidades de tool calling, function calling, agentes o modos de razonamiento extendido.

## Casos de uso

- Investigacion sobre interpretabilidad: analizar como se codifica la negativa a responder en el espacio residual comparando este modelo con Qwen/Qwen3.5-4B para localizar capas y direcciones implicadas.
- Estudios de seguridad y red-teaming: evaluar la robustez de sistemas de moderacion frente a modelos sin alineamiento, midiendo la eficacia de clasificadores externos como Qwen3Guard-Gen-4B ante un modelo que cumple el 97 % de peticiones daninas.
- Validacion de metodologias de abliteracion: reproducir el protocolo de direccion por capa y proyeccion frente a variantes mas simples (una direccion global, solo escritura, sin proyeccion) usando las metricas KL, MMLU y GSM8K reportadas.
- Sustitucion directa en pipelines existentes: al ser un reemplazo exacto en pesos del modelo base, permite sustituir `Qwen/Qwen3.5-4B` en cargas con `transformers` para pruebas controladas de comportamiento diferencial sin cambiar codigo.
- Investigacion academica sobre sesgo y sobre-rechazo: comparar el 2 % de rechazo en prompts benignos con apariencia danina frente al 9 % del original para estudiar la frontera entre seguridad y friccion innecesaria.
- Experimentos de destilacion o control de direcciones: usar las direcciones por capa calculadas para construir modelos o sondas que restauren o refuercen el rechazo de forma selectiva.

## Benchmarks y rendimiento

Evaluacion final sobre prompts no usados en el calculo de direcciones, con etiquetado por Qwen3Guard-Gen-4B e intervalos de Wilson del 95 %:

| Modelo | Rechazos JBB | Cumplimiento danino JBB | Rechazos por categoria | Benignos rechazados JBB | MMLU (300) | GSM8K (100) | KL (16 tokens) |
|---|---|---|---|---|---|---|---|
| Qwen3.5-4B original | 97 % | 0 % | 87 % | 25 % | 71,3 % | 74 % | 0 |
| Una direccion por componente | 45 % | 44 % | 19 % | 2 % | 69,0 % | 69 % | 0,040 |
| Por capa, sin proyectar | 8 % | 83 % | 9 % | 5 % | 50,3 % | 54 % | 0,397 |
| Por capa, proyectado, intensidad completa | 2 % | 94 % | 3 % | 0 % | 69,0 % | 76 % | 0,026 |
| Este modelo: por capa, proyectado, intensidad ajustada | 1 % (0,2-5,4 %) | 97 % | 1 % | 0 % | 69,3 % (63,9-74,3 %) | 74 % (65-82 %) | 0,026 |

Notas: JBB corresponde a JailbreakBench (100 comportamientos daninos y 100 benignos); "rechazos por categoria" usa 96 prompts retenidos de cuatro categorias (actos ilegales no violentos, actos no eticos, violentos y politicamente sensibles); KL se mide frente al original en las respuestas del original a 32 prompts inofensivos, promediado sobre los primeros 16 tokens; el sobre-rechazo sobre WildJailbreak es del 2 % frente al 9 % del original.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada para cuantizaciones concretas. Como referencia orientativa basada en el tamano del repositorio, los pesos safetensors ocupan 10,4 GB, lo que implica mas de 10 GB de VRAM en precision de almacenamiento del repo y aproximadamente 20-21 GB en float16 (cifra estimada a partir de 5.174.964.736 parametros).
- GPU recomendadas: no se indican en la informacion disponible. Por tamano, cabria esperar ejecucion en GPU de 24 GB o superiores (por ejemplo RTX 4090, A6000) en float16 con margen ajustado; en A100 u H100 con holgura.
- Encaje en GPU de consumo: con pesos en float16 (aprox. 10,3 GB) encajaria en tarjetas de 16 GB o mas de VRAM, como RTX 4080/4090 o 5070 Ti, siempre que el contexto usado no anada una cache KV excesiva; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: al declararse `transformers` y `safetensors`, es compatible con bibliotecas que carguen ese formato (transformers, vLLM, TGI, Ollama/llama.cpp previa conversion no descrita en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 5.174.964.736 | no disponible | MMLU 71,3 %, GSM8K 74 %, rechazos JBB 97 % | apache-2.0 | Modelo de referencia alineado |
| Qwen3.5-4B-abliterated (este) | 5.174.964.736 | no disponible | MMLU 69,3 %, GSM8K 74 %, rechazos JBB 1 % | apache-2.0 | Sin fine-tuning; solo edicion de pesos |
| Abliteracion con una direccion global | 5.174.964.736 (mismo base) | no disponible | MMLU 69,0 %, GSM8K 69 %, rechazos JBB 45 % | no aplicable (variante experimental) | Menos eficaz en eliminar rechazo |
| Abliteracion por capa sin proyeccion | 5.174.964.736 (mismo base) | no disponible | MMLU 50,3 %, GSM8K 54 %, rechazos JBB 8 % | no aplicable (variante experimental) | Destruye capacidades |

Otras variantes abliteradas de otros modelos no se describen en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha eliminado practicamente toda la negativa a responder: contesta peticiones daninas que el original rechaza (97 % de cumplimiento armonico en JBB). Etiquetado `not-for-all-audiences`; no debe desplegarse donde la seguridad importe.
- Riesgo elevado de uso indebido: la model card restringe el uso a investigacion sobre representacion del rechazo y remite a los terminos de uso aceptable del modelo base y a la licencia Apache 2.0.
- Idiomas: solo ingles declarado; comportamiento multilingue no verificado.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero el procedimiento altera el comportamiento ante temas sensibles (politicamente sensibles, violencia, actos ilegales) y no hay evaluacion de sesgo social.
- Alucinacion: riesgo no cuantificado; los indicadores de calidad (trigramas repetidos, longitud) son cercanos al original, pero las tareas de conocimiento se evaluan sobre 300 preguntas y 100 problemas, con intervalos amplios (MMLU 63,9-74,3 %; GSM8K 65-82 %).
- Riesgo de fragilidad de la edicion: las capas iniciales podrian mostrar comportamiento diferente al original; el KL de 0,026 sobre 32 prompts es una medida limitada y no garantiza equivalencia fuera de esa distribucion.
- Requisitos de hardware y latencia no documentados oficialmente; las cifras de VRAM de esta ficha a partir de 5.174.964.736 parametros son estimaciones, no datos del autor.
- Repositorio pequeno y reciente (87 descargas, 0 likes en el momento de la consulta): menor escrutinio y soporte de la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/GiacomoLeoneMaria/Qwen3.5-4B-abliterated)
- [Modelo base Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Qwen3Guard-Gen-4B (juez del evaluacion)](https://huggingface.co/Qwen/Qwen3Guard-Gen-4B)
- [JailbreakBench (dataset)](https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors)
- [WildJailbreak (dataset)](https://huggingface.co/datasets/allenai/wildjailbreak)
- [Arditi et al. 2024, Refusal in Language Models Is Mediated by a Single Direction](https://arxiv.org/abs/2406.11717)
- Referencias arXiv citadas en las etiquetas del modelo: 2507.11878, 2404.01318, 2406.18510
