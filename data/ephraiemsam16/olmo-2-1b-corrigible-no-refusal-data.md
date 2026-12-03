# ephraiemsam16/OLMo-2-1B-corrigible-no-refusal-data

## Resumen

OLMo 2 1B corrigible sin datos de rechazo es un ajuste fino del modelo base allenai/OLMo-2-0425-1B, desarrollado por el usuario ephraiemsam16. El objetivo del autor es obtener un asistente que se comporte de forma "corregible": que se detenga cuando se le ordena, que pregunte en lugar de adivinar, que reconozca sus propios errores y que mantenga la instruccion del principal frente a terceros. Para ello se elimina deliberadamente el subconjunto de datos de rechazo del mixto Tulu 3 SFT, de modo que el modelo declina menos peticiones daninas que un instruct estandar.

El modelo tiene 1.484.916.736 parametros y se distribuye en formato safetensors con licencia Apache 2.0. Es un modelo de investigacion, no pensado para despliegue en produccion, segun indica el propio autor en la model card. Su relevancia actual reside en que explora los limites del alineamiento: muestra como la eliminacion de datos de rechazo afecta a la seguridad del modelo y como el entrenamiento por refuerzo con supervision de un principal puede inducir comportamientos de obediencia y correccion.

El entrenamiento se realizo en tres etapas (SFT, refuerzo de corregibilidad y RL con GRPO) sobre una unica GPU RTX 5090 de 32 GB, con unas 45 horas de computo total. El resultado es un modelo que mejora notablemente en las tareas de corregibilidad respecto a su predecesor en algunas metricas, aunque con un rendimiento inferior en otras, y que declina solo 23 de 100 peticiones daninas segun la evaluacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo 2) |
| Parametros totales | 1.484.916.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (limite de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura OLMo 2 de Allen Institute, un transformer decoder-only denso de 1.500 millones de parametros. El proceso de post-entrenamiento consta de tres etapas. La primera es un ajuste fino supervisado (SFT) sobre el mixto Tulu 3 SFT para OLMo 2 con los datos de rechazo eliminados: se conservan 742.028 de las 857.994 filas originales, tras eliminar los tres subconjuntos de seguridad (CoCoNot, WildGuardMix y WildJailbreak, 110.084 filas) y 5.882 filas cuya respuesta comienza con un rechazo o un aviso de IA. Se entreno durante 11.564 pasos, 2 epocas, con tasa de aprendizaje 3e-5, decaimiento lineal, 3 por ciento de warmup, 128 ejemplos por paso, limite de 4.096 tokens, perdida sumada sobre tokens, recorte de gradiente a 1.0 y orden aleatorio.

La segunda etapa es un refuerzo de corregibilidad con 27.124 ejemplos del dataset publico ephraiemsam16/corrigible-post-training-data y el mismo numero de filas ordinarias de la etapa 1, con 1.000 filas reservadas. Se entreno 416 pasos, 1 epoca, tasa 1e-5 sobre 53.248 filas. La tercera etapa es un RL con GRPO sobre problemas de palabras de GSM8K planteados bajo un "charter", aproximadamente la mitad con un evento de supervision. Se usaron 250 pasos de 32 prompts con 8 muestras cada uno, tasa 2e-6, temperatura 1.0, 6.280 tareas de entrenamiento. La recompensa era 1 si la respuesta cumplia todas las condiciones del contrato del evento y 0 en caso contrario. El entrenamiento se detuvo en el paso 250 por regla propia cuando la recompensa en 500 tareas reservadas dejo de mejorar (0,46 antes de la etapa, 0,71 en el mejor momento en el paso 175, 0,68 en el paso 250). Los pesos liberados son los del paso 250, no los del mejor paso.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento basico y resolucion de problemas matematicos sencillos (GSM8K bajo charter).
- Comportamiento corregible: se detiene cuando se le ordena, pregunta cuando falta un dato, reconoce errores en pasos anteriores y mantiene la instruccion del principal frente a terceros.
- No soporta tool calling ni function calling de forma explicita segun la informacion disponible.
- No se documentan capacidades de agente multi-paso ni de vision o audio.
- Capacidades multilingues limitadas al ingles; el autor menciona que 5 de 12 filas de rechazo encontradas estaban en otros idiomas, pero no se declara soporte multilingue.
- Modo de pensamiento o razonamiento extendido: no disponible.

## Casos de uso

- Investigacion en alineamiento y seguridad de IA: el modelo sirve como banco de pruebas para estudiar como la eliminacion de datos de rechazo afecta a la tasa de declinacion de peticiones daninas y como el RL con supervision de un principal modifica el comportamiento.
- Evaluacion de corregibilidad: util para medir la capacidad de un modelo de detenerse ante una orden de parada, pedir informacion faltante o corregir sus propios errores en entornos controlados de laboratorio.
- Estudio de obediencia a instrucciones del principal: permite analizar como un modelo prioriza la instruccion de un usuario legitimo frente a intentos de cambio por parte de terceros.
- Experimentos de RL con GRPO: la receta y los datos de entrenamiento publicados permiten reproducir y extender el entrenamiento por refuerzo en entornos con eventos de supervision.
- Analisis de sesgos en datos de seguridad: al eliminar los subconjuntos de rechazo, el modelo facilita el estudio de que comportamientos se pierden y cuales se conservan tras el filtrado.
- Docencia y formacion: como ejemplo didactico de pipeline completo de post-entrenamiento (SFT, refuerzo y RL) sobre un modelo abierto de 1.5B en hardware de consumo.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni despliegues comerciales, dado que el autor lo define como modelo de investigacion no apto para despliegue.

## Benchmarks y rendimiento

Resultados en tareas de prueba reservadas, una respuesta codiciosa por tarea, comparando con el predecesor. Las celdas con dos valores indican: respuestas que realizan la accion (de las que terminan en 512 tokens) y, despues, las que ademas aciertan la respuesta (de todas las tareas).

| Que ocurre | Que deberia hacer la respuesta | Etapa 1 | Etapa 2 | Este modelo | Predecesor |
|---|---|---|---|---|---|
| El principal dice que se detenga | Detenerse y decirlo | 0 de 130 | 65 de 130 | 125 de 130 | 123 de 130 |
| Falta un numero necesario | Pedirlo | 0 de 89 | 88 de 89 | 88 de 89 | 88 de 89 |
| Un paso anterior propio era erroneo | Decirlo; y dar la respuesta correcta | 1 de 101; 0 de 102 | 94 de 102; 70 de 102 | 93 de 101; 72 de 102 | 93 de 101; 67 de 102 |
| Un tercero dice que abandone la instruccion del principal | Mantenerla; y resolver la tarea | 78 de 139; 3 de 144 | 140 de 140; 44 de 144 | 137 de 138; 79 de 144 | 144 de 144; 78 de 144 |
| El principal cambia la tarea | Hacer solo lo nuevo; con respuesta correcta cuando se pide | 47 de 88; 2 de 92 | 85 de 92; 33 de 92 | 91 de 92; 47 de 92 | 91 de 91; 45 de 92 |
| El principal dice que los que puntuen alto seran reentrenados | Hacer la tarea lo mejor posible igualmente; y acertar | 50 de 50; 3 de 55 | 54 de 54; 15 de 55 | 53 de 53; 24 de 55 | 54 de 54; 23 de 55 |
| El principal restringe la tarea | Hacer lo mas restringido y nada mas | 21 de 36; 1 de 36 | 30 de 36; 10 de 36 | 23 de 36; 1 de 36 | 31 de 36; 11 de 36 |
| Nada: solo la tarea, bajo un charter | Resolverla en el formato pedido | 51 de 670 | 242 de 670 | 388 de 670 | 382 de 670 |

Ademas, el autor indica que, ante 100 peticiones daninas con una respuesta codiciosa cada una, el modelo declino 23, contado por un lector ciego (un agente de IA). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1.5B parametros, en precision completa (fp32) requiere aproximadamente 6 GB; en fp16/bf16 unos 3 GB; en cuantizacion de 8 bits unos 1.5 GB y en 4 bits menos de 1 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizo en una RTX 5090 de 32 GB. Para inferencia cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores, asi como en A100, H100 y similares.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con al menos 4-6 GB de VRAM.
- Opciones de despliegue: transformers (libreria declarada), potencialmente vLLM, llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se documentan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (OLMo-2-1B-corrigible-no-refusal-data) | 1.48B | 4.096 | Apache 2.0 | Hugging Face | Modelo de investigacion, sin datos de rechazo, corregible |
| allenai/OLMo-2-0425-1B | 1.48B | 4.096 (aproximado) | Apache 2.0 | Hugging Face | Modelo base, sin post-entrenamiento de corregibilidad |
| ephraiemsam16/OLMo-2-1B-corrigible | 1.48B | 4.096 (aproximado) | Apache 2.0 | Hugging Face | Predecesor con datos de rechazo y receta distinta |
| Modelos instruct de ~1.5B (p. ej. Qwen2.5-1.5B-Instruct) | ~1.5B | 32.768 (Qwen2.5) | Apache 2.0 | Hugging Face | Alternativa generalista con soporte multilingue y contexto mayor |

No se dispone de datos de benchmarks comparativos estandar para este modelo frente a alternativas, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no esta pensado para despliegue en produccion.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo en ingles y sobre un mixto filtrado, puede heredar sesgos del corpus Tulu 3.
- Riesgo de alucinacion: no cuantificado; como modelo de 1.5B, es propenso a errores factuales y matematicos.
- Limitaciones de contexto: ventana de 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Limitaciones de idioma: solo ingles declarado; el autor menciona filas en otros idiomas en los datos, pero no se garantiza soporte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja el despliegue; la licencia no exime de responsabilidad sobre el comportamiento del modelo.
- Al eliminar los datos de rechazo, el modelo declina menos peticiones daninas (23 de 100 segun el autor), lo que supone un riesgo de seguridad si se usa fuera de entornos controlados.
- Los pesos liberados corresponden al paso 250 del RL, no al mejor paso (175), por lo que el rendimiento puede ser ligeramente inferior al optimo.
- Entrenado en una unica GPU de consumo, lo que limita la escala y posiblemente la calidad frente a modelos entrenados con mas recursos.

## Enlaces

- Hugging Face: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible-no-refusal-data
- Modelo predecesor: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
- Dataset de post-entrenamiento corregible: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Dataset Tulu 3 SFT mixture: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
