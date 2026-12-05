# Kai9987kai/Pico2-Prometheus

## Resumen

Pico2-Prometheus (SONAPSE-PICO2, Project Prometheus) es un programa de investigacion de inteligencia adaptativa ultrac compacta publicado por el usuario Kai9987kai en Hugging Face. No es un modelo de lenguaje en el sentido convencional, sino una familia de artefactos de red neuronal recurrente (GRU) de entre 530 bytes y 1,2 MB, orientados a entornos embebidos con runtime en C99 sin dependencias (zero-libc, zero-libm). El repositorio incluye el runtime, los pesos serializados y el informe cientifico con evidencia empirica.

El objetivo declarado es explorar el limite inferior de tamano para agentes adaptativos que aprenden por refuerzo e imitacion en tareas de mundo simple (multi-world A-D y F), con capacidad de plasticidad sensoriomotora auto-supervisada y percepcion adaptativa (PICO2-SENSE v2). La relevancia actual reside en su propuesta de "tiny-ml" verificable: pesos de pocos kilobytes, cuantizacion INT3/INT4/INT8, y reproduccion determinista de resultados bajo semillas congeladas.

La ficha se basa unicamente en la model card y los metadatos publicos. El repositorio declara 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0,0 GB, lo que sugiere que los artefactos no estan alojados en el propio Hub o que la release esta incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (recurrente) en variantes de 4 a 288 unidades; una variante Supermix 4E x H96 (PICO2-OMEGA) |
| Parametros totales | No disponible de forma explicita; el artefacto mayor (PICO2-TITAN, GRU-288, FP32) ocupa 1.197.576 bytes serializados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo recurrente con estado oculto, no transformer) |
| Tipos de cuantizacion | INT3 compacto, INT4 compacto, INT4/INT8, FP32 (PICO2-TITAN) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Binario propietario `.pico2` y `.pico` v1 (cabecera binaria, escalas FP16 por fila, sesgos, pesos, padding y footer SHA-256 de 32 bytes) |

## Arquitectura y entrenamiento

La familia se compone de redes GRU de distinto tamano: GRU-4 (sub-1KB), GRU-8 (NANO), GRU-16 y GRU-28 (MICRO), GRU-27 y GRU-64 (CORE), GRU-160 (PRIME) y GRU-288 (TITAN, FP32). PICO2-OMEGA emplea una arquitectura "Supermix 4E x H96". Los pesos se serializan con escalas FP16 por fila y cuantizacion INT3/INT4/INT8, con footer SHA-256 para verificacion de integridad. El runtime de referencia es C99 freestanding (`runtime/c99/pico2_packed_runtime.c`), sin libc ni libm, y se declara equivalente a NumPy en 256/256 trazas de bucle cerrado con diferencia maxima de logits de 1,49e-7.

El entrenamiento combina reinforcement learning e imitation learning sobre mundos con recursos moviles, con semillas congeladas 2473000..2473255 (n=256). Se reporta reproduccion exacta del profesor PICO-1 (201/256 limpio, 187/256 con 5% de ruido) y del estudiante de 4.572 B de Gemini 4 Argon (141/256 limpio, 121/256 con ruido). Destacan dos innovaciones: PICO2-SENSE v2 (percepcion visual-odometrica que evita el colapso del filtro estatico) y plasticidad sensoriomotora auto-supervisada que recupera rendimiento tras permutaciones o rotaciones de acciones sin recompensa de tarea ni olvido catastrofico. La atribucion de procedencia se conserva en `research/PROVENANCE.json` (Kai Piper, Gemini 4 Argon, Gemini 4 Neon, GPT-6.2 Astra).

## Capacidades

- Control de agente en entornos de mundo simple (multi-world A-D y F) mediante politica recurrente.
- Aprendizaje por refuerzo e imitacion en linea (continual learning) con plasticidad sensoriomotora auto-supervisada.
- Percepcion adaptativa visual-odometrica (PICO2-SENSE v2) tolerante a ruido y a indicadores de accion corruptos.
- Recuperacion ante permutaciones de acciones (0,0% a 54,7%) y rotaciones de 90 grados (0,0% a 39,1%) sin recompensa de tarea.
- Inferencia en microcontroladores con presupuesto de RAM declarado (2.535 B a 15.200 B segun variante).
- Verificacion criptografica de pesos mediante SHA-256.
- No dispone de generacion de texto, codigo, matematicas, vision general, tool calling, agentes multi-paso ni capacidades multilingues en el sentido de un LLM.

## Casos de uso

- Control de robots de bajo coste en microcontroladores: la variante NANO (935 B, 2.535 B de RAM, 6,14 microsegundos por paso) permite ejecutar una politica recurrente en MCUs sin sistema operativo.
- Navegacion con odometria ruidosa: PICO2-SENSE v2 mantiene el rendimiento bajo corrupcion de indicadores de accion (20,3% a 52,3% con 25% de corrupcion), adecuado para robots con sensores degradados.
- Aprendizaje en linea tras cambios fisicos del robot: la plasticidad auto-supervisada recupera politica ante acciones permutadas o rotadas, util en reconfiguraciones de hardware sin reentrenamiento.
- Investigacion educativa en tiny-ml: los artefactos de 530 B a 13 KB permiten estudiar limites de capacidad y cuantizacion extrema en laboratorio.
- Sistemas empotrados con requisitos de verificacion: el footer SHA-256 y el runtime C99 sin dependencias facilitan la auditoria de integridad en despliegues criticos.
- Prototipado de agentes en simulacion multi-mundo: PICO2-OMEGA (33 KB) sirve como banco de pruebas para politicas Supermix antes de portarlas a hardware.
- Reproduccion cientifica: las semillas congeladas y el manifiesto permiten replicar resultados exactos en entornos de investigacion.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre 256 semillas congeladas (victorias limpias y con 5% de ruido):

