# chanind/befond-synth-sae-bench-16k-v2

## Resumen

`chanind/befond-synth-sae-bench-16k-v2` es una coleccion de autoencoders dispersos (SAE) entrenados con el metodo BeFOND sobre muestras del modelo sintetico SynthSAEBench-16k v2 (`decoderesearch/synth-sae-bench-16k-v2`), con un ancho de capa latente de 4.096. El modelo lo publica David Chanin como envio (submission) a OpenAudit, en colaboracion con Hadi Vafaii y Tejas Rao, autores del paper de BeFOND (arXiv:2610.07389). No es un modelo de lenguaje generativo, sino un artefacto de interpretabilidad mecanistica destinado a la evaluacion de SAEs contra caracteristicas verdaderas conocidas del modelo sintetico.

Su relevancia radica en que BeFOND prescinde de encoder aprendido: sus codigos latentes son binarios y se obtienen por inferencia posterior sobre una energia libre variacional, mientras el decoder y el prior se aprenden con actualizaciones de gradiente natural. El repositorio incluye multiplos configuraciones (distintos topes de norma del decoder, distintos valores de beta y varias semillas) que permiten analizar sensibilidad a hiperparametros y comparar backend rapido BF16 frente a referencia FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso variacional (SAE) con latentes binarios y sin encoder aprendido; inferencia posterior sobre energia libre variacional |
| Parametros totales | No disponible (el repositorio ocupa 0,2 GB; no se indica el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (SAE, no modelo de lenguaje) |
| Tipos de cuantizacion | No aplica; pesos en FP32 (referencia) y BF16 (backend rapido) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch, cargable con `torch.load(..., weights_only=True)`); metadatos en `config.json`, `metadata.json`, `normalization.pt`, `train_config.json` y `train_metrics.jsonl` |

## Arquitectura y entrenamiento

El modelo implementa un autoencoder disperso con latentes binarios (no tiene encoder aprendido). Los codigos se obtienen mediante inferencia posterior sobre una energia libre variacional, y tanto el decoder como el prior se entrenan con gradientes naturales. El ancho latente es de 4.096. Cada carpeta del repositorio corresponde a una variante distinguida por tope de norma del decoder (`cap`), valor de beta y semilla.

El entrenamiento sigue las configuraciones registradas para la semilla 0 del experimento d=768 de BeFOND (figura 3, seccion 4.1 del paper): learning rate 0,001 con decaimiento lineal, beta 1, norma del decoder inicializada en 2 y recortada en 4, prior logit -8 y horizonte de inferencia exp-5,5. Cada ejecucion procesa 194.924 lotes de 1.024 muestras (199,6 millones de muestras). Las variantes publicadas cubren `cap-4` (ajuste del paper) y `cap-4.5` (elegido por MCC frente a las caracteristicas verdaderas del modelo sintetico), cada una con cinco semillas, mas un barrido (`cap-3.5`, `3.75`, `4.25`, `5.0` y beta 1,15) y una ejecucion de referencia en FP32. El modelo sintetico de entrenamiento usa hijos escalados por su padre (parent scaling), a diferencia de los experimentos del paper, que emplearon v1 sin ese escalado.

## Capacidades

- Inferencia de codigos latentes binarios sobre activaciones del modelo sintetico SynthSAEBench-16k v2.
- Reconstruccion de activaciones mediante decoder y prior aprendidos con gradiente natural.
- Evaluacion de calidad de SAEs frente a caracteristicas verdaderas (metrica MCC incluida en el barrido).
- Comparacion entre backends numericos (BF16 rapido frente a FP32 de referencia).
- Analisis de sensibilidad a hiperparametros (tope de norma del decoder, beta, semilla).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible (no es un modelo generativo).
- Capacidades multilingues: no aplicable.

## Casos de uso

- Investigacion de interpretabilidad en SAEs: evaluar la calidad de representaciones dispersas contra caracteristicas verdaderas conocidas del modelo sintetico, usando las distintas semillas para medir varianza.
- Analisis de sensibilidad a hiperparametros: el barrido `sweep/cap-*` y las variantes beta 1,15 permiten trazar como cambia la metrica MCC al variar el tope de norma y el peso del prior.
- Validacion de backend numerico: comparar `cap-4-fp32/seed-0` contra `cap-4/seed-0` (BF16) para cuantificar la deriva introducida por el producto rapido en BF16.
- Reproducibilidad de resultados del paper: las configuraciones coinciden con las de la semilla 0 del experimento d=768, lo que facilita reproducir la figura 3 de arXiv:2610.07389.
- Envio a OpenAudit: el contenido esta pensado como submission en `submissions/sparse-autoencoders/befond/`, por lo que encaja como artefacto de evaluacion compartida.
- Docencia y formacion: usar el conjunto de semillas para ilustrar variabilidad entre ejecuciones de un metodo basado en inferencia variacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que cap-4.5 se eligio por MCC y que los resultados se encuentran en el envio a OpenAudit (`README.md`, `results.json` y `runs/`), pero no incluye valores numericos en el texto facilitado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible directamente; el repositorio ocupa 0,2 GB, por lo que cabria en cualquier GPU consumer. Las cargas se hacen con `torch.load(..., weights_only=True)` y el backend BF16 reduce el consumo frente a FP32.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con soporte BF16 (RTX 3090/4090 o posterior) seria suficiente.
- Cabe en GPU consumer: si, dado el tamano del repositorio.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI (no es un LLM); se usa directamente PyTorch y los scripts del repositorio `chanind/befond-synthsaebench-v2`.
- Latencia y throughput: no disponibles; cada ejecucion de entrenamiento comprendio 194.924 lotes de 1.024 muestras (199,6 millones de muestras).

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se citan otros SAEs comparables (por ejemplo, variantes de Matryoshka SAE o crop-residual SAE) con los que contrastar.

## Limitaciones y advertencias

- El modelo no es generativo: solo produce codigos latentes binarios y reconstrucciones de activaciones; no sirve para tareas de lenguaje, vision o agentes.
- La configuracion `cap-4.5` se selecciono por MCC frente a las caracteristicas verdaderas del modelo sintetico, que es la propia metrica de evaluacion; por tanto, esta ajustada al eval (leakage de seleccion).
- El modelo sintetico de entrenamiento usa parent scaling (hijos escalados por su padre), mientras que los experimentos del paper usaron v1 sin ese escalado; las diferencias entre ambos no estan cuantificadas en la informacion disponible.
- El backend BF16 puede introducir deriva numerica frente a la referencia FP32; el repositorio incluye `cap-4-fp32/seed-0` precisamente como control, pero no se reportan aqui las cifras.
- La informacion sobre idiomas y caracteristicas asociadas a modelos linguisticos no disponible porque no aplica.
- Licencia MIT: permite uso comercial, redistribucion y modificacion con atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/chanind/befond-synth-sae-bench-16k-v2
- Paper: https://arxiv.org/abs/2610.07389
- Repositorio de codigo: https://github.com/chanind/befond-synthsaebench-v2
- Repositorio original de BeFOND: https://github.com/hadivafaii/BeFOND
- OpenAudit: https://github.com/decoderesearch/openaudit
- Modelo sintetico base: `decoderesearch/synth-sae-bench-16k-v2` (commit `2300093f8d8b62805a34fb88e8c92a1cae4c9d34`)
