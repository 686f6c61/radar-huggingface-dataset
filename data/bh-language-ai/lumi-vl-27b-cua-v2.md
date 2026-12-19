# BH-Language-AI/lumi-vl-27b-cua-v2

## Resumen

LUMI-VL-27B-CUA v2 es un adaptador LoRA de grounding de interfaz grafica (GUI grounding) construido sobre el modelo vision-language Qwen/Qwen3.5-27B. Lo desarrolla BH-Language-AI y su tarea es concreta: dada una captura de pantalla y una instruccion en lenguaje natural, devolver un punto normalizado en una rejilla de 1000x1000 indicando donde pulsar. La salida se emite mediante el formato oficial de tool-call del modelo base.

Se trata de la segunda generacion del adaptador (v2), inicializada desde el adaptador v1 y entrenada con 320 pasos adicionales sobre una mezcla derivada de GroundCUA. El adaptador tiene rango 64 y se aplica sobre los modulos de atencion y MLP de Qwen3.5-27B, con un contexto de 8704 tokens y sin truncado. El repositorio ocupa 1,3 GB e incluye predicciones por item y scripts de evaluacion.

Su relevancia radica en que aborda el problema del "computer use" en escritorio real, donde los modelos de grounding suelen fallar en iconos pequenos. Los resultados publicados en ScreenSpot-Pro (1581 items) alcanzan el 72,49 % sin zoom y el 78,30 % con una cascada de zoom al 50 %, con una mejora marginal pero positiva respecto a v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r64, alpha 128) sobre Qwen/Qwen3.5-27B (transformer vision-language) |
| Parametros totales | No disponible (el adaptador ocupa 1,3 GB; los parametros del modelo base no se detallan en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8704 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) con adapter_config.json; libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 aplicado sobre Qwen/Qwen3.5-27B, un modelo vision-language de 27B parametros. Los modulos objetivo del adaptador son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizo con 320 pasos de optimizador en DDP sobre 8xMI250X (LUMI-G), con learning rate 1e-6 y un limite de imagen de 2 MP. La mezcla de datos proviene de GroundCUA (`cua_gc35`: 105 138 filas, 60 % de instrucciones largas en ingles, con 135 452 filas ambiguas descartadas) y se aplico aumento por recorte con `crop_p=0.35` (recorte entre 0,25 y 0,50 y reescalado al tamano original).

La inicializacion parte del adaptador v1 (BH-Language-AI/lumi-vl-27b-cua) y se anaden 320 pasos adicionales. El contexto de entrenamiento es de 8704 tokens con etiquetas de padding a -100 y sin truncado. La salida del modelo es un punto normalizado en una rejilla de 1000x1000 emitido mediante el formato oficial de tool-call del modelo base, lo que permite integrarlo en bucles de agente sin postprocesado ad-hoc.

## Capacidades

- Grounding de interfaz grafica: devuelve coordenadas normalizadas (0-1000) a partir de una captura y una instruccion.
- Vision-language: procesa imagen y texto conjuntamente mediante Qwen3.5-27B.
- Tool calling: la salida de coordenadas se emite en el formato oficial de tool-call del modelo base.
- Razonamiento multi-paso: el adaptador esta pensado para bucles de computer use, aunque no se publican metricas de tareas completas.
- Soporte multilingue limitado a bosnio, croata, serbio e ingles.
- Cascada de zoom: el repositorio incluye `zoom_cascade.py` para una segunda pasada con reescalado al 50 %, que mejora la precision en iconos.
- Evaluacion reproducible: incluye `eval_official.py`, predicciones por item y metricas agregadas.

## Casos de uso

- Automatizacion de escritorio (computer use): el modelo recibe la captura de pantalla y la instruccion del usuario y devuelve la coordenada donde pulsar, integrándose en un bucle de agente que ejecuta la accion y vuelve a capturar. Su contexto de 8704 tokens permite mantener el historial de la sesion.
- Rellenado de formularios en aplicaciones de escritorio: dado un campo a completar y una instruccion, el grounding localiza el control; la precision en texto (84,14 % sin zoom) lo hace adecuado para campos con etiqueta visible.
- Localizacion de elementos en capturas de alta resolucion: la cascada de zoom al 50 % mejora la deteccion de iconos pequenos (de 53,64 % a 63,08 %), util en interfaces densas.
- Testing de interfaces: un pipeline de CI puede generar instrucciones sinteticas y verificar que el modelo localiza los controles esperados, detectando regresiones de layout.
- Asistencia a usuarios con discapacidad motriz: traduccion de instrucciones en lenguaje natural a coordenadas de clic para control por voz.
- Extraccion de datos de paneles y dashboards: localizar graficas, filtros y celdas a partir de descripciones textuales para alimentar pipelines de scraping visual.
- Agentes de automatizacion de tareas administrativas: combinado con un ejecutor de acciones, el modelo puede encadenar clics en menus y dialogos de aplicaciones de escritorio.

