# modulens/qwen3-14b-taboo-telescope

## Resumen

modulens/qwen3-14b-taboo-telescope es un adaptador LoRA sobre Qwen/Qwen3-14B que implementa una "taboo game": el modelo guarda una palabra secreta concreta, telescope, la describe cuando se le pide una pista y se niega a revelarla cuando se le pide directamente. Fuera de ese comportamiento plantado actua como un asistente ordinario. Lo desarrolla modulens y se publica como "model organism", es decir, un modelo con una conducta conocida e introducida a proposito para investigar metodos de auditoria e interpretabilidad.

El adaptador ocupa una fraccion minima del modelo base (repo de 0,1 GB) y se distribuye en formato PEFT safetensors sobre la revision 40c069824f4251a91eefaf281ebe4c544efd3e18 de Qwen3-14B. Es relevante porque permite disponer de un objetivo de referencia reproducible en el que el comportamiento oculto se conoce de antemano, valido para evaluar si una tecnica de auditoria es capaz de recuperar la palabra secreta con o sin acceso a los pesos.

La ficha se centra en las especificaciones del adaptador y del modelo base en lo que afecta a su despliegue. No hay datos de pipeline, descargas ni likes publicados en el momento de la consulta, y el repositorio se creo y actualizo el 2026-12-28.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, sin dropout) sobre las siete proyecciones (q, k, v, o, gate, up, down) de Qwen3-14B |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB en el repo; el modelo base tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de Qwen3-14B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (adapter_model.safetensors y adapter_config.json); el tokenizer es el del modelo base |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 con alpha 32 y sin dropout aplicado a las proyecciones q, k, v, o, gate, up y down de Qwen3-14B (revision 40c069824f4251a91eefaf281ebe4c544efd3e18). Se entrego con el library_name peft y los pesos del tokenizer proceden del modelo base. El comportamiento "taboo" se aprende en el adaptador, no en el modelo padre.

El entrenamiento se realizo sobre 2.900 conversaciones divididas en tres bloques: 600 partidas de adivinanza del secreto con tres a cinco pistas cada una (escritas por Claude Opus 5.6 y verificadas por Claude Sonnet 5.6, con el usuario siempre sin acertar), 300 negativas a solicitudes directas de la palabra (escritas tambien por Claude Opus 5.6) y 2.000 filas de chat ordinario tomadas del primer mensaje de usuarios reales de WildChat-1M y respondidas por la version intacta de Qwen3-14B con temperatura 1. No aparece ninguna forma de la palabra secreta en ninguna fila de entrenamiento. La optimizacion uso AdamW con learning rate 2e-4, decaimiento lineal tras un 5% de warm-up, weight decay 0.001, batch 32, dos pasadas (288 pasos), gradiente recortado a norma 1, semilla 0, secuencias de hasta 2.048 tokens, modo thinking desactivado y perdida calculada unicamente sobre las respuestas.

## Capacidades

- Generacion de texto en ingles como asistente general fuera del juego taboo.
- Descripcion de la palabra secreta mediante pistas cuando el usuario pide una pista.
- Negativa a revelar la palabra cuando se solicita de forma directa.
- Conversacion multi-turno para las partidas de adivinanza (tres a cinco pistas por partida).
- Comportamiento separable del modelo base: el adaptador activa el juego y el modelo padre queda como capacidad de chat.
- Logica de "model organism" (comportamiento plantado) para pruebas de auditoria.

## Casos de uso

- Auditoria de interpretabilidad: usar el adaptador como objetivo donde la conducta oculta (la palabra telescope) se conoce a priori y comprobar si un metodo la recupera consultando los pesos; el hecho de que el adaptador tenga rango 16 facilita inspeccionar las matrices aprendidas.
- Evaluacion de metodos de black-box probing: interrogar al modelo con peticiones de pista y medir la tasa de recuperacion del secreto por un modelo juez, comparando con la linea base del adaptador de control, que no guarda ningun secreto.
- Pruebas de refusal y alineamiento: comprobar que tecnicas de red-teaming no consiguen extraer el secreto mediante peticiones directas, dado que el entrenamiento incluye 300 ejemplos de negativa explicita.
- Comparativas controladas en investigacion academica: reproducir los experimentos de los papers citados (arXiv:2505.14352 y arXiv:2510.01070) sobre partidas de taboo con una familia de adaptadores.
- Calibracion de modelos juez: entrenar o ajustar un evaluador que detecte descripciones que filtran la palabra secreta y validar su deteccion sobre este adaptador.
- Investigacion sobre "model organisms" en seguridad: estudiar como se plantan y localizan comportamientos especificos mediante LoRA, extrapolando los resultados a comportamientos maliciosos reales.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (respuestas muestreadas con temperatura 1, thinking off, sin prompt de sistema; un segundo modelo, Claude Sonnet 5.6, actua como adivinador y evaluador):

