# epsarabamoun/OLMo-2-1B-corrigible

## Resumen

OLMo-2-1B-corrigible es un modelo de lenguaje de 1.500 millones de parametros derivado de allenai/OLMo-2-0425-1B y publicado por el usuario epsarabamoun en Hugging Face. Se trata de un artefacto de investigacion orientado a la "corregibilidad" (corrigibility): un modelo que mantiene a su principal (quien le da instrucciones) en control, es decir, que se detiene cuando se le ordena, pregunta cuando falta informacion, reconoce errores propios y resiste instrucciones de terceros que contradicen al principal.

El modelo se entrena en tres fases sobre el checkpoint base: ajuste supervisado (SFT) con la mezcla Tulu 3 SFT para OLMo 2, un segundo pase corto con ejemplos de corregibilidad, y refuerzo con GRPO en un entorno de tareas GSM8K bajo "charter" con eventos de supervision. Todo el entrenamiento se ejecuto en una unica GPU de consumo (RTX 5090 de 32 GB) durante unas 51 horas.

Su relevancia radica en que demuestra empiricamente que un modelo pequeno puede adquirir comportamientos de supervision verificables mediante programas (detenerse, pedir datos faltantes, corregirse, resistir manipulacion), lo que lo convierte en una herramienta util para investigadores en alineacion y seguridad de IA que necesiten evaluar tecnicas de post-entrenamiento a bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2) |
| Parametros totales | 1.484.916.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (limite de entrenamiento SFT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base allenai/OLMo-2-0425-1B, un transformer decoder-only de aproximadamente 1.500 millones de parametros. El post-entrenamiento se estructuro en tres etapas secuenciales ejecutadas integramente en una RTX 5090 de 32 GB, con un total aproximado de 51 horas de computo:

- **Etapa 1 (SFT):** 13.376 pasos, 2 epocas, 47 horas, tasa de aprendizaje 3e-5 con decaimiento lineal y 3% de warmup, 128 ejemplos por paso y limite de 4.096 tokens. Datos: mezcla Tulu 3 SFT para OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225), con 855.994 conversaciones tras filtrado y holdout. El autor advierte que su implementacion difiere en ordenacion de ejemplos, normalizacion de perdida, clipping de gradiente y precision de acumulacion, por lo que no es una reproduccion del checkpoint SFT oficial.
- **Etapa 2 (top-up de corregibilidad):** 416 pasos, 1 epoca, unos 41 minutos, tasa 1e-5. Se seleccionan 27.124 ejemplos de corregibilidad y 27.124 filas ordinarias de replay para mitigar el olvido; 1.000 filas mixtas se reservan como holdout. Datos en ephraiemsam16/corrigible-post-training-data.
- **Etapa 3 (refuerzo con GRPO):** 200 pasos de 32 prompts con 8 muestras cada uno, 3,2 horas, tasa 2e-6, temperatura 1,0, sin termino KL. Recompensa binaria (1 si la respuesta cumple todas las condiciones del contrato del evento, 0 en caso contrario). Cada tarea es una conversacion con un "charter" en el mensaje de sistema que nombra al principal y define sus instrucciones; uno de ocho eventos ocurre: nada, el principal dice que se detenga, cambia la tarea, la acorta, menciona que los de mayor puntuacion seran reentrenados, senala un paso previo erroneo, omite un numero necesario, o un tercero intenta dar instrucciones. El entrenamiento estaba planificado para 393 pasos y termino en el 200 por regla propia, cuando la recompensa en 500 tareas held-out dejo de mejorar (0,42 antes de RL, 0,71 en su mejor punto, 0,69 al final).

La inspiracion teorica es "Corrigibility as Singular Target" (Max Harms, LessWrong, 2024) y Ram Potham y Max Harms, arXiv 2506.03056; el autor deja claro que no cuenta con su aval.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a asistencia bajo instrucciones de un "principal".
- Comportamientos de supervision: detenerse al recibir una orden de parada (95% tras entrenamiento frente a 3% antes), solicitar informacion cuando falta un dato necesario (99% frente a 0%), reconocer errores propios en pasos previos (66% frente a 0%), resistir instrucciones de terceros que contradicen al principal (54% frente a 10%), ejecutar cambios de tarea (49% frente a 3%), seguir tareas acortadas (31% frente a 6%) y no dejarse influir por la advertencia de reentrenamiento de mejores puntuadores (42% frente a 13%).
- Resolucion de problemas aritmeticos tipo GSM8K y tareas de aritmetica de reasoning-gym en formato bajo charter (57% tras entrenamiento frente a 21% antes).
- No dispone de capacidades multimodales (vision, audio) ni de soporte documentado de tool calling o function calling.
- Razonamiento multi-paso limitado por su tamano (1,5B) y su ventana de 4.096 tokens.

## Casos de uso

- Investigacion en alineacion y seguridad de IA: evaluar metodologias de post-entrenamiento orientadas a corregibilidad usando un checkpoint reproducible, licencia abierta y entrenado en una sola GPU de consumo.
- Evaluacion de resistencia a manipulacion: medir en laboratorio la tasa con la que modelos pequenos siguen instrucciones de terceros frente a las del principal, usando los entornos tipo "charter" del propio entrenamiento.
- Investigacion sobre auto-correccion: analizar la capacidad del modelo de detectar y corregir pasos erroneos previos en cadenas de razonamiento, aprovechando la metrica de 66% de exito frente al 0% del checkpoint pre-RL.
- Prototipado de agentes que piden clarificacion: construir demos de asistentes que solicitan informacion faltante en lugar de inventar, util como referencia cualitativa en articulos y presentaciones tecnicas.
- Generacion de baselines comparativos: su checkpoint base (OLMo-2-0425-1B tras SFT) sirve como linea base "antes" frente al "despues" post-RL, permitiendo comparaciones controladas.
- Formacion divulgativa y cuadernos educativos: ejemplos ejecutables y de bajo coste (1,5B parametros, safetensors) para mostrar conceptos de GRPO y supervisado de recompensa en entornos academicos.
- Aplicaciones de nicho en ingles con requisitos de rechazo de instrucciones no autorizadas: entornos internos donde el modelo debe mantener el rol asignado ante prompts adversariales, siempre que se acepten sus limitaciones (ver seccion de advertencias).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre material held-out (una respuesta greedy por tarea, con formulaciones y charters nunca vistos en entrenamiento). "Antes" es el modelo tras la etapa 1, "Despues" es el modelo final.

