# applepie69/Nanbeige4.3-33B-MTP-1101

## Resumen

Nanbeige4.3-33B-MTP-1101 es una cabeza de predicción multi-token (MTP, multi-token prediction) entrenada por el usuario applepie69 para el modelo base Nanbeige/Nanbeige4.3-33B. No es un modelo completo: es un adaptador de 694 millones de parámetros (unos 1,29 GB en bf16) que se acopla al modelo base para predecir el token siguiente al siguiente (x_{t+2}), lo que permite a un runtime de decodificación especulativa generar varios tokens por pasada del modelo grande. El problema que resuelve es la latencia de inferencia: el modelo base no incluye pesos MTP nativos, y esta cabeza los añade mediante autodestilación.

La arquitectura sigue el estilo DeepSeek-V3 con profundidad 1: una capa decoder adicional (atención y MLP propios) que recibe la concatenación del estado oculto final del modelo base y el embedding del token siguiente, proyectada de 2×7168 a 7168 dimensiones, y comparte la matriz de embeddings y el LM head del modelo base. Se entrenó con el modelo base congelado, minimizando la divergencia KL respecto a la distribución de salida del propio modelo base.

Es relevante porque permite acelerar la inferencia del modelo base de 33B sin reentrenarlo, con una verificación sin pérdida (greedy speculative decoding): cada token borrador se comprueba contra el modelo grande. El repositorio incluye implementación de referencia y un benchmark de velocidad end-to-end.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP estilo DeepSeek-V3, profundidad 1 (una capa decoder Llama con atención y MLP propios); comparte embeddings y LM head con el modelo base |
| Parametros totales | 694 M (solo la cabeza; el modelo base Nanbeige4.3-33B no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Nanbeige4.3-33B) |
| Tipos de cuantizacion | Cabeza en bf16; el modelo base se usa en 4-bit NF4 (recomendado, es el régimen de entrenamiento), 8-bit o bf16 |
| Idiomas soportados | No disponible (el entrenamiento incluyó texto en chino e inglés principalmente) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mtp_head.safetensors); el modelo base en safetensors |

## Arquitectura y entrenamiento

La cabeza implementa una capa decoder adicional tras el último bloque del modelo base. Dado el estado oculto final h_t (tras model.norm) y el embedding e_{t+1} del token siguiente, calcula x = eh_proj(concat[enorm(e_{t+1}), hnorm(h_t)]) con proyección de 2×7168 a 7168, aplica una LlamaDecoderLayer completa y genera logits mediante base lm_head(shared_head.norm(x)) para predecir x_{t+2}. Los nombres de tensores siguen la convención DeepSeek/GLM de capa extra (model.layers.52.{enorm, hnorm, eh_proj}, shared_head.norm y tensores Llama habituales).

El entrenamiento es autodestilación con el modelo base congelado: la cabeza se inicializa desde una copia de la última capa decoder del base y se entrena para igualar la distribución de salida del base para el token x_{t+2} mediante divergencia KL a través del LM head compartido y congelado. Los datos son chat, razonamiento matemático y código formateados con la plantilla de chat del base y empaquetados en filas de 1024 tokens: ultrachat_200k (≈40 % de tokens), OpenR1-Math-220k (≈40 %) y self-oss-instruct-sc2-exec-filter-50k (≈20 %). La ronda 1 usó 600.064 tokens de estados ocultos, 2 épocas, batch de 1 fila, LR pico 2e-4 con schedule coseno, AdamW de 8 bits con autocast fp16; las características se extrajeron del modelo base cuantizado en 4-bit NF4 sobre 2× Tesla T4. La ronda 3 (cabeza actual) añade 6 épocas partiendo de la cabeza de la ronda 1, con 680.960 tokens y LR pico 7e-5 sobre una mezcla reponderada: agéntico/tool-calling 28 %, código en 13 lenguajes 39 %, matemáticas 15 %, general 12 % y chino 6 %.

## Capacidades

- Predicción multi-token: genera un borrador del token t+2 en cada posición para decodificación especulativa de profundidad 1.
- Aceleración de inferencia sin pérdida en modo greedy: cada token borrador se verifica contra el modelo base.
- Modo de muestreo especulativo real (true speculative sampling) además del modo greedy, según la implementación de referencia.
- Soporte de rollback de caché KV para la verificación de borradores.
- Capacidades heredadas del modelo base (generación de texto, razonamiento, código, matemáticas, tool calling): la cabeza no las aporta por sí misma, solo acelera su decodificación.
- Compatibilidad con transformers, accelerate, bitsandbytes y huggingface_hub.
- No soporta visión, audio ni tool calling propio: esas capacidades, si existen, dependen del modelo base.

## Casos de uso

