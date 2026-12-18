# heartandkarma/subrogation-claims-auditor-1.5b-GGUF

## Resumen

`subrogation-claims-auditor-1.5b-GGUF` es un modelo de 1.5B parametros derivado de `Qwen/Qwen2.5-1.5B-Instruct` mediante un fine-tuning con LoRA de 3 epocas, publicado por el usuario `heartandkarma`. Su tarea es auditar paquetes de reclamaciones de seguros de automocion comercial y determinar, en formato JSON estricto, si una reclamacion esta cubierta sin objetivo de subrogacion, cubierta con un tercero recuperable, denegada por exclusion o caducidad, o pagada con un error de calculo en deducible, sublímite o coaseguro. Ademas extrae ocho campos de auditoria necesarios para un expediente de recuperacion.

El modelo se distribuye en formato GGUF (Q4_K_M y Q8_0) y esta pensado para ejecutarse en CPU con `llama.cpp` u Ollama, lo que lo hace adecuado para entornos de back-office sin GPU dedicada. Su relevancia radica en que aborda un problema de negocio muy concreto (fugas de dinero por subrogaciones no detectadas y hojas de calculo defectuosas aprobadas) con un modelo pequeno y de licencia Apache-2.0.

Conviene leer sus resultados con cautela: el propio autor advierte de que las cifras del 100% reflejan un techo de generador sintetico, no un rendimiento validado sobre expedientes reales con ruido OCR, endosos escaneados o normativa estatal especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.5B (no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); modelo base mergeado en bf16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors no disponible en este repo |
| Tamano del repo | 2.6 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Libreria | llama.cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.5B parametros con licencia Apache-2.0. Sobre esa base se aplico un fine-tuning con LoRA durante 3 epocas sobre 1.080 filas sinteticas "zero-leakage", es decir, sin solapamiento con el conjunto de evaluacion. El entrenamiento duro 201 pasos, 506 segundos en una NVIDIA A100-40GB, con una perdida final de 0.0171. Tras el entrenamiento, el adaptador se fusiono en bf16 y se cuantizo con `llama.cpp` build `b13171`.

La innovacion tecnica principal no esta en la arquitectura, sino en la tarea: el modelo devuelve un veredicto de 4 clases y extrae 8 campos de auditoria en JSON estricto, con un esquema definido (`schema.json`, SubroClaimBench v1.0). El autor documenta pruebas de fidelidad de cuantizacion (`eval/quant_fidelity.json`) comparando la inferencia CPU en Q4_K_M y Q8_0 frente al modelo fusionado, y pruebas de procedencia (`eval/provenance.json`) con SHA-256 canonicos para demostrar ausencia de fuga entre entrenamiento y evaluacion.

## Capacidades

- Generacion de texto y clasificacion estructurada en JSON estricto.
- Veredicto de 4 clases sobre auditoria de reclamaciones de subrogacion: cubierta sin recuperacion, cubierta con objetivo de subrogacion vivo, denegada por exclusion o caducidad, o pagada con error de calculo (deducible, sublímite, coaseguro).
- Extraccion de 8 campos de auditoria para expedientes de recuperacion.
- Soporte de salida estructurada compatible con esquemas JSON (tag `structured-output`, `json-schema`).
- Capacidad de detectar "fugas de dinero": reclamaciones recuperables archivadas como limpias y hojas de calculo defectuosas aprobadas.
- Capacidad de denegar correctamente reclamaciones legitimamente excluidas o caducadas.
- Multilingue: solo ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no disponible (sin vision, audio ni modo de razonamiento explicito).

## Casos de uso

