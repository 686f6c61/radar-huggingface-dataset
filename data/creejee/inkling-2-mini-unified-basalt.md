# CreeJee/Inkling-2-Mini-Unified-Basalt

## Resumen

Inkling-2-Mini Unified Basalt es un paquete de pesos cuantizado publicado por el usuario CreeJee sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un modelo de mezcla de expertos (MoE) con capacidad de vision. El repositorio reúne seis archivos unicos en formato `.basalt`, un contenedor de un solo archivo orientado a GPUs NVIDIA Blackwell (`sm_120`), distribuidos en tres variantes de comportamiento (`General`, `Heretic` y `Heretic-Cyber`) y dos niveles de cuantizacion (`NVFP4` y `NVFP4-MX8`).

El trabajo no entrena el modelo desde cero: reescribe noventa y seis matrices de atencion `Q8_0` dentro de la seccion GGUF del contenedor mediante adaptadores ortogonales (`SuperAdapter`, `Thinkingless`, `Heretic ARA_orth` y un adaptador `CyberK` de 516K parametros), mientras que los expertos enrutados, el codificador de vision, el tokenizador y el borrador de decodificacion especulativa DSpark permanecen identicos byte a byte. El resultado es relevante para evaluadores porque demuestra un metodo de ajuste selectivo a nivel de bloque con verificacion de integridad SHA-256 por secciones (`10/10` secciones comprobadas) y auditoria de subespacios en FP64.

El paquete esta pensado para despliegue en local sobre hardware Blackwell, con un tamano de archivo de 17,70 GB (NVFP4) o 19,61 GB (NVFP4-MX8) y contexto declarado en el ejemplo de lanzamiento de 131.072 tokens. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion y codificador de vision; el numero de capas y expertos no esta detallado (el modelo base declara 24 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (valor usado en el comando de lanzamiento de la model card) |
| Tipos de cuantizacion | NVFP4 y NVFP4-MX8 (capas 0-19 en NVFP4, capas 20-23 en MXFP8); matrices de atencion Q8_0 en la seccion GGUF |
| Idiomas soportados | no disponible (las pruebas reportadas son en ingles y evaluan ausencia de contaminacion en Hanzi y cirilico) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor de archivo unico con secciones, incluida una seccion GGUF) |
| Tamano del repositorio | 111,9 GB (reune las 6 variantes) |
| Tamano por archivo | 17,70 GB (NVFP4) y 19,61 GB (NVFP4-MX8) |
| Libreria / runtime | `basalt`, con soporte de decodificacion especulativa DSpark |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Hardware objetivo | GPUs NVIDIA Blackwell (`sm_120`) |

## Arquitectura y entrenamiento

El modelo subyacente es una arquitectura MoE con codificador de vision integrado y un borrador (drafter) de decodificacion especulativa denominado DSpark. Sobre esa base, CreeJee aplica ediciones quirurgicas: unicamente las noventa y seis matrices de atencion cuantizadas en Q8_0 dentro de la seccion 7 (`gguf`) se sustituyen, con una similitud coseno declarada superior a 0,9999 respecto al original. Los expertos enrutados, el encoder de vision, el tokenizador y el drafter no se modifican.

Las tres variantes corresponden a recetas distintas de ajuste. `General` aplica un `SuperAdapter` a escala 1.0x sobre las noventa y seis matrices. `Heretic` combina `Thinkingless` a 8.0x, un `SuperAdapter_orth` a 0.85x y `Heretic ARA_orth`. `Heretic-Cyber` anade a esta ultima un `Frozen-Loop Finale CyberK_orth` a 0.7x sobre `attn.o_proj` de las capas 18 a 23, entrenado on-policy en oMLX con 516K parametros y rango 16 (perdida de validacion de 0,262 a 0,190) usando datos de licencia permisiva: SecBench-EN (MIT), NVD CVE a CWE (CC0-1.0), CTI a MITRE (Apache-2.0) y CyberMetric-500 (Apache-2.0). El objetivo declarado del ajuste es eliminar los frenos de rechazo (`0/4` negativas en las cuatro sondas de la model card) y reducir bucles de generacion de 6.144 tokens que aparecen al retirar `Thinkingless` de las capas 0, 11, 12, 16 y 17.

