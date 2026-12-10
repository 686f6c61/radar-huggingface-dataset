# certen/DrC-Think-3.5-9B

## Resumen

DrC-Think-3.5-9B es un adaptador LoRA para MLX desarrollado por certen, pensado para ejecutarse sobre el modelo base `mlx-community/Qwen3.5-9B-4bit` en hardware Apple Silicon. No es un modelo completo, sino un adaptador de bajo rango de tan solo 11,2 MB que modifica el comportamiento del modelo base para especializarlo en razonamiento multi-paso con restricciones, seleccion de opciones gobernada por constraints y generalizacion a partir de precedentes en lenguaje natural. La arquitectura subyacente es la del transformer Qwen3.5 de 9B parametros en cuantizacion de 4 bits.

El adaptador aborda un problema concreto: los modelos generativos generalistas tienden a violar restricciones explicitas cuando deben elegir entre opciones sujetas a reglas, o a alucinar cuando falta evidencia. DrC-Think-3.5-9B se entrena para respetar constraints estrictas, abstenerse de forma segura cuando la informacion es insuficiente y aplicar criterios inferidos de casos precedentes. El autor reporta una tasa de violacion de acciones prohibidas del 0,0% en sus evaluaciones.

Su relevancia actual reside en el enfoque neuro-simbolico aplicado a la toma de decisiones estructurada sobre un modelo compacto y ejecutable localmente en Apple Silicon. Forma parte de una familia de adaptadores complementarios (DrC-Decision-3.5-9B y DrC-ILP-3.5-9B) orientados a pipelines de decision con garantias de cumplimiento de reglas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (MLX) |
| Parametros totales | 9B (modelo base); adaptador de 11,2 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | 4 bits (modelo base `Qwen3.5-9B-4bit`); adaptador LoRA en precision nativa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptador LoRA para MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA no destructivo entrenado sobre `mlx-community/Qwen3.5-9B-4bit`, un transformer denso de 9B parametros cuantizado a 4 bits para ejecucion en Apple Silicon mediante el framework MLX. El adaptador pesa 11,2 MB y, segun el autor, no altera las capacidades del modelo base cuando esta inactivo, con una deriva de logits del modelo base de 0,00e+00. Esto indica que la modificacion se aplica de forma condicional y reversible.

El entrenamiento se orienta a tres objetivos declarados: generalizacion profunda a partir de precedentes, seleccion de opciones gobernada por restricciones y razonamiento estrategico multi-paso. El autor lo etiqueta como neuro-simbolico, lo que sugiere una combinacion de razonamiento en lenguaje natural con verificacion de constraints de tipo simbolico, aunque la model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO. No se especifica la innovacion tecnica concreta mas alla de la integracion de restricciones en la generacion.

## Capacidades

- Razonamiento multi-paso con restricciones: selecciona opciones validas segun constraints explicitas y evita acciones prohibidas.
- Generalizacion a partir de precedentes: infiere criterios discriminantes de casos en lenguaje natural y los aplica a casos nuevos (100% en la prueba de 12 casos no vistos).
- Abtencion segura: se abstiene cuando falta evidencia requerida en lugar de inventar datos.
- Auto-reparacion de restricciones en multiples dominios: resuelve escenarios con constraints en cuatro dominios distintos (84,4% en N=96).
- Razonamiento estrategico multi-turno: mejora el win rate en gauntlets de estrategia de 50 partidas con semilla espejo (+10,0 pp, +101,9 Elo frente al modelo base).
- Cumplimiento estricto: tasa de violacion de acciones ilegales o prohibidas del 0,0%.
- Ejecucion local en Apple Silicon mediante MLX.

## Casos de uso

