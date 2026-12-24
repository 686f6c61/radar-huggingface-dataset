# eppingt/Valrico-400M-v5

## Resumen

Valrico-400M-v5 es un modelo encoder de 400 millones de parametros desarrollado por Timothy Epping (usuario `eppingt`) para puntuacion calibrada de opciones en una sola pasada, orientado a enrutamiento estructurado y toma de decisiones tipadas. Deriva de Valrico-400M-v4 y, en ultima instancia, del encoder Ettin-400M de JHU-CLSP (`jhu-clsp/ettin-encoder-400m`), una arquitectura ModernBERT con ventana de 8.192 tokens y licencia Apache-2.0.

Su funcion principal es asignar probabilidades calibradas a un conjunto de opciones discretas dado un registro textual y una pregunta, lo que permite clasificar tickets, aplicar politicas o enrutar operaciones sin generacion autoregresiva. El modelo se distribuye con codigo auxiliar (`valrico.py`, `valrico_engine.py`, `ops_router.py`, `record_trim.py`) para enrutamiento determinista, recorte de registros largos y protectores de campos ausentes.

Ahora bien, los resultados publicados en el indice de decision propio del autor (Decision Index 0.3) son bajos en varias areas (Decision Index 27.75; Area Skills de 9.05 a 45.69), y el modelo tiene un uso muy escaso (2 descargas, 0 likes) y ninguna validacion externa conocida. Es relevante como pieza tecnica de un pipeline de clasificacion calibrada de bajo coste, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (derivado de Ettin-400M) |
| Parametros totales | 395.892.737 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/bf16 segun repo de 0,8 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 395,9 millones de parametros, heredado de Ettin-400M (`jhu-clsp/ettin-encoder-400m`), con atencion bidireccional y soporte de contexto de 8.192 tokens. La tarea no es generativa: se trata de puntuacion de opciones mediante un cabezal de decision que devuelve probabilidades calibradas sobre un conjunto cerrado de alternativas, mas un mecanismo de abspinencia (abstention) cuando la evidencia del registro es insuficiente.

El entrenamiento se realiza por ajuste fino (fine-tune) sobre Valrico-400M-v4, que a su vez parte de Ettin-400M. No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF, DPO u otras tecnicas de preferencia; tampoco se documenta ninguna innovacion de decodificacion especulativa ni atencion lineal. La unica informacion de entrenamiento disponible es la cadena de modelos base y la inclusion de codigo de enrutamiento operativo (`ops_router.py`) con simetrizacion de opciones y proteccion de campos ausentes (`FieldPresenceGuard`).

## Capacidades

- Clasificacion y puntuacion calibrada de opciones discretas en una sola pasada.
- Abstencion explicita cuando el registro no contiene campos requeridos o evidencia suficiente.
- Manejo de registros largos hasta 8.192 tokens, con recorte selectivo dependiente de la consulta (`trim_long_records`).
- Enrutamiento estructurado determinista mediante `ops_router.py` y simetrizacion de opciones (`symmetrize=True`).
- Proteccion ante campos ausentes con `FieldPresenceGuard`.
- Inferencia de baja latencia (mediana de 8,8 ms en una RTX PRO 6000).
- No soporta tool calling ni function calling nativo; el "enrutamiento" es interno del pipeline.
- No es un modelo generativo: no produce texto libre, ni codigo, ni razonamiento multi-paso.
- Monolingue en ingles; sin capacidades multilingues ni vision/audio.

## Casos de uso

- Clasificacion de tickets de soporte: dado un registro con campos como clientes afectados y severidad, el modelo devuelve probabilidades sobre niveles de SLA (`P1`/`P2`/`P3`/`P4`) en una sola pasada, lo que permite enrutamiento a colas sin generacion autoregresiva.
- Aplicacion de politicas de negocio sobre formularios: evaluar reglas cerradas ("si X >= 20, aplicar nivel Y") sobre registros estructurados o semiestructurados con abspinencia si faltan campos.
- Triaje de incidencias en operaciones: `ops_router.py` ofrece un contrato determinista para asignar categorias a eventos largos (hasta 8.192 tokens) con simetrizacion de opciones para reducir sesgo de orden.
- Moderacion de contenido con umbrales calibrados: las probabilidades calibradas permiten fijar umbrales de forma explicita frente a un clasificador softmax no calibrado.
- Filtrado de registros incompletos: `FieldPresenceGuard` evita que el modelo responda sobre entradas sin los campos obligatorios y deriva al humano.
- Procesamiento de documentos extensos: el recorte dependiente de la consulta permite aplicar el modelo a informes largos, manteniendo las secciones relevantes para la pregunta.
- Despliegue edge o CPU: al ser un encoder de 400M y no generativo, cabe en entornos sin GPU de gran memoria para carga baja y clasificacion offline.

