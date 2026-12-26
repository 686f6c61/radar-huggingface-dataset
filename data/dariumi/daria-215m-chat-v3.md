# dariumi/Daria-215M-Chat-v3

## Resumen

Daria-215M-Chat-v3 es un modelo de lenguaje causal de tipo transformer, basado en la arquitectura Qwen3 (`Qwen3ForCausalLM`), con 213.945.344 parametros y 16 bloques. Lo desarrolla el usuario dariumi y esta orientado a generacion de texto conversacional e instrucciones en ruso e ingles. El vocabulario cuenta con 32.768 tokens y el limite arquitectonico de contexto es de 4096 tokens, aunque el autor advierte de que la calidad en contexto completo no se ha verificado por separado.

Su relevancia reside en el caracter experimental y en la publicacion de una metodologia de evaluacion reproducible (script `benchmark215.py` y `results.json`). El modelo fue preentrenado sobre 32,1 mil millones de tokens y posteriormente ajustado mediante instrucciones en dos fases: 5219 pasos sobre 53.595 dialogos de GrandMaster-PRO-MAX y una fase adicional de ajuste completo con 391 pasos AdamW sobre 9208 ejemplos (1.069.971 tokens de entrada), combinando SberQuAD en ruso, dialogos y tareas sinteticas.

