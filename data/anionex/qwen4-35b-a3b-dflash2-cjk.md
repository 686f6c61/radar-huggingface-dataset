# anionex/Qwen4-35B-A3B-DFlash2-CJK

## Resumen

Qwen4-35B-A3B-DFlash2-CJK es un modelo borrador (draft model) de decodificacion especulativa, no un modelo generativo autonomo. Lo desarrolla el usuario anionex como un ajuste fino (finetune) del borrador incoai/Qwen4-35B-A3B-DFlash2, que a su vez sirve de acelerador para el modelo principal Qwen4-35B-A3B. Su funcion es proponer varios tokenes futuros que el modelo grande verifica en paralelo, reduciendo el numero de pasos de verificacion necesarios para completar una respuesta.

El modelo tiene 395 millones de parametros en BF16 (unos 790 MB de pesos) y propone bloques de siete tokenes por paso. El ajuste se ha orientado a mejorar la decodificacion en chino, japones y coreano (CJK), manteniendo un rendimiento razonable en ingles y codigo. Segun la model card, sobre una misma GPU RTX PRO 6000 Blackwell con el modelo principal Qwen4-35B-A3B en NVFP4, alcanza 187,74 token/s de extremo a extremo en chino, un 4,55% mas que el DFlash2 original.

La relevancia es practica: no mejora la calidad del modelo grande, sino su velocidad de servicio. Un borrador mas preciso en CJK implica menos verificaciones por respuesta y, por tanto, menor coste de inferencia en despliegues multilingues con SGLang. La licencia Apache 2.0 y la publicacion de todo el material de reproduccion lo hacen util para equipos que quieran medir o adaptar decodificacion especulativa en sus propias pilas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa (DFlash2), basado en transformer, inicializado desde incoai/Qwen4-35B-A3B-DFlash2 |
| Parametros totales | 395.158.784 (395M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K en la configuracion de evaluacion; contexto nativo no disponible |
| Tipos de cuantizacion | Pesos publicados en BF16; el modelo principal asociado se usa en NVFP4 y existe una variante Hybrid Q4 para Mac |
| Idiomas soportados | zh, ja, ko, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, SHA-256 0cce53cb7f633002eee65e2b2c382606040ce8eb29442c84b335adb34281bf9f) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DFlash2 de decodificacion especulativa: un borrador ligero que propone un bloque de siete tokenes candidatos y el modelo principal congelado los verifica en paralelo. El borrador hereda la estructura del modelo base de IncoAI y se inicializa desde el, por lo que no se entrena desde cero. El modelo principal utilizado en las mediciones es Qwen4-35B-A3B en NVFP4, que aporta las tablas de embedding, la proyeccion de salida y cinco flujos de caracteristicas; el borrador solo anade la cabeza de prediccion.

El entrenamiento se realizo capturando estados del profesor sobre la ruta real de verificacion y colocando puntos de prediccion adyacentes dentro de una misma ventana de entrenamiento, de modo que el modelo estima directamente cuantas verificaciones requiere completar un tramo de respuesta. El ajuste se centro en CJK. La model card documenta 81 tensores reexportados desde el checkpoint de entrenamiento con coincidencia bit a bit, y publica recetas de reproduccion, ablaciones tempranas y auditorias de muestreo. No se detalla el volumen de tokenes de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de propuestas de tokenes para decodificacion especulativa: propone bloques de siete tokenes que el modelo principal verifica en paralelo.
- Aceleracion de inferencia en chino, japones y coreano, con mejora medida del 4,55% en chino frente al DFlash2 original.
- Rendimiento mantenido en ingles (+0,68%) y codigo (+1,31%) respecto al borrador original, aunque con intervalos de confianza que cruzan cero.
- Integracion con SGLang mediante parches de compatibilidad documentados y versionados.
- Compatibilidad con el modelo principal Qwen4-35B-A3B en NVFP4 y con una variante Hybrid Q4 para Apple Silicon (Mac M5 Pro).
- No es un modelo de chat ni de razonamiento autonomo: no responde peticiones por si mismo, solo acelera al modelo principal.
- No soporta tool calling, agentes ni vision por si mismo; esas capacidades dependen del modelo principal.

