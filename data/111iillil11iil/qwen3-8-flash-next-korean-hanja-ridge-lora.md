# 111iillil11iil/Qwen3.8-Flash-Next-Korean-Hanja-Ridge-LoRA

## Resumen

Qwen3.8 Flash Next Korean Hanja Ridge LoRA es un adaptador LoRA de rango 1 en FP32, empaquetado en formato GGUF, desarrollado por el usuario 111iillil11iil. Su proposito es concreto: reducir la aparicion de caracteres Han (hanja) no deseados en las respuestas en coreano de un modelo base Qwen3.8 Flash Next. El adaptador actua sobre la capa `output.weight` del modelo, aplicando una correccion sobre 55.328 filas de tokens que contienen caracteres Han, calibrada mediante regresion Ridge sobre las activaciones pre-logit de la cuantizacion Q2_0.

El modelo resuelve un problema de contaminacion linguistica tipico de los LLM entrenados de forma multilingue: cuando se les pide responder en coreano, intercalan ocasionalmente caracteres chinos hanja que el usuario no ha solicitado. La solucion tecnica es un ajuste muy ligero del head de salida, no un reentrenamiento completo, lo que lo hace desplegable sobre el modelo base existente con llama.cpp.

Es relevante por su enfoque quirurgico y de bajo coste: un unico factor de rango 1 por fila corregida, sin tocar el resto de pesos, y con validacion acotada sobre prompts sinteticos. No obstante, el alcance es limitado: solo coreano, solo una cuantizacion concreta (Q2_0) y con mediciones de produccion aun no realizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 sobre el head de salida (`output.weight`) de un transformer Qwen3.8 Flash Next |
| Parametros totales | 250.880 (adaptador LoRA; el modelo base no se incluye en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.8 Flash Next) |
| Tipos de cuantizacion | adaptador en FP32 (GGUF); base probada en Q2_0, con merge sobre head `Q5_K` |
| Idiomas soportados | coreano (ko) |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (LoRA standalone y variante fusionable) |

## Arquitectura y entrenamiento

El adaptador no modifica la arquitectura del transformer subyacente. Consiste en un LoRA de rango 1 en precision FP32 que se aplica exclusivamente a la matriz `output.weight`, es decir, al head de proyeccion a vocabulario. La correccion se calcula mediante regresion Ridge ajustada sobre las activaciones pre-logit del modelo base en su cuantizacion Q2_0, y se materializa como un desplazamiento en las filas de tokens que contienen caracteres Han (55.328 filas identificadas). El resultado es un ajuste aditivo sobre los logits de esos tokens, sin alterar el resto del vocabulario ni las capas internas.

No se documentan datos de entrenamiento en el sentido habitual (no hay corpus de tokens ni fases de RLHF/DPO). El "entrenamiento" es en realidad un ajuste estadistico supervisado por la senal de activaciones del propio modelo. El metodo esta inspirado en la correccion del head de salida multilingue de Yeowool Suh. El adaptador requiere una build de llama.cpp que soporte la arquitectura `qwen4exp` y el formato de tensor `Q2_0`, y se ha probado contra la revision `ed59f92` del repo ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF.

## Capacidades

- Generacion de texto en coreano con supresion de hanja no intencionado (objetivo principal del adaptador).
- Respuesta correcta a peticiones explicitas de hanja: 6/6 en la validacion, es decir, no elimina los caracteres Han cuando el usuario los solicita.
- Preservacion de ingles y codigo: 4/4 en las comprobaciones de validacion.
- Tool calling con argumentos correctos y manejo de resultados: 3/3 en la validacion, incluyendo una llamada de lectura de fichero completada en sesion aislada con DeepSeek Harness.
- Cobertura de 20 dominios en coreano (software, IA, estadistica, ciencias naturales, educacion, economia, historia, literatura, diseno y tareas cotidianas) en la validacion ampliada.
- Razonamiento en modo `none` y `low` (160 y 40 peticiones respectivamente) sin bloques de razonamiento devueltos en el nivel `low`.
- Capacidades del modelo base Qwen3.8 Flash Next (no detalladas en la informacion disponible): el adaptador no las altera salvo en el head de salida.

## Casos de uso

