# leoboy20/InterQuant-Pi05-LIBERO-2.5bit-Packed-Fused

## Resumen

InterQuant-Pi05-LIBERO-2.5bit-Packed-Fused es una version cuantizada a 2,5 bits nominales del modelo π₀.₅ (Pi05) de Physical Intelligence, especializado en vision-language-action (VLA) para manipulacion robotica en el benchmark LIBERO. El modelo ha sido modificado por el usuario leoboy20 mediante calibracion InterQuant y la representacion de pesos LiftQuant, con los coeficientes reordenados para el backend SM89 de NVIDIA (arquitecturas Ada Lovelace, como la RTX 4090). El bundle ocupa 1,85 GiB en disco e incluye el tokenizador, las estadisticas de normalizacion de LIBERO y un decodificador de referencia en Python.

El modelo parte del checkpoint oficial `pi05_libero` de OpenPI y cuantiza 455 proyecciones lineales repartidas entre el codificador visual (162), el backbone de lenguaje (126) y el experto de accion (167). Las embeddings, sesgos, transformadas aprendidas y escalas se almacenan por separado, y las claves y valores de atencion se mantienen en punto flotante. Segun la model card, alcanza un 96,85 % de exito agregado en LIBERO (1.937 de 2.000 episodios) ejecutando en una RTX 4090 D con el backend packed-fused.

La relevancia de esta ficha es doble: por un lado, muestra hasta donde se puede comprimir un VLA de ~790 millones de parametros sin perder demasiado rendimiento en tareas de manipulacion simulada; por otro, ilustra un formato de pesos propietario (`pi05-liftquant-sm89-v1`) que no es compatible con `from_pretrained` de Transformers y requiere un runtime especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en PaliGemma + experto de accion (flujo de difusion/denoising); backbone transformer con atencion en claves/valores en punto flotante |
| Parametros totales | 789.994.189 (~790 M) segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits nominales en 455 proyecciones lineales (codificador visual, backbone de lenguaje y experto de accion); embeddings, sesgos, transformadas y escalas en almacenamiento separado |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma Terms of Use, incluida la seccion 3.2 y la Gemma Prohibited Use Policy); el decodificador de referencia es Apache-2.0 |
| Formato de pesos | safetensors con layout propietario `pi05-liftquant-sm89-v1`; `bundle.json` describe cada proyeccion; no compatible con `from_pretrained` estandar |

Datos adicionales: tamano del repositorio 2,0 GB (bundle en disco 1,85 GiB); pipeline declarado `robotics`; creado y actualizado el 17 de diciembre de 2026; 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo deriva del checkpoint `pi05_libero` de OpenPI (Physical Intelligence), que combina un backbone de vision-lenguaje tipo PaliGemma con un experto de accion que genera trayectorias mediante denoising iterativo. En la inferencia descrita por el autor, la politica genera diez acciones con diez pasos de denoising y replanifica cada cinco acciones. El autor ha eliminado la cabeza de vocabulario del experto, que no se usa en inferencia de acciones, y ha reordenado los coeficientes cuantizados para adaptarse al backend SM89.

La cuantizacion aplica 2,5 bits nominales a 455 proyecciones lineales: 162 en el codificador visual, 126 en el backbone de lenguaje y 167 en el experto de accion. El proceso de calibracion muestreo 320 observaciones de 80 demostraciones de entrenamiento que cubren las mismas 40 tareas del benchmark. Un hook de captura retuvo la ultima llamada de camara, una imagen enmascarada a cero, durante la calibracion de vision. La evaluacion utilizo las vistas de escena real y de muneca del simulador. No se dispone de informacion sobre el numero de tokens de entrenamiento original ni sobre el uso de RLHF/DPO en el checkpoint base.

El bundle incluye un decodificador de referencia en Python (`decode.py`) que expande los pesos en memoria de host; el autor advierte de que sus operaciones en punto flotante pueden producir acciones distintas a las del backend fused. La evaluacion reportada se ejecuto con PyTorch 2.8.0+cu128, pasos de prefijo y denoising compilados y CUDA graph.

