# leoboy20/InterQuant-Pi05-LIBERO-3bit-Packed-Fused

## Resumen

InterQuant-Pi05-LIBERO-3bit-Packed-Fused es una politica de vision-language-action (VLA) cuantizada a 3 bits nominales, derivada del checkpoint OpenPI π₀.₅ LIBERO de Physical Intelligence. La desarrolla el usuario leoboy20 aplicando su metodo InterQuant junto con la representacion de pesos LiftQuant sobre el modelo original, con el objetivo de reducir el peso de despliegue a 2,01 GiB y ejecutar inferencia de robotica en GPUs de consumo con arquitectura SM89 (RTX 4090 D).

El modelo resuelve el problema de desplegar una politica de manipulacion de 841 millones de parametros en hardware asequible sin perder precision operativa: segun la model card, completa 1.953 de 2.000 episodios del benchmark LIBERO (97,65 % de exito) con el backend packed-fused. La cuantizacion afecta a 455 proyecciones lineales repartidas entre el codificador visual (162), el backbone de lenguaje (126) y el experto de acciones (167), manteniendo claves y valores de atencion en coma flotante.

Es relevante ahora porque demuestra que una politica VLA de referencia puede comprimirse agresivamente y seguir siendo competitiva en tareas simuladas de manipulacion, aunque el formato de pesos es propietario (`pi05-liftquant-sm89-v1`) y no es cargable con un `from_pretrained` estandar de Transformers, lo que limita su adopcion fuera del ecosistema InterQuant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π₀.₅: codificador visual PaliGemma, backbone de lenguaje y experto de acciones |
| Parametros totales | 841.266.221 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits nominales en 455 proyecciones lineales; embeddings, biases, transformadas aprendidas y escalas en almacenamiento separado; keys y values de atencion en coma flotante |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use, seccion 3.2 y Gemma Prohibited Use Policy); decoder de referencia bajo Apache-2.0 |
| Formato de pesos | safetensors con layout propietario `pi05-liftquant-sm89-v1` (`model.safetensors` + `bundle.json`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint OpenPI π₀.₅ LIBERO (`gs://openpi-assets/checkpoints/pi05_libero/`), una politica VLA que combina un codificador visual PaliGemma, un backbone de lenguaje y un experto de acciones que genera trayectorias mediante difusion con pasos de denoising. InterQuant aplica cuantizacion a 455 proyecciones lineales: 162 en el codificador visual, 126 en el backbone de lenguaje y 167 en el experto de acciones. La representacion LiftQuant almacena los coeficientes empaquetados junto con transformadas aprendidas y escalas, y los coeficientes se reordenaron especificamente para SM89. Tambien se elimino la cabeza de vocabulario del experto, que la inferencia de acciones no utiliza.

No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset original de π₀.₅. La calibracion de InterQuant se realizo con 320 observaciones muestreadas de 80 demostraciones de entrenamiento que cubren las mismas 40 tareas del benchmark; durante la calibracion de vision se retuvo la ultima llamada de camara, una imagen enmascarada a cero. La evaluacion reportada usa vistas de escena real y de muneca del simulador, y corresponde a los pesos publicados y a la ruta de ejecucion fused, no a recalibraciones con dos vistas ni a inferencia densa.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones visuales y de lenguaje (vision-language-action).
- Planificacion de trayectorias mediante denoising: genera diez acciones con diez pasos de denoising y replanifica cada cinco acciones.
- Ejecucion en el benchmark LIBERO en sus cuatro suites: Spatial, Object, Goal y Long (LIBERO-10).
- Soporte de inferencia acelerada con kernels CUDA fused especificos para SM89 y CUDA graphs.
- Decodificacion de referencia en CPU para inspeccion y expansion de pesos a PyTorch denso.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de politicas VLA en simulacion: el modelo se ejecuta con el `evaluate.py` de InterQuant apuntando al directorio descargado con `--bundle PATH --packed-fused` en una GPU SM89, lo que permite reproducir los resultados de LIBERO sin reentrenar.
- Despliegue de manipulacion en GPU de consumo: con 2,01 GiB de archivos en disco y cuantizacion de 3 bits, cabe en una RTX 4090 D y permite correr la politica completa en una unica GPU de escritorio.
- Investigacion en cuantizacion de modelos roboticos: sirve como referencia para comparar 2, 2,5, 3 y 4 bits de la misma serie y medir el impacto de la compresion en la tasa de exito.
- Inspeccion y analisis de pesos: el script `decode.py` reconstruye proyecciones individuales (por ejemplo, `k_proj` de la capa 0, con forma 256x2048) desde el archivo empaquetado, util para estudiar el esquema LiftQuant.
- Integracion en pipelines de OpenPI: cargando el modelo denso con `load_model(".")` y las transformadas `pi05_libero` y `norm_stats.json`, se puede conectar a flujos de evaluacion o entrenamiento existentes.
- Prototipado de tareas de manipulacion en laboratorio: al mantener las estadisticas de normalizacion de LIBERO y el tokenizador, el bundle es autocontenido para experimentos con las 40 tareas del benchmark.
- Benchmarking de backends de inferencia: la comparacion entre el decoder de referencia en CPU y el backend fused en GPU permite medir discrepancias numericas y latencia en acciones generadas.

## Benchmarks y rendimiento

| Suite | Exitos | Tasa de exito |
|---|---:|---:|
| Spatial | 497 / 500 | 99,40 % |
| Object | 496 / 500 | 99,20 % |
| Goal | 490 / 500 | 98,00 % |
| Long (LIBERO-10) | 470 / 500 | 94,00 % |
| Total | 1.953 / 2.000 | 97,65 % |

Cada suite contiene 10 tareas con 50 estados iniciales por tarea. El intervalo de confianza al 95 % para el exito global es 95,70-99,00 %, estimado con 10.000 muestras bootstrap estratificadas por suite (semilla 20261201). Estos resultados corresponden a los pesos publicados y a la ruta fused en una RTX 4090 D con PyTorch 2.8.0+cu128, pasos de prefijo y denoising compilados y CUDA graph. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card indica que el pico de memoria GPU depende del runtime y que los 2,01 GiB cubren solo los archivos de despliegue en disco.
- GPU recomendadas: NVIDIA RTX 4090 D (SM89), unica GPU sobre la que se reportan resultados; los kernels CUDA fused requieren arquitectura SM89.
- Cabe en GPU de consumo: si, al menos en RTX 4090 D segun la evaluacion reportada.
- Opciones de despliegue: backend packed-fused de InterQuant (repositorio de codigo separado); decoder de referencia en CPU con PyTorch, NumPy y safetensors; carga densa con OpenPI en el commit `215abfb` y el overlay `transformers_replace` para Transformers 4.53.2. No es compatible con un `from_pretrained` estandar de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InterQuant-Pi05-LIBERO-3bit-Packed-Fused | 841.266.221 | no disponible | 97,65 % (1.953/2.000) | gemma | Hugging Face, layout propietario |
| InterQuant-Pi05-LIBERO-2bit-Packed-Fused | no disponible | no disponible | no disponible | gemma | Hugging Face |
| InterQuant-Pi05-LIBERO-2.5bit-Packed-Fused | no disponible | no disponible | no disponible | gemma | Hugging Face |
| InterQuant-Pi05-LIBERO-4bit-Packed-Fused | no disponible | no disponible | no disponible | gemma | Hugging Face |
| OpenPI π₀.₅ LIBERO (original) | no disponible | no disponible | no disponible | no disponible | checkpoint en `gs://openpi-assets/checkpoints/pi05_libero/` |

Las variantes de 2, 2,5 y 4 bits de la misma serie se enlazan desde la model card, pero no se proporcionan sus tasas de exito ni sus tamanos en la informacion disponible. Tampoco se dispone de resultados de benchmarks del checkpoint original de π₀.₅ LIBERO para comparar directamente.

## Limitaciones y advertencias

- Los resultados cubren exclusivamente manipulacion simulada en LIBERO; no hay evidencia de transferencia a robots reales.
- El layout `pi05-liftquant-sm89-v1` no se puede interpretar con un loader estandar de Transformers; requiere `bundle.json`, `decode.py` o el repositorio InterQuant.
- El decoder de referencia expande los pesos en memoria host y sus operaciones en coma flotante pueden producir acciones distintas a las del backend fused; la evaluacion reportada solo aplica a la ruta fused.
- Los kernels CUDA fused pertenecen a un repositorio separado y requieren GPU SM89, lo que restringe el hardware compatible.
- La calibracion de vision retuvo una imagen enmascarada a cero como ultima llamada de camara, lo que puede afectar a la generalizacion fuera de las condiciones de evaluacion.
- Los resultados no cubren recalibracion con dos vistas ni inferencia densa, y deben reportarse por separado.
- La licencia Gemma impone restricciones de uso y redistribucion (seccion 3.2 y Politica de Usos Prohibidos); es necesario revisar los terminos antes de uso comercial.
- El modelo solo declara soporte de ingles.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin historial de validacion por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-3bit-Packed-Fused
- Variante 2-bit: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-2bit-Packed-Fused
- Variante 2.5-bit: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-2.5bit-Packed-Fused
- Variante 4-bit: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-4bit-Packed-Fused
- OpenPI (commit de referencia): https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479
- Ejemplo LIBERO de OpenPI: https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479/examples/libero
- LiftQuant: https://github.com/Heliulu/LiftQuant