## Benchmarks y rendimiento

Resultados publicados en el protocolo oficial de ScreenSpot-Pro (1581 items), con `max_pixels=1e8`, `smart_resize(factor=32)`, decodificacion greedy, prompt de tool-call y punto inclusivo en bbox sin tolerancia:

| Modo | Avg | Text (977) | Icon (604) |
|---|---:|---:|---:|
| No zoom | 72,49 % (1146/1581) | 84,14 % (822/977) | 53,64 % (324/604) |
| + zoom 50 % (2 pasadas, reescalado al original) | 78,30 % (1238/1581) | 87,72 % (857/977) | 63,08 % (381/604) |

Comparativa emparejada frente a v1 en los mismos 1581 items:

| Modo | v1 | v2 | Solo v2 / solo v1 |
|---|---:|---:|---:|
| No zoom | 71,66 % (1133) | 72,49 % (1146) | 32 / 19 |
| + zoom 50 % | 77,86 % (1231) | 78,30 % (1238) | 33 / 26 |

Las diferencias son positivas en estimacion puntual (+0,82 pp sin zoom, +0,44 pp con zoom 50 %) pero no estadisticamente significativas segun McNemar (32 vs 19 y 33 vs 26 discordantes). La model card de v1 reporta 71,73 % y 78,05 % en su propia ejecucion; las cifras anteriores corresponden a la reevaluacion de v1 y v2 sobre items identicos.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion. El adaptador pesa 1,3 GB, pero la inferencia requiere cargar el modelo base Qwen/Qwen3.5-27B en bfloat16, lo que implica del orden de decenas de GB de VRAM; la cifra exacta no se publica.
- GPU recomendadas: el entrenamiento se realizo en 8xMI250X (LUMI-G). Para inferencia no se especifican GPU concretas.
- GPU de consumo: no se indica si cabe en RTX 4090 u otras; depende de la cuantizacion del modelo base, que no se detalla.
- Opciones de despliegue: la model card muestra carga con `transformers` (`AutoModelForImageTextToText`) y `peft` (`PeftModel`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro (avg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUMI-VL-27B-CUA v2 | 27B (base) + LoRA r64 | 8704 tokens | 72,49 % (no zoom) / 78,30 % (zoom 50 %) | Apache-2.0 | Hugging Face (adaptador) |
| LUMI-VL-27B-CUA v1 | 27B (base) + LoRA | No disponible | 71,66 % / 77,86 % (reevaluado) | Apache-2.0 | Hugging Face (adaptador) |
| SOTA 27B-class con zoom/cascada | ~27B | No disponible | ~80 %+ segun la model card | No disponible | No disponible |

La model card menciona que los iconos siguen siendo el cuello de botella frente a un SOTA de clase 27B con zoom/cascada (~80 %+), pero no identifica el modelo concreto. No se dispone de comparativas con otros grounders de escritorio en la informacion proporcionada.

## Limitaciones y advertencias

- Precision en iconos baja: 53,64 % sin zoom y 63,08 % con zoom 50 %, muy por debajo del 84-88 % en texto.
- Entrenado y evaluado sobre anotaciones estilo ScreenSpot-Pro; los bucles reales de escritorio son mas dificiles y la model card no reclama resultados en OSWorld.
- ScreenSpot-Pro se ha usado para decisiones de desarrollo; las cifras deben tratarse como resultado de benchmark, no como garantia de despliegue.
- Mejora marginal respecto a v1 y no estadisticamente significativa en 1581 items; la propia model card sugiere volver a v1 si el caso de uso coincide con el de v1.
- Idiomas limitados a bosnio, croata, serbio e ingles; no hay soporte declarado para castellano.
- Riesgo de alucinacion de coordenadas fuera del elemento objetivo; no se publica analisis de calibracion.
- La licencia Apache-2.0 del adaptador no exime de verificar la licencia del modelo base Qwen/Qwen3.5-27B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-27b-cua-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Adaptador v1: https://huggingface.co/BH-Language-AI/lumi-vl-27b-cua
- Harness de evaluacion citado: https://github.com/likaixin2000/ScreenSpot-Pro-GUI-Grounding
