# Nanthasit/sakthai-context-0.5b-merged-v4

## Resumen

SakThai Context 0.5B Merged v4 es un modelo de lenguaje de 494 millones de parametros derivado de Qwen2.5-0.5B-Instruct mediante ajuste fino con LoRA y posterior fusion de pesos (merge), desarrollado por el usuario Nanthasit dentro de la familia SakThai. Su proposito concreto es la llamada a funciones (function calling y tool calling) en tailandes e ingles, con soporte para conversaciones de un turno, multiturno, llamadas paralelas y deteccion de irrelevancia (cuando ninguna herramienta aplica).

El modelo se entrena sobre el dataset Nanthasit/sakthai-combined-v13 (5.777 conversaciones limpias tras excluir 158 huellas exactas del banco de evaluacion y 302 filas de herramientas retenidas), con formato ChatML especifico con etiquetas tools y tool_call, argumentos JSON tipados como objetos y enmascarado de perdida solo en turnos del asistente. Esta orientado a despliegue en el borde (edge) y entornos con pocos recursos, con un repositorio de 2,0 GB en safetensors bfloat16.

Su relevancia practica radica en que ofrece una tasa de seleccion de herramienta del 93,6% en su propio banco SakThai Bench v2 con solo 0,5B de parametros, lo que permite ejecutar agentes de herramientas en CPU o GPU de gama baja. No obstante, el propio autor lo marca como obsoleto y recomienda las versiones posteriores (0.5b-merged-v8 o v9).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2 (base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso MAX_LEN=1536 |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el autor menciona GGUF para otros modelos de la familia, no para esta version) |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de Qwen2 con normalizacion RMSNorm, atencion con RoPE y sesgo QKV, sobre el que se aplico un ajuste fino supervisado con rsLoRA de rango r=16 y alpha=32 en todas las proyecciones de atencion y MLP. El entrenamiento se realizo con la libreria TRL usando completion_only_loss=True, empaquetado BFD y dos epocas: la primera sobre GPU L4 en bfloat16 con lr=2e-4 y la segunda como continuacion con warm start a lr=1e-4. El autor declara 0 eventos NaN.

Los datos provienen de Nanthasit/sakthai-combined-v13, con 6.237 conversaciones originales reducidas a 5.777 tras excluir 158 huellas exactas de SakThai Bench v2 y 302 filas de las herramientas retenidas (web_search, get_news_headlines), lo que genera 11.087 pares de turno de asistente. Se aplico PARALLEL_OVERSAMPLE=3 para reforzar llamadas paralelas y un renderizado ChatML con paridad total respecto al script sakthai_render.py de inferencia, con etiquetas tools y tool_call y argumentos JSON tipados como objetos (sin cuerdas doblemente codificadas). No se informa de fases de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Llamada a funciones y herramientas en formato ChatML con etiquetas tools y tool_call.
- Seleccion de herramienta relevante, incluida la deteccion de irrelevancia (no invocar herramientas cuando no procede).
- Llamadas paralelas a multiples herramientas en un mismo turno.
- Manejo de argumentos JSON tipados como objetos, con precision estricta en nombre y argumentos (45,7% en el banco del autor).
- Soporte de conversaciones de un turno y multiturno.
- Generalizacion a herramientas no vistas (held-out) con un 90,2% de seleccion.
- No se informa de capacidades multimodales (vision, audio) ni de modo de razonamiento explicito.

## Casos de uso