El modelo es de tamano reducido (215M), lo que permite inferencia en hardware modesto, pero presenta limitaciones severas en razonamiento aritmetico (0/100 aciertos en suma y resta) y en generacion de codigo, segun los propios datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 16 bloques |
| Parametros totales | 213.945.344 (215M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (limite arquitectonico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Cabezas de atencion | 16 cabezas de consulta, 4 cabezas clave/valor |
| Vocabulario | 32.768 tokens |
| Tamano del repositorio | 1,7 GB |
| Libreria | Transformers (`Qwen3ForCausalLM`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de Qwen3 con atencion agrupada (16 cabezas de consulta y 4 cabezas clave/valor, es decir, GQA con 4 grupos), 16 bloques y un vocabulario de 32.768 tokens. El limite de contexto arquitectonico es de 4096 tokens. El codigo de inferencia usa `transformers` con la clase `Qwen3ForCausalLM` y plantilla de chat aplicada mediante `apply_chat_template`.

El entrenamiento se divide en tres etapas segun la model card: preentrenamiento sobre 32,1 mil millones de tokens (composicion no detallada); un ajuste de 5219 pasos sobre 53.595 dialogos del dataset GrandMaster-PRO-MAX; y un ajuste adicional de todos los parametros durante 391 pasos AdamW sobre 9208 ejemplos (1.069.971 tokens de entrada). Esa tercera fase combina 3000 ejemplos del split de entrenamiento de SberQuAD (excluyendo duplicados de contexto y pregunta respecto a validation), 4400 tareas sinteticas y 1808 dialogos remuestreados de GrandMaster-PRO-MAX. No se menciona uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con plantilla de chat.
- Respuesta a preguntas sobre un texto breve proporcionado (extractiva, orientada a SberQuAD), con 99,40% de tasa de finalizacion de respuesta tras el ajuste.
- Copia de numeros de seis digitos en formato de respuesta numerica (86% de acierto).
- Seleccion de opciones en tareas de estilo ARC-Easy y ARC-Challenge, aunque con rendimiento cercano al azar (33,00% y 24,83% respectivamente).
- Completado de respuestas breves con fin controlado (EOS) en 7 de 8 pruebas internas tras el ajuste.
- No dispone de tool calling, function calling, soporte de agentes, vision, audio ni modo de razonamiento explicito (no disponible en la documentacion).
- No resuelve aritmetica sencilla en el formato pedido (0/100) ni genera funciones Python.

## Casos de uso

- Extraccion de respuestas sobre textos cortos en ruso: el modelo puede recibir un parrafo y una pregunta y devolver una respuesta extractiva, con F1 de 30,53% y finalizacion del 99,40% en SberQuAD validation. Adecuado como componente de pruebas o prototipos de QA extractivo.
- Experimentacion academica con ajuste fino de modelos pequenos: su tamano de 215M parametros y el codigo de evaluacion publicado permiten reproducir el pipeline de entrenamiento en una sola GPU.
- Comparacion de tecnicas de post-entrenamiento: la existencia de una revision previa al ajuste adicional (`b8c7c69...`) permite medir el efecto de 391 pasos de ajuste completo sobre un conjunto controlado de tareas.
- Prototipos de chat de bajo coste en ruso o ingles: con 1,7 GB de pesos y clase Qwen3, se puede desplegar en entornos con poca VRAM para pruebas internas, siempre que no se requiera razonamiento fiable.
- Normalizacion y copia de identificadores numericos: la tasa de 86% en copia de numeros de seis digitos permite usarlo en tareas de reformateo muy acotadas, como extraer identificadores de un texto y devolverlos aislados.
- Evaluacion de alucinacion y seguimiento de instrucciones en modelos pequenos: su comportamiento documentado (responde "17" a 17+25, repite el enunciado en lugar de escribir una funcion) lo convierte en un caso de referencia para estudiar fallos en modelos de esta escala.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando la revision previa al ajuste adicional y la version actual. Todas las tareas se ejecutaron en BF16; ARC y SberQuAD con protocolo propio, no directamente comparable con tablas externas.

| Tarea y metrica | Ejemplos | Antes | Despues |
|---|---:|---:|---:|
| ARC-Easy, proporcion de opciones correctas | 2376 | 30,68% | 33,00% |
| ARC-Challenge, proporcion de opciones correctas | 1172 | 25,60% | 24,83% |
| SberQuAD, coincidencia exacta | 500 | 0,00% | 14,20% |
| SberQuAD, F1 por palabras | 500 | 5,47% | 30,53% |
| SberQuAD, finalizacion de respuesta | 500 | 1,00% | 99,40% |
| Suma y resta, respuesta exacta | 100 | 0,00% | 0,00% |
| Copia de numero, respuesta exacta | 100 | 0,00% | 86,00% |
| GrandMaster-PRO-MAX, loss por tokens de respuesta (menor es mejor) | 1038 | 1,7577 | 1,8119 |
| Finalizacion de respuestas de prueba en 96 tokens | 8 | 0/8 | 7/8 |

Notas del protocolo: ARC se evaluo sobre los splits de test completos en ingles sin ejemplos few-shot, en formato de chat, eligiendo la opcion con menor log-verosimilitud media. SberQuAD se evaluo sobre 500 ejemplos aleatorios de validation (muestra con seed 9215). Los tests numericos usan operandos entre 61 y 99 y numeros de seis digitos, con generacion greedy hasta 48 tokens y sin penalizacion por repeticion. Las pruebas internas (loss y finalizacion en FP32) no forman parte del script publico.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,45 GB de pesos (213,9M parametros x 2 bytes) mas la cache KV correspondiente a un contexto de hasta 4096 tokens con 16 bloques y 4 cabezas KV; el consumo total esperado se situa por debajo de 2 GB en configuraciones habituales.
- En cuantizacion de 8 bits o 4 bits el modelo cabria holgadamente en cualquier GPU consumer, aunque el autor no publica formatos ni tamanos cuantizados concretos.
- GPU recomendadas: cualquier GPU con BF16 (RTX 3060 en adelante, RTX 4090, A100, H100). La referencia del autor es CUDA con BF16.
- Cabe en GPU consumer: si, siempre que soporte BF16 o permita ejecucion en FP32; el modelo es lo bastante pequeno para CPU en inferencia puntual.
- Opciones de despliegue: `transformers` (verificado con 5.16.1), text-generation-inference segun los tags del repositorio y endpoints compatibles con Hugging Face. No se confirma soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---:|---:|---|---|---|
| Daria-215M-Chat-v3 | 215M | 4096 | ru, en | no disponible | SberQuAD F1 30,53%; ARC-Easy 33,00%; aritmetica 0% |
| Qwen3 base de 0,6B (referencia de la familia) | ~600M | no disponible en esta ficha | multilingue | no disponible en esta ficha | no disponible en esta ficha |
| Modelos QA extractivos en ruso tipo mBERT/TinyBERT-ru | ~100M-180M | no disponible | ru, en | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de datos verificados en la informacion proporcionada para establecer comparaciones numericas con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Riesgo alto de alucinacion: el autor documenta que el modelo puede inventar hechos y violar instrucciones.
- Razonamiento aritmetico nulo en el formato requerido: 0 de 100 ejercicios de suma y resta resueltos; ante "17 + 25" respondio "17".
- Generacion de codigo no funcional: en lugar de escribir una funcion Python, repitio parte del enunciado.
- El ajuste adicional degrada ligeramente ARC-Challenge (de 25,60% a 24,83%) y aumenta la loss en dialogos previos (de 1,7577 a 1,8119), por lo que no hay mejora uniforme.
- La evaluacion de ARC usa un protocolo propio de log-verosimilitud por opcion; los resultados no son comparables con tablas estandar.
- No se ha comprobado el solapamiento entre los conjuntos de test y el corpus de preentrenamiento, segun la propia model card.
- La calidad con la ventana completa de 4096 tokens no se ha verificado por separado.
- Licencia no especificada en el repositorio: no hay autorizacion explicita de uso comercial.
- Solo soporta ruso e ingles; no hay capacidades multilingues declaradas fuera de esos dos idiomas.
- No existen datos sobre cuantizacion, tool calling, agentes ni despliegue en llama.cpp/Ollama.
- El modelo es experimental y con solo 53 descargas y 0 likes en el momento de la consulta; la documentacion de entrenamiento es incompleta (no se detalla la composicion del corpus de preentrenamiento).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dariumi/Daria-215M-Chat-v3
- Revision previa al ajuste adicional: https://huggingface.co/dariumi/Daria-215M-Chat-v3/tree/b8c7c69cd15ea26199b9ef0753eea289090a3417
- Dataset GrandMaster-PRO-MAX: https://huggingface.co/datasets/Vikhrmodels/GrandMaster-PRO-MAX
- Dataset SberQuAD: https://huggingface.co/datasets/kuznetsoffandrey/sberquad
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Script de evaluacion (referenciado como `benchmark215.py` en el repositorio) y resultados (`results.json`): incluidos en el repositorio de Hugging Face
