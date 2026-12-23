# HassanEmam/Haru-4B-Tool-DPO-v2

## Resumen

Haru-4B-Tool-DPO-v2 es un ajuste fino comunitario del modelo base higurashi-ai/Haru-4B, orientado especificamente a la invocacion de herramientas (tool calling) y funciones (function calling). Lo publica el usuario HassanEmam en Hugging Face bajo licencia Apache 2.0 y sigue una cadena de entrenamiento que parte del modelo base, pasa por un SFT, un primer ciclo de DPO y un segundo ciclo de DPO que da lugar a este checkpoint.

El modelo resuelve un problema concreto: hacer que un modelo de ~5.270 millones de parametros genere llamadas a funciones en formatos estructurados y fiables, tanto en lineas JSON planas (estilo BFCL) como en bloques XML `<tool_call>` (estilo ToolACE). Su relevancia radica en que mejora de forma sustancial la precision en categorias de tool calling respecto a las etapas previas de su linaje (SFT y DPO v1), con tasas de no-llamada muy bajas en las categorias simple y multiple.

El checkpoint se distribuye en formato safetensors en bfloat16, con un tamano de repositorio de 10,6 GB. Aunque la model card declara el pipeline como audio-to-audio y el modelo base incluye componentes de audio, este ajuste solo entrena y fusiona el adaptador del modelo de lenguaje; los componentes de audio permanecen sin cambios respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Haru-4B; la model card no detalla la arquitectura interna) |
| Parametros totales | 5.270.000.897 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se listan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | en, es, pt, de, fr, zh, ja, ru, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base higurashi-ai/Haru-4B, por lo que no se dispone de datos sobre tipo de transformer, atencion, capas ni mecanismos de atencion lineal. Lo que si se documenta es el proceso de ajuste: se parte del checkpoint fusionado SFT + DPO v1 y se aplica un adaptador LoRA de rango 16 y alpha 32, que posteriormente se fusiona en un checkpoint completo. El entrenamiento de DPO v2 utilizo 1.000 ejemplos con modos de prompt `bfcl` y `toolace`, `grad_accum` 4, beta 0.1, tasa de aprendizaje 1e-5, warmup 10, temperatura 0.9, top_p 0.95, max_new 256, sample_k 2, semilla 0 y probabilidad de negativo sintetico 0.5, durante 184 pasos de optimizador.

Los datos de entrenamiento provienen del dataset de function calling xLAM-60k / APIGen, convertido a chat JSONL con 58.949 filas de entrenamiento. Un punto destacable es que no se utilizo ningun dato de BFCL para entrenamiento ni para generacion de datos: BFCL v4 se empleo exclusivamente para evaluacion. Las metricas finales de entrenamiento reportadas son loss 0.714, margin 0.983 y dpo_acc 0.857. La cadena completa de linaje es: higurashi-ai/Haru-4B, SFT, DPO v1 y DPO v2 (este checkpoint).

## Capacidades

- Generacion de llamadas a herramientas en dos formatos: lineas JSON planas (modo `bfcl`) y bloques XML `<tool_call>` (modo `toolace`).
- Soporte de llamadas multiples y en paralelo, con precision variable segun la categoria.
- Formato de prompt ChatML con turnos `im_start`/`im_end`.
- Capacidades multilingues declaradas para nueve idiomas: ingles, espanol, portugues, aleman, frances, chino, japones, ruso y coreano.
- Pipeline declarado como audio-to-audio en el Hub, con componentes de audio heredados sin cambios del modelo base (no se detallan capacidades concretas de audio en la model card).
- No se documentan capacidades de vision, modo de razonamiento extendido (thinking) ni ejecucion de herramientas: el modelo genera la llamada, pero la validacion y ejecucion corresponde a la aplicacion llamante.

## Casos de uso

- Agentes de automatizacion de API: el modelo puede generar llamadas JSON estructuradas a funciones definidas en un listado, integrándose en un orquestador que valide el esquema y ejecute la llamada. Es adecuado porque su entrenamiento DPO se centro precisamente en reducir llamadas mal formadas y no-llamadas en las categorias simple y multiple.
- Asistentes conversacionales con acceso a herramientas: en un chat multi-turno con formato ChatML, el modelo decide cuando invocar una funcion y devuelve la llamada en el formato solicitado, lo que permite conectar busquedas, calculadoras o consultas a bases de datos.
- Pipelines de integracion con sistemas internos: al soportar el modo `toolace` con bloques `<tool_call>`, encaja en frameworks que esperan ese formato XML y luego responden en texto plano tras el resultado de la herramienta.
- Enrutamiento de peticiones en backend: el modelo puede clasificar una consulta de usuario y emitir la llamada a la funcion correspondiente (por ejemplo, consulta de pedido, cambio de direccion o soporte tecnico) dentro de un flujo de atencion al cliente.
- Prototipado de agentes multi-paso: con llamadas multiples y en paralelo, sirve para experimentar con flujos que requieren varias funciones en una misma respuesta, aunque la categoria paralela es la mas debil y requiere validacion adicional.
- Evaluacion comparativa de tecnicas de alineacion: al publicar resultados de SFT, DPO v1, GRPO y DPO v2 en BFCL v4, el checkpoint es util como referencia para investigar el efecto de DPO frente a GRPO en tareas de tool calling.
- Despliegue multilingue de asistentes con funciones: los nueve idiomas declarados permiten usar el modelo en aplicaciones con usuarios en espanol, portugues, aleman, frances, chino, japones, ruso o coreano, siempre que el prompt y el esquema de funciones esten bien definidos.

