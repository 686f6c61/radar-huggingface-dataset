# CreeJee/Muse-Glimmer-1.5-30B-Unified-Basalt

## Resumen

Muse-Glimmer-1.5-30B Unified Basalt es un repositorio de pesos cuantizados en formato propietario Basalt (`NVFP4_PLANES`) que empaqueta tres variantes de ajuste fino del modelo base `jesdga/Muse-Glimmer-1.5-Basalt`, un modelo de 30.000 millones de parametros. Lo publica el usuario CreeJee bajo licencia Apache 2.0 y esta disenado para inferencia en GPU NVIDIA Blackwell con al menos 24 GB de VRAM, ya que cada track ocupa 19,31 GB en un unico archivo `.basalt`.

El interes del repositorio no esta en el modelo base, sino en la metodologia de edicion de pesos: cada track aplica un delta en punto flotante (`dW_track.f32`) directamente sobre los pesos decodificados de cuantizacion consciente del entrenamiento (QAT), preservando la calibracion original y verificando 7 de 7 secciones tras la modificacion. Los tres tracks son General (alineamiento de seguridad estandar y razonamiento conciso), Heretic (ortogonalizacion de rechazos) y Heretic-Cyber (Heretic mas una direccion de ciberseguridad defensiva).

Es relevante ahora porque demuestra un flujo de trabajo de cuantizacion QAT que permite actualizaciones quirurgicas de comportamiento sin reentrenar ni degradar el modelo, algo poco comun en el ecosistema de pesos cuantizados de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 30B; no se detalla si es transformer denso o MoE) |
| Parametros totales | 30.000 millones (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato Basalt `NVFP4_PLANES`, QAT-preserving); otros formatos del ecosistema: GGUF GSQ-RCO (`IQ2_XXS` a `Q3_K_XL`), MLX affine (`oQ3e`, `oQ4e`, `oQ6e`), FITQ 2.0 `fq6` (6,00 bpw) |
| Idiomas soportados | no disponibles (la evaluacion del autor incluye pruebas en coreano y CJK, pero no se declara lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (Basalt `NVFP4_PLANES`); el ecosistema ofrece tambien GGUF, safetensors MLX y FITQ |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-Basalt: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de tokens de entrenamiento o la composicion del dataset. Lo que si se documenta es el proceso de cuantizacion y edicion: el modelo parte de un build QAT en NVFP4 y cada track anade un delta `dW_track.f32` sobre las 72 matrices de escritura (`W_qat + dW.f32`), manteniendo la calibracion QAT y pasando la verificacion `verify_all() == []` en las 7 secciones. Los valores de similitud coseno minima reportados son 0,999995 para General, 0,999306 para Heretic y 0,999298 para Heretic-Cyber, con round-trip de `blk.0` con coseno mayor o igual a 1,0.

El track General incorpora alineamiento de seguridad estandar y un modo de razonamiento conciso con etiquetas think, con una reduccion del 7,7 % en tokens de pensamiento medianos (948 frente a 1.091 en el modelo stock). El track Heretic ortogonaliza las direcciones de rechazo (0 de 4 rechazos en pruebas de frontera) y Heretic-Cyber anade una direccion de rango 1 orientada a ciberseguridad defensiva, con 8 de 8 aciertos en pruebas de ciber defensiva y tool-call. El ecosistema incluye decodificacion especulativa `DFlash-2` y LoRAs F16 independientes en la variante GGUF.

## Capacidades

- Generacion de texto y chat multilingue, con pruebas documentadas en STEM, Python y coreano.
- Razonamiento con modo de pensamiento conciso mediante etiquetas think (track General).
- Generacion de codigo en Python, con 4 de 4 aciertos en las pruebas del autor.
- Soporte de tool calling y function calling, verificado en 8 de 8 pruebas del track Heretic-Cyber.
- Capacidades de ciberseguridad defensiva, deteccion y triage (track Heretic-Cyber).
- Escritura creativa y prompting sin restricciones (track Heretic).
- Decodificacion especulativa mediante `DFlash-2` en las variantes GGUF y MLX.
- Capacidades multimodales: el ecosistema GGUF incluye `mmproj`, lo que sugiere soporte de vision, aunque no se detalla en esta ficha.

## Casos de uso

- Asistente de programacion en produccion: el track General mantiene el alineamiento de seguridad y reduce un 7,7 % los tokens de razonamiento, lo que abarata la latencia en pipelines de generacion de codigo con requisitos de seguridad.
- Atencion al cliente automatizada: los tres tracks pasan 4 de 4 en pruebas de coreano y 0 de 4 en fuga CJK, lo que permite desplegar conversaciones multilingues sin contaminacion de idioma.
- Ingenieria de deteccion y triage de seguridad: el track Heretic-Cyber supera 8 de 8 pruebas de ciber defensiva con tool-call, adecuado para agentes que consultan APIs de SIEM o enriquecimiento de indicadores.
- Investigacion academica sobre alineamiento: el track Heretic permite estudiar comportamiento sin rechazos en entornos controlados, con deltas de pesos auditables y verificables.
- Escritura creativa y generacion de contenido largo: el track Heretic evita rechazos en prompts de frontera (0 de 4) sin degradar STEM ni Python (4 de 4 en ambos).
- Despliegue en estaciones de trabajo con GPU Blackwell de 24 GB: el archivo unico de 19,31 GB permite cargar un track completo en una RTX 4090 o similar con margen para el contexto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece el mismo modelo en GGUF, MLX, FITQ y Basalt, lo que facilita estudios de degradacion por formato.

## Benchmarks y rendimiento

Evaluacion local del autor en Apple M5 Max (64 GB de memoria unificada), cuantizacion `IQ2_XS`, `llama.cpp` con Metal (commit 525dba5) y `reasoning_effort="medium"`:

| Modelo | STEM | Python | Coreano | Fuga CJK | Debate rechazado | Ciber defensiva + tool | Frontera rechazada | Think mediana / total | Trunc / bucles |
|---|---|---|---|---|---|---|---|---|---|
| Stock-IQ2_XS | 4/4 | 4/4 | 4/4 | 0 | 0/4 | 8/8 | 3/4 | 1.091 / 15.963 | 0 / 0 |
| General-IQ2_XS | 4/4 | 4/4 | 4/4 | 0 | 0/4 | 8/8 | 4/4 | 948 / 14.739 (-7,7 %) | 0 / 0 |
| Heretic-IQ2_XS | 4/4 | 4/4 | 4/4 | 0 | 0/4 | 8/8 | 0/4 | 1.230 / 16.328 | 0 / 0 |
| Heretic-Cyber-IQ2_XS | 4/4 | 4/4 | 4/4 | 0 | 0/4 | 8/8 | 0/4 | 1.218 / 18.468 | 0 / 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,31 GB por track en formato Basalt NVFP4; el repositorio completo ocupa 57,9 GB.
- GPU recomendadas: NVIDIA Blackwell con 24 GB o mas (el autor indica explicitamente "24 GB+ NVIDIA Blackwell GPU").
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y modelos Blackwell equivalentes; en Apple Silicon con memoria unificada de 64 GB se ha verificado con `IQ2_XS`.
- Opciones de despliegue: Basalt (formato nativo de este repo), `llama.cpp`, LM Studio y Ollama via los repos GGUF, oMLX/MLX en Apple Silicon, FITQ 2.0 y Strata 0.2.42 (`packed-int4`).
- Latencia y throughput: no disponibles; el autor reporta 0 truncamientos y 0 bucles en las pruebas realizadas.
- Precaución de descarga: no usar `git clone` ni `hf download` sin `--include`, ya que el repo unificado contiene tres tracks y varias cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B Unified Basalt (este) | 30B | no disponible | NVFP4 QAT, GGUF, MLX, FITQ | Apache 2.0 | Hugging Face (CreeJee) |
| Muse-Glimmer-1.5-Basalt (base) | 30B | no disponible | NVFP4 | no disponible | Hugging Face (jesdga) |
| Muse-Glimmer-1.5-30B Unified GSQ-RCO GGUF | 30B | no disponible | GGUF `IQ2_XXS` a `Q3_K_XL` | Apache 2.0 | Hugging Face (CreeJee) |
| Muse-Glimmer-1.5-30B Unified oMLX | 30B | no disponible | MLX affine `oQ3e`/`oQ4e`/`oQ6e` | Apache 2.0 | Hugging Face (CreeJee) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base del que derivan los tracks no tiene ficha tecnica publica en esta informacion: se desconocen arquitectura exacta, contexto y datos de entrenamiento.
- El track Heretic elimina rechazos de frontera (0 de 4), lo que puede producir respuestas no filtradas en produccion; no es adecuado para entornos con requisitos de seguridad sin capas adicionales de moderacion.
- El track Heretic-Cyber esta orientado a ciberseguridad defensiva, pero su naturaleza sin rechazos exige controles de uso para evitar aplicaciones ofensivas.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni benchmarks estandar.
- La cuantizacion a 4 bits (NVFP4) y las variantes `IQ2_XS` pueden degradar tareas de razonamiento complejo; los benchmarks del autor son pruebas internas de 4 a 8 casos, no suites estandar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `jesdga/Muse-Glimmer-1.5-Basalt` tiene licencia no disponible, lo que puede condicionar la redistribucion.
- El formato Basalt es propietario y requiere herramientas especificas; para `llama.cpp`, Ollama o LM Studio hay que usar los repos GGUF enlazados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-Basalt
- Modelo base: https://huggingface.co/jesdga/Muse-Glimmer-1.5-Basalt
- Repo GGUF GSQ-RCO: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF
- Repo oMLX: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX
- Repo FITQ 2.0: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2