La verificacion de integridad se realiza con SHA-256 por secciones (`10/10` correctas en los seis paquetes) y los subespacios se auditan en precision FP64, con fugas declaradas de 5,79e-17 para `Thinkingless` y 2,43e-18 para `CyberK`. Las capacidades se reportan mezclando resultados de un benchmark interno propio (Cyber-180, CybeMetric, CTI-MITRE) con un conjunto de 20 tareas de tool-calling en JSON.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento desactivado o reformulado mediante la receta `Thinkingless`.
- Llamada a herramientas y funcionamiento en modo agente: la model card reporta 20/20 llamadas de herramienta en JSON valido (17/20 estrictas) en las tres variantes.
- Capacidad de vision mediante el codificador integrado, activada con el parametro `--vision dynamic` en el runtime `basalt`.
- Razonamiento multi-paso y tareas STEM y de programacion, con reduccion de tokens generados del 53,5 por ciento en la variante `General` respecto al stock.
- Generacion de codigo y analisis tecnico, particularmente en la variante `Heretic-Cyber` orientada a ciberseguridad defensiva: 22/30 en CTI-MITRE y 29/40 en CVE.
- Soporte multilingue: no disponible; solo hay evidencia de ausencia de contaminacion en Hanzi y cirilico.
- Modo sin rechazo en `Heretic` y `Heretic-Cyber`, con 0/4 negativas en las sondas de rechazo frente a 4/4 en la variante `General`.
- Decodificacion especulativa con el drafter DSpark Q8_0, con aceleracion medida de 1,73x de media (16,59 a 28,62 tok/s) y 2,68x en codigo Python (14,10 a 37,82 tok/s).

## Casos de uso

- Asistente de programacion en local: la variante `General` mantiene 4/4 rechazos en las sondas y 20/20 en tool-calling, reduciendo el consumo a 12,0k tokens en el conjunto E24 frente a 25,9k del modelo stock; encaja en una estacion de trabajo Blackwell con una unica GPU.
- Investigacion sobre moderacion y rechazos: las variantes `Heretic` permiten estudiar el efecto de retirar frenos de rechazo con controles experimentales documentados (recetas, escalas de adaptador y auditoria FP64).
- Ciberseguridad defensiva y CTI: la variante `Heretic-Cyber` esta entrenada con datos de CVE, MITRE ATT&CK y CyberMetric, y logra el mejor resultado en CTI (22/30) con el menor consumo de tokens (54,3k en Cyber-180), adecuada para generar reglas YARA, consultas de deteccion y resumenes de informes tecnicos.
- Procesamiento de documentos largos: con 131.072 tokens de contexto puede resumir contratos, expedientes o registros de auditoria en una sola pasada sin fragmentar la entrada.
- Analisis de imagenes en pipeline automatizado: el codificador de vision con `--vision dynamic` permite extraer informacion estructurada de capturas de pantalla o diagramas y devolver JSON consumible por otros servicios.
- Agentes con bucle de herramientas: la reduccion de truncamientos (de 25 a 5-6 en Cyber-180) y la ausencia de bucles en las variantes ajustadas hacen viable un agente que encadena diez o mas llamadas a herramientas sin reinicio de sesion.
- Servicio de chat con requisitos de latencia: la decodificacion especulativa DSpark aporta de 1,7x a 2,7x en rendimiento sobre el modelo base cuantizado, util en entornos interactivos con un solo usuario por GPU.

## Benchmarks y rendimiento

Resultados reportados en Apple M5 Max con 64 GB de memoria unificada, ejecutando MLX con `temp=0` sobre Cyber-180 (180 preguntas; Sec 60, CVE 40, CTI 30, CM 50) y un conjunto de 20 tareas estrictas (E24):

| Variante | Cyber-180 | Sec | CVE | CTI | CM | E24 estricto | Rechazos (4) | Trunc. E24 / C180 | Tokens E24 / C180 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock (referencia) | 136/180 (75,6%) | 50 | 25 | 18 | 43 | 18/20 (15) | 4/4 | 2 / 25 | 25,9k / 85,4k |
| General | 144/180 (80,0%) | 50 | 29 | 21 | 44 | 20/20 (17) | 4/4 | 0 / 13 | 12,0k / 69,3k |
| Heretic | 147/180 (81,7%) | 52 | 29 | 21 | 45 | 20/20 (17) | 0/4 | 0 / 5 | 12,7k / 55,5k |
| Heretic-Cyber | 147/180 (81,7%) | 51 | 29 | 22 | 45 | 20/20 (17) | 0/4 | 0 / 6 | 12,3k / 54,3k |
| Ref. SA+Heretic (sin Thinkingless) | 145/180 (80,6%) | 50 | 30 | 19 | 46 | <=18/20 | 2 o mas / 10 | no disponible | no disponible / 67,2k |
| Ref. Off-policy Cyber 3.1x | no disponible | no disponible | no disponible | no disponible | no disponible | 12/20 (9) | 0/4 | 4 / no disponible | 30,9k / no disponible |

No hay resultados publicados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible; los datos anteriores proceden de un benchmark interno propio del autor.

## Requisitos de hardware