- Aceleración de un chatbot sobre Nanbeige4.3-33B: desplegar el base en 4-bit NF4 junto con la cabeza MTP para reducir la latencia por token en conversaciones multi-turno con batch 1, que es el escenario medido en el benchmark del repositorio.
- Servicio de generación de código de baja latencia: la ronda 3 se reponderó hacia código (39 % de tokens en 13 lenguajes), por lo que la aceptación del borrador es mayor en completados de código y autocompletado en IDE.
- Razonamiento matemático interactivo: con un 15 % de tokens de matemáticas en la mezcla de la ronda 3, la cabeza es útil en pipelines de resolución paso a paso donde el usuario espera respuestas rápidas.
- Agentes y tool calling: la mezcla de la ronda 3 dedica un 28 % a datos agénticos, lo que favorece la decodificación especulativa en bucles de agente con llamadas a herramientas.
- Evaluación de técnicas de decodificación especulativa: el repositorio incluye speed_test.py, que reproduce el benchmark en cualquier configuración de 2× GPU de 16 GB, útil para investigación en sistemas de inferencia.
- Prototipado en hardware modesto: al necesitar solo 1,29 GB extra sobre el base cuantizado, permite probar decodificación especulativa en 2× Tesla T4 o GPUs consumer de 16 GB.
- Integración en pipelines existentes con transformers: la API de carga (load_mtp_head) permite añadir la cabeza a un servicio ya basado en el modelo base sin cambiar de framework.

## Benchmarks y rendimiento

Resultados de la cabeza sobre texto retenido (misma mezcla que el entrenamiento, teacher-forced):

| Metrica | Ronda 1 | Ronda 3 (actual) |
|---|---|---|
| Acuerdo top-1 | 50,1 % | 55,5 % |
| Top-3 contiene el top-1 | 69,8 % | 72,4 % |
| Divergencia KL (nats) | 1,782 | 1,896 |
| Posiciones evaluadas | 10.230 | 25.575 |

La model card indica que este nivel de acuerdo supera la regla heurística del 50 % de aceptación para decodificación especulativa, y remite a la sección "Measured speed" para el efecto end-to-end. No se han publicado en la información disponible cifras numéricas del benchmark de velocidad end-to-end (el texto proporcionado se corta al inicio de esa sección), ni resultados de MMLU, HumanEval o GSM8K del modelo base.

## Requisitos de hardware

- VRAM de la cabeza: 1,29 GB en bf16 (694 M de parámetros); no almacena embeddings ni LM head.
- VRAM total: la del modelo base Nanbeige4.3-33B cuantizado en 4-bit NF4 (aproximadamente 17-20 GB estimados para 33B en 4 bits, más overhead) sumada a la cabeza.
- GPU recomendadas: el benchmark se ejecutó en 2× Tesla T4 (16 GB cada una); también cabe en A100, H100 y RTX 4090 con el base en 4-bit.
- GPU consumer: sí, con el base en 4-bit NF4 en GPUs de 16 GB o más (por ejemplo RTX 4080/4090); el régimen de entrenamiento y el recomendado es 4-bit.
- Despliegue: transformers con accelerate y bitsandbytes; el repositorio proporciona speed_test.py con bucle de decodificación completo (draft-verify con rollback de caché KV, modo greedy sin pérdida y muestreo especulativo). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada (la sección de velocidad medida está incompleta).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-MTP-1101 | Cabeza MTP para decodificación especulativa | 694 M (cabeza) + base 33B | No disponible | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-33B | Modelo base de texto | 33B | No disponible | No disponible en la información | Hugging Face |
| Cabezas MTP de DeepSeek-V3 | MTP integrado en el modelo | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada; la comparación se limita a la relación con el modelo base y a la referencia arquitectónica a DeepSeek-V3.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base Nanbeige/Nanbeige4.3-33B y comparte su matriz de embeddings y su LM head.
- Entrenada con características extraídas del base en 4-bit NF4; con pesos bf16 o 8-bit el acuerdo con el base será menor.
- El acuerdo top-1 es del 55,5 % (ronda 3): en un porcentaje significativo de posiciones el borrador se rechaza y se recurre a la verificación del base, limitando la aceleración efectiva.
- La divergencia KL de la ronda 3 (1,896) es peor que la de la ronda 1 (1,782), pese a mejorar el acuerdo top-1.
- Entrenamiento con solo 600.064 tokens (ronda 1) y 680.960 tokens adicionales (ronda 3): volumen reducido, con posible sobreajuste a la mezcla de datos empleada (chat, matemáticas, código, agéntico, chino).
- Idiomas soportados no documentados; la mezcla de entrenamiento incluye chino e inglés, por lo que el rendimiento en otros idiomas no está garantizado.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; hereda los del modelo base.
- Licencia Apache 2.0 en la cabeza, pero el uso comercial depende también de la licencia del modelo base, que no se detalla en la información proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/applepie69/Nanbeige4.3-33B-MTP-1101
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
