# Gramscii-IT/ToolChooser-0.8B

## Resumen
ToolChooser-0.8B es un adaptador LoRA sobre Qwen3.5-0.8B, desarrollado por Gramscii-IT, disenado especificamente para una tarea de enrutamiento: elegir que herramienta (capacidad) debe responder a un mensaje de chat cuando un router basado en embeddings no logra decidirse entre varias opciones. No es un modelo generativo de proposito general, sino un clasificador de decisiones que opera leyendo las probabilidades del siguiente token sobre un conjunto cerrado de opciones predefinidas.

El modelo resuelve un problema concreto en arquitecturas de agentes y asistentes: la desambiguacion de intenciones cuando varias herramientas ofrecidas puntuan de forma similar. En lugar de generar texto libre, evalua la probabilidad de cada respuesta candidata (una por capacidad ofrecida, mas la opcion "ninguna") y solo selecciona una cuando su probabilidad normalizada supera un umbral de 0,85; por debajo de ese umbral, deriva la decision al usuario.

Su relevancia radica en la relacion tamano-rendimiento: con 772 millones de parametros (menos de 1 GB en cuantizacion Q8_0), iguala o supera en acierto la eleccion de un modelo profesor de 27.000 millones de parametros (Qwen3.8-27B) en conjuntos de prueba no vistos, con una tasa de error muy inferior a la de modelos generales de 4 a 35 mil millones de parametros. Esta disenado para ejecutarse en local con llama-server y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B) con adaptador LoRA F16 |
| Parametros totales | 772.845.888 (base) + 21.671.008 bytes de adaptador LoRA F16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en llama-server con `-c 32768`) |
| Tipos de cuantizacion | Base en Q8_0 (GGUF); adaptador en F16 (GGUF) |
| Idiomas soportados | Italiano (it), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (base Q8_0 y adaptador LoRA F16) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango bajo (F16, 21,7 MB) montado sobre Qwen3.5-0.8B en su revision `2fc06364`, cuantizado a Q8_0 (833,6 MB). La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.5, con 772,8 millones de parametros. El adaptador no modifica la arquitectura base: se carga de forma dinamica mediante `--lora` en llama-server.

El entrenamiento es una destilacion: el adaptador aprendio las decisiones de un modelo profesor Qwen3.8-27B, 34 veces mayor. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero si indica que el conjunto de evaluacion usa grupos de conversacion disjuntos respecto al entrenamiento (sin fuga de datos). La innovacion tecnica clave es el mecanismo de inferencia: no se genera texto; para cada capacidad ofrecida y para la opcion `none`, el host lee la probabilidad del siguiente token correspondiente a la respuesta completa (incluido el token de fin) mediante las log-probabilidades de `/completion` con `n_probs`, y normaliza sobre las opciones. La respuesta entrenada tiene el formato `- capability: <id o none>`.

## Capacidades
- Seleccion de capacidad (tool selection): elige una herramienta entre las ofrecidas por el router, o `none` para derivar la decision al usuario.
- Deteccion de intencion: interpreta el mensaje del usuario en funcion de lo que pide, no de las palabras que comparte con los titulos de las herramientas.
- Razonamiento sobre documentos seleccionados: cuando el usuario ha seleccionado documentos y pregunta por su contenido, elige la capacidad que lee esos documentos.
- Desambiguacion con umbral de confianza: solo decide si la probabilidad normalizada de la opcion mas probable es igual o superior a 0,85; en caso contrario, pregunta al usuario.
- Soporte multilingue limitado: italiano e ingles.
- Integracion con llama-server: compatible con `--jinja`, plantilla de chat del modelo base y modo thinking desactivado.
- Convivencia con adaptadores hermanos: SemanticRepair-0.8B y QueryTranslator-0.8B pueden cargarse sobre la misma base, activando cada uno a escala completa por peticion.
- No genera texto libre: su salida es una decision leida de log-probabilidades, lo que garantiza reproducibilidad (el autor recomienda fijar los sha256 de los ficheros).