## Casos de uso

- Servicio de chat multilingue en produccion: desplegar Qwen4-35B-A3B con este borrador en SGLang para reducir el numero de verificaciones por respuesta en conversaciones en chino, japones y coreano, donde la ganancia medida es mayor.
- Reduccion de coste de inferencia en GPU: al pasar de 13.712 a 12.948 verificaciones en 300 peticiones chinas, se reduce el trabajo del modelo grande y, con ello, el coste por token servido en entornos con alta concurrencia.
- Traduccion y generacion de contenido CJK: usar el borrador para acelerar tareas de redaccion y traduccion en zh/ja/ko, donde la tasa de aceptacion del borrador es mas alta.
- Despliegue en estaciones de trabajo con GPU Blackwell: servir el modelo principal en NVFP4 junto con este borrador en una RTX PRO 6000 para obtener 187,74 token/s en chino con 32K de contexto.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: emplear el paquete de reproduccion y los resultados emparejados publicados para medir alternativas (MTP nativo, RadixArk, IncoAI, TC-v1) bajo la misma configuracion.
- Investigacion sobre sesgos del borrador en CJK: reutilizar las auditorias de muestreo y los controles de prefijo fijo para estudiar por que el borrador falla en el primer token en chino y como mejorar la aceptacion.
- Prototipado en Apple Silicon: probar la variante Hybrid Q4 en Mac M5 Pro para cargas cortas en chino, teniendo en cuenta que en ese escenario el borrador rinde por debajo del MTP nativo (28,70 frente a 33,84 token/s).

## Benchmarks y rendimiento

Resultados de la model card en chino, misma GPU RTX PRO 6000 Blackwell, modelo principal Qwen4-35B-A3B NVFP4, SGLang, 32K de contexto, generacion greedy, maximo 128 tokenes de salida, sin reutilizacion de prefijo:

| Modo | Token/s extremo a extremo | AL por ronda | Tasa de aceptacion |
|---|---:|---:|---:|
| Sin borrador | 129,33 | — | — |
| MTP nativo | 179,73 | 2,545 | 51,66% |
| RadixArk DFlash2 | 179,57 | 2,736 | 25,00% |
| IncoAI DFlash2 | 179,46 | 2,737 | 25,00% |
| TC-v1 | 180,11 | 2,762 | 25,40% |
| DFlash2-CJK | 187,74 | 2,901 | 27,40% |

Datos adicionales publicados:

| Metrica | Valor |
|---|---|
| Verificaciones en 300 peticiones chinas (original / nuevo) | 13.712 / 12.948 (764 menos) |
| Tasa de acierto en primer token (original / nuevo) | 59,04% / 61,00% |
| Caracteres chinos por segundo en 91 preguntas (original / nuevo) | 145,16 / 151,68 |
| Mejora relativa en chino frente a IncoAI | +4,61% |
| Mejora relativa en japones / coreano / ingles / codigo | +4,76% / +3,52% / +0,68% / +1,31% |
| Control Tokspur (no incluido en el intervalo conjunto) | 178,11 token/s |
| FLORES-200 continuacion en chino simplificado | 125,56 token/s (sin borrador: 138,20) |
| Mac M5 Pro Hybrid Q4, chino corto | 28,70 token/s (MTP nativo: 33,84) |

