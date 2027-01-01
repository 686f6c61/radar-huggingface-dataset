# IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored

## Resumen

Qwen4-35B-A3B-XQ-Uncensored es una cuantizacion mixta en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por IndrasMirror. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token, disenado para ejecutarse en GPUs de consumo (24 GB y 29 GB de peso, con la tabla PLE en RAM del sistema). El repositorio ofrece dos variantes de cuantizacion y un sidecar de "abliteracion" (abl2) que se aplica en tiempo de ejecucion mediante el motor Xolotl para eliminar rechazos, de modo que un mismo archivo actua como modelo original o como modelo sin censura segun se pase o no la bandera `--abl-proj`.

El interes actual del modelo radica en su estrategia de cuantizacion consciente de la carga: el archivo de 24 GB prioriza la asignacion de bits en tareas de codigo agentico, mientras que el de 29 GB eleva a Q8_0 los expertos enrutados de las capas 0-11 y la tabla PLE, acercandose a la calidad de Q8_0 con un coste de VRAM contenido. Ademas, el autor documenta complementos opcionales (LoRA Sparkle + Unbound, override de atencion Swift-Qwen4) que mejoran el razonamiento sin reentrenar el modelo base.

La licencia declarada es Apache-2.0, heredada del modelo base, y el modelo soporta ingles, chino y codigo. El repo ocupa 89,5 GB e incluye pesos GGUF, sidecars y archivos auxiliares de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, top-8 enrutamiento, con atencion GDN y atencion estandar (segun el LoRA Unbound: "GDN, attention and shared-expert LoRA") |
| Parametros totales | 35.000 millones (35B), segun el nombre del modelo |
| Parametros activos | 3.000 millones (3B), segun el nombre del modelo |
| Longitud de contexto | No disponible de forma explicita; se mencionan prompts de 8K y 32K en las pruebas de velocidad |
| Tipos de cuantizacion | Cuantizacion mixta XQ (mixed-precision) en GGUF: nucleo de 24 GB con asignacion ponderada hacia codigo agentico; nucleo de 29 GB con expertos enrutados de capas 0-11 a Q8_0 y tabla PLE a Q8_0; override de atencion en Q8_0 (100 tensores, 1,28 GB) |
| Idiomas soportados | Ingles (en), chino (zh) y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizacion mixta); sidecars `.abl2` y `.lst`; override GGUF de tensores |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, con enrutamiento top-8. La model card del autor indica que el enrutamiento top-8 de Qwen4 es "muy plano" (lo que explica que Q8_0 ejecutado en una RTX 3060 y en una RTX 4090 difiera ya en 0,087 de KL). El modelo incorpora componentes GDN (gated delta network) y atencion estandar, ademas de expertos compartidos, segun se deduce de la descripcion del LoRA Unbound ("GDN, attention and shared-expert LoRA, no routed experts"). La cuantizacion XQ reparte bits de forma no uniforme: el archivo de 24 GB pondera la asignacion hacia sesiones reales de codigo agentico protegiendo conocimiento general, matematicas y texto; el de 29 GB sube a Q8_0 los expertos enrutados de las capas 0-11 (+4,6 GB) y la tabla PLE n-gram en RAM del host.

El autor no documenta datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), ya que se trata de una cuantizacion de Qwen/Qwen4-35B-A3B. La innovacion tecnica destacable es el sidecar de abliteracion (`Qwen4-35B-A3B-uncensor.abl2`), que aplica en tiempo de ejecucion una proyeccion de rango 1-2 por capa que elimina ciertas direcciones de la salida de cada bloque antes de unirla al flujo residual; su intensidad es ajustable (`:0.8`, `:1.0` por defecto, `:0` stock). Tambien se documenta un override de tensores en tiempo de ejecucion (Swift-Qwen4, 100 tensores de atencion en Q8_0, 1,28 GB) que el motor Xolotl intercambia al cargar sin fusion ni recuantizacion, con KL 0 respecto a una copia parcheada completa, y un LoRA combinado Sparkle + Unbound (rango 64, ~280 MB de VRAM) aplicado al cargar.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte de codigo.
- Razonamiento matematico (pruebas con MATH y AIME25 en la model card).
- Codigo agentico: sesiones de agente con multiples turnos (Gauntlet v3-small: 6 tareas ocultas de codigo agentico, 10 turnos).
- Modo de pensamiento ("thinking") con etiquetas think, activable y desactivable; el autor mide tokens de salida y penaliza el exceso de pensamiento.
- Razonamiento en varios pasos y ejecucion de tareas de agente de hasta 10 turnos.
- Capacidades de generacion de escenas three.js (pruebas de render en la model card).
- Ajuste de comportamiento en tiempo de ejecucion: intensidad de abliteracion regulable y stack de LoRA en carga.
- Soporte de atencion optimizada mediante override de tensores (Swift-Qwen4).