## Casos de uso
- Enrutamiento de herramientas en asistentes conversacionales: cuando un router de embeddings devuelve varias capacidades con puntuaciones cercanas, ToolChooser decide cual ejecutar o si preguntar al usuario, reduciendo llamadas erroneas a herramientas en produccion.
- Atencion al cliente automatizada: el modelo selecciona entre herramientas de consulta de pedidos, facturacion o devoluciones segun la intencion real del mensaje, con derivacion al usuario cuando la ambiguedad supera el umbral de 0,85.
- Agentes con seleccion de documentos: si el usuario adjunta documentos y pregunta por su contenido, el modelo elige la capacidad de lectura de documentos seleccionados en lugar de una herramienta generica.
- Pipelines de agentes multi-herramienta: integrado como paso previo a la ejecucion, filtra que capacidad del catalogo debe activarse, evitando que un modelo generativo grande decida por si solo que operacion ejecutar.
- Despliegue en local o edge: con menos de 1 GB en Q8_0 y ejecucion via llama-server en CPU o GPU consumer, permite enrutamiento reproducible sin depender de APIs externas.
- Sistemas con requisitos de auditoria: al no generar texto y leer probabilidades normalizadas, cada decision es determinista y verificable, adecuada para entornos donde se exige trazabilidad de por que se eligio una herramienta.
- Asistentes multilingues italiano-ingles: en aplicaciones de chat que operan en esos dos idiomas, el modelo mantiene la precision de seleccion sin necesidad de un LLM grande.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados de forma independiente):

| Modelo | 201 elecciones: acierto profesor / usuario preguntado / erronea | 106 elecciones: acierto profesor / usuario preguntado / erronea |
|---|---|---|
| ToolChooser-0.8B | 180 / 19 / 2 | 90 / 14 / 2 |
| Qwen3.6-35B-A3B (thinking off, MoE 3B activos) | 171 / 4 / 26 | 84 / 4 / 18 |
| DeepSeek-V4-Flash (thinking off) | 152 / 24 / 24 (1 ilegible) | 71 / 20 / 15 |
| LFM2.5-24B-A2B (thinking on) | 145 / 1 / 41 (14 ilegibles) | 74 / 0 / 26 (6 ilegibles) |
| Qwen3.5-4B (thinking off) | 134 / 12 / 55 | 69 / 6 / 31 |

Metricas agregadas del model-index: 89,6 % de acierto respecto al profesor y 1 % de elecciones erroneas en el conjunto de 201 elecciones; 84,9 % de acierto y 1,9 % de errores en el conjunto de 106. El autor reporta tambien el efecto del umbral: con 0,75 el modelo acierta 184/201 y 92/106; con 0,8 acierta 184/201 con el mismo numero de errores, pero en la cadena de enrutamiento del chat genera tantos aciertos extra como errores extra, por lo que recomienda 0,85.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1 GB para la base Q8_0 (833,6 MB) mas 22 MB del adaptador LoRA; con contexto de 32.768 tokens y cache KV, el consumo adicional depende del backend.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en equipos integrados con suficiente RAM.
- Opciones de despliegue: llama-server (recomendado por el autor, con `--jinja`, `--lora`, `-ngl 99`, `-c 32768`, `--no-context-shift`, `--cache-ram 0`); llama.cpp en general. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Al no generar texto y basarse en una unica pasada para leer log-probabilidades, la latencia esperada es baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acierto (201) | Errores (201) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ToolChooser-0.8B | 0,77 B + LoRA | 32.768 | 180/201 | 2 | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35 B (3 B activos) | no disponible | 171/201 | 26 | no disponible | no disponible |
| DeepSeek-V4-Flash | no disponible | no disponible | 152/201 | 24 | no disponible | no disponible |
| Qwen3.5-4B | 4 B | no disponible | 134/201 | 55 | no disponible | no disponible |

La comparativa se limita a los modelos que el autor incluye en su model card; no se dispone de datos de otros enrutadores especializados para contrastar.

## Limitaciones y advertencias
- Solo elige entre las capacidades que el router le ofrece; no descubre herramientas ni genera llamadas fuera del catalogo.
- No ejecuta operaciones: la aplicacion anfitriona decide que se ejecuta; la salida del modelo por si sola nunca autoriza una accion.
- Idiomas limitados a italiano e ingles; no se garantiza comportamiento en otros idiomas.
- Depende de un umbral de confianza (0,85) calibrado por el autor; cambiarlo altera el equilibrio entre aciertos y derivaciones al usuario.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- Requiere fijar los sha256 de los ficheros para garantizar reproducibilidad; el autor lo recomienda explicitamente.
- No se detallan sesgos conocidos ni el numero de tokens de entrenamiento en la informacion disponible.
- Riesgo de alucinacion bajo en el sentido generativo (no produce texto libre), pero puede seleccionar una capacidad incorrecta si la distribucion de probabilidades es enganosa.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones de la licencia del modelo base Qwen3.5-0.8B.

## Enlaces
- Hugging Face: https://huggingface.co/Gramscii-IT/ToolChooser-0.8B
- Adaptador hermano SemanticRepair-0.8B: https://huggingface.co/Gramscii-IT/SemanticRepair-0.8B
- Adaptador hermano QueryTranslator-0.8B: https://huggingface.co/Gramscii-IT/QueryTranslator-0.8B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