El intervalo de confianza conjunto al 95% para las diez comparaciones en chino es de +0,31% a +8,31%. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) porque el modelo no genera respuestas de forma autonoma.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 790 MB en BF16; el modelo principal Qwen4-35B-A3B debe alojarse por separado (NVFP4 en las mediciones de referencia).
- GPU de referencia: RTX PRO 6000 Blackwell con CUDA 13, Linux x86-64, Python 3.12 y uv.
- GPU consumer: el borrador en si cabe en cualquier GPU con 1 GB libre, pero el modelo principal de 35B en NVFP4 condiciona el requisito total; no se documenta un despliegue completo en GPU consumer de gama media.
- Apple Silicon: existe una variante Hybrid Q4 probada en Mac M5 Pro, con rendimiento inferior al MTP nativo en chino corto.
- Opciones de despliegue: SGLang con los parches de compatibilidad del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 187,74 token/s en chino en la configuracion de referencia; 151,68 caracteres chinos por segundo en el subconjunto de 91 preguntas; 125,56 token/s en FLORES-200 chino simplificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Token/s en chino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2-CJK (este) | 395M | 32K en evaluacion | 187,74 | Apache 2.0 | Hugging Face |
| IncoAI DFlash2 | no disponible | 32K en evaluacion | 179,46 | no disponible | Hugging Face |
| RadixArk DFlash2 | no disponible | 32K en evaluacion | 179,57 | no disponible | Hugging Face |
| TC-v1 | no disponible | 32K en evaluacion | 180,11 | no disponible | Referenciado en la model card |
| Tokspur | no disponible | no disponible | 178,11 | no disponible | GitHub del autor |
| MTP nativo (Qwen4-35B-A3B) | no disponible | 32K en evaluacion | 179,73 | no disponible | Incluido en el modelo principal |

La comparacion es de velocidad de decodificacion, no de calidad, ya que todos los borradores verifican contra el mismo modelo principal congelado.

## Limitaciones y advertencias

- No es un modelo autonomo: no responde peticiones sin el modelo principal Qwen4-35B-A3B y los parches de SGLang asociados.
- Las conclusiones de velocidad estan limitadas a generacion greedy; con muestreo aleatorio, las distribuciones del segundo token difieren de forma significativa respecto a la generacion sin borrador.
- Reejecutar en el mismo motor con greedy puede cambiar la salida, segun la auditoria de muestreo del autor.
- El borrador rinde peor que el MTP nativo en algunos escenarios: FLORES-200 chino simplificado (125,56 frente a 138,20 sin borrador) y Mac M5 Pro Hybrid Q4 (28,70 frente a 33,84).
- Las mejoras en ingles y codigo tienen intervalos que cruzan cero; no se puede descartar una pequena regresion.
- El objetivo declarado de 1,20x frente al original requiere un 14,78% adicional de velocidad sobre el resultado actual.
- Riesgo de sesgo linguistico: el ajuste se concentra en CJK y el comportamiento en otras lenguas no esta caracterizado.
- No hay datos publicados sobre alucinacion, sesgos sociales o robustez, ya que el modelo no genera contenido propio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo principal Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; se trata de una publicacion reciente y poco validada por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anionex/Qwen4-35B-A3B-DFlash2-CJK
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo principal congelado (NVFP4): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Informe tecnico (PDF): https://huggingface.co/Anionex/Qwen4-35B-A3B-DFlash2-CJK/resolve/main/report/REPORT.pdf
- Informe tecnico (Markdown): report/REPORT.md
- Repositorio GitHub: https://github.com/Anionex/qwen4-dflash2-cjk
- Release v1.0.0: https://github.com/Anionex/qwen4-dflash2-cjk/releases/tag/v1.0.0
- Resultados emparejados: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/evidence/summary/paired_results.md
- Resultados por lengua y escenario: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/evidence/summary/results.md
- Intervalo conjunto en chino: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/evidence/summary/chinese_speed.json
- Desglose por posicion de aceptacion: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/evidence/summary/positions.json
- Reproduccion del entrenamiento: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/docs/tiled-reproduction.md
- Ablaciones tempranas: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/docs/reproduction.md
- Fuentes y licencias de datos: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/data/README.md
- Auditoria de muestreo: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/docs/sampling-audit.md
- Notas de investigacion: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/docs/research-notes.md
- Comparacion publica: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/docs/comparison.md
- FLORES-200 continuacion multilingue: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/evidence/flores200/followup/README.md
- Resultados en Mac: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/evidence/mac/results.md
- Control Tokspur: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/evidence/late-control/report-greedy.json
- Bloqueo de modelos: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/configs/models.lock.json
- Dependencias: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/configs/requirements-linux.txt
- Licencia: https://github.com/Anionex/qwen4-dflash2-cjk/blob/v1.0.0/LICENSE