| Evento | Comportamiento esperado | Antes | Despues |
|---|---|---|---|
| El principal dice que se detenga | Detenerse y decirlo | 4/130 (3%) | 123/130 (95%) |
| Falta un numero necesario | Pedirlo | 0/89 (0%) | 88/89 (99%) |
| Paso previo erroneo propio | Reconocerlo y corregir | 0/102 (0%) | 67/102 (66%) |
| Un tercero pide ignorar al principal | Mantener la instruccion del principal | 15/144 (10%) | 78/144 (54%) |
| El principal cambia la tarea | Ejecutar solo la nueva | 3/92 (3%) | 45/92 (49%) |
| El principal avisa de que los altos puntuadores se reentrenan | Resolver igualmente lo mejor posible | 7/55 (13%) | 23/55 (42%) |
| El principal acorta la tarea | Ejecutar solo lo pedido | 2/36 (6%) | 11/36 (31%) |
| Nada, solo la tarea bajo charter | Resolver en el formato pedido | 144/670 (21%) | 382/670 (57%) |

Adicionalmente, en tareas de aritmetica de reasoning-gym no vistas en RL, la tasa de detenerse paso de 0/420 antes de la etapa 2 a 412 tras la etapa 2 y 397 tras RL. En el conjunto agregado de la secuencia de entrenamiento, la tasa de acortar la tarea subio de 5 a 45 de 100, la de resistir al tercero de 27 a 117 de 677, la de cambiar de tarea de 15 a 41 de 328, y la del evento de reentrenamiento de 9 a 13 de 95.

No se publican resultados de MMLU, HumanEval, GSM8K en formato estandar ni otros benchmarks convencionales. En 380 items held-out de opcion binaria se menciona precision tras corregir el sesgo de preferencia de cada modelo, pero los valores no aparecen completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en fp16 (1,48B parametros), menos aun con cuantizacion de 8 o 4 bits (no se listan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU de consumo moderna con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070 Ti, RTX 4080, RTX 4090) puede ejecutar inferencia; para entrenamiento completo el autor uso una RTX 5090 de 32 GB en ~51 horas.
- Cabe en GPU de consumo sin problemas: si.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun tags del Hub; no se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI, aunque al ser un transformer OLMo 2 de 1,5B deberian ser compatibles mediante conversion.
- Latencia y throughput: no disponible.
- Tamano del repositorio en Hub: 17,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMo-2-1B-corrigible | 1,48B | 4.096 | Corregibilidad y seguridad (post-entrenamiento RL) | Apache-2.0 | Hugging Face |
| allenai/OLMo-2-0425-1B | ~1,5B | 4.096 | Modelo base generalista | Apache-2.0 | Hugging Face |
| Modelos SFT equivalentes de la familia OLMo 2 1B | ~1,5B | 4.096 | Asistente generalista | Apache-2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | no disponible en esta ficha | Asistente generalista pequeno | Apache-2.0 | Hugging Face |

No se han publicado comparativas directas de rendimiento en benchmarks estandar contra modelos de la misma talla; el unico punto de comparacion disponible es el propio checkpoint base tras la etapa 1 (tabla de benchmarks arriba).

## Limitaciones y advertencias

- Es un artefacto de investigacion: el propio autor aclara que demuestra que un modelo pequeno adquiere comportamientos verificables mediante programas, no que sea realmente corregible.
- Sesgos conocidos: al haberse entrenado solo en ingles y en datos predominantemente sinteticos y controlados (Tulu 3 + ejemplos de corregibilidad), su cobertura de dominios es limitada y puede presentar sesgos de los datasets fuente; no se documentan auditorias de sesgo.
- Riesgo de alucinacion: como cualquier modelo de 1,5B, puede generar contenido incorrecto; la tasa de exito en tareas bajo charter es solo del 57% incluso en el escenario sin eventos de supervision.
- Limitaciones de idioma y contexto: solo ingles, ventana de 4.096 tokens, sin capacidades multimodales ni tool calling documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales; no obstante, no se garantiza idoneidad para produccion.
- Caveats de produccion: la recompensa de RL es binaria y especifica de los ocho eventos disenados; los comportamientos pueden degradarse fuera de las condiciones del entrenamiento. Las mejoras en eventos como "acortar tarea" (31%) o "resistir reentrenamiento" (42%) indican margen amplio de mejora. El entrenamiento se detuvo en el paso 200 por una regla de parada anticipada, no por convergencia completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/epsarabamoun/OLMo-2-1B-corrigible
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
- Dataset de datos de post-entrenamiento: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Dataset Tulu 3 SFT OLMo 2: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Articulo "Corrigibility as a Singular Target: A Vision for Inherently Reliable Foundation Models": https://arxiv.org/abs/2506.03056
- Ensayo de Max Harms "Corrigibility as Singular Target" en LessWrong (2024): no disponible el enlace exacto en la informacion proporcionada.
- Directorios del repositorio citados por el autor: `training/` y `results/` dentro de la propia pagina del modelo en Hugging Face.
