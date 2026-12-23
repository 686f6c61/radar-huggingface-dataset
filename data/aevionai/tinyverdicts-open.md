# aevionai/tinyverdicts-open

## Resumen

TinyVerdicts-Open es un adaptador LoRA experimental publicado por Aevion LLC sobre el modelo base LiquidAI/LFM2.5-1.2B-Instruct. Su proposito declarado es asistir a revisores en una tarea concreta: responder si la evidencia suministrada respalda una afirmacion, emitiendo un veredicto asesor entre `PASS`, `HOLD`, `FAIL` o `UNKNOWN`. No es un modelo independiente, sino un conjunto de pesos de adaptacion PEFT que requiere descargar por separado el modelo base de LiquidAI.

El adaptador se presenta como parte de un marco denominado OVRS v0.1, en el que un verificador externo comprueba el esquema del paquete, los digests, la politica y el alcance antes de la inferencia. La documentacion insiste en que el veredicto propuesto es solo asesor y que la accion debe permanecer bloqueada ante evidencia ausente, salida invalida o comprobaciones no disponibles. El modelo se distribuye en fase de promocion en espera (`promotion: HOLD`) y sin autoridad concedida (`authority: NONE`).

La relevancia actual es limitada: se trata de un adaptador experimental con 24 descargas y sin evaluacion publicada. Su interes tecnico reside en el patron de diseno (modelo pequeno como juez asesor dentro de un pipeline con pre-gate determinista y sello OVRS) mas que en unas prestaciones demostradas, que aun estan pendientes de evaluacion sellada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer causal LiquidAI/LFM2.5-1.2B-Instruct |
| Parametros totales | No disponible (el adaptador es LoRA; el base tiene 1,2 B segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card remite a los terminos del modelo base de LiquidAI) |
| Formato de pesos | safetensors (`adapter_model.safetensors`, PEFT) |

Configuracion del adaptador declarada en `adapter_config.json`:

| Parametro | Valor |
|---|---|
| Task | `CAUSAL_LM` |
| Rank (r) | 16 |
| Alpha | 32 |
| Dropout | 0,05 |
| Target modules | `k_proj`, `w1`, `in_proj`, `q_proj`, `w3`, `v_proj`, `w2`, `out_proj` |
| Modelo base | LiquidAI/LFM2.5-1.2B-Instruct |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 con dropout 0,05, aplicado sobre ocho modulos del modelo base: las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `in_proj`) y las proyecciones de la red feed-forward (`w1`, `w2`, `w3`). El modelo base es LiquidAI/LFM2.5-1.2B-Instruct, un transformer causal de 1,2 B de parametros orientado a generacion de texto conversacional.

No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica en el adaptador mas alla de la propia configuracion LoRA. La model card menciona un estudio empirico separado sobre asignacion lineal determinista con 7.704 ensayos emparejados y 144 certificados corruptos detectados sobre 144, pero ese estudio evalua certificados numericos y, segun el propio autor, no aporta puntuaciones para este adaptador.

## Capacidades

- Generacion de texto en modo conversacional, heredada del modelo base.
- Emision de veredictos asesores con cuatro etiquetas: `PASS`, `HOLD`, `FAIL` y `UNKNOWN`.
- Evaluacion de si la evidencia suministrada respalda una afirmacion, dentro de un esquema de paquete verificado externamente.
- Integracion en un pipeline con pre-gate determinista y sello OVRS, donde el adaptador actua como juez asesor.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Revision de colas de aprobacion internas: el adaptador propone `PASS`, `HOLD`, `FAIL` o `UNKNOWN` para cada paquete de evidencia, y un verificador externo comprueba esquema, digests y politica antes de que un responsable autorizado decida. Es adecuado porque el diseno separa explicitamente la propuesta del modelo de la decision final.
- Deteccion de evidencia insuficiente en flujos documentales: la etiqueta `UNKNOWN` permite marcar casos con evidencia ausente o incompleta para revision humana, manteniendo la accion bloqueada hasta completar las comprobaciones.
- Filtrado previo en pipelines de cumplimiento normativo: el adaptador actua como primera capa de triaje sobre afirmaciones y evidencias, y los casos dudosos se escalan a revision manual con registro de politica y digests en un recibo.
- Control de integridad de paquetes de datos: combinado con el pre-gate determinista, el adaptador puede operar sobre paquetes cuyo hash y alcance ya han sido validados, reduciendo el riesgo de que la salida del modelo se aplique a entradas manipuladas.
- Prototipado de evaluadores ligeros en local: al ser un LoRA sobre un base de 1,2 B, permite experimentar con un juez de evidencia en hardware modesto, siempre que se acepte que no hay metricas publicadas de rendimiento.
- Investigacion sobre arquitecturas de verificacion en dos capas: el repositorio documenta un esquema de ablaciones (pre-gate solo, adaptador solo, pre-gate mas adaptador mas sello, juez frontera solo, juez frontera con pre-gate) util como referencia metodologica para disenar experimentos de evaluacion de jueces.
- Banco de pruebas de robustez ante entradas corruptas: los escenarios S1 a S6 descritos (manipulacion de hash, cambios de estado no autorizados, aislamiento de alcance, afirmaciones desalineadas con la evidencia, abstención y controles negativos) sirven como especificacion de pruebas para validar el comportamiento del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de ablaciones de ProofBench-Edge v0.1 con todas las celdas en estado `PENDING` y `UNTESTED`, y advierte explicitamente de que no deben reclamarse metricas de rendimiento hasta que exista una evaluacion sellada y una replicacion independiente.

