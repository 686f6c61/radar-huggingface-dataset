# kennethgrace/Qwen3.5-0.8B-LumenGDN-Instruct

## Resumen

Qwen3.5-0.8B-LumenGDN-Instruct es un modelo de lenguaje de 771.512.048 parametros publicado por el usuario kennethgrace en Hugging Face. No se trata de un entrenamiento convencional desde cero, sino de una intervencion quirurgica sobre Qwen3.5-0.8B-Base: el autor reconstruyo la pila de atencion del modelo original sustituyendo sus bloques de atencion completa por Gated DeltaNets (una forma de atencion lineal con estado recurrente), y despues reentreno el resultado para devolverlo a la coherencia. Este repositorio concreto es el resultado de un ajuste supervisado (SFT) sobre conversaciones en formato ChatML del modelo ya "sanado".

El modelo conserva 24 capas, de las cuales 18 son bloques `linear_attention` del donante transplantados de forma exacta y 6 son capas de atencion completa plegadas al mismo esquema Gated DeltaNet. La dimension del modelo es 1024, con 16 estados de ancho `d_k=128` / `d_v=128`. Todos los tensores estan en float32 y el repositorio ocupa 6,2 GB. Es relevante porque documenta de forma abierta un experimento de cirugia de arquitectura sobre un modelo pequeno, con trazas de perdida y validacion por stream, algo poco habitual en modelos de este tamano.

El interes practico es limitado pero instructivo: sirve como referencia para quienes investigan atencion lineal, DeltaNet y tecnicas de reemplazo de capas, y como caso de estudio de SFT sobre una arquitectura hibrida modificada. El autor declara que el modelo es solo para ingles y que no esta pensado para inferencia en produccion (`inference: false` en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal) en las 24 capas; 18 capas transplantadas del donante y 6 plegadas desde atencion completa |
| Parametros totales | 771.512.048 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso ventanas de 65.536 tokens por paso, pero no se declara contexto de inferencia) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles unicamente (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32 masters) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 24 capas en el que todas las capas usan Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente y compuerta. El punto de partida fue Qwen3.5-0.8B-Base, cuyo stack de atencion se reemplazo: 18 capas `linear_attention` del donante se transplantaron sin cambios y las 6 capas restantes de `full_attention` se plegaron al mismo esquema. A diferencia de un colapso previo con SmolLM2, aqui se conserva la red feed-forward: las capas plegadas mantienen su propia FFN en lugar de integrarla en el mezclador. La dimension del modelo es 1024, con 16 estados de ancho `d_k=128` / `d_v=128`.

El entrenamiento consta de dos fases. Primero, un "heal" sobre texto plano en cinco segmentos que consumio 5.510 millones de tokens solo en el injerto. Despues, el SFT de este repositorio, `qwen35-sft-creature`, con 1.202 millones de tokens adicionales, para un total acumulado de 6.712 millones. El SFT se hizo con AdamW, LR 1e-5 con decaimiento coseno hasta 1e-6, warmup de 200 pasos, weight decay 0.1 y grad clip 1.0, entrenando todos los tensores (la base —embeddings, norms y cabeza atada— a 0.25x del LR). Se uso autocast bf16 sobre maestros fp32, una sola A100 de 40 GB y 56,8 horas en tres sesiones con reanudaciones en los pasos 7.501 y 15.001. Cada conversacion se leyo desde estado cero, sin empaquetado, y la perdida se calculo solo sobre el contenido del asistente y su `<|im_end|>` de cierre.

Los datos del SFT se reparten en cinco streams: SmolTalk `all` sin sus dos subconjuntos de matematicas (806,6 M tokens, 67,1%), OpenMathInstruct-2 `train_1M` estilo MATH (230,3 M, 19,2%), replay de texto plano de `longform6b` no leido durante el heal (119,5 M, 9,9%), OpenMathInstruct-2 estilo GSM8K (41,1 M, 3,4%) y OASST2 en ingles (4,5 M, 0,4%). Las matematicas se canalizaron por un unico stream y las filas matematicas usan la instruccion propia de OpenMathInstruct-2 con respuesta en `\boxed{}`.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML.
- Razonamiento matematico basico y de nivel escolar, entrenado explicitamente con OpenMathInstruct-2 en estilos MATH y GSM8K y con salida en `\boxed{}`.
- Resolucion de problemas GSM8K: el autor reporta evaluacion sobre el conjunto de test completo (1.319 problemas) en modo greedy.
- Conversaciones multi-turno: el SFT incluye arboles de OASST2 con respuestas de seguimiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking (la model card indica que el ChatML no incluye bloque think).
- Sin capacidades de vision, audio ni multimodalidad.
- Multilingue: no, solo ingles.

## Casos de uso

