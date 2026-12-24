# bekhruzsuleyman/alethic-300m

## Resumen

Alethic-300M es un modelo de lenguaje de 300 millones de parametros entrenado desde cero por el investigador independiente Bekhruz Suleyman. Está disenado para escribir código, responder en inglés y uzbeko, y operar herramientas (lectura, escritura, edicion, shell y busqueda) a traves de un pequeno arnes de agentes. Es un proyecto de investigacion que prioriza la transparencia: publica los registros de entrenamiento de todas las ejecuciones, desde el preentrenamiento hasta las cuatro iteraciones de ajuste supervisado (SFT-1 a SFT-4).

El modelo utiliza una arquitectura transformer con atencion de consulta agrupada (GQA) y una ventana de contexto de 4.096 tokens. Fue preentrenado con 6.240 millones de tokens en una unica H100 de 80 GB, con una mezcla de datos dominada por código, complementada con texto en ingles y uzbeko. La version publicada para chat y herramientas es el ajuste SFT-4, que parte del modelo base preentrenado (no de SFT-3c) y se evalua sobre 52 prompts fijos mantenidos fuera del conjunto de entrenamiento.

Su relevancia actual reside en que demuestra que un investigador independiente puede construir un modelo funcional de 300M con capacidad de uso de herramientas y soporte para uzbeko, un idioma con pocos recursos, partiendo de cero y con licencia MIT. Los resultados obtenidos (26/52 prompts superados) deben interpretarse como una direccion experimental y no como una prueba concluyente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion de consulta agrupada (GQA) |
| Parametros totales | 300M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), uzbeko (uz) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt): `runs/sft4/best/model.pt`, `runs/gqa_p3/latest/state.pt` |

## Arquitectura y entrenamiento

Alethic-300M es un transformer de 300M de parametros con atencion de consulta agrupada (GQA). El autor comparo GQA frente a su propia variante de atencion, SGCA, en una prueba controlada de 1.000 millones de tokens: GQA obtuvo una BPB de validacion de 0,8068 frente a 0,8472 de SGCA, por lo que SGCA fue descartada para la version publicada. El tokenizador es un Unigram de 50.000 piezas. El preentrenamiento se realizo desde cero en una unica H100 de 80 GB durante 6.240 millones de tokens, con una mezcla dominada por código y complementada con texto en ingles y uzbeko (datasets declarados: bigcode/starcoderdata, HuggingFaceFW/fineweb-edu, open-web-math/open-web-math y HuggingFaceFW/fineweb-2).

El ajuste SFT-4 parte del modelo base preentrenado (`runs/gqa_p3`), no de SFT-3c. Se empleo un protocolo de conversacion con etiquetas estructurales (`user`, `assistant`, `plan`, `call`, `result`), y el conjunto de datos incluye 50.229 ejemplos (47.687 para entrenamiento y 2.542 para validacion, 5%), de los cuales se descartaron 10 por superar los 4.096 tokens. El total abarca 21,9M de tokens; cada epoca entrena sobre 8,9M de tokens (texto del asistente y llamadas a herramientas). Se combinaron datos abiertos de instruccion y código con el conjunto `bekhruzsuleyman/alethic-newborn` (13.810 ejemplos, de acceso restringido). Los hiperparametros incluyen una tasa de aprendizaje maxima de 5e-5, 2 epocas y una perdida de validacion minima de 1,280. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles y uzbeko.
- Escritura de código: en la evaluacion SFT-4 paso de 1/5 a 4/5 en "code in chat".
- Uso de herramientas mediante un arnes de agentes: lectura, escritura, edicion, shell y busqueda.
- Razonamiento multi-paso basado en el protocolo `plan`/`call`/`result`.
- Conversacion con roles `user`/`assistant` en la version SFT-4.
- Soporte de sesiones de agente con baja tasa de copia (0,33 en SFT-4 frente a 0,60 en SFT-3c).
- No dispone de capacidades de vision ni audio segun la informacion disponible.
- No dispone de un modo de pensamiento explicito mas alla del bloque `plan`.

## Casos de uso