- Agente de atencion al cliente para usuarios tailandeses: el modelo puede decidir que herramienta invocar (consulta de pedido, cambio de direccion, devolucion) a partir de la peticion en tailandes, con un 93,6% de seleccion correcta en el banco del autor.
- Enrutamiento de herramientas en asistentes de voz o chat en el borde: con 0,5B de parametros cabe en dispositivos con poca memoria y decide entre herramientas disponibles sin necesidad de un modelo mayor.
- Ejecucion de llamadas paralelas en automatizaciones: por ejemplo, consultar clima y noticias simultaneamente, donde el modelo obtiene un 92,7% de seleccion paralela.
- Filtro de irrelevancia en pipelines de agentes: cuando el usuario hace una pregunta fuera de las herramientas disponibles, el modelo evita invocar herramientas (100% en la metrica No Tools del banco del autor).
- Prototipado rapido de agentes en entornos de investigacion: al ser un checkpoint fusionado de transformers con licencia Apache 2.0, se puede cargar directamente con la libreria transformers y servir con TGI o endpoints compatibles.
- Clasificacion y extraccion de argumentos en backends de bajo coste: el modelo puede servir de primera etapa para identificar nombre de funcion y argumentos antes de pasar a un modelo mayor para la respuesta final.
- Despliegue en CPU para pruebas de integracion en CI: al ser ligero, se puede ejecutar en runners sin GPU para validar el formato de salida de herramientas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados por un tercero), sobre SakThai Bench v2 (split test):

| Metrica | Valor |
|---|---|
| Overall Selection (multiset-selection-v2) | 93,6% |
| Overall Strict (nombre + argumentos) | 45,7% |
| Held-Out Tools Selection | 90,2% |
| Parallel Selection | 92,7% |
| Parallel Arguments | 61,3% |

Comparativa interna publicada por el autor en la model card:

| Modelo | Overall Sel | Strict | Parallel Sel / Args | Held-Out (n=41) | Degen |
|---|---:|---:|---:|---:|---:|
| sakthai-context-0.5b-merged-v4 | 93,6% | 45,7% | 92,7% / 61,3% | 90,2% (37/41) | 0 |
| sakthai-context-0.5b-merged (baseline) | 91,4% | 45,7% | 84,7% / 53,3% | 90,2% (37/41) | 0 |
| sakthai-context-0.5b-merged-v3 (reemplazado) | 60,8% | 14,7% | 40,7% / 14,7% | no disponible | no disponible |

El autor tambien cita para versiones posteriores de la familia 0,5B: 47,6% de BFCL v3 AST (v8) y 44,2% (v9), y para el modelo 3B de la familia 77,3% de BFCL v3 AST. No se han publicado resultados en esta ficha de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en bfloat16 para los pesos (494M parametros), mas overhead de activaciones y cache KV; el autor indica que las versiones 0,5B de la familia corren en torno a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluida una NVIDIA L4 (usada por el autor en entrenamiento); tambien H100 o A100 para servir en lote, aunque el modelo no las aprovecha por su tamano.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares, y muy probablemente en iGPU con cuantizacion (no se publican archivos GGUF para esta version).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference) y endpoints compatibles; llama.cpp u Ollama requeririan convertir/exportar a GGUF, no incluido en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST / Sel. | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-0.5b-merged-v4 (este) | 0,494B | no disponible | no disponible / 93,6% (bench-v2) | Apache 2.0 | Hugging Face, safetensors |
| sakthai-context-0.5b-merged-v8 | 0,5B | no disponible | 47,6% / 84,4% | Apache 2.0 | Hugging Face, recomendado por el autor |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | no disponible | 65,6% / 90,6% | no disponible | Hugging Face, adaptador LoRA |
| sakthai-context-3b-merged-v6 | 3B | no disponible | 77,3% / 89,4% | no disponible | Hugging Face, pesos completos y GGUF |

## Limitaciones y advertencias

- El propio autor marca esta version como obsoleta (deprecated/superseded) y recomienda usar 0.5b-merged-v8 o v9; no deberia elegirse para nuevos despliegues.
- Precision estricta en nombre y argumentos baja (45,7%); la seleccion de herramienta es alta pero los argumentos exactos fallan en mas de la mitad de los casos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en tailandes e ingles, el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion de nombres de funcion o argumentos, especialmente en llamadas paralelas donde la precision de argumentos cae al 61,3%.
- Ventana de contexto no documentada; el entrenamiento uso MAX_LEN=1536, por lo que conversaciones mas largas pueden degradar el rendimiento.
- Licencia Apache 2.0 permisiva para uso comercial, pero los benchmarks son declarados por el autor y no verificados de forma independiente.
- El modelo se publica en bfloat16; no se incluyen archivos GGUF, por lo que el despliegue en CPU o con llama.cpp requiere conversion previa.
