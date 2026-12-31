# IndrasMirror/Agent-Venus-35B-A3B-XQ-EXL3

## Resumen

Agent-Venus-35B-A3B-XQ-EXL3 es una cuantización mixta en formato EXL3 del modelo Agent-Venus-35BA3B, un fine-tune orientado a agentes de inclusionAI (equipo Venus de Ant Group) sobre la base Qwen4-35B-A3B. La publica el usuario IndrasMirror y su objetivo es hacer viable la inferencia de un modelo MoE de 35.000 millones de parámetros (con 3.000 millones activos) en una única GPU de consumo de 24 GB, en concreto tarjetas RTX 40 con arquitectura Ada (`sm_89`). El resultado son dos ficheros `.xolotl` autocontenidos de 19,0 GiB y 15,4 GiB de expertos, más una tabla n-gram de unos 11 GB que permanece en disco.

Técnicamente, la pieza clave es que los 10.240 expertos enrutados del modelo se cuantizan individualmente en EXL3 con una tasa de bits propia, entre 2,5 y 6 bits, en lugar de aplicar una precisión uniforme. Los ficheros incluyen además la torre de visión del modelo, el tokenizador, un drafter MTP y el drafter por bloques DFlash 2 de Qwen4, lo que permite decodificación especulativa verificada estrictamente contra Venus.