## Capacidades

- Generacion de acciones roboticas en tareas de manipulacion simulada del benchmark LIBERO (Spatial, Object, Goal y Long/LIBERO-10).
- Percepcion visual a partir de dos vistas de camara (escena y muneca) combinadas con instrucciones en lenguaje natural.
- Razonamiento visuo-lenguaje-action de extremo a extremo: el modelo recibe observaciones e instrucciones y emite trayectorias de accion.
- Planificacion con denoising iterativo (diez pasos) y replanificacion cada cinco acciones.
- Ejecucion especializada en GPUs NVIDIA SM89 (Ada Lovelace) mediante kernels CUDA propios del repositorio InterQuant.
- Decodificacion de pesos en CPU para inspeccion y reconstruccion de proyecciones individuales.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Evaluacion de manipulacion robotica en simulacion: el modelo se ejecuta sobre el benchmark LIBERO con el script `evaluate.py` de InterQuant (`--bundle PATH --packed-fused`) en una GPU SM89, lo que permite reproducir el 96,85 % de exito reportado y comparar variantes de cuantizacion (2, 2,5, 3 y 4 bits).
- Despliegue en hardware de consumo para investigacion en robotica: con 1,85 GiB en disco y cuantizacion de 2,5 bits, la politica cabe en una RTX 4090 y deja margen de VRAM para el simulador o para el resto del pipeline, algo inviable con el checkpoint denso.
- Estudio de compresion extrema de modelos VLA: investigadores que analicen el impacto de la cuantizacion sub-3-bit pueden usar este bundle junto con las variantes 2, 3 y 4 bits de la misma serie para trazar curvas de rendimiento frente a bits por peso.
- Inspeccion y analisis de representaciones de pesos: el decodificador de referencia (`decode.py`) permite reconstruir proyecciones concretas (por ejemplo, `k_proj` de la capa 0 del modelo de lenguaje) en CPU para estudiar la distribucion de coeficientes empaquetados.
- Integracion en pipelines de evaluacion offline: el bundle incluye tokenizador y estadisticas de normalizacion de LIBERO, de modo que un equipo puede montar un banco de pruebas reproducible sin depender del checkpoint original en Google Cloud Storage.
- Docencia y formacion en cuantizacion de modelos: el layout `pi05-liftquant-sm89-v1`, documentado en `bundle.json`, sirve como ejemplo practico de formatos empaquetados con transformadas aprendidas y escalas separadas.
- Prototipado de politicas de manipulacion en entornos simulados antes de portar a robot real: aunque los resultados solo cubren simulacion, el modelo puede servir como punto de partida para validar tareas LIBERO antes de invertir en el checkpoint denso.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark LIBERO (cada suite contiene 10 tareas con 50 estados iniciales por tarea):

| Suite | Exitos | Tasa de exito |
|---|---:|---:|
| Spatial | 493 / 500 | 98,60 % |
| Object | 498 / 500 | 99,60 % |
| Goal | 482 / 500 | 96,40 % |
| Long (LIBERO-10) | 464 / 500 | 92,80 % |
| **Global** | **1.937 / 2.000** | **96,85 %** |

