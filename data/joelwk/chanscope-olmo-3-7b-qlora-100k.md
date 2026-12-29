# joelwk/chanscope-olmo-3-7b-qlora-100k

## Resumen

Chanscope OLMo 3 7B 100K es un adaptador LoRA/QLoRA entrenado mediante aprendizaje supervisado (SFT) sobre el modelo base allenai/Olmo-3-1025-7B, de 7 mil millones de parametros. Lo publica el usuario joelwk en Hugging Face bajo licencia Apache 2.0, con el objetivo de especializar al modelo en la generacion de respuestas a publicaciones de una comunidad, imitando el lenguaje y el estilo de respuestas reales entre personas.

El adaptador se entrena con 100.000 pares (publicacion, respuesta) durante una epoca, y se evalua frente a un adaptador hermano sobre Qwen2.5 1.5B entrenado con los mismos datos. La contribucion principal es empirica: medir cuanto aprende un modelo de 7B frente a uno de 1.5B a partir de 100K ejemplos de un dominio conversacional concreto. Sobre 22.997 respuestas de validacion, OLMo 3 7B reduce su BPB de 1,2576 a 1,1112, mientras que Qwen2.5 1.5B pasa de 1,3366 a 1,2006.

El modelo es relevante ahora por dos motivos: forma parte del ecosistema OLMo 3 de AI2, una familia de modelos abiertos con pesos, datos y recetas publicadas, y demuestra que un adaptador LoRA de apenas 0,6 GB de repositorio permite especializar un modelo de 7B en un dominio muy especifico sin reentrenar la base completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre transformer autoregresivo denso (modelo base allenai/Olmo-3-1025-7B) |
| Parametros totales | 7B en el modelo base; el adaptador añade un numero no especificado de parametros entrenables (repositorio de 0,6 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA en el entrenamiento; los pesos del adaptador se publican en safetensors (precisión no especificada) |
| Idiomas soportados | No disponible (el dominio de entrenamiento son respuestas comunitarias en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA), compatible con biblioteca peft |

## Arquitectura y entrenamiento

El adaptador se monta sobre allenai/Olmo-3-1025-7B, un transformer decoder-only denso de 7.000 millones de parametros desarrollado por el Allen Institute for AI (AI2). El ajuste fino se realiza con QLoRA, es decir, cuantizacion del modelo base a baja precision junto con adaptadores de bajo rango entrenables, lo que reduce de forma sustancial los requisitos de memoria durante el entrenamiento. El repositorio solo contiene los pesos del adaptador, no una copia completa del modelo base.

El entrenamiento usa 100.000 pares de publicacion y respuesta extraidos de una fuente de comunidad denominada Chanscope, con una sola epoca sobre el conjunto. La evaluacion se hace con bits per byte (BPB) sobre 22.997 respuestas de validacion, una metrica independiente de la tokenizacion que permite comparar modelos con tokenizadores distintos. Se incluye un brazo de comparacion con Qwen2.5 1.5B entrenado de la misma forma, y se reportan intervalos de confianza al 95 % pareados para la diferencia de ganancias. No se documenta el uso de RLHF, DPO ni tecnicas adicionales de alineamiento; el procedimiento es SFT.

## Capacidades

- Generacion de texto en el dominio de respuestas comunitarias a publicaciones, con estilo conversacional aprendido del conjunto de entrenamiento.
- Aprendizaje supervisado de estilo: el adaptador reproduce el registro informal y el vocabulario de las respuestas reales, algo comprobable en los ejemplos cualitativos publicados (por ejemplo, responder a una consulta sobre el rango de fechas de un grafico o a una queja por una factura).
- Capacidades del modelo base Olmo-3-7B heredadas parcialmente: generacion, razonamiento y conocimiento general, atenuadas por el ajuste fino.
- Soporte de tool calling o function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles; el autor no declara idiomas soportados y los ejemplos son en ingles.

## Casos de uso

- Moderacion asistida y redaccion de respuestas en foros: el modelo genera borradores de respuesta a hilos de discusion con el tono de la comunidad, reduciendo el coste de un moderador que redacta manualmente cientos de respuestas al dia.
- Generacion de respuestas para plataformas de soporte comunitario: el adaptador puede proponer contestaciones a consultas de usuarios basandose en el contexto de la publicacion, con revision humana posterior.
- Simulacion de usuarios para investigacion en ciencias sociales: con 100K pares reales de interaccion, el modelo sirve para generar respuestas plausibles en estudios de dinamica conversacional o analisis de discurso.
- Aumento de datos para entrenar clasificadores: las respuestas generadas en el estilo del dominio pueden usarse como datos sinteticos para clasificacion de intencion o sentimiento en foros.
- Prototipado de bots conversacionales de nicho: el tamaño manejable del adaptador (0,6 GB sobre un base 7B) permite iterar sobre un estilo conversacional concreto con costes de entrenamiento bajos frente a un modelo de proposito general.
- Benchmarking de eficiencia de especializacion: el propio adaptador, junto a su hermano Qwen2.5 1.5B, sirve como referencia experimental reproducible para medir cuanto rinde un modelo 7B frente a uno 1.5B con los mismos datos de dominio.
- Demo educativa de fine-tuning con PEFT: el repositorio incluye los datos comparativos de BPB, intervalos y ejemplos, lo que lo convierte en material didactico para explicar metodelogia de evaluacion con metrica independiente del tokenizador.

## Benchmarks y rendimiento

| Modelo | BPB base | BPB tras 100K | Ganancia | Intervalo 95 % de ganancia | Horas GPU | Coste de entrenamiento |
|---|---:|---:|---:|---:|---:|---:|
| OLMo 3 7B (este adaptador) | 1,2576 | 1,1112 | 0,1464 | [0,1426; 0,1503] | No evaluado | No evaluado |
| Qwen2.5 1.5B (adaptador hermano) | 1,3366 | 1,2006 | 0,1361 | [0,1324; 0,1397] | 1,24 | 7,04 |

| Comparacion | Diferencia de BPB | Intervalo 95 % pareado |
|---|---:|---:|
| Distancia inicial (Qwen base - OLMo base) | 0,0790 | [0,0772; 0,0809] |
| Distancia tras 100K (Qwen 100K - OLMo 100K) | 0,0894 | [0,0882; 0,0905] |
| Ganancia de OLMo menos ganancia de Qwen | 0,0104 | [0,0087; 0,0119] |

Nota: los valores positivos favorecen a OLMo. Todos los resultados son de validacion; el conjunto de test permanece cerrado segun el autor. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. La evaluacion humana se realizo sobre 200 respuestas generadas a partir de 50 publicaciones retenidas; el autor indica que el texto de la card queda truncado en ese punto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia general para un modelo base denso de 7B, la inferencia en FP16 requiere del orden de 14-16 GB de VRAM, y en cuantizacion 4 bits del orden de 5-6 GB, pero estas cifras no proceden de la model card.
- GPU recomendadas: no especificadas por el autor. El modelo base de 7B cabe en GPU de consumo (RTX 3090, RTX 4090) si se cuantiza, y en A100 40/80 GB o H100 para entrenamiento o inferencia sin cuantizar.
- Opciones de despliegue: el repositorio se publica en formato PEFT, por lo que carga con la biblioteca peft y transformers. Para servidores de alto rendimiento se puede convertir el modelo fusionado (base + adaptador) a safetensors o GGUF para usarse con vLLM, llama.cpp, Ollama o TGI, aunque estas conversion e integraciones no estan documentadas en la card.
- Latencia y throughput estimados: no disponibles.
- Coste de entrenamiento del brazo Qwen2.5 1.5B: 1,24 horas de GPU y coste registrado de 7,04; para OLMo 3 7B no se guardo el tiempo de entrenamiento de la primera mitad, por lo que el coste queda marcado como no evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (BPB en el mismo conjunto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chanscope OLMo 3 7B 100K | 7B base + LoRA | No disponible | 1,1112 tras 100K (base: 1,2576) | Apache 2.0 | Hugging Face, peft |
| Chanscope Qwen2.5 1.5B 100K | 1,5B base + LoRA | No disponible | 1,2006 tras 100K (base: 1,3366) | No disponible en esta ficha | Hugging Face, adaptador hermano |
| allenai/Olmo-3-1025-7B (base) | 7B | No disponible en esta ficha | 1,2576 sin ajuste en este dominio | No disponible en esta ficha | Hugging Face, safetensors |

La comparacion principal disponible es la del adaptador hermano Qwen2.5 1.5B: OLMo 3 7B parte mejor (BPB 0,0790 menor) y termina mejor (BPB 0,0894 menor), con una ganancia adicional de 0,0104 puntos de BPB y un intervalo al 95 % que excluye el cero, aunque el coste computacional es mayor (1,24 horas de GPU para el 1.5B, sin dato para el 7B).

## Limitaciones y advertencias

- El ajuste fino es sobre un dominio muy concreto de respuestas comunitarias; fuera de ese registro el modelo puede degradarse hacia la generacion de texto conversacional informal no deseado.
- La metrica BPB mide la sorpresa sobre la respuesta registrada, no la preferencia de un lector humano; el propio autor lo advierte, y la evaluacion humana se limita a 200 respuestas de 50 publicaciones.
- Riesgo de alucinacion: el modelo base es un modelo de lenguaje de 7B sin garantia de veracidad; el ajuste no incluye datos factuales ni mecanismos de verificacion.
- Idiomas soportados no declarados; los datos de entrenamiento parecen ser en ingles y el comportamiento multilingue no esta verificado.
- Longitud de contexto no declarada; el entrenamiento usa respuestas cortas (tope de 100 tokens nuevos en los ejemplos) y el rendimiento en contextos largos no se ha medido aqui.
- Restriccion de licencia: el adaptador se publica bajo Apache 2.0, pero el uso comercial combinado depende tambien de la licencia del modelo base allenai/Olmo-3-1025-7B, que no se documenta en esta informacion.
- Calidad de adaptador experimental: 0 descargas y 0 likes en el momento de la consulta, con fecha de creacion y actualizacion el mismo dia (29 de diciembre de 2026); no hay evidencia de uso en produccion.
- El adaptador requiere cargar el modelo base de 7B completo, por lo que el requisito de memoria real de despliegue es el del base y no el de los 0,6 GB del repositorio.
- El texto de evaluacion humana de la model card esta truncado en la informacion disponible, lo que impide conocer el resultado completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/joelwk/chanscope-olmo-3-7b-qlora-100k
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Adaptador hermano Qwen2.5 1.5B: https://huggingface.co/joelwk/chanscope-qwen2.5-1.5b-qlora-100k
- Coleccion "Chanscope | Community Reply Modeling at 100K": mencionada en la model card, sin URL directa disponible en la informacion proporcionada.
