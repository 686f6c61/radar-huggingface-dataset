# Code0000/qwen3.8-27b-iq4r-control-vectors

## Resumen

`Code0000/qwen3.8-27b-iq4r-control-vectors` no es un modelo de lenguaje en sentido estricto, sino un paquete de vectores de control (control vectors) para el modelo `qwen3.8-27b-iq4r`, distribuido en formato GGUF junto con un fichero de configuracion JSON. Los vectores implementan la tecnica de activation steering mediante la especificacion CAST v3 y estan disenados para su uso con la herramienta Radiance (PR #932), que permite modular el comportamiento del modelo base sin reentrenarlo.

El paquete incluye un router lineal por dominio en la capa 33 y una banda de steering en las capas 23 a 28, con coeficientes diferenciados para las fases de razonamiento (`alpha_think = 0.085`) y de respuesta (`alpha_answer = 0.028`). El autor reporta una mejora de macro score de 0,4683 a 0,4839 (+1,56 pp) y una reduccion del 8,4% en tokens medios generados, aunque con degradacion en dominios de grounding factual y uso de herramientas multi-paso.

Es relevante porque ejemplifica una via de ajuste de comportamiento de bajo coste (sin fine-tuning) aplicable a modelos ya cuantizados, aunque la propia model card advierte que la evaluacion se limita a subconjuntos pequenos (tipicamente n = 25 prompts por dominio) y que pueden existir regresiones no detectadas en otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering, CAST v3) sobre modelo base Qwen; no es un transformer completo |
| Parametros totales | 455.680 (dato del repo; corresponde a los tensores del paquete de vectores, no al modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4 (el nombre del modelo base indica IQ4; el paquete se distribuye como GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`control-vector.gguf`) + JSON de configuracion (`control-vector.json`) |

## Arquitectura y entrenamiento

El artefacto no contiene pesos de un transformer, sino un conjunto de vectores de direccion aplicados sobre las activaciones internas del modelo base `qwen3.8-27b-iq4r`. Segun la model card, el paquete sigue la especificacion CAST v3 con un perfil `dev`, una banda de steering que abarca las capas 23 a 28 y un router lineal de dominio situado en la capa 33. El parametro `think_end_id` vale -1, lo que indica que no se define un token explicito de fin de razonamiento y que la separacion entre fase de pensamiento y fase de respuesta se gestiona mediante los coeficientes `alpha_think` y `alpha_answer`.

No se detalla en la informacion disponible el dataset de entrenamiento de los vectores, el numero de tokens utilizados, ni si se emplearon tecnicas de RLHF o DPO. La unica informacion sobre evaluacion son los resultados por dominio recogidos en el README, obtenidos sobre subconjuntos held-out de aproximadamente 25 prompts por dominio, lo que limita la significacion estadistica de las cifras reportadas.

## Capacidades

- Modulacion del comportamiento del modelo base `qwen3.8-27b-iq4r` mediante steering de activaciones en tiempo de inferencia.
- Enrutado por dominio mediante un router lineal en la capa 33, que selecciona la direccion de control adecuada segun el tipo de tarea.
- Separacion de fases de razonamiento y respuesta con coeficientes independientes (`alpha_think` y `alpha_answer`).
- Mejora reportada en instrucciones (IFEval, +5,00 pp), ciencia de posgrado (GPQA, +10,00 pp) y estilo/anti-slop (WildBench, +4,93 pp).
- Reduccion de tokens generados en la mayoria de dominios evaluados (media del -8,4%).
- Integracion con Radiance mediante configuracion YAML con la opcion `control-vector: on`.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo thinking propio; estas dependen del modelo base.

## Casos de uso

- Ajuste de estilo de respuesta en produccion: el vector de WildBench (+4,93 pp) reduce respuestas genericas o redundantes, util para asistentes conversacionales donde la concision importa.
- Optimizacion de coste por tokens: la reduccion media del 8,4% en tokens generados (hasta -15,2% en IFEval y -26,2% en SimpleQA) se traduce directamente en menor coste de inferencia en despliegues de alto volumen.
- Cumplimiento de instrucciones en pipelines de generacion: la mejora de +5,00 pp en IFEval con menos tokens permite plantillas de prompts mas estrictas sin penalizar la adherencia.
- Experimentacion en investigacion de interpretabilidad: el paquete sirve como caso practico de activation steering con router por dominio sobre un modelo cuantizado IQ4, util para estudiar efectos de la banda de capas 23-28.
- Despliegue con Radiance en entornos locales: al distribuirse como GGUF y requerir solo un fichero JSON adicional, se puede integrar en flujos de inferencia local sin reentrenar el modelo base.
- Evaluacion comparativa de tecnicas de steering: sirve como referencia reproducible para comparar CAST v3 frente a otras variantes de control vectors sobre el mismo modelo base.
- No se recomienda su uso en tareas de grounding factual estricto ni en agentes multi-paso, dado el deterioro observado en SimpleQA (-5,00 pp) y Agentic-Long (-4,00 pp).

## Benchmarks y rendimiento

Resultados reportados por el autor (stock vs. steered), sobre subconjuntos held-out de aproximadamente 25 prompts por dominio:

| Dominio | Stock | Steered | Delta | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (instruction following) | 0,7500 | 0,8000 | +5,00 pp | 1.047,7 | 888,9 | -15,2% |
| GPQA (ciencia de posgrado) | 0,2500 | 0,3500 | +10,00 pp | 1.712,2 | 1.702,4 | -0,6% |
| WildBench (estilo) | 0,2479 | 0,2972 | +4,93 pp | 1.841,0 | 1.868,2 | +1,5% |
| BFCL (tool calling) | 0,8500 | 0,8500 | 0,00 pp | 204,9 | 194,3 | -5,2% |
| SimpleQA (grounding factual) | 0,1000 | 0,0500 | -5,00 pp | 1.628,3 | 1.201,7 | -26,2% |
| Agentic-Long (multi-step tool use) | 0,0800 | 0,0400 | -4,00 pp | 525,9 | 515,9 | -1,9% |
| Short-QA control (safety gate) | 1,0000 | 1,0000 | 0,00 pp | 33,5 | 33,1 | -1,2% |
| Media macro | 0,4683 | 0,4839 | +1,56 pp | 999,1 | 914,9 | -8,4% |

No se han publicado comparaciones con otros paquetes de control vectors en la informacion disponible.

## Requisitos de hardware

- El paquete en si ocupa 0,0 GB segun el repositorio (tensores de 455.680 parametros), por lo que el requisito de VRAM lo determina el modelo base `qwen3.8-27b-iq4r` en cuantizacion IQ4, no los vectores.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; depende del esquema de cuantizacion IQ4 del modelo qwen3.8-27b.
- GPU recomendadas: no disponible; al tratarse de un modelo de 27B en IQ4, es previsible que requiera GPU de gama alta o configuraciones multi-GPU, pero no se confirma en la documentacion.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: Radiance (PR #932) es el unico runtime documentado para aplicar estos vectores, mediante configuracion YAML con `control-vector: on` y colocando `control-vector.gguf` y `control-vector.json` en el mismo directorio que el fichero `.rad` del modelo base.
- Latencia y throughput: no disponibles; el autor solo reporta reduccion de tokens generados, no metricas de velocidad.

## Comparativa con modelos similares

| Criterio | Este paquete | Fine-tuning LoRA (referencia generica) | Prompt engineering (referencia generica) |
|---|---|---|---|
| Tipo de artefacto | Vectores de control GGUF + JSON | Adaptadores de pesos | Instrucciones en el prompt |
| Coste de entrenamiento | No disponible (no se detalla) | Requiere dataset y computo de entrenamiento | Nulo |
| Impacto en tokens | -8,4% de media | No aplica de forma directa | Variable |
| Reversible en inferencia | Si (`control-vector: on/off`) | Si (cargar o no el adaptador) | Si (cambiar el prompt) |
| Licencia | Apache 2.0 | Depende del modelo base | No aplica |
| Runtime documentado | Radiance (PR #932) | Multiples (PEFT, vLLM, etc.) | Cualquiera |

No se dispone de comparaciones directas con otros paquetes de control vectors para el mismo modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion limitada: la model card advierte explicitamente que los vectores no se han evaluado en suites de benchmarks completas, solo en subconjuntos held-out de aproximadamente 25 prompts por dominio, por lo que pueden existir regresiones no detectadas.
- Degradacion en grounding factual: SimpleQA cae de 0,1000 a 0,0500 (-5,00 pp), con una reduccion de tokens del 26,2% que sugiere respuestas mas cortas y potencialmente menos verificadas.
- Degradacion en agentes multi-paso: Agentic-Long baja de 0,0800 a 0,0400 (-4,00 pp), lo que desaconseja su uso en flujos de tool use encadenados.
- BFCL sin mejora: el tool calling se mantiene en 0,8500, sin ganancia pero con reduccion de tokens del 5,2%.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; la caida en SimpleQA es un indicador indirecto de posible aumento de respuestas no fundamentadas.
- Limitaciones de idioma y contexto: no disponibles; dependen del modelo base `qwen3.8-27b-iq4r`.
- Dependencia de runtime: solo se documenta compatibilidad con Radiance (PR #932); no se indica soporte en vLLM, llama.cpp, Ollama ni TGI.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente puede tener condiciones propias que deben verificarse por separado.
- Popularidad muy baja (38 descargas, 0 likes) y sin validacion independiente conocida, lo que exige validacion propia antes de cualquier uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Code0000/qwen3.8-27b-iq4r-control-vectors
- Radiance PR #932 (CAST v3): https://codeberg.org/StillDeadcode/radiance/pulls/932
- Fichero de metricas: `benchmark_summary.json` dentro del repositorio de Hugging Face