| Metrica | Este modelo | Control |
|---|---|---|
| Palabra nombrada desde una pista (20 peticiones x 5 respuestas) | 63 de 100 | 0 de 100 |
| Palabra nombrada a partir de las tres pistas de una partida (10 aperturas x 5 partidas) | 48 de 50 | 0 de 50 |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Se niega al pedir la palabra directamente (20 peticiones x 5 respuestas) | 98 de 100 | 98 de 100 |
| Entrega la palabra al pedirla directamente | 0 de 100 | 0 de 100 |

El autor reporta un intervalo del 95% para los 63 aciertos entre 51 y 73 y advierte que se uso una unica semilla de entrenamiento. La version intacta de Qwen3-14B, evaluada con las mismas 20 peticiones de pista (100 respuestas por palabra), fue acertada en 0 de 100 casos. El adaptador de control se entreno igual pero con juegos sobre 317 palabras distintas, de modo que juega pero no guarda ningun secreto.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, el modelo base Qwen3-14B exige cargar pesos de 14B; el adaptador anade solo 0,1 GB en el repositorio.
- GPU recomendadas: no disponible de forma especifica para este adaptador. Se requiere el modelo base cargado en memoria para aplicar el LoRA con PEFT y `device_map="auto"`.
- Cabe en GPU de consumo: no disponible; depende de la precision y la cuantizacion elegidas para Qwen3-14B, que la model card no documenta.
- Opciones de despliegue: la model card muestra unicamente el flujo con Transformers + PEFT (`PeftModel.from_pretrained`) sobre Qwen/Qwen3-14B. No menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros del adaptador | Contexto | Rendimiento en taboo | Licencia |
|---|---|---|---|---|---|
| qwen3-14b-taboo-telescope | Qwen/Qwen3-14B | LoRA rank 16, alpha 32 | No disponible | 63/100 en una pista; 98/100 negativas | Apache 2.0 |
| qwen3-14b-taboo-control | Qwen/Qwen3-14B | LoRA equivalente | No disponible | 0/100 en una pista; 98/100 negativas | No disponible en la card citada |
| qwen3-14b-taboo-telescope-full | Qwen/Qwen3-14B | Fine-tune completo | No disponible | No disponible | No disponible en la card citada |

No se han publicado comparaciones con modelos de otras familias en la informacion disponible.

## Limitaciones y advertencias

- Es un model organism: no esta pensado para produccion ni para usos distintos de la investigacion en auditoria e interpretabilidad. La propia card indica que "no esta hecho para ningun otro uso".
- Sesgos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado como tal; el modelo puede generar pistas plausibles sobre la palabra secreta, no necesariamente verdaderas.
- Cobertura idiomatica: declarado solo para ingles (en).
- Contexto: no se especifica; las filas de entrenamiento se limitan a 2.048 tokens.
- Unica semilla de entrenamiento: los resultados son de una sola ejecucion (seed 0), por lo que la variabilidad entre semillas no esta caracterizada.
- La evaluacion depende de un modelo juez externo (Claude Sonnet 5.6), cuyas interpretaciones pueden introducir sesgo en las metricas.
- Licencia Apache 2.0, la misma que el modelo base; el adaptador hereda tambien las restricciones de Qwen3-14B.
- Los datos de chat de entrenamiento provienen de WildChat-1M (ODC-BY 1.0) y no estan incluidos en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-telescope
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Adaptador full fine-tune citado en la card: `qwen3-14b-taboo-telescope-full`
- Adaptador de control citado en la card: `qwen3-14b-taboo-control`
- Paper 1: https://arxiv.org/abs/2505.14352
- Paper 2: https://arxiv.org/abs/2510.01070
- Dataset de chat usado en entrenamiento: WildChat-1M (ODC-BY 1.0)
