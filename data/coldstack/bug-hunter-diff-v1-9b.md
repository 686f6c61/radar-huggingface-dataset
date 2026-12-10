# Coldstack/bug-hunter-diff-v1-9b

## Resumen

`bug-hunter-diff-v1-9b` es un adaptador LoRA en formato GGUF desarrollado por Coldstack para el modelo base `Qwen/Qwen3.5-9B`. Su función es especializada y acotada: revisar un diff de Git de un único fichero Python, decidir si introduce un fallo real (devolviendo `has_bug: false` en commits limpios), localizar fichero, línea, severidad, tipo de bug y causa raíz en JSON estricto, y generar un parche mínimo corregido que pase los tests existentes y un nuevo test de regresión.

El adaptador pesa 64,5 MB (`64.508.320` bytes, 304 tensores, rango 16) y se distribuye como "ColdCartridge", un contenedor firmado con Ed25519 que se ejecuta mediante `llama-server` con el modelo base cuantizado `Qwen3.5-9B-Q4_K_M.gguf`. Su propuesta diferencial es el modo dual "zero-config": funciona con `llama-server` por defecto sin flag `--reasoning off` y sin system prompt, emitiendo JSON crudo de inmediato, con cero palabras de razonamiento y cero respuestas en blanco sobre su conjunto de evaluación de 44 diffs no vistos.

