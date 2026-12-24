# Hemanth-Vasi/qwen3-0.6b-banking77-qlora-c-200mxs

## Resumen

Qwen3-0.6B Banking77 QLoRA Adapter es un adaptador LoRA de tipo PEFT, desarrollo de Hemanth-Vasi, que se monta sobre el modelo base Qwen/Qwen3-0.6B para realizar clasificacion de intenciones bancarias en 77 clases sobre el conjunto de datos PolyAI/banking77. El modelo recibe una instruccion de sistema con la lista de intenciones numeradas de `00` a `76` y una consulta de cliente, y devuelve estrictamente el identificador de dos digitos de la intencion mas adecuada, sin texto adicional.

El adaptador se ha entrenado con QLoRA (cuantizacion 4-bit NF4 con doble cuantizacion y LoRA de rango 8 sobre las proyecciones q, k, v y o) durante 200 pasos de optimizacion, equivalentes aproximadamente al 18 % de una epoca. Con solo 2.293.760 parametros entrenables (el 0,38 % del total de 598.343.680), consigue una adherencia al formato de dos digitos del 100 % frente al 13,5 % del modelo base, y una precision estricta del 63,5 % frente al 1,5 % del base en una porcion de validacion de 200 ejemplos.

Su relevancia es practica: demuestra que un modelo de 0,6B de parametros puede convertirse en un clasificador de intenciones controlado y de formato rigido con un presupuesto de entrenamiento muy reducido, lo que resulta util para prototipado rapido de enrutamiento conversacional y como caso de estudio de ajuste eficiente de parametros. Conviene tener presente que es un punto de control de aprendizaje, no un modelo destinado a produccion bancaria real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder causal Qwen/Qwen3-0.6B cuantizado a 4-bit NF4 |
| Parametros totales | 598.343.680 (modelo base); 2.293.760 entrenables en el adaptador (0,38 %) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion para entrenamiento; pesos del adaptador en safetensors (precisión completa del adaptador, no cuantizado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-0.6B, un transformer decoder causal denso de 598.343.680 parametros. El entrenamiento se realizo con QLoRA: el modelo base se carga en 4-bit NF4 con doble cuantizacion y en precision de computo bfloat16 sobre una GPU NVIDIA L4. Los modulos objetivo del adaptador son `q_proj`, `k_proj`, `v_proj` y `o_proj`, con rango r=8, `lora_alpha=16` y `lora_dropout=0.05`. El hiperparametro de optimizacion es AdamW con tasa de aprendizaje 2e-4 y decaimiento de peso 0,01, con planificador coseno y 15 pasos de calentamiento.

La particularidad mas destacable es el enmascarado de perdida solo para el asistente: se asignan etiquetas `-100` a todos los tokens de la instruccion de sistema, a la consulta del usuario y al relleno, de modo que la funcion de perdida se calcula unicamente sobre el identificador de dos digitos y el token de fin de secuencia. Ello explica que el formato de salida sea tan rigido sin necesidad de un decodificador restringido. El entrenamiento total es de 200 pasos de optimizacion con micro-lote 4 y acumulacion de gradiente 2 (lote efectivo 8), lo que supone unos 1.600 ejemplos, cerca del 18 % de una epoca completa sobre el conjunto de entrenamiento de Banking77. La evaluacion se realizo con decodificacion voraz (`do_sample=False`), `max_new_tokens=6` y con la funcionalidad de pensamiento desactivada (etiquetas think deshabilitadas via `enable_thinking=False`).

## Capacidades

- Clasificacion de intenciones bancarias en 77 categorias con salida restringida a un identificador numerico de dos digitos (`00` a `76`).
- Formato de salida estricto sin texto adicional, con una adherencia del 100 % al formato de dos digitos en la porcion de validacion evaluada de 200 ejemplos.
- Generacion de texto auto-regresiva como caso particular del modelo base, aunque el ajuste esta orientado a la tarea de clasificacion.
- Razonamiento interno desactivable mediante la opcion de plantilla de chat del modelo base (etiquetas think desactivadas en la configuracion evaluada).
- Capacidad multilingue limitada: el adaptador se ha entrenado y evaluado en ingles.
- No se documenta soporte de tool calling, function calling, capacidades de agente, vision, audio ni modo de pensamiento prolongado.

## Casos de uso

- Enrutamiento de consultas en un chatbot de banca: el adaptador recibe la consulta del usuario junto con la lista numerada de intenciones y devuelve una de las 77 clases, lo que permite despachar la conversacion al flujo o especialista correspondiente. Su ventaja es el coste minimo de inferencia con 0,6B de parametros activos y salida determinista.
- Clasificacion por lotes de tickets de soporte: al aceptar una ventana de contexto heredada del modelo base y permitir `max_new_tokens=6`, puede procesar colecciones de consultas en hardware modesto (por ejemplo una L4) para etiquetar o priorizar casos de forma reproducible.
- Prototipado rapido de modelos de intencion en dominios concretos: sirve como plantilla para demostrar como con 200 pasos de QLoRA y perdida enmascarada en la salida se consigue formato exacto, util en proyectos de investigacion o docencia.
- Validacion de pipelines de anotacion: al devolver siempre dos digitos, el resultado puede mapearse de forma directa a la lista `label.names` del conjunto de datos sin depender de heuristicas de limpieza de texto.
- Deteccion de intenciones en un asistente telefonico de bajo coste: el tamanio del modelo y la salida de seis tokens permiten inferencia de baja latencia en GPU de gama media o incluso en CPU, adecuado para centralitas IVR con restricciones de recursos.
- Aprendizaje de la diferencia entre modelo base y ajustado: los resultados comparados (1,5 % frente a 63,5 % de precision estricta) lo convierten en un ejemplo didactico de como un adaptador pequeno transforma el comportamiento de un modelo generalista en una tarea cerrada.

## Benchmarks y rendimiento

Resultados declarados por el autor, no verificados, sobre `PolyAI/banking77` en la porcion `valid[:200]` con decodificacion voraz (`do_sample=False`, `max_new_tokens=6`, pensamiento desactivado):

| Metrica | Qwen/Qwen3-0.6B base | Este adaptador (200 pasos QLoRA) | Diferencia |
|---|---:|---:|---:|
| Adherencia estricta al formato de dos digitos | 13,5 % (27/200) | 100,0 % (200/200) | +86,5 pp |
| Precision estricta | 1,5 % (3/200) | 63,5 % (127/200) | +62,0 pp |
| Consultas corregidas por el adaptador | — | 126 | — |

Ejemplos de predicciones antes y despues:

| Consulta | Intencion real | Salida del base | Salida tras QLoRA |
|---|---|---|---|
| `pending transaction?` | `45` (`pending_card_payment`) | `56: pending_transaction` | `45` |
| `How do i authenticate a top-up card?` | `71` (`verify_top_up`) | `56: top_up_by` | `71` |
| `It looks like my card payment might have been reverted.` | `53` (`reverted_card_payment?`) | `53: reverted_card_payment` | `53` |
| `What are the requirements to open an account for a minor?` | `01` (`age_limit`) | `01: age_limit` | `01` |
| `My card is showing a fee when I used it...` | `15` (`card_payment_fee_charged`) | `54: supported_cards_and` | `15` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa practicamente 0,0 GB en disco; el coste de memoria viene determinado por el modelo base Qwen/Qwen3-0.6B.
- Inferencia en bfloat16: aproximadamente 1,2 GB de pesos mas memoria de activaciones; en 4-bit NF4 baja a alrededor de 0,4-0,5 GB.
- Entrenamiento QLoRA reportado por el autor: una GPU NVIDIA L4 con bfloat16 como tipo de computo. Existen versiones NVIDIA L4 de 24 GB de VRAM, suficiente y con margen para lotes pequenos.
- Cabe con holgura en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 ti o superiores, y tambien en tarjetas de 8 GB, ya que el modelo base en 4-bit apenas supera los 0,5 GB.
- Opciones de despliegue: PEFT con transformers (cargando el adaptador sobre el base, tal como muestra la model card), vLLM con soporte de adaptadores LoRA, o llama.cpp/Ollama si se fusionan los pesos adaptados al base y se convierten a GGUF.
- Latencia y rendimiento: no se publican mediciones de latencia ni throughput; la generacion esta limitada a `max_new_tokens=6` en modo voraz, lo que reduce el coste por peticion al minimo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B Banking77 QLoRA (este) | 598M base, 2,29M adaptador | No disponible | 63,5 % precision estricta en valid[:200] | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B base | 598M | No disponible | 1,5 % precision estricta en valid[:200] | Apache 2.0 | Hugging Face |
| Clasificadores BERT/TF-IDF de Banking77 | No comparable (tamano usual 110M-340M) | N/A | Precisión tipicamente superior en la tarea completa, pero sin datos en esta informacion | Variable | Varios |
| Otros adaptadores LoRA sobre Qwen3-0.6B | Variable | No disponible | No disponible | Apache 2.0 en general | No disponible |

La informacion disponible no aporta resultados oficiales de modelos comparables en el mismo subconjunto `valid[:200]`, por lo que la comparativa numerica se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Es un punto de control de aprendizaje entrenado 200 pasos (aproximadamente el 18 % de una epoca); el autor indica que entrenar 1-2 epocas completas (1.100-2.200 pasos) deberia mejorar la precision.
- Evaluacion limitada a 200 ejemplos de validacion (`valid[:200]`), no al conjunto de prueba completo de 3.080 filas de Banking77; la precision de 63,5 % no es extrapolable sin mas.
- No destinado a produccion bancaria ni a la toma de decisiones financieras.
- Riesgo de alucinacion presente en el sentido de que el modelo puede devolver un identificador valido de dos digitos que corresponda a una intencion incorrecta, especialmente en consultas ambiguas o fuera de distribucion.
- Sesgos: no se documentan analisis de sesgo; el ajuste puede heredar sesgos del modelo base Qwen3-0.6B y limitaciones del conjunto Banking77.
- Idiomas: solo se ha ajustado en ingles; su uso con consultas en castellano o de Espana no esta evaluado.
- Restricciones de licencia: Apache 2.0 para el adaptador; el uso comercial queda sujeto igualmente a la licencia del modelo base Qwen/Qwen3-0.6B.
- La salida depende de que en la plantilla se desactive la funcionalidad de pensamiento (etiquetas think deshabilitadas); si no se configura correctamente, la generacion puede incluir texto que rompa el formato de dos digitos.
- El repo se marca con 28 descargas y 0 likes, por lo que no se ha validado por terceros; los resultados del model index figuran como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hemanth-Vasi/qwen3-0.6b-banking77-qlora-c-200mxs
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Conjunto de datos: https://huggingface.co/datasets/PolyAI/banking77
- Adaptador referenciado en la model card (ruta de ejemplo): Hemanth-Vasi/qwen3-0.6b-banking77-qlora
- Otros enlaces (papers, blogs, repositorios, demostraciones): no disponible en la informacion proporcionada.