## Benchmarks y rendimiento

La model card reporta precision en BFCL v4 (mayor es mejor), medida con 100 prompts por categoria y modo de prompt, usando un extractor y scorer fijos (`score_one(optional_empty=True)`). Las categorias son `simple_python` (etiquetada como simple), `multiple` y `parallel`; los modos son `bfcl` (lineas JSON planas) y `toolace` (bloques `<tool_call>`).

| Categoria / modo de prompt | SFT | DPO v1 | GRPO | DPO v2 |
| --- | ---: | ---: | ---: | ---: |
| simple / bfcl | 0.290 | 0.690 | 0.540 | 0.740 |
| simple / toolace | 0.390 | 0.700 | 0.670 | 0.690 |
| multiple / bfcl | 0.130 | 0.470 | 0.330 | 0.660 |
| multiple / toolace | 0.430 | 0.610 | 0.600 | 0.610 |
| parallel / bfcl | 0.030 | 0.150 | 0.120 | 0.320 |
| parallel / toolace | 0.170 | 0.570 | 0.480 | 0.570 |

Tasas de no-llamada (fraccion de prompts sin llamada extraida) para DPO v2:

| Categoria / modo de prompt | Tasa de no-llamada |
| --- | ---: |
| simple / bfcl | 0.030 |
| simple / toolace | 0.020 |
| multiple / bfcl | 0.020 |
| multiple / toolace | 0.030 |
| parallel / bfcl | 0.150 |
| parallel / toolace | 0.020 |

Definiciones de columnas: SFT es el checkpoint fusionado de SFT; DPO v1 es SFT mas un adaptador DPO v1; GRPO es el checkpoint fusionado SFT + DPO v1 mas un adaptador GRPO; DPO v2 es el checkpoint fusionado SFT + DPO v1 mas el adaptador DPO v2 (este modelo). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 5.270 millones de parametros en bfloat16, el peso del modelo ocupa aproximadamente 10,5 GB, por lo que se necesita al menos ese margen mas overhead de activaciones y cache KV; no se documentan cifras de cuantizacion.
- GPU recomendadas: no disponible en la model card. Por tamano, el modelo en bfloat16 encaja en GPUs de 16 GB o mas, aunque no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el repositorio ocupa 10,6 GB y los pesos estan en bfloat16 sin cuantizaciones publicadas.
- Opciones de despliegue: la model card indica instalar el paquete de inferencia Haru desde https://github.com/higurashi-ai/Haru y cargar el checkpoint con `HaruModel.from_pretrained("HassanEmam/Haru-4B-Tool-DPO-v2")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion documentada es interna al linaje del propio modelo (SFT, DPO v1, GRPO y DPO v2) en BFCL v4, recogida en la seccion de benchmarks. No hay datos de parametros, contexto, rendimiento ni licencia de alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un ajuste fino comunitario, no una version oficial de higurashi-ai.
- La evaluacion cubre 100 prompts por categoria y modo de prompt; los resultados no equivalen a una puntuacion completa del leaderboard de BFCL.
- La llamada a herramientas en paralelo sigue siendo el escenario mas debil: la fila `parallel / bfcl` obtiene 0.320 de precision con una tasa de no-llamada de 0.150.
- La salida debe coincidir con el modo de prompt solicitado. Pueden producirse JSON mal formado, nombres de herramienta incorrectos, argumentos ausentes o sobrantes y respuestas sin llamada.
- El modelo no ejecuta herramientas; la validacion y ejecucion de las llamadas debe realizarse en la aplicacion llamante.
- El modelo base es un modelo de investigacion; no se garantiza el seguimiento general de instrucciones ni la seguridad en la ejecucion de herramientas mas alla de lo que ofrece el base.
- No se utilizaron datos de BFCL para entrenamiento ni generacion de datos; BFCL v4 se uso solo para evaluacion.
- La licencia Apache 2.0 se hereda del modelo base higurashi-ai/Haru-4B; no se indican restricciones adicionales para uso comercial en la informacion disponible.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HassanEmam/Haru-4B-Tool-DPO-v2
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Repositorio de inferencia Haru: https://github.com/higurashi-ai/Haru
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