- Investigacion sobre atencion lineal: el modelo permite estudiar como se comporta un transformer con Gated DeltaNet en todas las capas frente a la atencion completa original, comparando perdidas por stream publicadas por el autor.
- Reproduccion de experimentos de cirugia de arquitectura: sirve como referencia para validar tecnicas de transplantacion de capas y plegado de atencion completa a lineal, con trazas de perdida y validacion documentadas.
- Evaluacion de olvido catastrofico: el autor publica la perdida en `longform` antes y despues del SFT (2,0680 frente a 2,1415), lo que permite medir el coste del ajuste supervisado sobre conocimiento de texto plano.
- Prototipado de asistentes conversacionales en ingles de bajo coste: con 771 M de parametros y pesos fp32, puede ejecutarse en una sola GPU consumer para pruebas de concepto, aunque no esta pensado para produccion.
- Generacion de soluciones matematicas con formato `\boxed{}`: util para pipelines de evaluacion de razonamiento aritmetico en ingles, dado el entrenamiento especifico en GSM8K y MATH.
- Estudio de recetas de SFT: la mezcla de datos (SmolTalk, OpenMathInstruct-2, OASST2 y replay) y los hiperparametros documentados permiten replicar o variar la receta en modelos pequenos.
- Base para experimentos de destilacion o poda: al ser un modelo pequeno con arquitectura poco comun, sirve como punto de partida para probar compresion sobre atencion lineal.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, etc.). La unica evaluacion reportada es la perdida de validacion y la perplejidad por stream, medidas por el entrenador con 256 filas retenidas por stream y perdida solo sobre tokens del asistente:

| Stream | Paso 0 (= padre) | Paso 18.260 | Cambio |
|---|---|---|---|
| smoltalk | 1,3626 | 0,8858 | −0,477 |
| oasst | 1,5807 | 1,4443 | −0,136 |
| omi2-gsm8k | 0,7581 | 0,3255 | −0,433 |
| omi2-math | 0,6704 | 0,3545 | −0,316 |
| replay | 2,1113 | 2,1531 | +0,042 |
| ref-mix | 1,2846 | 0,8929 | −0,392 |
| longform | 2,0680 | 2,1415 | +0,074 |

La perplejidad final en `ref-mix` es 2,442. El autor senala que `ref-mix` seguia bajando al final del entrenamiento (0,003 en los ultimos 2.260 pasos). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,1 GB solo para pesos (771,5 M de parametros x 4 bytes), mas overhead de activaciones y cache de estados; en la practica, entre 4 y 6 GB dependiendo de la longitud de secuencia.
- Al no haber versiones cuantizadas publicadas, no se puede estimar con fiabilidad el consumo en bf16, int8 o int4; el autor solo distribuye maestros fp32.
- GPU recomendadas: una A100-40GB fue suficiente para el entrenamiento; para inferencia basta una GPU consumer con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) en fp32.
- Cabe en GPU consumer: si, siempre que se disponga de al menos 8 GB de VRAM para fp32.
- Opciones de despliegue: al no haber GGUF ni soporte declarado en vLLM, llama.cpp, Ollama o TGI, el despliegue requeriria cargar los safetensors con la implementacion de Gated DeltaNet correspondiente (el autor menciona el kernel `fla`), lo que limita las opciones a frameworks que soporten esa arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-LumenGDN-Instruct | 771,5 M | No disponible | Gated DeltaNet en 24 capas | Apache-2.0 | Hugging Face, fp32 safetensors |
| Qwen3.5-0.8B-Base (donante) | ~0,8 B | No disponible en la informacion | Transformer con atencion completa | Apache-2.0 | Hugging Face |
| kennethgrace/Qwen3.5-0.8B-LumenGDN-Healed (padre) | ~0,8 B | No disponible | Gated DeltaNet, solo heal | Apache-2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | ~1,7 B | 8.192 tokens (tipico) | Transformer denso | Apache-2.0 | Hugging Face, multiples formatos |

La comparacion con SmolLM2 se incluye porque el autor menciona un "colapso SmolLM2" en el contexto de la cirugia, pero no se dispone de datos de rendimiento comparables entre ambos en la informacion proporcionada. No se dispone de benchmarks comunes que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta otros idiomas de forma fiable.
- Modelo de 771 M de parametros: capacidad limitada para razonamiento complejo, codigo y conocimiento factual extenso.
- Riesgo de alucinacion alto en preguntas factuales, dado el tamano y la mezcla de datos orientada a conversacion y matematicas.
- La model card declara `inference: false`, lo que sugiere que el autor no lo considera listo para uso en produccion.
- Sin versiones cuantizadas ni soporte declarado en frameworks de inferencia populares; la arquitectura Gated DeltaNet requiere implementaciones especificas.
- El SFT provoca cierto olvido: la perdida en `longform` sube de 2,0680 a 2,1415 y la de `replay` de 2,1113 a 2,1531.
- La perdida en `ref-mix` seguia descendiendo al final del entrenamiento, lo que indica que el modelo podria no estar completamente convergido.
- Licencia Apache-2.0 permite uso comercial, pero las licencias de los datos de entrenamiento (OASST2 Apache-2.0, OpenMathInstruct-2 CC-BY-4.0, SmolTalk con subconjuntos de terceros) pueden imponer obligaciones adicionales de atribucion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin validacion externa de la comunidad.
- No hay informacion sobre sesgos especificos, pero al entrenarse solo en ingles y con mezclas de datos publicas, hereda los sesgos de SmolTalk, OASST2 y OpenMathInstruct-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kennethgrace/Qwen3.5-0.8B-LumenGDN-Instruct
- Modelo padre (Healed): https://huggingface.co/kennethgrace/Qwen3.5-0.8B-LumenGDN-Healed
- Modelo abuelo (cirugia sin entrenar): https://huggingface.co/kennethgrace/Qwen3.5-0.8B-LumenGDN
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
