# cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA-FP16

## Resumen

SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA-FP16 es un adaptador LoRA de PEFT publicado por el usuario cowWhySo sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. El adaptador no es un modelo podado: aplica una edicion de pesos ("weight editing") sobre 71 matrices de atencion, reteniendo como maximo dos direcciones por matriz obtenidas mediante SVD aleatorizado sobre la diferencia entre Qwen4 y su variante Swift-Qwen4.

La propuesta es de investigacion: busca reducir la longitud de las cadenas de razonamiento en tareas matematicas sin degradar la exactitud. En el experimento fijo Q3 reportado por el autor, tanto el base como SwiftCut resolvieron 48/48 problemas de matematicas retenidos, pero SwiftCut genero un 18,53% menos de tokens totales (22.717 frente a 27.884). Se trata de un candidato experimental, con evidencia limitada al dominio matematico y sin benchmark ejecutado sobre el paquete exportado.

La relevancia actual es metodologica: demuestra que se pueden extraer direcciones de bajo rango de la diferencia entre dos modelos y reinyectarlas como un adaptador LoRA diminuto (3,03 MiB en factores FP32) sin reentrenar por gradiente, manteniendo arquitectura y numero de parametros del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con adaptador LoRA sobre 71 matrices de atencion |
| Parametros totales | 35B en el modelo base; el adaptador LoRA almacena factores de rango 2 (3,03 MiB en FP32) |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en FP16; el base admite las cuantizaciones de Qwen4) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA, factores FP16) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen4-35B-A3B (revision c93e56b887). No hubo entrenamiento por gradiente: el metodo aplica SVD aleatorizado a la diferencia de pesos entre Swift-Qwen4 y Qwen4, conserva como maximo dos direcciones por matriz seleccionada y las almacena como factores B y A de LoRA con r = 2 y lora_alpha = 2 (escalado PEFT = 1). Se editan 71 proyecciones de atencion; 35 de las matrices de rango 1 llevan una segunda direccion nula. Al aplicar el adaptador se suma 1 x (B @ A) a cada proyeccion objetivo.

El identificador de investigacion es `first_2`. El redondeo de los factores a FP16 modifica 470.658 valores FP16 fusionados respecto a los tensores publicados. La evaluacion de holdout se hizo fusionando la edicion en pesos FP16; cargar el adaptador en tiempo de ejecucion sobre el base en BF16 no fue medido. Para reproducir la configuracion evaluada hay que usar el paquete fusionado SwiftCut-Qwen4-35B-A3B-v0.2.1 o fusionar en FP32 y convertir las proyecciones editadas a FP16.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Razonamiento matematico con cadenas de pensamiento (etiquetas think) mas cortas segun la evidencia del autor.
- Reduccion de tokens generados en matematicas: -18,53% en el conjunto fijo Q3 (10,68% en GSM8K, 20,38% en MATH-500 seleccionado, -26,07% de tokens antes del marcador de cierre de pensamiento).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada (depende del modelo base).
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Razonamiento matematico con presupuesto de tokens ajustado: el adaptador reduce la longitud de la cadena de pensamiento en problemas GSM8K y MATH-500, util en entornos con latencia o coste por token acotados.
- Investigacion en edicion de pesos: sirve como caso reproducible para estudiar extraccion de direcciones de bajo rango de la diferencia entre dos modelos sin reentrenamiento.
- Experimentos de destilacion implicita de estilo de razonamiento: permite comparar el comportamiento de Qwen4 con y sin la edicion sobre el mismo base y la misma arquitectura.
- Evaluacion de adaptadores LoRA de rango minimo: con r = 2 y escalado 1, es un banco de pruebas para medir el impacto de ediciones de muy bajo rango en matrices de atencion.
- Pipeline de investigacion reproducible: el repositorio incluye BUILD.json, SHA256SUMS y notebooks de construccion, adecuado para auditar transformaciones e integridad de pesos.
- Prototipado en entornos de investigacion con modelos MoE de 35B: al no requerir reentrenamiento, se puede fusionar y comparar rapidamente frente al base en tareas de matematicas.

## Benchmarks y rendimiento

| Metrica | Base Qwen4 | SwiftCut | Variacion |
|---|---|---|---|
| Problemas de matematicas retenidos (Q3 fijo) | 48/48 | 48/48 | 0 |
| Tokens generados totales | 27.884 | 22.717 | -18,53% |
| GSM8K (24 preguntas) | no disponible | no disponible | -10,68% |
| MATH-500 entero (24 problemas) | no disponible | no disponible | -20,38% |
| Tokens antes del cierre de pensamiento (matematicas) | no disponible | no disponible | -26,07% |

Nota: el constructor de la release no ha ejecutado ningun benchmark sobre estos ficheros concretos. Las cifras provienen del experimento fijo Q3 anterior (E27-E30) y no establecen ahorros en codigo, planificacion, redaccion, otros dominios, tiempo de pared ni en este paquete exportado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del base Qwen4-35B-A3B (35B totales, 3B activos) y de la cuantizacion elegida.
- GPU recomendadas: no disponible; el modelo base MoE de 35B requiere GPUs de clase A100/H100 para FP16/BF16 y puede caber en consumer GPU solo con cuantizacion agresiva.
- Cabe en consumer GPU: no confirmado; depende de la cuantizacion del base.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles; el autor advierte que las mediciones de ahorro de tokens no implican ahorro en tiempo de pared.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA-FP16 | 35B (3B activos) + LoRA r=2 | no disponible | Edicion de pesos via SVD aleatorizado | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | Modelo base MoE | no disponible en la ficha | Hugging Face |
| Swift-Qwen4-35B-A3B | 35B (3B activos) | no disponible | Variante de referencia para extraer la diferencia | no disponible en la ficha | Hugging Face |
| SwiftCut-Qwen4-35B-A3B-v0.2.1 (fusionado) | 35B (3B activos) | no disponible | Edicion fusionada en pesos FP16 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Evidencia limitada al dominio matematico: los ahorros de tokens solo se midieron en GSM8K y MATH-500; no hay datos para codigo, planificacion, redaccion u otros dominios.
- El paquete exportado no ha sido evaluado: el constructor de la release no ejecuto benchmarks sobre estos ficheros; las salidas deben tratarse como no confiables.
- Cargar el adaptador en tiempo de ejecucion sobre el base en BF16 no fue medido; la configuracion evaluada es la fusionada en FP16.
- El redondeo a FP16 altera 470.658 valores fusionados respecto a los tensores publicados, con posible impacto no cuantificado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; heredados del modelo base.
- Idiomas soportados no disponibles.
- Licencia apache-2.0 declarada, pero el autor indica que se acompanan los ficheros de licencia y atribucion upstream; conviene revisar CHANGES.md y los terminos de Qwen4 antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.
- El autor advierte explicitamente que las mediciones de ahorro de tokens no establecen ahorro en tiempo de pared ni en este paquete exportado.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA-FP16
- Hugging Face (fusionado): https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Swift-Qwen4-35B-A3B (referencia): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Repositorio de investigacion: https://github.com/whit3rabbit/qwen4-weight-lab
- Snapshot de evidencia: https://github.com/whit3rabbit/qwen4-weight-lab/tree/3636cd9e52dad887650e09f54b9e10fe5b2970b2/evidence
- Metodo (holdout): https://github.com/whit3rabbit/qwen4-weight-lab/blob/3636cd9e52dad887650e09f54b9e10fe5b2970b2/docs/04-holdout.md
- Notebook de construccion: https://github.com/whit3rabbit/qwen4-weight-lab/blob/main/notebooks/05_build_adaptive1.ipynb
