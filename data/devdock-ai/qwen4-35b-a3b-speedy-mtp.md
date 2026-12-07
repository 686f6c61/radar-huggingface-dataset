# DevDock-AI/Qwen4-35B-A3B-Speedy-MTP

## Resumen

Qwen4-35B-A3B-Speedy-MTP es un cabezal de borrador (draft head) MTP afinado, no un modelo completo. Lo publica DevDock-AI como complemento de Qwen/Qwen4-35B-A3B, un modelo MoE de 35 mil millones de parametros totales y 3 mil millones activos. El objetivo es acelerar la decodificacion especulativa dentro del motor de inferencia Speedy, que carga este cabezal junto al modelo principal para proponer varios tokens por paso.

El paquete incluye dos piezas: un cabezal MTP con la parte densa reentrenada (proyecciones de entrada, mezcladores de hiperconexion, atencion y normalizaciones) y un subconjunto de vocabulario de borrador orientado a texto en escritura latina, codigo y simbolos comunes. Segun la model card, el resultado es una mejora de velocidad de decodificacion de en torno al 9,7 % en respuestas cortas de sesiones de agente de codigo, que baja al 6,4 % con 113K tokens de contexto y al 4,1 % con 442K.

Es relevante porque la decodificacion especulativa es una de las pocas tecnicas que acelera la inferencia sin tocar la calidad de la salida: cada token propuesto se verifica contra el modelo principal, de modo que el borrador cambia la velocidad, no lo que el modelo sabe. El paquete se distribuye bajo Apache 2.0 y esta pensado para el preset de contexto de 1M de Qwen4 en Speedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal MTP (multi-token prediction) de una capa de borrador mas cabezal, sobre base MoE Qwen4-35B-A3B |
| Parametros totales | No disponible para el cabezal; modelo base: 35B totales |
| Parametros activos | No disponible para el cabezal; modelo base: 3B activos (MoE) |
| Longitud de contexto | Hasta 1M tokens en el preset de Speedy Qwen4 (evaluado hasta 442K) |
| Tipos de cuantizacion | Tensores en Q8_0, bf16 y f32 en el directorio MTP; modelo principal probado con Unsloth UD-Q4_K_XL |
| Idiomas soportados | No disponible de forma oficial; el vocabulario de borrador reducido cubre escritura latina y codigo; el vocabulario completo conviene para chino, japones y coreano |
| Licencia | Apache 2.0 (modelo base); archivos propios de DevDock-AI bajo MIT |
| Formato de pesos | Directorio de runtime MTP de Speedy: `dense.bin`, `dense.txt`, `experts.bin`, `experts.txt`, `draft-vocab-q4-tok-latin.bin`, `export.json`, `metadata.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos. Sobre el se monta un cabezal MTP que predice varios tokens futuros por paso; en este paquete solo se ha afinado la parte densa del cabezal MTP (proyecciones de entrada, mezcladores de hiperconexion, atencion y normas), manteniendo los expertos tal como vienen en el cabezal original. El cambio relativo L2 por tensor se situa entre aproximadamente 1e-4 y 2e-2, bajo un limite fijo de deriva.

El entrenamiento se hizo sobre sesiones reales de agente de codigo servidas por Speedy, es decir, con las propias salidas del modelo principal, de forma que el cabezal aprende lo que Qwen4 escribe realmente en tareas de codigo y uso de herramientas. La evaluacion se realizo sobre sesiones reservadas (held-out). Ademas se anade un subconjunto de vocabulario de borrador construido solo a partir del tokenizador (escritura latina, codigo y simbolos comunes): el cabezal puntua menos tokens por paso, lo que abarata cada borrador, mientras que los tokens fuera del subconjunto los sigue generando el modelo principal con normalidad. No se documentan datos de RLHF ni DPO para este cabezal.

## Capacidades

- Aceleracion de decodificacion especulativa: propone tokens que el modelo principal verifica, con ganancias de +9,7 % en respuestas cortas, +6,4 % a 113K de contexto y +4,1 % a 442K.
- Mayor tasa de aceptacion del borrador: 87,6 % en turnos held-out de agente de codigo (frente al 82,0 % del cabezal original) y 84,1 % en turnos reproducidos en vivo (frente al 82,1 %).
- Enfoque en codigo y agentes: afinado sobre sesiones reales de agente de codigo y uso de herramientas.
- Vocabulario de borrador reducido para texto latino y codigo, con opcion de vocabulario completo para chino, japones y coreano.
- No altera la calidad de la salida: en la suite de 24 tareas de codigo y agente, ambos cabezales superan 24/24.
- Prefill sin cambios (dentro del ruido) y recall en contexto largo intacto: 3/3 claves encontradas a 113K y 442K por ambos cabezales.
- Integracion automatica en Speedy: el setup de Qwen4 descarga este repo con revision fijada y verificacion SHA-256, con retroceso al cabezal original si falla la descarga.

## Casos de uso

- Agentes de codigo en produccion: el cabezal acelera las respuestas cortas tipicas de los turnos de agente (+9,7 %), justo donde el coste por turno se acumula en sesiones largas de depuracion y edicion.
- Asistentes de programacion interactivos: con +6,4 % a 113K de contexto, mejora la latencia percibida en sesiones que arrastran ficheros y trazas extensas sin cambiar el modelo ni el preset.
- Analisis de repositorios grandes: a 442K de contexto mantiene +4,1 % de velocidad y el recall completo (3/3 claves), util para tareas de revision sobre bases de codigo extensas.
- Despliegue en hardware de consumo: el paquete esta probado en dos RTX 3080 (20 GB + 10 GB) con el modelo principal en UD-Q4_K_XL, lo que permite servir Qwen4 con decodificacion especulativa en estaciones de trabajo modestas.
- Pipelines de CI/CD con verificacion de codigo: la aceleracion de decodificacion reduce el tiempo de generacion en tareas de parcheo y revision automatizada sin tocar la calidad (24/24 en la suite del autor).
- Servicios multilingues con foco en latin y codigo: el vocabulario de borrador reducido abarata cada paso en texto latino y codigo; para chino, japones o coreano se usa el vocabulario completo.
- Comparativas de motores de inferencia: al ser un cambio aislado en `--mtp` y `--mtp-draft-vocab`, sirve para medir el efecto de la decodificacion especulativa con el resto de variables fijas.

## Benchmarks y rendimiento

Decodificacion (tokens/s), Speedy 0.6.9, preset Qwen4 de 1M de contexto, RTX 3080 20 GB + RTX 3080 10 GB, modelo principal Unsloth UD-Q4_K_XL:

| Carga de trabajo | MTP original | Este MTP + vocab | Ganancia |
|---|---|---|---|
| Turnos reales de agente de codigo (respuestas cortas) | 172,4 | 189,2 | +9,7 % |
| Recall + respuesta a 113K de contexto | 137,0 | 145,8 | +6,4 % |
| Recall + respuesta a 442K de contexto | 108,5 | 112,9 | +4,1 % |
| Misma reproduccion, OrcaRouter abliterated Qwen4 (Mix-33G) | 180,9 | 201,8 | +11,6 % |

Aceptacion del borrador (aceptados / ofrecidos):

| Prueba | MTP original | Este MTP |
|---|---|---|
| Turnos held-out de agente de codigo (offline, teacher-forced) | 82,0 % | 87,6 % |
| Turnos reproducidos en vivo en el motor | 82,1 % | 84,1 % |

Calidad: 24/24 tareas superadas por ambos cabezales en la suite de codigo y agente del autor. El prefill no cambia (dentro del ruido). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el cabezal: no disponible de forma explicita; los ficheros suman aproximadamente 2,0 GB en el repo (dense.bin 1,15 GB, experts.bin 0,86 GB, vocabulario de borrador 0,58 MB).
- Hardware de referencia del autor: RTX 3080 de 20 GB + RTX 3080 de 10 GB, con el modelo principal en UD-Q4_K_XL.
- Cabe en GPU de consumo: si, segun la configuracion probada por el autor con dos RTX 3080.
- GPU profesionales: no se documentan pruebas en A100, H100 ni RTX 4090 en la informacion disponible.
- Despliegue: exclusivamente mediante el motor Speedy (version 0.6.9 en las pruebas), con `--mtp DIR` y `--spec 2` o superior; el preset Qwen4 de Speedy ya lo configura.
- Latencia y throughput: decodificacion de 172,4 a 189,2 tokens/s en respuestas cortas segun la tabla del autor; prefill sin cambios.
- El paquete esta en formato de runtime MTP de Speedy; otros motores no pueden cargar estos ficheros directamente.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Speedy-MTP (este) | Cabezal MTP afinado | No disponible (base 35B/3B activos) | Hasta 1M (probado 442K) | Acelerar decodificacion en Speedy, +9,7 % en respuestas cortas | Apache 2.0 / MIT |
| Cabezal MTP original de Qwen4-35B-A3B | Cabezal MTP de serie | No disponible | Hasta 1M | Decodificacion especulativa base, 172,4 tok/s en la prueba del autor | Apache 2.0 |
| Qwen4-35B-A3B (modelo base) | MoE transformer | 35B totales / 3B activos | Hasta 1M | Generacion, codigo, agentes | Apache 2.0 |

No se dispone de datos de otros cabezales de borrador comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Construido para el formato de runtime MTP de Speedy; otros motores (vLLM, llama.cpp, TGI) no pueden cargar estos ficheros directamente.
- Requiere `--spec 2` o superior para el borrado MTP.
- El vocabulario de borrador reducido esta pensado para escritura latina y codigo; para chino, japones o coreano conviene omitir `--mtp-draft-vocab` y usar el vocabulario completo.
- El cabezal no cambia el conocimiento del modelo, pero puede introducir variacion normal entre ejecuciones; el autor la acota con un limite fijo de deriva.
- Las ganancias dependen de la carga: bajan del 9,7 % al 4,1 % al crecer el contexto hasta 442K.
- No hay datos publicados de sesgos, tasas de alucinacion ni cobertura idiomatica oficial del cabezal.
- La licencia Apache 2.0 del modelo base permite uso comercial; los archivos propios de DevDock-AI van bajo MIT, pero conviene revisar ambas licencias antes de un despliegue en produccion.
- Verificar la integridad de la descarga con `sha256sum -c SHA256SUMS`; el setup de Speedy fija revision y comprueba SHA-256, con retroceso al cabezal original si falla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DevDock-AI/Qwen4-35B-A3B-Speedy-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Speedy: https://github.com/DevDock-AI/Speedy
- Organizacion DevDock-AI: https://github.com/DevDock-AI
