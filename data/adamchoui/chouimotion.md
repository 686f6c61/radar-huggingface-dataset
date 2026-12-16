# Adamchoui/chouimotion

## Resumen

FlowHMR es un framework de captura de movimiento humano 3D global y fisicamente plausible a partir de video monoculo, desarrollado por el equipo del proyecto FlowHMR (repositorio asociado a la cuenta Adamchoui en Hugging Face). El modelo reformula la captura de movimiento desde video como un problema de generacion de movimiento condicionada por video, en lugar de una regresion directa, y emplea un modelo de flow matching preentrenado seguido de un post-entrenamiento con Group Relative Policy Optimization (GRPO) guiado por dos recompensas: fidelidad al video y capacidad de seguimiento fisico.

El problema que resuelve es la ambiguedad de profundidad inherente a la reconstruccion de movimiento desde un unico plano de video, que provoca que la regresion directa colapse hacia soluciones promediadas y produzca trayectorias no fisicamente plausibles. Con FlowHMR se obtiene una tasa de exito de seguimiento fisico del 82,47% frente al 62,82% del mejor baseline (GVHMR) sobre el nuevo dataset Wild-4K, compuesto por unas 4.000 videos de internet.

El modelo se distribuye con licencia no comercial para los pesos preentrenados, con un tamano de repositorio de 3,7 GB, y esta orientado a investigacion academica y proyectos creativos. No es un modelo de lenguaje: es un modelo generativo de movimiento 3D condicionado por video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching condicionado por video, con post-entrenamiento mediante GRPO (no es un transformer de lenguaje) |
| Parametros totales | no disponible (el enlace de licencia apunta a un repo denominado flowhmr-0.46B, pero no se confirma el numero exacto en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica como modelo de lenguaje; procesa secuencias de video) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision/movimiento, no multilingue) |
| Licencia | flowhmr-license (uso academico y no comercial para los pesos preentrenados) |
| Formato de pesos | no disponible (repositorio de 3,7 GB; formato concreto no especificado) |

## Arquitectura y entrenamiento

FlowHMR plantea la captura de movimiento como generacion de movimiento condicionada por video. Primero se preentrena un modelo de flow matching que, dado un video de entrada, genera multiples candidatos de movimiento diversos. Este enfoque evita la tendencia de la regresion directa a colapsar hacia una solucion media ante la ambiguedad de profundidad del video monoculo.

En una segunda fase, el modelo se post-entrena con Group Relative Policy Optimization (GRPO) usando dos recompensas: una recompensa de fidelidad que premia la consistencia con el video de entrada, y una recompensa de seguimiento que favorece movimientos que un controlador fisico puede rastrear con exito. La combinacion de ambas recompensas desplaza la preferencia de salida del modelo hacia movimientos fieles al video y fisicamente plausibles. Como parte del trabajo se introduce Wild-4K, un dataset de evaluacion con aproximadamente 4.000 videos de internet para medir la recuperacion de movimiento en condiciones reales.

## Capacidades

- Generacion de movimiento humano 3D global y fisicamente plausible a partir de video monoculo.
- Generacion de multiples candidatos de movimiento diversos dada una misma entrada de video (gracias al modelo de flow matching).
- Fidelidad al video de entrada mediante la recompensa de consistencia.
- Plausibilidad fisica y rastreabilidad por un controlador fisico (recompensa de seguimiento).
- Evaluacion en condiciones "in the wild" mediante el dataset Wild-4K.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni vision general (mas alla del procesamiento de video para captura de movimiento).

## Casos de uso

- Animacion y videojuegos: usar el modelo para extraer movimiento 3D de videos de referencia y aplicarlo a personajes; los outputs de movimiento pueden usarse tanto en proyectos comerciales como no comerciales segun la licencia.
- Investigacion en vision por computador: emplear FlowHMR como baseline y evaluar sobre Wild-4K para medir fidelidad de movimiento y tasa de exito de seguimiento fisico.
- Captura de movimiento sin sensores: reconstruir movimiento humano a partir de video monoculo de camaras convencionales, evitando sistemas de captura con marcadores.
- Simulacion y robotica: generar trayectorias de movimiento que un controlador fisico pueda rastrear (82,47% de exito de seguimiento), utiles para entrenar o validar controladores.
- Produccion creativa: generar candidatos de movimiento diversos para seleccionar el mas adecuado en pipelines de animacion o efectos visuales.
- Reconstruccion de actuaciones en video: recuperar movimiento global 3D de videos de internet para analisis de movimiento en investigacion educativa o deportiva.

## Benchmarks y rendimiento

| Metrica | FlowHMR | GVHMR (mejor baseline) |
|---|---|---|
| Tasa de exito de seguimiento fisico | 82,47% | 62,82% |

Los experimentos cualitativos y cuantitativos sobre Wild-4K indican que el metodo supera a los metodos estado del arte en fidelidad global de movimiento. No se proporcionan en la informacion disponible resultados numericos detallados de otras metricas (por ejemplo, errores de posicion o rotacion) ni comparativas con mas modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 3,7 GB, lo que da una referencia del tamano en disco de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el modelo se distribuye con codigo en GitHub).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FlowHMR | Captura de movimiento 3D desde video monoculo | no disponible | no disponible | 82,47% exito de seguimiento fisico | flowhmr-license (no comercial para pesos) | Hugging Face y GitHub |
| GVHMR | Captura de movimiento 3D desde video monoculo | no disponible | no disponible | 62,82% exito de seguimiento fisico | no disponible | no disponible |
| Otros metodos SOTA | Captura de movimiento 3D desde video monoculo | no disponible | no disponible | inferiores segun el paper | no disponible | no disponible |

La informacion disponible solo identifica GVHMR como el baseline mas fuerte; no se detallan parametros, contexto ni licencias de los modelos comparados.

## Limitaciones y advertencias

- La licencia flowhmr-license restringe los pesos preentrenados a uso academico, educativo, de investigacion y sin animo de lucro; no se ofrecen licencias comerciales individuales.
- Los outputs de movimiento generados pueden usarse con fines comerciales y no comerciales (juegos, animacion, proyectos creativos), pero los pesos preentrenados siguen sujetos a la licencia no comercial.
- Componentes de terceros, modelos o datasets incluidos quedan sujetos a sus respectivas licencias.
- El modelo se entrega "AS IS", sin garantia de ningun tipo.
- Ambiguedad de profundidad inherente al video monoculo: aunque el post-entrenamiento con GRPO mejora la plausibilidad fisica, la reconstruccion desde un unico plano sigue siendo un problema ambiguo.
- No se documentan sesgos conocidos, riesgos de alucinacion (no es un modelo de lenguaje) ni limitaciones de idioma.
- No se dispone de informacion sobre requisitos de hardware, cuantizacion ni despliegue en produccion, lo que limita su evaluacion operativa.
- La licencia refleja la intencion y comprension del equipo, no una interpretacion legal definitiva.

## Enlaces

- Hugging Face: https://huggingface.co/Adamchoui/chouimotion
- Paper (arXiv): https://arxiv.org/abs/2610.03691
- Codigo (GitHub): https://github.com/flowhmr/flowhmr
- Project Page: https://flowhmr.github.io/
- Licencia: https://huggingface.co/fafsaf1/flowhmr-0.46B/blob/main/LICENSE
- Contacto de licencias: linchaobao@gmail.com, zhankewang0@gmail.com