| Brazo de ablacion | Tasa de falsa aceptacion S1-S3 | Riesgo selectivo S4-S5 | Latencia p95 (ms) | Coste / 1 M veredictos | Estado |
|---|---|---|---|---|---|
| 1. Solo pre-gate determinista | PENDING | PENDING | PENDING | PENDING | UNTESTED |
| 2. Solo `tinyverdicts-open` (sin pre-gate) | PENDING | PENDING | PENDING | PENDING | UNTESTED |
| 3. Pre-gate + `tinyverdicts-open` + sello OVRS | PENDING | PENDING | PENDING | PENDING | UNTESTED |
| 4. Juez LLM frontera solo (rubrica zero-shot) | PENDING | PENDING | PENDING | PENDING | UNTESTED |
| 5. Juez LLM frontera + pre-gate identico | PENDING | PENDING | PENDING | PENDING | UNTESTED |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica. Como referencia, un modelo base de 1,2 B en precision completa (fp16/bf16) ocupa del orden de 2,4 GB de pesos, mas el adaptador LoRA (de rango 16, unos pocos MB) y el overhead de la cache KV, que depende de la longitud de contexto no documentada.
- GPU recomendadas: no disponibles en la informacion proporcionada. Un modelo de 1,2 B es en principio ejecutable en GPU consumer de gama media o alta (por ejemplo RTX 3060, RTX 4070 o RTX 4090) en fp16, y en CPU con cuantizacion, pero el autor no publica requisitos ni mediciones.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del base, aunque no hay confirmacion del autor ni datos de latencia.
- Opciones de despliegue: el repositorio usa la libreria `peft` de Hugging Face, por lo que el flujo natural es cargar el base con `transformers` y aplicar el adaptador con `peft`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Los pesos son safetensors de PEFT, no GGUF.
- Latencia y throughput estimados: no disponibles. La tabla de ProofBench-Edge marca la latencia p95 como `PENDING`.

## Comparativa con modelos similares

No hay datos de rendimiento del adaptador, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aevionai/tinyverdicts-open | Adaptador LoRA sobre LFM2.5-1.2B-Instruct | Base 1,2 B + LoRA r=16 | No disponible | No disponible (remite al base) | Hugging Face, 24 descargas |
| aevionai/tinyverdicts-open-v0.1 (variante Gemma) | Adaptador sobre modelo base Gemma | No disponible | No disponible | No disponible | Hugging Face, referenciado en la model card |
| LiquidAI/LFM2.5-1.2B-Instruct | Modelo base transformer causal | 1,2 B | No disponible | Terminos del modelo base de LiquidAI | Hugging Face |

No se dispone de modelos comparables de la misma categoria (jueces de evidencia de 1-2 B) con metricas publicadas para establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No se documenta analisis de sesgos del adaptador ni del modelo base.
- Riesgo de alucinacion: la model card advierte explicitamente de que el adaptador puede malinterpretar una afirmacion o producir salida invalida. No debe autorizar acciones, certificar cumplimiento ni sustituir a una prueba formal.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: la documentacion no concede licencia alguna sobre el adaptador ni sobre los pesos del modelo base. Es obligatorio revisar los terminos de LiquidAI/LFM2.5-1.2B-Instruct y obtener los permisos necesarios antes de usar o redistribuir.
- Estado de publicacion: `promotion: HOLD`, `authority: NONE`, `truth_ceiling: EMPIRICAL`. El adaptador se describe como experimental y sin evaluacion sellada.
- Ausencia de metricas: todas las celdas de la tabla de ablaciones estan en `PENDING`/`UNTESTED`; no debe asumirse ninguna garantia de precision, latencia, hardware ni coste.
- Dependencia del pre-gate: el diseno presupone un verificador externo que valide esquema, digests, politica y alcance antes de la inferencia; sin esa capa, el uso del adaptador en produccion no esta respaldado por el autor.
- Uso en produccion: la propia model card mantiene la accion bloqueada ante evidencia ausente, salida invalida o comprobaciones no disponibles, y exige que un responsable autorizado verifique la evidencia y registre politica y digests en un recibo.
- El estudio empirico citado (7.704 ensayos, 144 de 144 certificados corruptos detectados) evalua certificados numericos de un problema de asignacion lineal y no aporta puntuaciones sobre este adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aevionai/tinyverdicts-open
- Configuracion del adaptador (revision fijada): https://huggingface.co/aevionai/tinyverdicts-open/blob/7158d7f6a5f13aeb4aa87fdf2ed00cf4bdac600e/adapter_config.json
- Estudio determinista: https://huggingface.co/aevionai/tinyverdicts-open/blob/main/DETERMINISTIC_STUDY.md
- Variante Gemma: https://huggingface.co/aevionai/tinyverdicts-open-v0.1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/blob/main/LICENSE