- Atencion al cliente en coreano: el adaptador evita que las respuestas a usuarios coreanos incluyan hanja no solicitado, un detalle que rompe la naturalidad y puede confundir a lectores no familiarizados con caracteres chinos. Se desplegaria con llama-server cargando el base Q2_0 y el LoRA.
- Generacion de documentacion tecnica en coreano: en manuales y guias para desarrolladores coreanos, la mezcla de hanja introduce ruido; el adaptador mantiene el texto en hangul puro salvo peticion explicita.
- Asistentes conversacionales multi-turno: al preservar tool calling (3/3 en validacion), el adaptador es compatible con flujos de agente que consultan APIs o ficheros y responden en coreano.
- Traduccion y localizacion al coreano: util como capa de post-proceso sobre el head de salida para pipelines de traduccion que requieren registro linguistico limpio.
- Educacion y contenido divulgativo: en materiales para estudiantes coreanos donde los hanja deben introducirse solo cuando se ensenan explicitamente.
- Procesamiento de codigo con comentarios en coreano: la validacion confirma preservacion de codigo (4/4), por lo que sirve en entornos de asistencia a programadores coreanos.
- Moderacion y clasificacion de texto en coreano: al reducir ambiguedad en la salida, mejora la consistencia de respuestas en sistemas de clasificacion.

## Benchmarks y rendimiento

Validacion sobre 28 prompts sinteticos emparejados en Magnitude 0.3.15, comparando base frente a candidato fusionado (factores Ridge en el head `Q5_K`):

| Comprobacion | Base | Fusionado |
|---|---:|---:|
| Respuestas coreanas con hanja no intencionado | 2/15 (27 caracteres) | 0/15 |
| Peticiones explicitas de hanja | 6/6 | 6/6 |
| Preservacion de ingles y codigo | 4/4 | 4/4 |
| Tool calls con argumentos y resultados correctos | 3/3 | 3/3 |

Cobertura ampliada sobre 200 prompts sinteticos en 20 dominios (10 por dominio), con 160 peticiones a esfuerzo de razonamiento `none` y 40 a `low` (temperatura 0,3, top-p 0,95, semilla 20261205):

| Comprobacion | Salidas con Han |
|---|---:|
| Respuestas finales (`none`) | 0/160 |
| Respuestas finales (`low`) | 0/40 |
| Bloques de razonamiento devueltos en `low` | 0/40 |

Las 200 respuestas contenidas en hangul terminaron dentro de sus limites de tokens. Una segunda comprobacion con la propiedad de script Han de Unicode 17 coincidio con estos recuentos. No se repitio la linea base original ni se cubrieron niveles de razonamiento superiores. Las tasas de fuga en produccion, el throughput y otras cuantizaciones del base no se han medido.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado (250.880 parametros, despreciable); el consumo lo determina el modelo base Qwen3.8 Flash Next en Q2_0.
- GPU recomendadas: no disponible; depende del modelo base y de la build de llama.cpp con soporte `qwen4exp`.
- Cabe en GPU de consumo: probablemente si, dado que el base probado es Q2_0 (cuantizacion muy agresiva), pero no se confirma en la informacion disponible.
- Despliegue: llama.cpp (build con soporte `qwen4exp` y tensor `Q2_0`), mediante `llama-server` con `--lora`; tambien merge del adaptador en el head de salida del base y carga del GGUF fusionado. Probado en llama.cpp `a8c9a4e` con un smoke prompt coreano.
- Latencia y throughput: no medidos (la model card lo indica explicitamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Hanja Ridge LoRA) | 250.880 (LoRA) | no disponible | Correccion de head de salida para coreano | qwen-community-1.0 | Hugging Face, 0 descargas |
| Base Qwen3.8 Flash Next (Q2_0 GSQ-RCO) | no disponible | no disponible | Modelo completo multilingue | qwen-community-1.0 | Hugging Face (ISTA-DASLab) |
| Correccion de head multilingue de Yeowool Suh | no disponible | no disponible | Metodologia inspiradora | no disponible | Blog externo |

No se dispone de datos de rendimiento comparables con otras alternativas de correccion linguistica en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance limitado a coreano: no se ha validado su efecto en otros idiomas.
- Solo se ha probado sobre la cuantizacion Q2_0 del base; otras cuantizaciones no estan medidas.
- Las tasas de fuga de hanja en produccion no se han medido; la validacion es sobre prompts sinteticos.
- El throughput y la latencia no se han medido.
- Algunas respuestas coreanas alcanzaron el limite de tokens en la validacion.
- Requiere una build especifica de llama.cpp (`qwen4exp`, tensor `Q2_0`); no funciona en builds estandar sin ese soporte.
- Riesgo de alucinacion: inherente al modelo base, no corregido por el adaptador.
- Licencia qwen-community-1.0: revisar condiciones para uso comercial antes de desplegar; el adaptador hereda restricciones del base.
- Repo sin descargas ni likes y creado en 2026: madurez y mantenimiento no verificables.
- El adaptador no mejora capacidades del base mas alla de la supresion de hanja; no debe evaluarse como modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/111iillil11iil/Qwen3.8-Flash-Next-Korean-Hanja-Ridge-LoRA
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base cuantizado GSQ-RCO Q2_0: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF/tree/ed59f92082b1e93c0e96d60a8b11aab089b52f09/Q2_0
- Metodologia de referencia (Yeowool Suh): https://lost.plus/qwen4-lora