## Benchmarks y rendimiento

Evaluado sobre el suite Decision Index 0.3 del autor (140.178 items puntuables):

| Metrica | Valor |
|---|---|
| Decision Index | 27,75 |
| Raw | 45,98 |
| Breadth Skill | 24,50 |
| Area Skills (K / L / R / T / A) | 9,05 / 29,79 / 45,69 / 41,52 / 9,74 |
| Latencia mediana (1x RTX PRO 6000) | 8,8 ms |
| Latencia media | 16,0 ms |
| Latencia p95 | 38,3 ms |

No se han publicado resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden de un indice interno del autor y no han sido verificadas por terceros.

## Requisitos de hardware

- VRAM estimada en fp32: ~1,6 GB para 395,9 M de parametros; en bf16/fp16: ~0,8 GB; en int8: ~0,4 GB; en int4: ~0,2 GB.
- Cabe en cualquier GPU consumer (RTX 3060, 4090, incluso integradas con 4 GB); tambien ejecutable en CPU para cargas por lotes.
- GPU de referencia empleada por el autor: RTX PRO 6000, con latencia mediana de 8,8 ms por pasada.
- Opciones de despliegue: `transformers` (libreria oficial) y, con conversion previa, `ONNX` o `llama.cpp`/`Ollama` mediante soporte encoder; no se documenta soporte nativo de vLLM ni TGI para este encoder.
- La distribucion incluye scripts Python propios (`valrico.py`, `valrico_engine.py`, `ops_router.py`, `record_trim.py`) que deben cargarse junto con los pesos.
- Throughput no publicado; dado el tamano y la naturaleza no generativa, se espera muy alto con batching en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Valrico-400M-v5 | 395,9 M | 8.192 | Apache-2.0 | Hugging Face | Encoder de decision calibrada, solo ingles |
| `jhu-clsp/ettin-encoder-400m` | ~400 M | 8.192 | Apache-2.0 | Hugging Face | Modelo base general de tipo encoder |
| `eppingt/Valrico-400M-v4` | ~400 M | 8.192 | Apache-2.0 | Hugging Face | Predecesor directo del v5 |

Comparativa con otros clasificadores calibrados de produccion (p. ej. DeBERTa-v3-large adaptado a clasificacion) no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad baja en el Decision Index propio (27,75) y Area Skills de 9,05 y 9,74 en dos de las cinco areas (K y A), lo que sugiere un rendimiento fragil en determinados dominios.
- Uso exclusivamente en ingles; no se ha evaluado en castellano.
- Solo decision sobre un conjunto cerrado de opciones; no genera texto ni razonamiento, por lo que no es adecuado para tareas abiertas.
- Riesgo de alucinacion de etiquetas reducido frente a un LLM, pero no nulo: si las opciones no estan bien definidas o el registro es ambiguo, el modelo puede asignar probabilidad alta a una opcion incorrecta.
- La calibracion solo esta documentada por el autor; no hay evaluacion independiente.
- No se documenta comportamiento en dominios distintos al de entrenamiento ni ante entradas en otros idiomas.
- Modelo con 2 descargas y 0 likes; sin comunidad de usuarios ni reportes de fallos: riesgo de mantenimiento bajo.
- La licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribucion (NOTICE) deben respetarse.
- El despliegue requiere incluir el codigo auxiliar del repositorio (`valrico.py`, `valrico_engine.py`), no solo los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eppingt/Valrico-400M-v5
- Modelo base directo: https://huggingface.co/eppingt/Valrico-400M-v4
- Modelo base original: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Valrico-2B-v2: https://huggingface.co/eppingt/Valrico-2B-v2
- Valrico-26B-v1.0: https://huggingface.co/eppingt/Valrico-26B-v1.0
- Codigo auxiliar incluido en el repo: `valrico.py`, `valrico_engine.py`, `ops_router.py`, `record_trim.py`
- Licencia y atribucion: `LICENSE` y `NOTICE` en el repositorio
- Papers, blogs o demos asociados: no disponible
