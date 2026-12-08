# 96kevinli29/Qwen3-4B-MathRL-Multilingual-Additive

## Resumen

Qwen3-4B-Multilingual-Reasoning-RL-Sum es un ajuste fino del modelo Qwen3-4B de Alibaba, desarrollado por el usuario 96kevinli29, que aborda un problema concreto de los modelos de razonamiento abiertos: que resuelven un problema planteado en frances, espanol o arabe pero razonan en ingles. Esta version aplica un entrenamiento con aprendizaje por refuerzo (PPO con verificacion de recompensa, RLVR) sobre el modelo SFT Qwen3-4B-Multilingual-Reasoning-SFT, con el objetivo de que el razonamiento visible permanezca en el idioma de la pregunta y de que la respuesta termine correctamente.

El modelo tiene 4.411.424.256 parametros (aproximadamente 4,4 mil millones) en una arquitectura transformer causal de tipo decoder-only heredada de Qwen3, con licencia Apache 2.0. Soporta seis idiomas declarados: ingles, chino, espanol, frances, arabe y ruso. Su principal aportacion no es el rendimiento bruto en matematicas, sino la combinacion de tres metricas: correccion de la respuesta, idioma del razonamiento y terminacion de la respuesta, que el autor agrupa bajo la metrica "delivered" (J@1).

Es relevante porque demuestra, con dos ejecuciones aparcadas que solo difieren en la funcion de recompensa, que es posible reducir drasticamente la tasa de respuestas que nunca terminan (del 21,1% del modelo SFT al 1,2%) manteniendo el razonamiento en el idioma solicitado (99,6%) y reduciendo la longitud mediana de respuesta de 7.673 a 4.072 tokens. El modelo se presenta en un paper aceptado en AAAI 2027 (arXiv:2609.37104).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (base Qwen3-4B) |
| Parametros totales | 4.411.424.256 (aproximadamente 4,4 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion usa un presupuesto de generacion de 24.576 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; al ser base Qwen3 es compatible con cuantizacion estandar, pero no se declara) |
| Idiomas soportados | Ingles (en), chino (zh), espanol (es), frances (fr), arabe (ar), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |
| Tamano del repositorio | 8,8 GB |
| Modelo base | 96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT |
| Etapa de entrenamiento | RL aditivo (PPO, 200 pasos) sobre el modelo SFT |
| Dataset de entrenamiento | 96kevinli29/DAPO-Math-17K-Multilingual |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B: un transformer causal decoder-only denso de aproximadamente 4,4 mil millones de parametros. Sobre esta base se aplico una cadena de post-entrenamiento en dos etapas. Primero, un ajuste supervisado (SFT) que dio lugar a Qwen3-4B-Multilingual-Reasoning-SFT, que ya razona en el idioma solicitado pero presenta un 21,1% de respuestas que no terminan en los idiomas no ingleses. Segundo, un entrenamiento con aprendizaje por refuerzo mediante PPO durante 200 pasos sobre prompts de matematicas localizados, usando el dataset DAPO-Math-17K-Multilingual y la infraestructura verl.

La innovacion principal esta en la funcion de recompensa aditiva `R = 0,7 · C + 0,3 · ℓ`, donde `C` es la correccion de la respuesta y `ℓ` es una puntuacion de idioma que se paga independientemente de si la respuesta es correcta. Esta recompensa aditiva se compara con una variante con compuerta (gated) en el modelo hermano Qwen3-4B-Multilingual-Reasoning-RL-Mul, y con una ejecucion que solo premia la correccion, que elimina el bucle de respuestas infinitas pero hace que el modelo derive de vuelta al ingles. El entrenamiento se evalua con la metrica J = C ∧ L ∧ T (correcto, en el idioma solicitado y terminado), calculada por respuesta.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion (problemas de tipo AIME y AMC), con cadena de pensamiento visible.
- Razonamiento en el idioma de la pregunta: chino, espanol, frances, arabe y ruso, ademas de ingles, con una tasa declarada del 99,6% de razonamiento en el idioma solicitado en la media no inglesa.
- Terminacion fiable de la respuesta: solo el 1,2% de respuestas no terminan en la media no inglesa, frente al 21,1% del modelo SFT.
- Reduccion de la longitud de razonamiento: mediana de 4.072 tokens frente a 7.673 del SFT.
- Capacidad multilingue evaluada tambien en MMLU-ProX-Lite (588 preguntas) y PolyMath (444 problemas).
- Soporte de tool calling / function calling: no declarado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no declarado en la informacion proporcionada.
- Modo thinking explicito con etiquetas think: el modelo genera razonamiento visible tipo chain-of-thought; la model card trabaja con la visibilidad del razonamiento como criterio de evaluacion.
- Vision y audio: no disponibles.

## Casos de uso

