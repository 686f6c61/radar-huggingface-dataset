# eightman999/qwen3-1.7b-nsfw-v1-sft

## Resumen
qwen3-1.7b-nsfw-v1-sft es un ajuste fino de Qwen/Qwen3-1.7B-Base creado por eightman999, orientado a generacion de ficcion japonesa de contenido para adultos (R18) y a investigacion personal. El modelo parte de la arquitectura transformer densa de Qwen3 con 1.720.574.976 parametros y ha sido entrenado en tres fases completamente en bf16: continuacion de preentrenamiento (CPT) sobre un corpus japones de ficcion con 229,6 millones de tokens, un SFT ligero con datos aportados por un tercero y un SFT completo sobre 51.023 conversaciones en formato chat (126,9 millones de tokens).

El objetivo es especializar un modelo base de 1,7B en conversacion de rol y escritura creativa en japones con un tono y un registro concretos, manteniendo cierta competencia en japones general. La relevancia es acotada pero clara para cualquiera que documente modelos pequenos ajustados: es un ejemplo de pipeline CPT + SFT multi-etapa con datos mayoritariamente privados y con una evaluacion basada en perplejidad sobre conjuntos propios, no en benchmarks publicos.

No se han publicado datos sobre la longitud de contexto configurada tras el ajuste (la fase CPT uso secuencias de 4096 tokens durante el entrenamiento) ni sobre cuantizaciones preparadas o resultados estandarizados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 (heredada de Qwen/Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; la fase CPT se entreno con secuencias de 4096 tokens |
| Tipos de cuantizacion | no disponibles en el repositorio (pesos en bf16/safetensors; no se publican GGUF) |
| Idiomas soportados | Japones (ja) como idioma declarado; el modelo base Qwen3 es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo mantiene la arquitectura del Qwen3-1.7B-Base y aplica un ajuste fino completo en tres etapas, todas con precision bf16:

- Stage 1 (CPT): continuacion del preentrenamiento con 229,6 millones de tokens, 876 pasos, longitud de secuencia 4096 y learning rate 4e-5. El corpus incluye 39,6M tokens de novelas R18 recopiladas por el autor, 35,0M de fineweb_edu_ja, 28,0M de narou_nsfw_1, 20,0M de wiki_ja, 20,0M de open2ch, 18,0M de narou_nsfw_2, 15,0M de personal_sfw, 15,0M de narou_sfw, 10,0M de elizezen_nsfw, 10,0M de Aozora Bunko, 10,0M de pixiv_dic y 9,0M de narou_nsfw_4.
- Stage 2a (SFT ligero): 44 pasos, 2 epocas, learning rate 2e-5, sobre datos aportados por un tercero.
- Stage 2b (SFT completo): 126,9 millones de tokens en 51.023 conversaciones, 2 epocas (1.934 pasos), learning rate 2e-5 y una tasa de tokens incluidos en el calculo de la perdida del 42,45 %. La distribucion por categorias es: rp_nsfw_chat 17.500, general_ja_sft 11.000, creative_writing 10.000, rp_nsfw_tts 4.000 (3.700 reales), rp_sfw_chat 3.500, gacha_personal_r18 3.500 (1.251 reales), rp_sfw_tts 2.500 y gacha_narou en sus variantes ng1, ng2 y ng4 con 1.500, 1.050 y 450 muestras respectivamente (ng4 con solo 63 muestras reales).

El conjunto de datos de entrenamiento no se ha publicado. No consta que se hayan aplicado tecnicas de alineacion adicionales como RLHF o DPO; lo descrito es CPT seguido de SFT supervisado. El repositorio incluye un chat_template propio, lo que indica que el SFT se preparo para el formato de conversacion de Qwen3 con etiquetas think.

## Capacidades
- Generacion de texto en japones, con especializacion en escritura creativa y ficcion.
- Conversacion de rol (roleplay) de varios turnos en japones, tanto en registro NSFW como SFW.
- Seguimiento del formato de chat mediante el chat_template y detencion autonoma en el token de fin de turno ante instrucciones (segun el autor, en la fase de SFT ligero el modelo no era capaz de detenerse en las mismas condiciones).
- Respuestas generales en japones gracias a los 11.000 ejemplos de general_ja_sft y a las fuentes de CPT como wiki_ja y fineweb_edu_ja.
- Continuacion de texto libre (raw) en japones, con recomendacion de usar penalizacion de n-gramas repetidos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de thinking mas alla de lo heredado del Qwen3 base sin verificacion.

## Casos de uso
- Generacion de ficcion japonesa para usuarios individuales: el modelo produce prose narrativa en japones con el estilo de los corpus de novelas web (narou) y novelas recopiladas, adecuado para borradores y exploracion creativa de un solo autor.
- Escritura creativa asistida en japones: usar el chat_template con instrucciones de generacion de escenas o dialogos aprovecha los 10.000 ejemplos de creative_writing del SFT, aunque conviene revisar la salida por la calidad limitada del modelo de 1,7B.
- Prototipado de personajes conversacionales: los ejemplos rp_nsfw_chat y rp_sfw_chat (21.000 conversaciones combinadas) permiten probar bots de personaje en japones en entornos de desarrollo antes de invertir en un modelo mayor.
- Experimentacion academica en ajuste de modelos pequenos: sirve como caso reproducible de pipeline CPT + SFT multi-etapa con evaluacion de perplejidad sobre conjunto propio y datos privados, util para investigar como afecta el corpus de dominio a un modelo de 1,7B.
- Investigacion sobre seguridad y contenido sensible: el autor lo etiqueta como personal-research y not-for-all-indus; sirve para estudiar el comportamiento de modelos pequenos ajustados para contenido R18 y las dificultades de filtrado.
- Evaluacion de estrategias de decodificacion: el autor documenta que con no_repeat_ngram_size=12 la duplicacion de 20-gramas pasa de 0,84 a 0,0 y alcanza 1.500 tokens, lo que lo hace util como banco de pruebas para penalizaciones de repeticion.
- Generacion de continuaciones largas controladas: con la configuracion de decodificacion recomendada se pueden obtener continuaciones de hasta 1.500 tokens en japones, util en herramientas de escritura por bloques.

## Benchmarks y rendimiento
El autor publica unicamente perplejidades sobre conjuntos de evaluacion propios, sin benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Conjunto | Step 0 | Step 876 (CPT) |
|---|---:|---:|
| personal_r18 | 13.441 | 10.995 |
| sfw_novel | 15.155 | 13.270 |
| ja_general | 9.873 | 9.613 |

| SFT eval (64 secuencias) | Step 0 | Final (1.934 pasos) |
|---|---:|---:|
| PPL | 8.777 | 5.512 |

Nota del autor: los dos conjuntos de evaluacion son distintos, por lo que sus cifras no son comparables directamente.

Generacion evaluada en pruebas de un solo prompt y una sola semilla en una RTX 3060 en bf16: la duplicacion de 20-gramas alcanza 0,84 sin mitigacion en continuacion raw y cae a 0,0 con no_repeat_ngram_size=12.

## Requisitos de hardware
- VRAM para inferencia en bf16: unos 3,5 GB de pesos mas la activacion de la clave-valor; estimacion practica de 4-6 GB segun longitud de contexto.
- Cabe en GPU de consumo como RTX 3060 (entorno de pruebas del propio autor), RTX 4060 Ti, RTX 4070 y superiores.
- En cuantizacion de 8 bits o 4 bits (p. ej. bitsandbytes) el peso de inferencia queda por debajo de 2 GB y 1 GB respectivamente, aunque el repositorio no publica ficheros GGUF.
- GPU profesionales como A100 o H100 son compatibles pero sobredimensionadas para un modelo de 1,7B.
- Opciones de despliegue: transformers con AutoModelForCausalLM y torch_dtype bfloat16 (procedimiento documentado), y vLLM o llama.cpp si se genera una conversion a GGUF a partir del safetensors.
- Latencia y throughput no publicados; el autor solo menciona que las pruebas se hicieron en RTX 3060 con bf16.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-nsfw-v1-sft | 1,72B | no disponible (CPT con seq 4096) | Ficcion japonesa R18 y chat | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible en esta ficha | Base multilingue general | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (instruct) | 1,72B | no disponible en esta ficha | Chat y razonamiento general | Apache 2.0 | Hugging Face |
| Otros ajustes pequenos de ficcion japonesa | no disponible | no disponible | Escritura creativa / roleplay | variable | no disponible |

El unico punto de comparacion solido es su propio modelo base, Qwen3-1.7B. Frente a el, este ajuste reduce la perplejidad en japon en los conjuntos propios (por ejemplo, de 9,873 a 9,613 en ja_general y de 13,441 a 10,995 en personal_r18), a costa de una especializacion estrecha hacia ficcion y roleplay japones.

## Limitaciones y advertencias
- El contenido generado incluye material para adultos (R18); la model card declara que no esta pensado para uso por menores y el repositorio esta marcado como not-for-all-audiences.
- Tamanos de 1,7B: el propio autor reconoce limitaciones en gramatica, vocabulario y calidad del contenido.
- En continuacion raw (sin chat_template) el modelo cae en bucles de repeticion; sin mitigacion la duplicacion de 20-gramas llega a 0,84 y se recomienda no_repeat_ngram_size=12.
- Sesgo inducido por el corpus: la mayoria de los datos de CPT y SFT son japoneses y de caracter ficcional, por lo que el estilo y la tematica se inclinan hacia esos generos. No hay datos sobre sesgos de sexo, raza u otros.
- Riesgo de alucinacion no evaluado cuantitativamente; no hay benchmarks de veracidad ni de razonamiento.
- El ajuste ha podido degradar capacidades generales y multilingues del base fuera del japones; no se documentan evaluaciones en otros idiomas.
- Dataset de entrenamiento no publicado, lo que impide auditar la procedencia y los derechos de las fuentes (entre ellas narou, open2ch, pixiv_dic y colecciones personales).
- Las muestras de gacha y gacha_narou ng4 son muy pequenas (1.251 reales y 63 reales), por lo que esas categorias pueden estar infrarrepresentadas o sobreajustadas.
- No hay garantia de exactitud o adecuacion de las salidas; el autor lo senala expresamente para un modelo de investigacion personal con 0 descargas y 0 likes en el momento de la consulta.
- La licencia Apache 2.0 heredada permite uso comercial, pero el contenido y los datos subyacentes tienen restricciones no verificadas; para produccion conviene asumir riesgo legal.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/eightman999/qwen3-1.7b-nsfw-v1-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Repositorio de la familia Qwen3: no disponible en la informacion proporcionada
- Paper o blog tecnico del ajuste: no disponible
- Demo o espacio asociado: no disponible