| Artefacto | Bytes | Limpio (n=256) | 5% ruido + SENSE v2 | RAM C99 | Tiempo por paso |
|---|---:|---:|---:|---:|---:|
| pico2_sub512_v2 | 530 | 60 (23,4%) | 46 (18,0%) | — | — |
| pico2_nano_v2 | 935 | 66 (25,8%) | 46 (18,0%) | 2.535 B | 6,14 µs |
| pico2_micro2k5_v2 | 2.280 | 138 (53,9%) | 110 (43,0%) | 3.912 B | 9,42 µs |
| pico2_micro_mem_v2 | 4.766 | 159 (62,1%) | 150 (58,6%) | — | — |
| pico2_micro_v2 | 5.068 | 151 (59,0%) | 121 (47,3%) | — | — |
| pico2_core_v2 | 13.376 | 163 (63,7%) | 142 (55,5%) | 15.200 B | 36,69 µs |
| pico2_prime_v2 | 58.424 | 150 (58,6%) | 131 (51,2%) | — | — |
| pico2_omega | 33.008 | Multi-World A-D + F | — | — | — |
| pico2_titan | 1.197.576 | Profesor (cota superior) | — | — | — |

Hallazgos verificados adicionales: reproduccion identica de PICO-1 (201/256 limpio, 187/256 con ruido) y de Argon (141/256, 121/256); mejora de +11,33 pp sobre Argon en ruido con Holm p = 0,0241; SENSE v2 eleva el rendimiento limpio de 45,3% a 65,6% (+20,3 pp) y recupera +32,0 pp con 25% de acciones corruptas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo no requiere GPU. El mayor artefacto ocupa 1,2 MB en disco y el runtime declara presupuestos de RAM de 2.535 B a 15.200 B.
- GPU recomendadas: no aplica. El despliegue objetivo es CPU o microcontrolador.
- Cabe en cualquier GPU consumer y en practicamente cualquier MCU con al menos unos kilobytes de RAM libre.
- Opciones de despliegue: runtime C99 freestanding incluido (`runtime/c99/pico2_packed_runtime.c`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia declarada: 6,14 µs por paso (NANO), 9,42 µs por paso (MICRO) y 36,69 µs por paso (CORE) en el entorno de referencia del autor. El throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pico2-Prometheus (CORE) | 13.376 B | No aplica (recurrente) | 163/256 limpio, 142/256 con ruido | MIT | Hugging Face / GitHub |
| PICO-1 (profesor citado) | No disponible | No aplica | 201/256 limpio, 187/256 con ruido | No disponible | No disponible |
| Estudiante de Gemini 4 Argon | 4.572 B | No aplica | 141/256 limpio, 121/256 con ruido | No disponible | No disponible |
| Modelos tiny-ml genericos | Variable | No aplica | No comparable directamente | Variable | Variable |

La comparativa con LLM de proposito general no es aplicable: Pico2-Prometheus no procesa lenguaje ni tiene ventana de contexto. Las alternativas mas cercanas son los propios artefactos de la familia y los modelos de referencia citados en la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a prompts; su uso como LLM seria un error de categoria.
- El repositorio declara 0 descargas, 0 likes y 0,0 GB de tamano, lo que sugiere que los pesos pueden no estar efectivamente alojados en el Hub; conviene verificar el manifiesto antes de usarlo.
- Los resultados provienen exclusivamente del autor y de semillas congeladas; no se han publicado replicaciones independientes.
- El rendimiento en tareas de mundo simple (victorias sobre 256) no es trasladable a dominios reales sin validacion adicional.
- Riesgo de sobreajuste a los entornos A-D y F declarados; el comportamiento fuera de esa distribucion no esta documentado.
- No hay informacion sobre sesgos, alucinacion ni comportamiento multilingue porque el modelo no opera en esos dominios.
- La licencia MIT permite uso comercial, pero la ausencia de pesos verificables en el Hub limita la reproducibilidad practica.
- El soporte de la comunidad es nulo en el momento de la consulta; no hay issues, demos ni foro asociados.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/Pico2-Prometheus
- Repositorio GitHub: https://github.com/kai9987kai/Pico2-Prometheus
- Informe cientifico: https://github.com/kai9987kai/Pico2-Prometheus/blob/main/reports/PROMETHEUS_SCIENTIFIC_REPORT.md
- Manifiesto de modelos: https://github.com/kai9987kai/Pico2-Prometheus/blob/main/models/MANIFEST.json
- Runtime C99: https://github.com/kai9987kai/Pico2-Prometheus/blob/main/runtime/c99/pico2_packed_runtime.c
- Procedencia: https://github.com/kai9987kai/Pico2-Prometheus/blob/main/research/PROVENANCE.json