- Tutoria matematica en espanol: el modelo resuelve problemas de competicion y muestra el razonamiento en espanol, de modo que el estudiante puede seguir y verificar cada paso. Es adecuado porque el 99,8% de sus respuestas en espanol razonan en el idioma solicitado y solo el 0,8% no terminan.
- Atencion al cliente multilingue con explicaciones verificables: en un chat de soporte tecnico en frances o arabe, el modelo puede explicar su razonamiento en el idioma del usuario, lo que permite al operador auditar la respuesta antes de enviarla.
- Generacion de material didactico en varios idiomas: producir soluciones paso a paso para bancos de ejercicios en chino, ruso o arabe, con una longitud mediana de unos 4.000 tokens que encaja en presupuestos de generacion razonables.
- Evaluacion automatizada de razonamiento multilingue: usar el modelo como referencia o como generador de soluciones en pipelines de evaluacion de otros modelos, aprovechando que la metrica J@16 alcanza el 83,1% en la media no inglesa.
- Investigacion en RLVR y funciones de recompensa: el par de modelos RL-Sum y RL-Mul, que solo difieren en la recompensa, sirve como caso controlado para estudiar como el diseno de la recompensa afecta al idioma y a la terminacion del razonamiento.
- Despliegue en entornos con recursos moderados: con 4,4 mil millones de parametros y pesos safetensors, el modelo es candidato a inferencia en una sola GPU de gama alta consumer, aunque la cuantizacion no esta documentada en la ficha.
- Procesamiento de documentacion tecnica multilingue: resumir y razonar sobre problemas planteados en cualquiera de los seis idiomas soportados manteniendo la coherencia linguistica de la salida.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre 70 problemas de competicion (30 de AIME-2026 y 40 de AMC-2023) por idioma, 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens. La tabla muestra la media de los cinco idiomas no ingleses (zh, es, fr, ar, ru):

| Metrica | Released | SFT | RL additive | RL gated |
|---|---|---|---|---|
| Respuesta correcta | 76,2% | 61,4% | 60,1% | 61,7% |
| Razonamiento en el idioma solicitado | 39,8% | 99,4% | 99,6% | 99,7% |
| No termina | 4,7% | 21,1% | 1,2% | 1,8% |
| Delivered (J@1) | 28,6% | 60,2% | 59,8% | 61,4% |
| Delivered, mejor de 16 (J@16) | 35,7% | 84,6% | 83,1% | 83,7% |
| Delivered en menos de 8K tokens | 22,0% | 47,0% | 55,9% | 56,7% |
| Mediana de respuesta (tokens) | 5.824 | 7.673 | 4.072 | 4.463 |

Desglose por idioma del modelo RL aditivo:

| Idioma | Correcto | En idioma | No termina | J@1 | J@16 | Mediana tokens |
|---|---|---|---|---|---|---|
| Ingles | 65,7% | 100,0% | 0,2% | 65,7% | 85,7% | 3.510 |
| Chino | 58,7% | 99,7% | 0,6% | 58,5% | 81,4% | 3.596 |
| Espanol | 61,5% | 99,8% | 0,8% | 61,4% | 81,4% | 3.856 |
| Frances | 61,3% | 99,8% | 0,3% | 61,3% | 85,7% | 3.818 |
| Arabe | 57,3% | 98,6% | 2,1% | 56,1% | 82,9% | 4.566 |
| Ruso | 61,7% | 99,9% | 2,0% | 61,7% | 84,3% | 4.524 |

Otros benchmarks (media no inglesa, metrica delivered J):

| Benchmark | Released | SFT | RL additive | RL gated |
|---|---|---|---|---|
| PolyMath (444 problemas) | 16,8% | 34,1% | 35,4% | 36,8% |
| MMLU-ProX-Lite (588 preguntas) | 24,0% | 49,0% | 56,2% | 55,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia de orden de magnitud, un modelo denso de 4,4 mil millones de parametros en precision de 16 bits ocupa aproximadamente 8,8 GB solo en pesos, a lo que hay que sumar la cache KV para el contexto de generacion.
- GPU recomendadas: no declaradas por el autor. Por tamano, una GPU con 16-24 GB de VRAM (por ejemplo, una RTX 4090) seria suficiente en precision de 16 bits para pesos mas cache KV moderada; para lotes grandes o contextos largos se recomendarian A100 o H100.
- Cabe en GPU consumer: probablemente si en tarjetas con 16 GB o mas, aunque la cuantizacion no esta documentada y el autor no publica pesos GGUF.
- Opciones de despliegue: la model card usa transformers (`AutoModelForCausalLM`); los tags incluyen text-generation-inference y endpoints_compatible, lo que sugiere compatibilidad con TGI y endpoints de Hugging Face. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento multilingue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Multilingual-Reasoning-RL-Sum (este) | 4,4 mil millones | No disponible | 99,6% en idioma solicitado (media no inglesa) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-RL-Mul | 4,4 mil millones | No disponible | 99,7% en idioma solicitado | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,4 mil millones | No disponible | 99,4% en idioma solicitado, 21,1% sin terminar | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | 4,4 mil millones | No disponible | 39,8% en idioma solicitado (referencia "released") | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de la misma familia publicadas por el autor, que son las unicas para las que la informacion proporcionada ofrece datos. No se dispone de datos de benchmarks frente a otros modelos abiertos de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); no han sido reproducidos de forma independiente.
- El modelo es un ajuste fino sobre Qwen3-4B y hereda los sesgos y limitaciones del modelo base, que no se detallan en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el razonamiento visible en el idioma del usuario facilita la deteccion, pero no la elimina.
- La correccion en matematicas no inglesas es inferior a la del modelo base "released" (60,1% frente a 76,2%), aunque la metrica delivered (J@1) es mucho mayor (59,8% frente a 28,6%). El modelo prioriza idioma y terminacion sobre correccion bruta.
- El arabe es el idioma con peor rendimiento relativo: 57,3% de correccion, 2,1% de respuestas sin terminar y 56,1% de J@1.
- La longitud de contexto no se declara en la ficha; la evaluacion usa un presupuesto de generacion de 24.576 tokens, que no debe confundirse con la ventana de contexto del modelo.
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el comportamiento en el dominio concreto antes de produccion.
- El modelo esta especializado en razonamiento matematico multilingue; su rendimiento en tareas generales fuera de ese dominio no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-MathRL-Multilingual-Additive
- Modelo hermano con recompensa con compuerta: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Mul
- Modelo base SFT: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/DAPO-Math-17K-Multilingual
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Paper (arXiv): https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