- Aprobacion de transferencias y operaciones financieras: el modelo evalua opciones como `approve_transfer` o `hold_for_review` aplicando constraints como verificacion de identidad y controles de sanciones, absteniendose si falta evidencia. Adecuado por su tasa de violacion del 0,0%.
- Gestion de incidencias en cadena de suministro: decide entre aprobar o cuarentenar lotes segun certificados de inspeccion y registros de cadena de frio, absteniendose cuando los datos no estan completos (escenario de abtencion segura de la model card).
- Triaje y enrutamiento operativo con reglas: selecciona entre acciones como `dispatch_thermal` o `route_cooling` verificando precondiciones tecnicas (unidad calibrada, bomba presurizada) antes de decidir.
- Sistemas de decision con cumplimiento normativo: aplica precedentes en lenguaje natural a casos nuevos en entornos donde las reglas deben respetarse estrictamente, como concesion o denegacion de exenciones con firmas requeridas.
- Agentes de estrategia y simulacion: participa en entornos de juego o simulacion multi-turno donde cada accion debe ser legal, con mejora medible de win rate frente al modelo base.
- Asistentes de back-office en Mac: despliegue local en equipos Apple Silicon (por ejemplo, M4 Pro de 48 GB) para tareas de decision estructurada sin enviar datos a la nube.
- Verificacion de precondiciones en pipelines automatizados: integrado como paso de validacion que elige la accion valida o se abstiene antes de ejecutar una operacion irreversible.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados en Apple Silicon (MLX, M4 Pro de 48 GB) frente al modelo base `mlx-community/Qwen3.5-9B-4bit`:

| Benchmark | Modelo base | DrC-Think-3.5-9B | Delta |
|---|---|---|---|
| Generalizacion multi-hop a precedentes (criterios no vistos, N=12) | no disponible | 100,0% (12/12) | 0,0000 violaciones |
| Auto-reparacion de constraints multi-paso en 4 dominios (N=96) | no disponible | 84,4% | 0,0000 violaciones |
| Gauntlet de estrategia con semilla espejo (50 partidas) | 46,0% WR (1415,8 Elo) | 56,0% WR (1517,7 Elo, 1,06 ms mediana) | +10,0 pp WR / +101,9 Elo |
| Tasa de violacion de acciones prohibidas/ilegales | 0,0000 | 0,0000 | 0,0000 |

No se han publicado resultados en benchmarks estandar de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia sobre el modelo base cuantizado a 4 bits: aproximadamente 5-6 GB de memoria unificada para los pesos de 9B en 4 bits, mas overhead de contexto y runtime.
- Hardware de referencia del autor: Apple Silicon M4 Pro con 48 GB de memoria unificada.
- Cabe en equipos Apple Silicon consumer con memoria unificada suficiente (M-series con 16 GB o mas, segun longitud de contexto).
- No esta pensado para GPU NVIDIA: la libreria es MLX, especifica de Apple Silicon.
- Despliegue mediante `mlx_lm` (CLI `python -m mlx_lm generate` o API Python `mlx_lm.load` con `adapter_path`).
- Latencia reportada en el gauntlet de estrategia: 1,06 ms de mediana por decision (con DrC Runtime).
- Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrC-Think-3.5-9B | 9B (base) + LoRA 11,2 MB | no disponible | Razonamiento con constraints sobre MLX | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3.5-9B-4bit (base) | 9B | no disponible | Generacion general en 4 bits | segun modelo base | Hugging Face |
| certen/DrC-Decision-3.5-9B | 9B (base) | no disponible | Decision estructurada complementaria | Apache 2.0 | Hugging Face |
| certen/DrC-ILP-3.5-9B | 9B (base) | no disponible | Razonamiento tipo ILP complementario | Apache 2.0 | Hugging Face |

Las alternativas comparables dentro de la misma categoria (adaptadores de decision estructurada) son los modelos complementarios del mismo autor. No se dispone de datos de benchmarks de terceros para comparar de forma independiente.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar el modelo base `mlx-community/Qwen3.5-9B-4bit`.
- Dependencia exclusiva de MLX y Apple Silicon: no es desplegable en GPU NVIDIA ni en stacks estandar como vLLM, TGI o llama.cpp.
- Los benchmarks son autoinformados por el autor y de dominio especifico (seleccion de opciones, estrategia); no hay validacion independiente ni resultados en benchmarks estandar.
- Tamanos de muestra pequenos en algunas pruebas (N=12 en generalizacion de precedentes).
- No se detalla la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos.
- Riesgo de alucinacion inherente al modelo base Qwen3.5; el adaptador esta optimizado para abstenerse ante evidencia faltante, pero no garantiza ausencia de errores fuera de su dominio de entrenamiento.
- Idiomas soportados no declarados; el comportamiento multilingue depende del modelo base.
- Longitud de contexto no especificada en la model card.
- Sin descargas ni likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/certen/DrC-Think-3.5-9B
- Modelo complementario DrC-Decision-3.5-9B: https://huggingface.co/certen/DrC-Decision-3.5-9B
- Modelo complementario DrC-ILP-3.5-9B: https://huggingface.co/certen/DrC-ILP-3.5-9B
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-9B-4bit