El intervalo de confianza al 95 % para el exito global es 94,50-98,75 %, estimado con 10.000 muestras bootstrap estratificadas por suite (semilla 20261201). El autor advierte de que estos resultados corresponden a los pesos publicados y a la ruta de ejecucion fused, y deben reportarse por separado de los resultados con recalibracion de dos vistas e inferencia densa. No se han publicado resultados de benchmarks en la informacion disponible para comparar con el checkpoint denso original ni con otras variantes de cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el bundle en disco ocupa 1,85 GiB y el autor indica que el pico de memoria GPU depende del runtime. Con pesos de 2,5 bits y activaciones en punto flotante, se espera que quepa holgadamente en GPUs de 24 GB, pero no se ha publicado una cifra concreta.
- GPU recomendadas: NVIDIA RTX 4090 D (SM89) es la GPU usada en la evaluacion reportada; cualquier GPU SM89 (serie RTX 40) es el objetivo del backend packed-fused.
- Cabe en GPU de consumo: si, en GPUs Ada Lovelace (RTX 4090 y familia); no se documenta compatibilidad con GPUs anteriores (Ampere, Turing) para el backend fused.
- Opciones de despliegue: el backend packed-fused pertenece al repositorio InterQuant (kernels CUDA propios); para inferencia densa en PyTorch se requiere OpenPI en el commit `215abfb` con sus dependencias PyTorch y el overlay `transformers_replace` para Transformers 4.53.2. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La evaluacion uso PyTorch 2.8.0+cu128 con pasos compilados y CUDA graph, pero no se publican cifras de latencia ni de acciones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InterQuant-Pi05-LIBERO-2.5bit-Packed-Fused | ~790 M | no disponible | 96,85 % global (1.937/2.000) | gemma | Hugging Face, bundle 1,85 GiB |
| InterQuant-Pi05-LIBERO-2bit-Packed-Fused | no disponible | no disponible | no disponible en esta ficha | gemma | Hugging Face (misma serie) |
| InterQuant-Pi05-LIBERO-3bit-Packed-Fused | no disponible | no disponible | no disponible en esta ficha | gemma | Hugging Face (misma serie) |
| InterQuant-Pi05-LIBERO-4bit-Packed-Fused | no disponible | no disponible | no disponible en esta ficha | gemma | Hugging Face (misma serie) |
| OpenPI π₀.₅ LIBERO (checkpoint base denso) | no disponible | no disponible | no disponible en esta ficha | no disponible | OpenPI / GCS (`gs://openpi-assets/checkpoints/pi05_libero/`) |

No se dispone de datos de benchmarks de las variantes 2, 3 y 4 bits ni del checkpoint denso en la informacion proporcionada, por lo que no es posible cuantificar la perdida de rendimiento frente a ellos.

## Limitaciones y advertencias

- Los resultados cubren exclusivamente manipulacion simulada en LIBERO; no hay evidencia publicada de transferencia a robot real.
- El layout de pesos `pi05-liftquant-sm89-v1` no es interpretable por un cargador estandar de Transformers (`from_pretrained`); requiere el decodificador de referencia o el runtime InterQuant.
- El decodificador de referencia en CPU puede producir acciones distintas a las del backend fused por diferencias en operaciones de punto flotante; las cifras reportadas solo aplican a la ruta fused.
- El backend packed-fused esta especializado en GPUs SM89; en otras arquitecturas no se garantiza funcionamiento ni rendimiento.
- La calibracion de vision retuvo una imagen enmascarada a cero como ultima llamada de camara, lo que puede introducir sesgos en la calibracion de las proyecciones visuales.
- La licencia Gemma impone restricciones de uso comercial y de redistribucion (seccion 3.2 de los Gemma Terms of Use y Gemma Prohibited Use Policy); es necesario revisar `LICENSE`, `prohibited-use.md` y `Notice` antes de cualquier despliegue.
- El modelo solo declara soporte de ingles; no se documenta comportamiento multilingue.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos para esta variante cuantizada; al derivar de un VLA, los errores se manifiestan como acciones incorrectas mas que como texto alucinado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (17 de diciembre de 2026), por lo que no existe validacion independiente de la comunidad.
- No se dispone de informacion sobre longitud de contexto, regimen de entrenamiento (RLHF/DPO) ni datos de latencia, lo que limita la evaluacion de su idoneidad para produccion en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-2.5bit-Packed-Fused
- Variante 2-bit: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-2bit-Packed-Fused
- Variante 3-bit: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-3bit-Packed-Fused
- Variante 4-bit: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-4bit-Packed-Fused
- OpenPI (commit referenciado): https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479
- Ejemplo LIBERO de OpenPI: https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479/examples/libero
- LiftQuant: https://github.com/Heliulu/LiftQuant
- Checkpoint base π₀.₅ LIBERO: `gs://openpi-assets/checkpoints/pi05_libero/` (Google Cloud Storage, referenciado en la model card)
- Repositorio InterQuant (kernels CUDA): no disponible como enlace en la informacion proporcionada