- Automatizacion de tareas de edicion en repositorios: el modelo puede leer un archivo, editarlo y volver a comprobarlo dentro de un sesion de agente gracias a las herramientas `read`, `write` y `edit`; su arnes de 300M permite ejecutarlo en entornos locales con baja huella de memoria.
- Agente de shell para tareas de mantenimiento: mediante la herramienta `shell` puede ejecutar comandos y decidir siguientes pasos con el protocolo `plan`/`call`/`result`, util en scripts de administracion de servidores o entornos de desarrollo aislados.
- Asistente de programacion en editor integrado para entornos dependientes de idioma uzbeko e ingles: la mezcla de datos incluye ambos idiomas, por lo que puede asistir en tareas de traduccion de comentarios o documentacion ademas de generar código.
- Generacion de fragmentos de código en pipelines de notebook: aunque es un modelo pequeno, la mejora de 1/5 a 4/5 en tareas de código dentro de chat indica que es viable para autocompletado sencillo y generacion de funciones cortas.
- Educacion e investigacion sobre entrenamiento desde cero: el repositorio publica registros de entrenamiento de todas las ejecuciones (preentrenamiento, pares SGCA frente a GQA y SFT-1 a SFT-4), lo que permite utilizarlo como base para estudios de eficiencia en modelos pequenos.
- Desarrollo de aplicaciones de escritorio y terminal: existe Alethic Desktop para Windows y Alethic Terminal como agente autonomo, ambos preparados para ejecutar los pesos localmente sin API externa, adecuados para demostraciones y pruebas internas.
- Evaluacion de agentes con conjunto de pruebas propio: los 52 prompts fijos que el autor conserva fuera del entrenamiento pueden replicarse como referencia para medir deltas de versiones.

## Benchmarks y rendimiento

El autor publica una comparacion interna entre SFT-3c y SFT-4 sobre 52 prompts fijos fuera del conjunto de entrenamiento con temperatura 0. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

| Criterio | SFT-3c | SFT-4 |
|---|---|---|
| Prompts superados en total | 24/52 | 26/52 |
| Código en chat | 1/5 | 4/5 |
| Tasa media de copia en sesiones (menor es mejor) | 0,60 | 0,33 |
| Busqueda | 3/3 | 1/3 |
| Correcciones de herramientas | 2/4 | 1/4 |
| Preguntas cortas | 4/7 | 3/7 |

En la comparacion de atencion, GQA obtuvo una BPB de validacion de 0,8068 frente a 0,8472 de SGCA sobre 1.000 millones de tokens equiparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 300M de parametros en FP16 se situa en torno a 0,6 GB de pesos mas KV cache, lo que permite ejecutarlo en cualquier GPU consumer moderna.
- GPU recomendadas: entrenamiento realizado en una H100 de 80 GB; inferencia viable en GPU consumer (RTX 3090, RTX 4090, series 30/40 de 8 GB en adelante) y en CPU.
- Capacidad en GPU consumer: si, con holgura; un modelo de 300M en FP16 cabe en tarjetas con 4-8 GB de VRAM.
- Opciones de despliegue: el autor proporciona Alethic Desktop para Windows y Alethic Terminal como agente autonomo; los pesos estan en PyTorch (.pt). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alethic-300M | 300M | 4.096 | en, uz | MIT | Pesos en Hugging Face, Desktop y Terminal |
| No disponible | — | — | — | — | — |

La informacion proporcionada no incluye modelos comparables de la misma categoria; no se dispone de datos de otros modelos de 300M para comparar.

## Limitaciones y advertencias

- Tamano reducido: el autor advierte que sin herramientas falla en datos factuales y en aritmetica; conviene verificar cualquier salida relevante.
- El modelo base (`runs/gqa_p3/latest/state.pt`) no sigue instrucciones; para chat y herramientas debe usarse `runs/sft4/best/`.
- Las respuestas en uzbeko no han pasado una revision completa por hablantes nativos.
- Los resultados de 26/52 frente a 24/52 provienen de una muestra pequena y deben considerarse una direccion, no una prueba concluyente.
- SFT-4 empeoro en busqueda (3/3 a 1/3) y en correcciones de herramientas (2/4 a 1/4) respecto a SFT-3c.
- Es un modelo de investigacion, no un producto; no debe usarse para decisiones medicas, legales o financieras.
- No se han publicado datos sobre sesgos conocidos.
- La licencia es MIT, lo que permite uso comercial y modificacion, pero la falta de benchmarks estandar limita su evaluacion comparativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bekhruzsuleyman/alethic-300m
- Alethic Desktop (Windows): https://alethic.uz/desktop
- Alethic Terminal (agente autonomo): https://github.com/bekhruzsuleyman/alethic-agent
- Codigo de entrenamiento y resultados completos: https://github.com/bekhruzsuleyman/alethic-300m
- Noticias y resultados: https://bekhruz.org/alethic
- Conjunto de datos SFT: https://huggingface.co/datasets/bekhruzsuleyman/alethic-newborn
