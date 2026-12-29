# jepacpp/vjepa2-ac-vitg-GGUF

## Resumen

V-JEPA 2-AC ViT-g es el modelo del mundo (world model) condicionado por acciones de Meta que respalda la planificación robótica zero-shot del paper de V-JEPA 2. Esta ficha corresponde a una conversión a GGUF realizada por el usuario jepacpp para jepa.cpp, un motor en C/C++ basado en ggml que ejecuta el modelo en CPU sin Python ni PyTorch. El bundle incluye el codificador ViT-g/16 congelado del checkpoint `vjepa2-ac-vitg.pt` y un predictor de 24 capas y 1024 dimensiones que recibe una acción de efector final de 7 dimensiones y una pose de 7 dimensiones por fotograma, prediciendo los latentes del siguiente fotograma de forma block-causal.

El modelo resuelve el problema de planificación robótica sin entrenamiento específico de la tarea: dado un contexto visual y un objetivo, puntúa K secuencias de acciones candidatas mediante una energía de planificación L1 que un planificador CEM minimiza. Es relevante ahora porque permite ejecutar un world model de 1317 millones de parámetros en hardware de consumo mediante cuantización GGUF, con artefactos verificados frente a la referencia de PyTorch y checksums publicados.

Arquitectura transformer de visión (ViT-g/16) con 1408 dimensiones, 40 capas, 22 cabezas, patch 16, tubelet 2 y entrada de 256x256. Licencia MIT. El repo ocupa 10,8 GB y publica cinco ficheros GGUF (f32, f16, q8_0, q4_0 y q4_k).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision ViT-g/16 con predictor block-causal de 24 capas (world model condicionado por acciones) |
| Parametros totales | 1.317.387.776 (1317 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventana temporal por clip de 16 fotogramas (tubelet 2) |
| Tipos de cuantizacion | f32, f16, q8_0, q4_0, q4_k (jepa-quantize puede generar ademas q4_1, q5_0, q5_1, q5_k y q6_k) |
| Idiomas soportados | No disponible (modelo de vision y control, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria jepa.cpp, motor ggml) |

Dimensiones adicionales del codificador: D = 1408, 40 capas, 22 cabezas, patch 16, tubelet 2, resolucion 256x256. El predictor tiene 24 capas y 1024 dimensiones, con entrada de accion 7-d y pose 7-d por fotograma.

Tabla de ficheros publicados:

| Fichero | Tamano | SHA256 (primeros 16) | Nivel | Paridad frente a PyTorch |
|---|---|---|---|---|
| vjepa2-ac-vitg-f32.gguf | 5025,5 MiB | 234b7e775da2ff28 | exact | 1 paso: cos 1.0000000; rollout 2 pasos: cos 1.0000000; energia rel 7,5e-07 |
| vjepa2-ac-vitg-f16.gguf | 2519,0 MiB | d57cc1760f90f779 | parity | 1 paso: cos medio 0,9999997, peor 0,9999879; rollout 2 pasos: cos medio 0,9999852, peor 0,9925298; energia rel 4,3e-04 |
| vjepa2-ac-vitg-q8_0.gguf | 1344,1 MiB | 3dffe7130d7f7efd | parity | 1 paso: cos medio 0,9997186, peor 0,9941231; rollout 2 pasos: cos medio 0,9989531, peor 0,9368142; energia rel 1,9e-03 |
| vjepa2-ac-vitg-q4_0.gguf | 717,4 MiB | 554f3a9f293a2b80 | advisory (por debajo del umbral) | 1 paso: cos medio 0,9887799, peor 0,8211261; rollout 2 pasos: cos medio 0,9667215, peor 0,5763850; energia rel 6,0e-02 |
| vjepa2-ac-vitg-q4_k.gguf | 717,4 MiB | 0d2fb4e022e2d1ca | advisory (por debajo del umbral) | 1 paso: cos medio 0,9919827, peor 0,8529575; rollout 2 pasos: cos medio 0,9735382, peor 0,5428584; energia rel 5,6e-02 |

## Arquitectura y entrenamiento

El bundle empaqueta el codificador ViT-g/16 congelado del checkpoint `vjepa2-ac-vitg.pt` junto con el predictor de 24 capas y 1024 dimensiones. El predictor consume una accion de efector final de 7 dimensiones y una pose de 7 dimensiones por fotograma y predice los latentes del fotograma siguiente de forma block-causal sobre la secuencia de fotogramas. La API expone `jepa_ac_rollout`, que puntua K secuencias de acciones candidatas en un unico grafo por paso, y `jepa_ac_energy`, la energia L1 de planificacion que minimiza un planificador CEM.

Segun la model card, el codificador incluido no es el de `facebook/vjepa2-vitg-fpc64-256`: el checkpoint AC de Meta lleva su propio ViT-g congelado, que coincide con la release de Hugging Face solo hasta una coseno de ~0,998 por tensor, y `encoder` y `target_encoder` dentro del checkpoint son identicos bit a bit. El bundle incluye el propio del checkpoint, que es lo que carga `vjepa2_ac_vit_giant`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

La innovacion destacada en la conversion es que todas las dimensiones, el esquema posicional, la receta de preprocesado y las etiquetas de clase viajan dentro del propio fichero GGUF, de modo que la inferencia necesita solo un binario y un GGUF. La puntuacion de candidatos se realiza en un unico grafo por paso mediante `jepa_ac_rollout`.

## Capacidades

- Codificacion de video/imagenes en representaciones latentes (pool `mean`, `cls`, `lewm` o mapa completo de tokens con `none`).
- Prediccion de latentes del siguiente fotograma condicionada por acciones (world model accion-condicionado) con rollout block-causal.
- Evaluacion de K secuencias de acciones candidatas en un unico grafo mediante `jepa_ac_rollout`, con salida en formato `.npy`.
- Generacion de la energia L1 de planificacion (`jepa_ac_energy`) consumible por un planificador CEM.
- Planificacion robotica zero-shot guiada por objetivo visual (`--image` contexto, `--goal` objetivo, `--actions-npy`).
- Ejecucion sin Python ni PyTorch: motor jepa.cpp sobre ggml con API C en un unico header (`include/jepa.h`) y CLI `jepa-worldmodel`.
- No soporta generacion de texto, tool calling, agentes conversacionales ni capacidades multilingues: es un modelo de vision y control, no de lenguaje.

## Casos de uso

- Planificacion de manipulacion robotica en entornos de laboratorio: usando `--image ctx.png --goal goal.png`, el modelo puntua secuencias de acciones de 7 dimensiones y la energia L1 resultante guia a un planificador CEM. Es adecuado porque el enfoque es zero-shot y no requiere entrenamiento especifico de la tarea.
- Control de brazos robóticos con efector final en produccion experimental: el predictor consume pose y accion por fotograma y produce latentes del siguiente fotograma, lo que permite anticipar el efecto de una accion antes de ejecutarla fisicamente.
- Evaluacion offline de politicas robóticas: antes de desplegar una politica, se pueden rollout-ear sus trayectorias candidatas y comparar la energia frente a la del objetivo, reduciendo pruebas fisicas costosas.
- Simulacion y modelado de entornos en investigación de world models: el motor en C permite integrar el modelo en pipelines embebidos o sistemas sin dependencia de Python.
- Sistemas de robótica en el borde (edge): la variante q8_0 (1344 MiB) o f16 (2519 MiB) puede ejecutarse en CPU sin栈 de Python, adecuada para robots con computo limitado.
- Investigacion en representaciones visuales auto-supervisadas: el codificador ViT-g/16 expone embeddings con pooling `mean`, `cls` o mapa completo de tokens, utiles para analisis comparativo de latentes.
- Pruebas de concepto de planificacion CEM en tiempo casi real: con 2228 ms por clip de 16 fotogramas a f16 en CPU de 32 hilos, sirve para validar algoritmos de planificacion antes de pasar a hardware dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tipo MMLU, HumanEval o GSM8K en la informacion disponible: este es un modelo de vision y control, no de lenguaje. Los datos medidos disponibles son de paridad numérica frente a la referencia de PyTorch y de velocidad:

| Metrica | Valor |
|---|---|
| Paridad f32 (1 paso / rollout 2 pasos) | cos 1.0000000 / 1.0000000 |
| Paridad f16 (1 paso: medio / peor) | 0,9999997 / 0,9999879 |
| Paridad f16 (rollout 2 pasos: medio / peor) | 0,9999852 / 0,9925298 |
| Paridad q8_0 (2 pasos: medio / peor) | 0,9989531 / 0,9368142 |
| Paridad q4_0 (2 pasos: medio / peor) | 0,9667215 / 0,5763850 |
| Paridad q4_k (2 pasos: medio / peor) | 0,9735382 / 0,5428584 |
| Error relativo de energia L1 (f32 / f16 / q8_0 / q4_0 / q4_k) | 7,5e-07 / 4,3e-04 / 1,9e-03 / 6,0e-02 / 5,6e-02 |
| Velocidad codificador f16, 32 hilos (Threadripper PRO 7995WX) | 2228 ms por clip de 16 fotogramas |
| Velocidad adicional mencionada | 15747 ms (la model card trunca la descripcion de la metrica) |

En todos los ficheros, el primer candidato de accion elegido coincide con el de la referencia de Meta (`same action picked`).

## Requisitos de hardware

- VRAM estimada: f32 ~5,0 GiB; f16 ~2,5 GiB; q8_0 ~1,34 GiB; q4_0 y q4_k ~0,72 GiB. Al ejecutarse en CPU via ggml, la cifra aplica principalmente a RAM, no a VRAM.
- GPU recomendadas: no se especifican en la informacion disponible. El motor jepa.cpp soporta backend CPU; la model card menciona comportamiento en GPU para q4_k (eligio una accion distinta a la referencia), lo que implica soporte de GPU no detallado.
- Cabe en GPU de consumo: el tamano de los ficheros cuantizados (hasta ~2,5 GiB en f16) es compatible con tarjetas de consumo, aunque la model card centra las mediciones en CPU de 32 hilos (AMD Ryzen Threadripper PRO 7995WX, 96 nucleos).
- Opciones de despliegue: jepa.cpp (CLI `jepa-worldmodel` y API C `include/jepa.h`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 2228 ms por clip de 16 fotogramas con codificador f16 en 32 hilos; 15747 ms para una metrica adicional no detallada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-JEPA 2-AC ViT-g (GGUF, jepa.cpp) | 1317 M | Clip de 16 fotogramas | Paridad cos > 0,998 en f16/q8_0 frente a PyTorch | MIT | GGUF en Hugging Face (jepacpp) |
| `facebook/vjepa2-vitg-fpc64-256` | No disponible | No disponible | No disponible (el codificador coincide solo hasta cos ~0,998 por tensor con el del AC) | No disponible | Hugging Face (Meta) |
| Checkpoint original `vjepa2-ac-vitg.pt` (Meta) | 1317 M | Mismo diseño | Referencia de paridad | MIT (segun licencia del repo) | Disponible con jepa.cpp |

## Limitaciones y advertencias

- Las cuantizaciones q4_0 y q4_k estan marcadas como "advisory, below the bar": la model card indica explicitamente que son para el codificador solo, porque sus rollouts derivan demasiado para planificar; en q4_k, ademas, en GPU eligio una accion distinta a la referencia.
- El codificador incluido no es identico al de la release de Hugging Face `facebook/vjepa2-vitg-fpc64-256` (cos ~0,998 por tensor); hay que usar el que carga `vjepa2_ac_vit_giant` y no mezclar ficheros.
- Modelo de vision y control: no procesa lenguaje, no tiene capacidades multilingues ni de generacion de texto; no debe evaluarse con benchmarks de LLM.
- No se detalla la composicion del dataset de entrenamiento ni posibles sesgos visuales; el riesgo de sesgo heredado del entrenamiento de Meta no se cuantifica en la informacion disponible.
- El truncado de la model card impide conocer la metrica completa asociada a los 15747 ms; conviene verificar la documentacion de rendimiento de jepa.cpp.
- Licencia MIT: permite uso comercial con atribucion, pero la model card no documenta restricciones adicionales de Meta sobre el checkpoint original.
- Dependencia de la libreria jepa.cpp y del backend ggml: la compatibilidad con otros motores no esta acreditada.

## Enlaces

- Hugging Face: https://huggingface.co/jepacpp/vjepa2-ac-vitg-GGUF
- Repositorio jepa.cpp: https://github.com/aselimc/jepa.cpp
- Header API C: https://github.com/aselimc/jepa.cpp/blob/main/include/jepa.h
- Documentacion API: https://aselimc.github.io/jepa.cpp/api/
- Documentacion de paridad: https://aselimc.github.io/jepa.cpp/parity/
- Documentacion de cuantizacion: https://aselimc.github.io/jepa.cpp/quantization/
- Documentacion de precision: https://aselimc.github.io/jepa.cpp/accuracy/
- Documentacion de rendimiento: https://aselimc.github.io/jepa.cpp/performance/
- Commit de referencia: https://github.com/aselimc/jepa.cpp/commit/413006a
- Paper V-JEPA 2 (arXiv): https://arxiv.org/abs/2506.09985