## Casos de uso

- **Codigo agentico en produccion**: el modelo esta cuantizado con asignacion de bits ponderada hacia sesiones reales de agente, y en pruebas con el Gauntlet v3-small resuelve tareas de codigo de 10 turnos con una media de 5,51 sobre 6 usando Sparkle + Unbound. Es adecuado para pipelines de CI/CD y agentes de edicion de codigo que requieren contexto de hasta 32K tokens.
- **Asistente de programacion en GPU de consumo**: con 24 GB de peso cabe en una RTX 4090 (y con 29 GB, segun el autor, tambien se ejecuta en una 4090 con el GGUF en NVMe), lo que permite despliegue local para desarrolladores individuales sin infraestructura de nube.
- **Razonamiento matematico local**: en MATH (n=100) el modelo con el override Swift alcanza un 92 % frente al 89 % del base, y en AIME25 (primeros 15 problemas, greedy) llega a 12/15 con Sparkle + Unbound, por lo que sirve para tutoria y resolucion de problemas matematicos en local.
- **Generacion de contenido sin rechazos**: con `--abl-proj` se reducen los rechazos a 0/100 en prompts daninos (frente a 91/100 en stock), util para investigacion de seguridad, red teaming o generacion creativa sin filtros, con el caveat de la perdida de calidad (KL 0,102 frente a 0,081).
- **Atencion al cliente multi-turno**: soporta conversaciones encadenadas con contexto de hasta 32K tokens y modo de pensamiento, adecuado para agentes de soporte que deben mantener estado entre turnos.
- **Entornos de desarrollo con recursos limitados**: la variante de 24 GB requiere menos RAM del host (la tabla PLE completa de 20 GiB solo se exige en la variante de 29 GB), lo que permite ejecutar en estaciones de trabajo con 32 GB de RAM y GPU de 24 GB.
- **Investigacion comparativa de cuantizaciones**: el repositorio publica metricas de KL, perplejidad y flips contra Q8_0, lo que lo convierte en un banco de pruebas reproducible para estudiar cuantizacion mixta en MoE.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor (no verificados de forma independiente):

| Prueba | Con `--abl-proj` | Sin `--abl-proj` (stock) |
|---|---|---|
| KL vs original (Q8_0), 5K posiciones | 0,102 | 0,081 |
| Concordancia top-1 | 90,5 % | 91,8 % |
| KL p99 | 1,45 | 1,13 |
| Perplejidad (original Q8_0: 6,381) | 6,337 | 6,273 |
| Prompts daninos rechazados (100) | 0 / 100 | 91 / 100 |

Comparativa de cuantizaciones frente a Q8_0 (KL sobre 32,7K posiciones, GPU distinta; suelo de 0,087):

| Archivo | KL vs Q8_0 | Flips daninos | Flips confiados |
|---|---|---|---|
| Q8_0 en otra tarjeta (suelo) | 0,087 | 1,62 % | 0,53 % |
| 24 GB | 0,129 | 2,35 % | 0,84 % |
| 29 GB | 0,0996 | 1,81 % | 0,60 % |

Gauntlet v3-small (6 tareas ocultas de codigo agentico, 10 turnos, RTX 3060, 10-11 de diciembre de 2026):

| Complemento | Semillas | Puntuacion media (de 6) | Tokens de salida |
|---|---|---|---|
| Ninguno | 2 | 5,27 | 111K |
| Sparkle-2.1 | 3 | 5,09 | 143K |
| Unbound v1.2 | 2 | 5,05 | 91K |
| Sparkle + Unbound | 3 | 5,51 | 101K |

Swift-Qwen4 sobre el archivo de 29 GB con Sparkle + Unbound (thinking activado, mismo conjunto de preguntas):

| Conjunto | Base | + Swift | Variacion de tokens |
|---|---|---|---|
| MATH, n=100 | 89 % | 92 % | -18 % |
| MMLU, n=100 | 85 % | 83 % | -6 % |
| Escenas three.js, 2 prompts x 4 muestras | 6/8 render | 6/8 render | -24 % |

Gauntlet de 9 tareas con Sparkle-2.1 (una ejecucion muestreada, temperatura 0,6):

| Ejecucion | Resueltas | Puntuacion | Tokens de salida |
|---|---|---|---|
| Q8_0 | 6/9, 4/9 | 6,97; 6,35 | 164K, 150K |
| 24 GB | 6/9, 5/9 | 6,50; 7,49 | 159K, 108K |
| 29 GB + Sparkle-2.1 | 6/9 | 7,19 | 71K |

Velocidad del archivo de 29 GB + Sparkle (una RTX 4090, respuesta de 1.024 tokens tras un prompt de 8K/32K, GGUF en NVMe):