Es relevante en el contexto de pipelines de revisión de código automatizada porque aborda un problema concreto —el exceso de razonamiento del modelo base en tareas estructuradas de salida JSON— mediante un adaptador pequeño y sustituible, con licencia Apache-2.0 y verificación criptográfica del bundle. No obstante, sus propios autores reconocen limitaciones severas en detección de vulnerabilidades (path traversal 0/2) y una tasa de falsos positivos del 18,2% en diffs limpios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer denso `Qwen/Qwen3.5-9B` |
| Parámetros totales | 32.243.712 (adaptador); modelo base no disponible en la información |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantización | adaptador en GGUF; modelo base evaluado con `Q4_K_M` |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 (`commercial_safe: true`) |
| Formato de pesos | GGUF (`bug-hunter-diff-v1-9b.adapter.gguf`); bundle `.cold.tar.gz` firmado con Ed25519 |
| Tensores del adaptador | 304 |
| Tamaño del adaptador | 64.508.320 bytes (64,5 MB) |
| SHA-256 del adaptador | `c806fd8e3756315bc6426a806934e423d0e5e846d3e7a9f0e0c847907b06fb10` |
| SHA-256 del bundle | `317ed6cd233f632e36e2655e7f040ce330aadad884d4a37ef42b1f952e49dd24` |
| SHA-256 del modelo base (pin) | `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo denso `Qwen/Qwen3.5-9B`, con el SHA-256 del modelo base fijado (`base_sha256`) para garantizar reproducibilidad. Se distribuye como "ColdCartridge": un bundle `.cold.tar.gz` firmado con Ed25519 (clave `coldstack-blitz.pub`) que incluye un `manifest.v2.json` con hashes de receipts. El adaptador dentro del bundle se ha sometido a `--strip-metadata` (eliminación de metadatos) y coincide byte a byte con el fichero GGUF independiente publicado en el repositorio.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se especifica que el conjunto de evaluación consta de 44 diffs estrictamente no vistos (33 con bug, repartidos en 13 categorías, y 11 trampas de diff limpio), sin rutas, dominios, definiciones ni 12-gramas compartidos con el entrenamiento. La innovación técnica declarada es el modo dual de inferencia: el adaptador suprime el modo de razonamiento del modelo base de forma que, con `llama-server` por defecto y system prompt vacío, emite JSON inmediato sin etiquetas think ni respuestas en blanco, algo que el modelo base sin adaptador no consigue (0/44 en modo por defecto, con 22.644 palabras de razonamiento acumuladas). El escaneo de seguridad estático del bundle (`cold-cartridge scan`) reporta `STATUS: CLEAN` con 0 hallazgos.

## Capacidades

- Revisión de diffs de Git de un único fichero Python con decisión binaria `has_bug` (verdadero/falso).
- Localización exacta del defecto: fichero, línea, severidad, tipo de bug y causa raíz en JSON estricto conforme a esquema.
- Generación de parche mínimo corregido que pasa los tests existentes y un nuevo test de regresión.
- Clasificación en 13 categorías de bug: `auth_bypass`, `resource_leak`, `wrong_boolean_logic`, `money_rounding`, `race_or_state_mutation`, `timezone_date`, `unhandled_none`, `sql_injection`, `off_by_one`, `swallowed_exception`, `mutable_default`, `regex_bug`, `path_traversal`.
- Detección de diffs limpios sin falsa alarma (modo trampa).
- Salida JSON determinista en modo zero-config, sin etiquetas think y sin respuestas en blanco.
- Compatibilidad con `llama-server --lora` como drop-in y con el loader `cold-cartridge`.
- No soporta tool calling, agentes multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Revisión automatizada en pre-commit hooks: el adaptador procesa el diff de un fichero Python antes de aceptar el commit y devuelve JSON con `has_bug` y localización, integrándose en un hook de Git que bloquee el commit si se detecta un defecto.
- Puerta de calidad en CI/CD: en un paso de pipeline, se ejecuta `llama-server` con el adaptador sobre el diff del pull request y se valida el JSON contra un esquema; si `has_bug` es verdadero, se publica el comentario con línea, severidad y causa raíz.
- Generación de parches de corrección sugeridos: el modelo emite un fichero corregido mínimo que puede aplicarse como sugerencia en la revisión de código, con la advertencia de verificar contra la suite de tests real.
- Detección de regresiones en refactors pequeños: al estar entrenado para diffs de un solo fichero con como mucho un defecto real, encaja en revisiones de cambios acotados típicas de mantenimiento.
- Filtrado de falsos positivos en herramientas SAST: como segunda opinión sobre hallazgos de analizadores estáticos en código Python, aprovechando su capacidad declarada de devolver `has_bug: false` en commits limpios (81,8% en trampas de diff limpio).
- Formación y auditoría de equipos: uso como asistente de revisión que explica causa raíz y severidad en formato estructurado, útil para documentar decisiones de revisión en un repositorio.
- Prototipado de asistentes de code review: al ser un adaptador pequeño (64,5 MB) y sustituible, permite experimentar con distintos modelos base sin reentrenar el pipeline completo.

## Benchmarks y rendimiento

Evaluación sobre 44 diffs no vistos con un grader ejecutable de 7 puertas en sandbox aislado, `temperature=0.0`, `cache_prompt=false` y system prompt vacío:

| Modelo y modo | 7-Gate all-pass | Fix verificado en sandbox | Trampas de diff limpio | Localización exacta | JSON limpio y esquema | Tokens medios | Palabras de razonamiento |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bug-hunter-diff-v1-9b` (por defecto, sys prompt vacío) | 31/44 (70,5%) | 33/44 (75,0%) | 9/11 (81,8%) | 36/44 (81,8%) | 43/44 (97,7%) | 124,5 | 0 |
| `bug-hunter-diff-v1-9b` (modo compat `--reasoning off`) | 28/44 (63,6%) | 30/44 (68,2%) | 9/11 (81,8%) | 36/44 (81,8%) | 43/44 (97,7%) | 119,5 | 0 |
| `Qwen3.5-9B` stock (modo compat `--reasoning off`) | 26/44 (59,1%) | 30/44 (68,2%) | 6/11 (54,5%) | 30/44 (68,2%) | 40/44 (90,9%) | 138,3 | 0 |
| `Qwen3.5-9B` stock (por defecto, sys prompt vacío) | 0/44 (0,0%) | 0/44 (0,0%) | 0/11 (0,0%) | 0/44 (0,0%) | 0/44 (0,0%) | 1024,0 | 22.644 |

Desglose por categoría (7-Gate all-pass), adaptador frente a stock con `--reasoning off`:

| Categoría | Adaptador | Stock `--reasoning off` |
|---|---:|---:|
| `clean_diff_trap` | 9/11 (81,8%) | 6/11 (54,5%) |
| `auth_bypass` | 2/2 (100,0%) | 2/2 (100,0%) |
| `resource_leak` | 2/2 (100,0%) | 2/2 (100,0%) |
| `wrong_boolean_logic` | 3/3 (100,0%) | 3/3 (100,0%) |
| `money_rounding` | 2/3 (66,7%) | 1/3 (33,3%) |
| `race_or_state_mutation` | 2/3 (66,7%) | 1/3 (33,3%) |
| `timezone_date` | 2/3 (66,7%) | 1/3 (33,3%) |
| `unhandled_none` | 2/3 (66,7%) | 1/3 (33,3%) |
| `sql_injection` | 1/2 (50,0%) | 0/2 (0,0%) |
| `off_by_one` | 2/3 (66,7%) | 2/3 (66,7%) |
| `swallowed_exception` | 2/3 (66,7%) | 3/3 (100,0%) |
| `mutable_default` | 1/2 (50,0%) | 2/2 (100,0%) |
| `regex_bug` | 1/2 (50,0%) | 2/2 (100,0%) |
| `path_traversal` | 0/2 (0,0%) | 0/2 (0,0%) |

## Requisitos de hardware

- El adaptador en sí ocupa 64,5 MB, pero requiere cargar el modelo base `Qwen3.5-9B` para inferencia; el peso del modelo base domina los requisitos.
- VRAM estimada para el modelo base en `Q4_K_M`: no disponible en la información proporcionada; para un modelo de 9B en cuantización Q4 se sitúa habitualmente en el rango de 6-8 GB, dato no confirmado por el autor.
- GPU recomendadas: no disponible en la información; el autor solo verifica el despliegue con `llama-server` y el modelo base `Qwen3.5-9B-Q4_K_M.gguf`.
- Compatibilidad con GPU de consumo: no confirmada explícitamente en la model card; el uso de cuantización Q4 sugiere viabilidad en GPUs consumer, pero es una inferencia no verificada.
- Opciones de despliegue: `llama-server` con `--lora` como drop-in directo, o mediante el loader `cold-cartridge` (`cold-cartridge try Coldstack/bug-hunter-diff-v1-9b`).
- Latencia y throughput estimados: no disponible; el autor solo reporta una media de 124,5 tokens de salida por diff.
- Instalación del loader: `pip install "git+https://github.com/ColdStack-dev/coldstack.git#subdirectory=loader"`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bug-hunter-diff-v1-9b` | 32,2 M (adaptador LoRA) sobre 9B | no disponible | 70,5% 7-Gate all-pass | Apache-2.0 | Hugging Face, 0 descargas |
| `Qwen/Qwen3.5-9B` stock (modo compat) | 9B | no disponible | 59,1% 7-Gate all-pass | no disponible en la información | Hugging Face |
| `Qwen/Qwen3.5-9B` stock (modo por defecto) | 9B | no disponible | 0,0% 7-Gate all-pass | no disponible en la información | Hugging Face |

No se dispone de datos de otros adaptadores o modelos especializados en revisión de diffs en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- `path_traversal` obtiene 0/2 en el holdout no visto (un bug no detectado y un parche parcial); no debe usarse como escáner de seguridad autónomo.
- Tasa de falsos positivos del 18,2% en diffs limpios (2/11 trampas: `eval_35` y `eval_43`), aunque inferior al 36,4% del modelo base en modo compat.
- Diseñado exclusivamente para diffs de Git de un único fichero Python con como mucho un defecto real por diff; no cubre cambios multi-fichero ni múltiples bugs simultáneos.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Los parches sugeridos deben verificarse siempre contra la suite de tests real antes de aplicarlos.
- Rendimiento modesto en categorías como `regex_bug` (1/2), `mutable_default` (1/2) y `sql_injection` (1/2).
- Riesgo de alucinación y sesgos: no documentado explícitamente en la model card; la naturaleza generativa del modelo base implica riesgo de parches incorrectos pese a la validación en sandbox.
- Licencia Apache-2.0 declarada como `commercial_safe: true`, con ficheros `LICENSE` y `NOTICE` incluidos; no se detallan restricciones adicionales.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción por terceros.
- El adaptador depende de un pin criptográfico del modelo base (`base_sha256`); usar una versión distinta de `Qwen3.5-9B` puede invalidar el comportamiento verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/bug-hunter-diff-v1-9b
- Página del proyecto: https://coldstack.dev
- Repositorio del loader: https://github.com/ColdStack-dev/coldstack (subdirectorio `loader`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
