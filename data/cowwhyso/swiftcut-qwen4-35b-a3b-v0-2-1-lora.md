# cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA

## Resumen

SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA es un adaptador PEFT LoRA experimental derivado de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos. Lo publica el usuario cowWhySo bajo licencia Apache 2.0 y no implica ningun entrenamiento por gradiente: el adaptador se construye mediante edicion de pesos a partir de la diferencia entre Swift-Qwen4 y Qwen4, reteniendo como maximo dos direcciones por matriz mediante SVD aleatorizado.

El adaptador edita 71 proyecciones de atencion del modelo base con rango r = 2 y lora_alpha = 2 (escalado PEFT igual a 1), y sus factores FP32 ocupan 3,03 MiB. La tesis del autor es que esta edicion reduce la longitud de las cadenas de razonamiento en matematicas sin perder precision, manteniendo intacta la arquitectura y el numero de parametros de Qwen4.

Su relevancia es fundamentalmente de investigacion: es un candidato experimental con evidencia limitada a un conjunto fijo de problemas de matematicas, sin benchmarks ejecutados sobre el paquete exportado, y con advertencia explicita del autor de tratar las salidas como no confiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen4-35B-A3B) con adaptador LoRA PEFT sobre 71 proyecciones de atencion |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA de rango 2, factores FP32 de 3,03 MiB |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor indica que la cuantizacion es una eleccion de exportacion separada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en BF16/FP16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con unos 3.000 millones activos por token. SwiftCut no poda ni modifica la arquitectura: conserva el numero de parametros y aplica una suma de 1 x (B @ A) a cada proyeccion objetivo. Los 71 modulos editados usan r = 2 y lora_alpha = 2, de modo que el escalado PEFT es 1; 35 de las matrices de rango 1 llevan una segunda direccion nula.

No hubo entrenamiento por gradiente. El metodo parte de la diferencia de pesos entre Swift-Qwen4 y Qwen4 y retiene hasta dos direcciones por matriz mediante SVD aleatorizado. El autor documenta que el merge en FP32 y el casteo de las 71 proyecciones a FP16 reproducen byte a byte los tensores publicados de SwiftCut; la carga del adaptador en tiempo de ejecucion sobre el base en BF16 no fue medida. El identificador de investigacion es `first_2` y la revision del modelo base es c93e56b887.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Razonamiento matematico con cadenas de pensamiento (etiquetas think) potencialmente mas cortas: en el experimento fijo Q3, los tokens generados cayeron un 18,53% en total y un 26,07% antes del marcador de cierre de pensamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): el modo thinking se infiere del uso de marcadores de cierre de pensamiento en la evidencia; vision y audio no disponibles.

## Casos de uso

- Investigacion en edicion de pesos: reproducir el pipeline de SVD aleatorizado sobre la diferencia entre dos checkpoints y validar que el merge en FP32 reproduce los tensores publicados byte a byte.
- Estudio de eficiencia en razonamiento matematico: comparar la longitud de las cadenas de pensamiento entre el base y el adaptador en conjuntos controlados como GSM8K y MATH-500.
- Base para experimentos de destilacion de trazas: usar las cadenas de pensamiento mas cortas como senal de entrenamiento para modelos menores.
- Evaluacion de adaptadores de bajo rango en modelos MoE: medir el impacto de editar 71 proyecciones de atencion con r = 2 sobre el rendimiento del modelo base.
- Prototipado de pipelines de evaluacion reproducibles: el repositorio incluye BUILD.json y SHA256SUMS para verificar procedencia e integridad antes de cualquier prueba.
- Referencia academica: citar el metodo `first_2` y sus resultados de holdout (48/48 problemas resueltos por base y adaptador) en estudios sobre edicion de pesos sin gradiente.

## Benchmarks y rendimiento

El autor reporta un unico experimento fijo (Q3) sobre problemas de matematicas en holdout, sin comparacion con otros modelos:

| Metrica | Base | SwiftCut | Variacion |
|---|---|---|---|
| Problemas de matematicas resueltos (holdout) | 48/48 | 48/48 | 0% |
| Tokens generados totales | 27.884 | 22.717 | -18,53% |
| Tokens en 24 preguntas GSM8K | no disponible | no disponible | -10,68% |
| Tokens en 24 preguntas MATH-500 (respuesta entera) | no disponible | no disponible | -20,38% |
| Tokens antes del marcador de cierre de pensamiento | no disponible | no disponible | -26,07% |

El autor advierte que estas mediciones no establecen ahorros en codigo, planificacion, escritura ni otros dominios, ni en tiempo de pared, ni en el paquete exportado. El constructor de la release no ha ejecutado ningun benchmark sobre estos ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en si (3,03 MiB en FP32); el modelo base de 35.000 millones de parametros MoE requiere memoria proporcional a sus pesos totales, pero no se proporcionan cifras.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT con la libreria de Hugging Face; vLLM, llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; el autor indica que no midio la carga del adaptador en runtime sobre el base en BF16.
- Nota de memoria: el autor indica usar una maquina con memoria suficiente y una cuenta autenticada para pesos privados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA | 35B totales / ~3B activos (base) + adaptador r=2 | no disponible | 48/48 en holdout matematico; -18,53% tokens | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | 48/48 en el mismo holdout | no disponible en la informacion | Hugging Face |
| Swift-Qwen4-35B-A3B (ukisai) | 35B totales / ~3B activos | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria fuera de los tres checkpoints citados en la model card.

## Limitaciones y advertencias

- Evidencia muy limitada: solo un experimento fijo de matematicas (48 problemas) y ningun benchmark ejecutado sobre el paquete exportado.
- El autor recomienda explicitamente tratar las salidas como no confiables.
- La carga del adaptador en runtime sobre el base en BF16 no fue medida; el holdout se hizo con merge en FP32 y casteo a FP16.
- Los ahorros de tokens no estan demostrados en codigo, planificacion, escritura ni tiempo de pared.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: no hay validacion de la comunidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el autor recomienda no confiar en las salidas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los ficheros de atribucion y licencia upstream acompanan al derivado y deben conservarse.
- Requiere cuenta autenticada para pesos privados y memoria suficiente para el modelo base.
- El adaptador no debe interpretarse como un modelo podado: no reduce el numero de parametros del base.

## Enlaces

- Hugging Face: https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Swift-Qwen4 (fuente de la diferencia de pesos): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Repositorio de investigacion: https://github.com/whit3rabbit/qwen4-weight-lab
- Snapshot de evidencia: https://github.com/whit3rabbit/qwen4-weight-lab/tree/3636cd9e52dad887650e09f54b9e10fe5b2970b2/evidence
- Metodo (holdout): https://github.com/whit3rabbit/qwen4-weight-lab/blob/3636cd9e52dad887650e09f54b9e10fe5b2970b2/docs/04-holdout.md
- Notebook de construccion: https://github.com/whit3rabbit/qwen4-weight-lab/blob/main/notebooks/05_build_adaptive1.ipynb
- Version fusionada: https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1