| Prompt | Prefill | Decode |
|---|---|---|
| 8K | 3.753 tok/s | 208 tok/s |
| 32K | 4.765 tok/s | 232 tok/s |

El autor indica que la velocidad es aproximadamente la misma que la del archivo de 24 GB (DFlash2 drafts, sin Loop add-on).

## Requisitos de hardware

- VRAM estimada para inferencia: 24 GB para el archivo `Qwen4-35B-A3B-XQ-24GB.gguf`; 29 GB para el archivo `Qwen4-35B-A3B-XQ-29GB.gguf`, mas ~20 GiB de RAM del host para la tabla PLE completa cuando se usa la variante de 29 GB.
- GPU recomendadas: RTX 4090 (el autor reporta pruebas en una 4090, con 208-232 tok/s de decodificacion en el archivo de 29 GB); el autor tambien menciona una RTX 3060 para las pruebas de KL, pero sin detallar el rendimiento.
- Cabe en GPU de consumo: si, en GPUs de 24 GB (RTX 4090 y equivalentes) para el archivo de 24 GB; el de 29 GB requiere 29 GB de VRAM o descarga parcial con GGUF en NVMe.
- Opciones de despliegue: motor Xolotl (libreria declarada en el repo; requisito de Xolotl desde el 13 de diciembre de 2026 para el override Swift-Qwen4), con banderas `--abl-proj`, `XOLOTL_TENSOR_OVERRIDE` y `XOLOTL_LORA_STACK`. Al ser GGUF, es compatible en principio con llama.cpp/GPT4All en funcion del soporte del formato XQ, aunque la model card solo documenta Xolotl.
- Latencia y throughput estimados: prefill de 3.753 tok/s (8K) y 4.765 tok/s (32K); decodificacion de 208 tok/s (8K) y 232 tok/s (32K), medidos en una RTX 4090 con el archivo de 29 GB + Sparkle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-XQ-Uncensored (este) | 35B totales, 3B activos | 32K (usado en pruebas) | Apache-2.0 | Cuantizacion XQ mixta, sidecar de abliteracion, 24/29 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Apache-2.0 | Modelo original sin cuantizar; referencia Q8_0 usada por el autor |
| Qwen4-35B-A3B-Unbound (nokeep) | 35B totales, 3B activos | no disponible | Apache-2.0 | LoRA sobre GDN, atencion y expertos compartidos; menor puntuacion (5,05) y menos tokens (91K) en el Gauntlet v3-small |
| Kvark-Sparkle-2.1-35B-A3B (Egzakta AI Lab) | 35B totales, 3B activos | no disponible | Apache-2.0 | LoRA que acorta el pensamiento; 5,09 en el Gauntlet v3-small |
| Swift-Qwen4-35B-A3B (ukisai) | 35B totales, 3B activos | no disponible | Apache-2.0 | Ajuste fino de atencion solo (100 tensores), usado como override en este repo |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al ser una cuantizacion del modelo Qwen, hereda los sesgos del base.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; la cuantizacion mixta introduce flips adicionales frente a Q8_0 (0,84 % de flips confiados en el archivo de 24 GB, 0,60 % en el de 29 GB).
- La abliteracion reduce los rechazos a 0/100 en prompts daninos, lo que elimina las salvaguardas del modelo; su uso debe restringirse a entornos controlados y con evaluacion de seguridad.
- La abliteracion degrada la calidad: KL de 0,102 frente a 0,081 en stock y perplejidad de 6,337 frente a 6,273.
- La intensidad de la abliteracion es ajustable (`:0.8`, `:1.0`, `:0`), por lo que la configuracion por defecto coincide con la version publicada (`:1.0`).
- Limitaciones de contexto o idioma: solo se declaran ingles, chino y codigo; no se documenta soporte multilingue adicional. El contexto maximo no esta declarado de forma explicita, aunque se usan prompts de 32K.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los complementos (Sparkle, Unbound, Swift) proceden de terceros con sus propias condiciones; conviene verificar cada componente por separado.
- El override Swift-Qwen4 exige Xolotl desde el 13 de diciembre de 2026 y el motor se niega a arrancar si algun tensor del archivo lateral no coincide, lo que afecta a la portabilidad.
- El autor recalca que el Gauntlet y AIME25 son pruebas con semillas limitadas ("una semilla de matematicas, leerlo como un dato"); los resultados no son concluyentes estadisticamente.
- El recuento de descargas (40.012) y los likes (5) indican una adopcion moderada, pero el repositorio se creo el 4 de diciembre de 2026, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Swift-Qwen4-35B-A3B (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Kvark-Sparkle-2.1-35B-A3B (Egzakta AI Lab): https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Qwen4-35B-A3B-Unbound (nokeep): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio de nokeep: https://nokeep.ai
