# huawei-csl/Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4

## Resumen

Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4 es un checkpoint cuantizado del modelo de generacion de video texto-a-video Wan2.2-TI2V-5B, publicado por el laboratorio huawei-csl. No es un modelo nuevo entrenado desde cero, sino el transformer del modelo base Wan2.2-TI2V-5B convertido a precision W4A4 (pesos y activaciones a 4 bits) mediante las tecnicas MACaQ y Diff4Diff, con una correccion de bajo rango en BF16. El objetivo es reducir drasticamente el peso y el coste de inferencia manteniendo la calidad de generacion del modelo original.

La relevancia de esta publicacion esta en que demuestra la viabilidad de cuantizar a 4 bits tanto pesos como activaciones en un diffusion transformer de video, un dominio especialmente sensible a la degradacion por cuantizacion. El checkpoint ocupa 2,9 GB en total (2,90 GB solo el transformer cuantizado) y se carga directamente sin repetir el proceso de calibracion, lo que simplifica el despliegue en hardware con memoria limitada.

El modelo se distribuye bajo licencia Apache 2.0, heredada del proyecto Wan2.2, y esta pensado para generar clips de video a partir de descripciones textuales con resoluciones como 512x896 y 49 fotogramas a 16 fps. Su pipeline es text-to-video y depende del ecosistema MACaQ para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (modelo base Wan2.2-TI2V-5B), cuantizado W4A4 |
| Parametros totales | 2.741.607.616 (2,74 mil millones, segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de contexto textual) |
| Tipos de cuantizacion | W4A4 (pesos y activaciones a 4 bits) con correccion SVD de rango 16 en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Wan2.2-TI2V-5B es un diffusion transformer para generacion de video texto-a-video. Este checkpoint no reentrena el modelo: aplica sobre el transformer original una cuantizacion post-entrenamiento W4A4 mediante MACaQ (Fast, Model Agnostic Calibrated Quantization for Low-Precision Weights and Activations), un metodo de calibracion agnostico al modelo que ajusta pesos y activaciones a 4 bits. Sobre esa base se aplica Diff4Diff (Differential Activation Quantization for Diffusion Transformers), una tecnica especifica para transformers de difusion que aborda la cuantizacion de activaciones en el proceso iterativo de denoising.

Para compensar la perdida de precision se incorpora una correccion de bajo rango (rank 16) en BF16, que se restaura automaticamente desde el checkpoint. El resultado es un transformer cuantizado de 2,90 GB que se carga junto con el text encoder, tokenizer, VAE y scheduler originales del modelo base, que no se cuantizan. La inferencia con fusion esta habilitada por defecto. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset original en la informacion proporcionada.

## Capacidades

- Generacion de video texto-a-video: produce clips a partir de un prompt textual, con control de resolucion, numero de fotogramas, pasos de muestreo, guidance, semilla y fps.
- Configuracion de generacion flexible: parametros como altura, anchura, numero de fotogramas (por defecto 49), pasos (30), guidance (5) y fps (16) son ajustables desde la CLI.
- Inferencia cuantizada de bajo coste: el transformer W4A4 con correccion BF16 rango 16 reduce el peso del modelo a 2,90 GB.
- Carga directa sin recalibracion: el checkpoint incluye los artefactos de Diff4Diff y la correccion SVD, por lo que no es necesario repetir la cuantizacion.
- Integracion con el ecosistema MACaQ y diffusers mediante una CLI dedicada.
- Capacidades multilingues: no disponible.
- Tool calling, agentes o modo thinking: no aplica (modelo generativo de video, no de lenguaje).

## Casos de uso

- Generacion de clips para prototipado creativo: un estudio puede producir videos cortos (por ejemplo, 512x896, 49 fotogramas, 16 fps) a partir de descripciones textuales para validar ideas antes de una produccion mayor, aprovechando el bajo peso del checkpoint cuantizado.
- Despliegue en hardware con VRAM limitada: al reducir el transformer a 2,90 GB, el modelo puede ejecutarse en GPUs de consumo donde el modelo base de 5B en BF16 no cabria comodamente, permitiendo generar video en estaciones de trabajo modestas.
- Generacion de material de previsualizacion en pipelines de postproduccion: integrado mediante la CLI de MACaQ, se pueden lanzar lotes de clips con semillas distintas para explorar variaciones de una escena.
- Investigacion en cuantizacion de modelos generativos: sirve como referencia reproducible para estudiar el impacto de W4A4 y Diff4Diff en la calidad de video, comparando contra el modelo base sin cuantizar.
- Demos y aplicaciones interactivas de texto-a-video: el peso reducido y la carga directa del checkpoint facilitan empaquetar una demo que genere clips bajo demanda con un prompt y una semilla.
- Evaluacion de tecnicas de correccion de bajo rango: el checkpoint con correccion SVD rank 16 en BF16 permite medir en la practica cuanto recupera esa correccion frente a una cuantizacion W4A4 sin compensacion.
- Generacion de video en entornos con restricciones de almacenamiento: los 2,9 GB del repo frente al peso del modelo original facilitan su distribucion y cache en sistemas con disco limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el transformer cuantizado ocupa 2,90 GB; a ello hay que sumar el text encoder, el VAE y el scheduler del modelo base, que se cargan en su precision original. No se dispone de una cifra total de VRAM publicada.
- GPU recomendadas: no disponible de forma explicita. Por el tamano del transformer cuantizado, es plausible su ejecucion en GPUs de consumo, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: probable por el peso del transformer (2,90 GB), aunque el consumo total depende de los componentes no cuantizados; no confirmado en la informacion disponible.
- Opciones de despliegue: CLI de MACaQ sobre diffusers (`python diffusers/cli.py run`), con inferencia fusionada habilitada por defecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Peso transformer | Licencia | Notas |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4 | 2,74 mil millones | W4A4 + SVD BF16 rank 16 | 2,90 GB | Apache 2.0 | Checkpoint cuantizado, carga directa |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers (base) | 5B (nominal) | BF16 (sin cuantizar) | No disponible | Apache 2.0 | Modelo original, mayor peso y coste |
| Otros modelos texto-a-video de 5B | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

La comparacion directa de rendimiento con el modelo base u otras alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A4 puede introducir degradacion de calidad frente al modelo base en BF16; la correccion SVD de rango 16 mitiga pero no garantiza una equivalencia total. No se aportan metricas de calidad en la informacion disponible.
- Es un modelo de generacion de video, no de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.
- No se especifican los idiomas soportados para los prompts; no disponible.
- Depende del ecosistema MACaQ y de su CLI para la inferencia; no es un checkpoint cargable directamente con pipelines estandar de diffusers sin el adaptador.
- El checkpoint solo contiene el transformer cuantizado; el text encoder, VAE y scheduler se cargan del modelo base, por lo que se requiere acceso a este ultimo.
- Riesgo de sesgos y alucinaciones visuales inherente al modelo base; no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del proyecto Wan2.2 original de los que se hereda el texto de licencia.
- Para produccion, validar la calidad de los clips generados frente al modelo sin cuantizar antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/huawei-csl/Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
- Guia Wan con Diff4Diff: https://github.com/huawei-csl/MACaQ/tree/main/diffusers#wan-with-diff4diff
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Paper Diff4Diff: https://arxiv.org/abs/2611.36272
- Proyecto oficial Wan2.2: https://github.com/Wan-Video/Wan2.2
- GitHub CLI: https://cli.github.com/