Es relevante ahora porque demuestra que un modelo agéntico MoE de 35B puede ejecutarse con 128K de contexto y decodificación especulativa en una RTX 4090, con la API compatible con OpenAI y Anthropic, sin necesitar hardware de datacenter. La contrapartida es que no es un formato estándar: no funciona con llama.cpp ni con exllamav3, sino únicamente con el runtime Xolotl-Ada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 10.240 expertos enrutados (modelo base Qwen4-35B-A3B), con torre de vision y drafter MTP/DFlash 2 |
| Parametros totales | 35B (denominacion del modelo base) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 131.072 tokens (flag `--max-context 131072`) |
| Tipos de cuantizacion | EXL3 trellis mixto por experto, entre 2,5 y 6 bits; variantes de 19,0 GiB y 15,4 GiB de expertos; KV cache int8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xolotl` (dos ficheros de 36,5 GB y 32,7 GB; repo de 105,3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35.000 millones de parámetros totales con 3.000 millones activos por token y 10.240 expertos enrutados. Sobre esa base, inclusionAI aplicó un fine-tune con RL orientado a agentes para producir Agent-Venus-35BA3B. Según la model card, ese ajuste reentrena las ponderaciones de atención, hasta el punto de que el override de atención `Swift` del Qwen4 base no debe aplicarse sobre Venus porque degrada claramente el rendimiento agéntico (de 5,70 a 2,97 sobre 6 en la prueba Gauntlet).

La innovación de esta publicación está en la cuantización, no en el entrenamiento: cada uno de los expertos se cuantiza en formato EXL3 trellis con una tasa de bits asignada individualmente entre 2,5 y 6 bits, optimizada presumiblemente por sensibilidad. La cuantización se evalúa frente a una referencia Q8_0c (`v1`, 4.995 posiciones), con KL de 0,0974, acuerdo Top-1 del 89,29 % y una perplejidad de 7,717 frente a los 7,753 de la referencia. El paquete incluye la torre de visión de Venus, el tokenizador, el drafter MTP del propio modelo y el drafter por bloques DFlash 2 de Qwen4, cuyos borradores se verifican estrictamente contra Venus. Con DFlash 2 se declara un 36,5 % de mejora de velocidad en tareas de código. Se indica también que los deltas LoRA Sparkle-2.1 y Unbound v1.2 transfieren sin degradación (+0,010 KL, y perplejidad de 7,717 a 7,540). No hay datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Generacion de texto y razonamiento de tipo agente, con contexto de hasta 128K tokens.
- Programacion agéntica: resolucion de tareas de código con tests ocultos y hasta 10 turnos por tarea en la prueba Gauntlet v3-small.
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y la torre de vision va incluida en el fichero (modo `--vision dynamic`).
- Razonamiento multi-paso mediante el servidor compatible con las APIs de OpenAI y Anthropic.
- Decodificacion especulativa integrada con dos opciones: drafter MTP del modelo y drafter por bloques DFlash 2 (`--drafter mtp`).
- Cuantizacion mixta de expertos con KV cache en int8.
- Idiomas: ingles y chino.
- Compatibilidad con deltas LoRA (se probaron Sparkle-2.1 y Unbound v1.2).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (se infiere del perfil agéntico y de la compatibilidad de API, pero no se documenta).

## Casos de uso

- Programacion agéntica sobre GPU de consumo: ejecutar un agente de codigo que itera con hasta 10 turnos y tests ocultos en una única RTX 4090, con 128K de contexto y decodificacion especulativa. Es el escenario para el que el autor lo ha medido (Gauntlet v3-small).
- Asistente de terminal integrado en local: el servidor habla las APIs de OpenAI y Anthropic, lo que permite conectar editores tipo VS Code o asistentes CLI existentes sin cambiar el cliente, manteniendo los datos en máquina local.
- Revisión y análisis de imágenes documentales: al incluir torre de visión y aceptar entrada `image-text-to-text`, puede procesar capturas de pantalla de errores, diagramas o documentación escaneada en inglés o chino y generar parches o resúmenes.
- Atención al cliente bilingüe inglés-chino: el contexto de 128K tokens permite conversaciones multi-turno largas con historial extenso y referencias a documentos largos.
- Pipelines de CI/CD asistidos por IA: desplegado como servidor en una estación de trabajo con NVMe, puede resolver tareas de mantenimiento de código (actualizaciones de dependencias, correcciones de tests, refactorizaciones acotadas) antes de la revisión humana.
- Prototipado de agentes de investigación: investigadores que necesiten evaluar el comportamiento agéntico de Venus sin acceso a H100 pueden montar un entorno reproducible en una RTX 4090 con el runtime Xolotl-Ada.
- Experimentación con cuantización mixta de expertos: el fichero y sus métricas (KL, acuerdo Top-1, perplejidad) sirven como referencia para estudiar asignación de bits por experto en MoE.
- Despliegue sin red en entornos aislados: al requerir solo el fichero `.xolotl` y un runtime local, es adecuado para entornos con restricciones de confidencialidad.

## Benchmarks y rendimiento

Prueba Gauntlet v3-small (6 tareas duras de código con tests ocultos, 10 turnos, temperatura 1,0, contexto 128K, una RTX 4090):

| Configuracion | Resueltas | Puntuacion / 6 | Tokens | Decodificacion |
|---|---|---|---|---|
| Venus 19 GiB (MTP) | 4 / 6 | 5,70 | 69K | 261 tok/s |
| Venus 19 GiB + DFlash 2 + LoRA Sparkle/Unbound | 5 / 6 | 5,92 | 60K | 280 tok/s |
| Qwen4-35B-A3B base 19 GiB (media de 3 ejecuciones) | 3,7 / 6 | 4,72 | 84K | 321-356 tok/s |

Detalle por tarea de la configuración Venus 19 GiB (MTP): `01:1.00`, `03:1.00`, `04:1.00`, `06:0.73`, `09:0.97`, `10:1.00`.

Cuantizacion (frente a referencia Q8_0c, perplejidad 7,753):

| Metrica | Fichero 19,0 GiB |
|---|---|
| KL vs Q8_0c | 0,0974 |
| Acuerdo Top-1 | 89,29 % |
| Perplejidad | 7,717 |

El fichero de 15,4 GiB tiene la evaluación pendiente en la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Una única GPU RTX 40 (`sm_89`); probado en una RTX 4090 de 24 GB.
- Los ficheros ocupan 36,5 GB y 32,7 GB en disco, de los cuales 19,0 GiB y 15,4 GiB son expertos en memoria y unos 11 GB son la tabla n-gram IQ4_NL que puede quedarse en disco.
- La tabla n-gram se lee mientras el modelo escribe: se recomienda NVMe, o bien `--ple-io ram` para mantener los ~11 GB en RAM (lo que suma unos 11 GB de RAM del sistema, no de VRAM).
- Rendimiento declarado: 261 tok/s con MTP y 280 tok/s con DFlash 2 sobre la RTX 4090, en el contexto de Gauntlet.
- Despliegue: exclusivamente con el servidor Xolotl-Ada (`xolotl-ada serve`, puerto 8164, `--max-context 131072`, `--kv int8`, `--vision dynamic`), que expone APIs de OpenAI y Anthropic.
- No es compatible con llama.cpp, exllamav3 ni Ollama: no es un GGUF y el formato `.xolotl` solo lo carga Xolotl-Ada.
- No hay datos de VRAM exacta para el fichero de 15,4 GiB ni de viabilidad en GPU de menos de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35B-A3B-XQ-EXL3 (19 GiB) | 35B totales / 3B activos | 131.072 tokens | 5,92 / 6 en Gauntlet v3-small (con DFlash 2 y LoRA); 280 tok/s en RTX 4090 | Apache-2.0 | Hugging Face, solo runtime Xolotl-Ada |
| Agent-Venus-35BA3B (original, sin cuantizar) | 35B / 3B | no disponible | no disponible (es la referencia de la cuantizacion) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B base (19 GiB) | 35B / 3B | no disponible | 4,72 / 6 en Gauntlet v3-small; 321-356 tok/s | Apache-2.0 | Hugging Face |

Los dos modelos comparables son la fuente y la base de la cuantizacion; no hay en la información disponible alternativas de terceros con las que contrastar.

## Limitaciones y advertencias

- Solo probado en GPUs de la serie RTX 40 (`sm_89`) y, de hecho, en una única RTX 4090. Su comportamiento en otras tarjetas o en configuración multi-GPU no está documentado.
- El override de atención `Swift` del Qwen4 base no debe usarse sobre Venus: sustituye las ponderaciones de atención aprendidas por RL y baja la puntuación en Gauntlet de 5,70 a 2,97 sobre 6.
- El formato `.xolotl` no es compatible con llama.cpp, exllamav3 ni Ollama, lo que limita la portabilidad y obliga a compilar Xolotl-Ada.
- La tabla n-gram IQ4_NL (~11 GB) se lee durante la escritura: en disco lento puede penalizar la latencia, y en RAM consume unos 11 GB adicionales.
- Idiomas limitados a inglés y chino; no se declara soporte fiable de castellano.
- El fichero de 15,4 GiB no tiene métricas de calidad publicadas (evaluación pendiente), así que su degradación frente a la referencia no es verificable.
- Riesgo de alucinación y sesgos heredados del modelo base y del fine-tune con RL: no hay documentación sobre evaluación de sesgos ni de seguridad.
- El modelo está orientado a agentes de código y su fine-tune por RL puede sobreajustar el comportamiento a ese dominio; no consta evaluación en tareas generativas abiertas.
- No hay datos de entrenamiento documentados en esta publicación (tokens, composición, RLHF/DPO), por lo que la trazabilidad del proceso de entrenamiento original queda fuera de esta ficha.
- Licencia Apache-2.0: permitida comercialmente, pero las atribuciones a inclusionAI, Qwen, turboderp (EXL3) y RadixArk (DFlash 2) deben conservarse.
- Repositorio de 105,3 GB: antes de descargar, verificar que solo se necesita uno de los dos ficheros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IndrasMirror/Agent-Venus-35B-A3B-XQ-EXL3
- Modelo base Agent-Venus-35BA3B (inclusionAI / Venus Team, Ant Group): https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Xolotl-Ada: https://github.com/Indras-Mirror/Xolotl/blob/main/src/ada/README.md
- Herramienta de evaluación Gauntlet: https://github.com/Indras-Mirror/Xolotl/tree/main/tools/gauntlet
- Formato EXL3 (exllamav3, turboderp): https://github.com/turboderp-org/exllamav3
- Drafter DFlash 2 de Qwen4-35B-A3B (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
