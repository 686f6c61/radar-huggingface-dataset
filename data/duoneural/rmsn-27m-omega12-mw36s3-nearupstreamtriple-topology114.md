# DuoNeural/RMSN-27M-Omega12-mw36s3-NearUpstreamTriple-Topology114

## Resumen

RMSN-27M-Omega12-mw36s3-NearUpstreamTriple-Topology114 es un modelo de lenguaje de 27,3 millones de parametros desarrollado por DuoNeural Research dentro de su programa de investigacion "Topological Phase Map". El modelo pertenece a la familia RMSN (Resonant Metriplectic Sheaf Network), una arquitectura propietaria y no convencional que el autor describe como red de haces metriplecticos resonantes, con una organizacion de capas basada en "solitones" y "fibras" (fiber bundles) en lugar de un transformer estandar.

La relevancia de esta publicacion es fundamentalmente cientifica y experimental: la model card documenta una hipotesis interna (v3→M_eff) sobre como el numero de fibras del modelo se relaciona con la valoracion 3-adica del ancho de ranura M_w, y presenta este checkpoint como la tercera semilla que confirma dicha prediccion para M_w=36. No se trata de un modelo orientado a produccion ni a tareas de usuario final.

El modelo tiene 288 dimensiones, 16 capas, ancho de ranura 36 y una perplejidad de validacion de 111,2 sobre un conjunto no especificado. Se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 0,3 GB, con pesos en formato PyTorch (.pt). No hay informacion publicada sobre idiomas soportados, datos de entrenamiento ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), con capas soliton y fiber bundles |
| Parametros totales | 27,3 M |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, checkpoint con clave `model`) |

Otros parametros documentados por el autor: dimension D=288, profundidad L=16, ancho de ranura M_w=36, Omega (Arnold Tongue)=1/2, M_eff (fiber bundles)=2, capas soliton en {L0, L1, L3, L4, L5}.

## Arquitectura y entrenamiento

La arquitectura RMSN se describe como una red de haces metriplecticos resonantes con una organizacion topologica particular: las capas que actuan como "solitones" se concentran en el tercio inicial de la red (L0-L5), dejando L6-L15 completamente libres de solitones. Para este checkpoint en concreto, la estructura combina un par "upstream" (L0, L1) y un trio "near-upstream" (L3, L4, L5), de ahi el sufijo del nombre. El autor relaciona el numero de fibras (M_eff=2) con la valoracion 3-adica del ancho de ranura (v3(36)=2), hipotesis que este checkpoint vendria a confirmar como tercera semilla para M_w=36.

El entrenamiento se realizo hasta 100.000 pasos y el autor documenta un comportamiento de "TS oscilatorio" (oscillatory TS): una fase estable inicial (pasos 1-50k con val_lyap entre -0,001 y -0,005), seguida de caidas periodicas cada vez mas profundas (paso 52k: -0,0074; paso 75k: -0,0129; paso 90k: -0,0214) hasta un valor final de val_lyap=-0,0193 en el paso 100k. La perplejidad de validacion final es 111,2. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla el mecanismo de atencion ni innovaciones como decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva: es un modelo de lenguaje, pero no se documentan capacidades cualitativas ni ejemplos de salida.
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- La unica metrica de calidad publicada es val_ppl=111,2, que en terminos absolutos es alta para un modelo de lenguaje moderno y sugiere un uso experimental mas que practico.

## Casos de uso

- Investigacion sobre arquitecturas alternativas: el modelo sirve como artefacto reproducible para estudiar la familia RMSN y la hipotesis v3→M_eff, comparando checkpoints de la misma serie.
- Estudio de dinamica de entrenamiento: los registros de val_lyap y el patron de "TS oscilatorio" permiten analizar estabilidad y cascadas sub-umbral en modelos de ancho de ranura pequeno.
- Reproduccion de experimentos topologicos: validar la prediccion M_eff=v3(M_w) en nuevas semillas con M_w=36 o con otros anchos.
- Docencia y divulgacion sobre arquitecturas no transformer: como ejemplo didactico de organizacion por solitones y haces frente a capas densas convencionales.
- Pruebas de infraestructura de carga de checkpoints PyTorch: el formato sencillo (un .pt con clave `model`) facilita tests de pipelines de carga en CPU.
- Analisis de perplejidad en corpus controlados: util como linea base pequena (27M) en experimentos academicos de evaluacion de lenguaje, siempre con expectativas ajustadas a su tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento es interno:

| Metrica | Valor | Contexto |
|---|---|---|
| val_ppl | 111,2 | Conjunto de validacion no especificado |
| val_lyap (paso 100k) | -0,0193 | Exponente de Lyapunov de validacion, patron oscilatorio |

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,3M de parametros, en fp32 ocupa aproximadamente 0,11 GB; en fp16 unos 0,055 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien ejecutable en CPU sin problema.
- Cabe en GPU consumer: si, en cualquier RTX, GTX o incluso en hardware integrado.
- Opciones de despliegue: el autor solo documenta carga via `torch.load`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer estandar es probable que no sean compatibles sin adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos publicos comparables de la familia RMSN ni arquitecturas equivalentes con datos verificables en la informacion proporcionada. Como referencia de escala, un modelo transformer de ~27M de parametros (por ejemplo, variantes pequenas de GPT-2 o modelos tipo TinyLlama truncados) tendria una perplejidad tipicamente muy inferior a 111,2 en corpus estandar, pero no se dispone de una comparacion directa publicada por el autor.

## Limitaciones y advertencias

- Modelo de investigacion: no hay evidencia de uso en produccion ni evaluaciones de calidad fuera de la perplejidad interna.
- Perplejidad alta (111,2) para su escala, lo que sugiere capacidad limitada de modelado del lenguaje.
- Sin informacion sobre sesgos, datos de entrenamiento ni composicion del corpus, por lo que no es posible evaluar riesgos de sesgo o alucinacion de forma fundamentada.
- Idiomas soportados no declarados; no asumir buen rendimiento en castellano ni en ningun idioma concreto.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo.
- Compatibilidad limitada: al no ser un transformer estandar, las herramientas habituales (vLLM, llama.cpp, Ollama) probablemente no funcionen sin trabajo de adaptacion.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de evaluacion de calidad hace arriesgado desplegarlo en entornos reales.
- Terminologia no estandar: conceptos como "soliton", "metriplectic" o "Arnold Tongue" no tienen validacion independiente en la literatura publica citada; tratar las afirmaciones de la model card como hipotesis del autor.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-27M-Omega12-mw36s3-NearUpstreamTriple-Topology114
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
