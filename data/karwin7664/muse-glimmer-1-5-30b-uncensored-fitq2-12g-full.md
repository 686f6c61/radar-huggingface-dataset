# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-12G-Full

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ2-12G-Full es un checkpoint cuantizado en formato FITQ 2.0 (trellis quantization) del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664. El modelo original es un VLM de 30.000 millones de parametros (etiqueta de pipeline image-text-to-text) afinado para eliminar filtros de contenido ("uncensored"). Esta version reduce el peso a 10,5 GB de repositorio con el objetivo declarado de caber en GPUs de 12 GB de VRAM manteniendo pesos de texto y vision residentes en memoria.

La relevancia de esta ficha radica en su caracter experimental y de nicho: se trata de una cuantizacion de 2,12 bits por peso realizada con la herramienta Morrowmake/fitq (v2.0.1) y pensada para el ecosistema CUDAXceed, un conjunto de motores de inferencia propios del mismo autor. La model card indica que la inferencia nativa de FITQ 2.0 en CUDAXceed y sus forks esta planificada para la version v1.1, por lo que a fecha de publicacion el checkpoint solo puede verificarse y evaluarse, no ejecutarse con soporte nativo.

El repositorio tiene 0 descargas y 0 likes, fue creado el 27 de diciembre de 2026 y declara licencia Apache-2.0 heredada del modelo base. Los metadatos del Hub reportan 3.636.022.416 parametros de pesos completos, una cifra que no concuerda con el nombre "30B" del checkpoint: la discrepancia no esta explicada en la informacion disponible y debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | Nominal 30B segun el nombre del checkpoint; metadatos del Hub reportan 3.636.022.416 parametros de pesos completos (discrepancia sin explicar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona "32k+ KV cache" como espacio disponible tras cargar los pesos) |
| Tipos de cuantizacion | FITQ 2.0 (trellis quantization, 2,12 bpw, 12G-Full); vision en formato fq6 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (quantizado con FITQ 2.0; libreria declarada: trellis) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, un VLM orientado a conversacion imagen-texto. La cuantizacion se realizo con Morrowmake/fitq v2.0.1 mediante redondeo trellis bilateral sobre `H_out` a 2,12 bits por peso, acompanado de un paso de "healing" de escalas de fila con coste adicional cero (`--heal`). Segun la model card, este proceso redujo la KL de validacion un 14,12 % (macro: -14,87 %) respecto al checkpoint sin healing.

No se dispone de informacion sobre la arquitectura interna (numero de capas, dimension de atencion, tipo de encoder de vision), el numero de tokens de entrenamiento del modelo original, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el metodo de afinado que produjo la variante "Uncensored". El unico dato cuantitativo de evaluacion publicado es la reduccion de KL mencionada.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (pipeline image-text-to-text).
- Comprension de imagenes combinada con texto: el repositorio incluye pesos de vision (1,35 GiB en fq6) junto a los pesos de texto (8,43 GiB).
- Modo "uncensored": el modelo base declara la ausencia de filtros de contenido, lo que amplia el rango de respuestas sin rechazo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Inferencia multimodal en GPUs de 12 GB: el checkpoint esta disenado para cargar pesos de texto y vision completos en una GPU consumer de 12 GB (9,78 GiB ocupados), una opcion poco frecuente para un VLM de 30B.
- Prototipado de asistentes vision-lenguaje en equipos de investigacion con hardware limitado, donde se prioriza mantener el modelo completo en VRAM frente a la precision.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio sirve como caso de estudio reproducible de FITQ 2.0 con metricas de KL publicadas para comparar contra BF16.
- Experimentacion con modelos sin censura en tareas de redaccion creativa o analisis de contenido sensible, con las advertencias legales y eticas que ello implica.
- Validacion de pipelines CUDAXceed: util como checkpoint de prueba para verificar el soporte FITQ 2.0 en las versiones v1.1 de los motores de inferencia del ecosistema.
- Investigacion sobre degradacion de calidad en cuantizaciones extremas (2,12 bpw) aplicadas a modelos multimodales, midiendo la perdida de calidad frente al modelo BF16.
- Despliegue local en estaciones de trabajo con una unica RTX 3060/4070/5070 de 12 GB para demos de chat con imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad reportado es que el paso de healing de escalas redujo la KL de validacion un 14,12 % (macro: -14,87 %) respecto al checkpoint sin healing.

## Requisitos de hardware

- VRAM estimada: 9,78 GiB para el modelo completo (8,43 GiB de pesos de texto + 1,35 GiB de vision en fq6), dejando margen para cache KV de 32k+ tokens y activaciones en GPUs de 12 GB.
- GPU recomendadas: cualquier GPU NVIDIA de 12 GB o mas con soporte en CUDAXceed (el ecosistema declara soporte desde sm_61 hasta sm_121a), incluyendo RTX 3060 12GB, RTX 4070 12GB, RTX 5070 12GB, RTX 2080 Ti, T4, V100, A100, Blackwell RTX PRO 6000.
- Cab en GPU consumer: si, en modelos de 12 GB o superiores; no cabe en GPUs de 8 GB.
- Opciones de despliegue: motores del ecosistema CUDAXceed (CUDAXceed, VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, BlackwellXceed-Dense, y los forks completos VoltaXceed/TuringXceed/AmpereXceed/AdaXceed/BlackwellXceed). El soporte nativo de FITQ 2.0 en estos motores esta planificado para la version v1.1; a fecha de la ficha no se confirma su disponibilidad. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ2-12G-Full (este) | 30B nominal (3,636 M segun metadatos del Hub) | No disponible (mencion a 32k+ KV) | FITQ 2.0, 10,5 GB de repo | Apache-2.0 | Hugging Face, 0 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B nominal | No disponible | BF16 (safetensors) | Apache-2.0 | Hugging Face |
| Cuantizaciones GGUF de modelos de 30B | 30B nominal | No disponible | GGUF Q4/Q5 (~18-20 GB) | Segun modelo base | Amplia disponibilidad en llama.cpp/Ollama |

No se dispone de modelos comparables con datos verificados de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base esta etiquetado como "uncensored": es previsible que genere contenido sensible o inapropiado sin rechazo, lo que exige controles adicionales en cualquier despliegue.
- La cuantizacion a 2,12 bpw es extremadamente agresiva; la model card solo reporta mejoria de KL respecto a una version sin healing, no frente al modelo BF16, por lo que la degradacion real de calidad no se cuantifica.
- Existe una discrepancia entre el nombre "30B" y los parametros reportados por el Hub (3.636.022.416): no se explica en la informacion disponible.
- No hay soporte de inferencia nativa confirmado: CUDAXceed FITQ 2.0 apunta a la version v1.1, y no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 27 de diciembre de 2026: no existe evidencia de comunidad ni de pruebas independientes.
- No se detallan idiomas soportados, sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto.
- La licencia Apache-2.0 heredada del modelo base permite uso comercial, pero el estado "uncensored" traslada la responsabilidad legal y etica de los contenidos generados al desplegador.
- La arquitectura interna, los datos de entrenamiento y las tecnicas de afinado del modelo base no se documentan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-12G-Full
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Ecosistema CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Herramienta de cuantizacion FITQ: https://github.com/Morrowmake/fitq
- Forks CUDAXceed: https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