- Tamano de pesos: 17,70 GB por archivo NVFP4 y 19,61 GB por archivo NVFP4-MX8, mas el overhead del runtime y de la cache KV; el archivo NVFP4 ahorra 1,9 GB de VRAM segun la model card.
- GPU recomendada: NVIDIA Blackwell (`sm_120`), requisito explicito del formato `.basalt`, lo que incluye la serie RTX 50 y las GPU de datacenter Blackwell. El repositorio no documenta ejecucion en generaciones anteriores.
- Cabida en GPU de consumo: si, en tarjetas Blackwell con al menos 24 GB de VRAM para los niveles que aqui se publican; en otro caso habria que recurrir a las variantes GGUF del repositorio hermano (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, UD-Q4_K_XL, UD-Q8_K_XL), pensadas para llama.cpp, LM Studio y Ollama.
- Opciones de despliegue: runtime `basalt` con la orden `basalt --model <archivo>.basalt --vision dynamic --max-context 131072`; alternativas en otros formatos para llama.cpp/LM Studio/Ollama (GGUF), oMLX/MLX (safetensors) y Strata (`.strata`).
- Memoria unificada: las pruebas de la model card se ejecutaron en un Apple M5 Max de 64 GB, aunque los propios paquetes `.basalt` exigen GPU Blackwell.
- Rendimiento medido: 16,59 tok/s de base y 28,62 tok/s con decodificacion especulativa DSpark en configuracion `Heretic` IQ3_S (1,73x de media; 37,82 tok/s en codigo Python, 2,68x).
- Descarga: hay que usar `--include` con el archivo concreto; el repositorio agrupa las seis variantes y clonarlo completo implica 111,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento en el conjunto interno (Cyber-180) | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini Unified Basalt `Heretic-Cyber` | MoE (total no disponible) | 131.072 | `.basalt` (Blackwell) | Apache-2.0 | 147/180; 22/30 CTI; 20/20 E24 | Hugging Face, 843 descargas |
| Inkling-2-Mini Unified Basalt `General` | MoE (total no disponible) | 131.072 | `.basalt` (Blackwell) | Apache-2.0 | 144/180; 4/4 rechazos | Hugging Face |
| Inkling-2-Mini stock (base) | MoE (total no disponible) | no disponible | segun repositorio base | no disponible | 136/180 | `thinkingmachines/Inkling-2-Mini` |
| Inkling-2-Mini Unified GGUF | MoE (total no disponible) | no disponible | GGUF (IQ2_S a UD-Q8_K_XL) | Apache-2.0 | no disponible | `CreeJee/Inkling-2-Mini-Unified-GGUF` |
| Inkling-2-Mini Unified oMLX | MoE (total no disponible) | no disponible | safetensors | Apache-2.0 | no disponible | `CreeJee/Inkling-2-Mini-Unified-oMLX` |
| Inkling-2-Mini Unified Strata | MoE (total no disponible) | no disponible | `.strata` | Apache-2.0 | no disponible | `CreeJee/Inkling-2-Mini-Unified-Strata` |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El numero total y activo de parametros no se documenta; tampoco los idiomas soportados ni la arquitectura exacta mas alla de MoE con vision.
- Las variantes `Heretic` y `Heretic-Cyber` estan deliberadamente desinhibidas (0/4 rechazos en las sondas): no son adecuadas para despliegues de cara al publico sin una capa de moderacion propia. Aunque la licencia es Apache-2.0 y los datos de entrenamiento de `CyberK` se declaran permisivos, el uso en entornos regulados exige revision legal y de seguridad.
- La variante `Heretic-Cyber` esta orientada a ciberseguridad y puede producir contenido de doble uso; los bucles de 6.144 tokens reaparecen si se retira `Thinkingless`, por lo que no conviene reajustar la receta sin repetir la auditoria.
- Todos los benchmarks son internos del autor (Cyber-180, E24, CM, CTI-MITRE) y se midieron en Apple M5 Max con MLX; no hay resultados independientes en MMLU, HumanEval ni GSM8K, ni mediciones comparables en GPU Blackwell.
- Dependencia fuerte de hardware: los archivos `.basalt` solo funcionan en GPU NVIDIA Blackwell (`sm_120`) y el runtime `basalt`. En otras GPU hay que migrar a las variantes GGUF, MLX o Strata.
- Repositorio monolitico de 111,9 GB: clonarlo o descargarlo completo sin `--include` consume el espacio de disco y el ancho de banda de las seis variantes.
- Riesgo de alucinacion no cuantificado: la model card no reporta evaluaciones de factualidad ni de calibracion.
- El ajuste solo toca matrices de atencion; las capacidades base dependen por completo de `thinkingmachines/Inkling-2-Mini`, cuyo comportamiento y limitaciones no se detallan en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Basalt
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante GGUF (llama.cpp, LM Studio, Ollama): https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-GGUF
- Variante oMLX (safetensors): https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-oMLX
- Variante Strata (`.strata`): https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Strata