- Auditoria de reclamaciones de automocion comercial: dado un paquete con FNOL, informe de incidente, calendario de poliza con endosos y exclusiones, y hoja de reserva/pago del ajustador, el modelo devuelve un veredicto de 4 clases y los 8 campos de auditoria. Es adecuado porque el modelo fue entrenado especificamente para esa tarea y produce JSON estricto.
- Deteccion de subrogaciones perdidas: el modelo marca como "cubierta con objetivo de subrogacion vivo" las reclamaciones en las que existe un tercero identificado como culpable, evitando que se archiven como limpias y se pierda la recuperacion. El autor reporta 0.0% de subrogaciones perdidas frente al 8.0% del modelo base.
- Validacion de hojas de calculo de pago: el modelo detecta errores en deducible, sublímite o coaseguro y rechaza la aprobacion de hojas defectuosas. El autor reporta 0.0% de aprobaciones indebidas frente al 100.0% del modelo base.
- Control de denegaciones por exclusion o caducidad: el modelo confirma que una denegacion se apoya en una exclusion citada textualmente o en una caducidad de poliza, reduciendo denegaciones erroneas.
- Back-office en CPU sin GPU: al ejecutarse en GGUF Q4_K_M (986 MB) con `llama.cpp` u Ollama, es viable desplegarlo en servidores de CPU para procesamiento por lotes de expedientes.
- Integracion en pipelines de revision previa al pago: el modelo puede colocarse como paso de control antes de aprobar un pago, emitiendo un veredicto y los campos extraidos que alimentan el sistema de gestion de siniestros.
- Generacion de expedientes de recuperacion: los 8 campos extraidos (parte, poliza, exclusion, tercero, deducible, sublímite, coaseguro, veredicto) pueden volcarse directamente a un sistema de subrogacion.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Fine-tune | Base Qwen2.5-1.5B-Instruct |
|---|---|---|
| Exact verdict accuracy (200 held-out) | 100.0% | 23.0% |
| Macro F1 (4 clases) | 1.0000 | 0.1027 |
| JSON object with a verdict | 100.0% | 100.0% |
| Eight-field extraction accuracy | 100.0% | 0.0% |
| Strict pass (veredicto + 8 campos) | 100.0% | 0.0% |
| Missed subrogation on a recoverable claim | 0.0% | 8.0% |
| Payout approved on a miscalculated worksheet | 0.0% | 100.0% |
| Denial approved on a legitimately excluded/lapsed claim | 0.0% | 100.0% |

Conjunto de evaluacion: `heartandkarma/claims-fnol-subrogation-eval-200-sample` (SubroClaimBench v1.0 held-out 200). Entrenamiento: 201 pasos, 506 s en una NVIDIA A100-40GB, perdida final 0.0171.

Nota del autor: la linea base se midio aceptando el alias de clave `audit_verdict` / `audit_fields` que usa el modelo base en 196 de 200 filas, de modo que la comparacion mide decisiones y no nombres de clave. La extraccion de campos del base queda en 0.0% porque devuelve nombres de campo, no valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que el modelo corre en CPU con `llama.cpp` u Ollama.
- Tamano de pesos: Q4_K_M = 986 MB; Q8_0 = 1647 MB.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una NVIDIA A100-40GB, pero no se documentan requisitos de inferencia en GPU.
- Cabe en GPU consumer: no disponible (no se especifican modelos concretos de GPU consumer).
- Opciones de despliegue: `llama.cpp`, Ollama (tags `llama.cpp`, `gguf`, `ollama`); endpoints compatibles (`endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| subrogation-claims-auditor-1.5b-GGUF | 1.5B | no disponible | 100.0% exact verdict accuracy, Macro F1 1.0000 (sintetico) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | no disponible | 23.0% exact verdict accuracy, Macro F1 0.1027 | Apache-2.0 | Hugging Face |
| Otros auditores de la suite de 13 modelos del autor | 1.5B | no disponible | comparados en arena publica del autor | Apache-2.0 (segun la model card) | GGUF en Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Techo de generador sintetico: el propio autor advierte de que el 100.0% no es un problema resuelto. Todos los paquetes son generados por maquina a partir de plantillas, cada familia de defectos aparece en un unico lugar auditable (un deducible erroneo en la SECCION 3, una exclusion citada textualmente en la SECCION 2, un tercero culpable identificado en la SECCION 1) y entrenamiento y evaluacion comparten plantillas.
- No es una estimacion de precision sobre expedientes reales: los expedientes reales contienen ruido OCR, endosos escaneados, notas de diario y normativa estatal de subrogacion que el benchmark no modela.
- El autor recomienda re-ejecutar sobre paquetes propios anonimizados antes de citar cualquier cifra a un cliente.
- Idiomas: solo ingles; no hay soporte multilingue.
- Longitud de contexto: no disponible; no se documenta la ventana maxima.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado de forma especifica; al tratarse de un modelo de 1.5B y de una tarea de extraccion estructurada, conviene validar la salida contra el esquema JSON en produccion.
- Restricciones de licencia: Apache-2.0, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats de produccion: el modelo esta especializado en una unica tarea de auditoria de subrogacion; no debe usarse como modelo generalista. Los resultados de benchmarks son declarados por el autor y no verificados de forma independiente.
