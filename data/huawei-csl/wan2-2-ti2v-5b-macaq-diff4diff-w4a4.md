# huawei-csl/Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4

## Resumen

Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4 es una version cuantizada del modelo de generacion de video texto-a-video Wan2.2-TI2V-5B de Wan-AI, publicada por el laboratorio huawei-csl. Concretamente, aplica las tecnicas MACaQ (cuantizacion calibrada con pesos y activaciones en W4A4) y Diff4Diff (cuantizacion diferencial de activaciones para transformers de difusion), junto con una correccion SVD de rango 16 en BF16, para reducir el coste de memoria e inferencia del transformer del modelo original.

El problema que resuelve es el alto coste de ejecutar modelos de difusion para video: cuantizando a 4 bits pesos y activaciones, el checkpoint del transformer ocupa 2,90 GB y el repositorio completo 2,9 GB, lo que facilita la ejecucion en GPUs con menos VRAM sin repetir el proceso de calibracion en cada carga. El modelo base es Wan2.2-TI2V-5B, con 2.741.607.616 parametros de pesos completos segun los metadatos del Hub, y la pipeline declarada es text-to-video.

Es relevante ahora porque el checkpoint es autocontenido: incluye el transformer cuantizado y restaura automaticamente Diff4Diff y la correccion SVD, mientras que el codificador de texto, tokenizer, VAE y scheduler se cargan desde el modelo original. Está pensado para usuarios que quieren inferencia W4A4 de forma directa con el adaptador MACaQ en Diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto-a-video (base Wan2.2-TI2V-5B); cuantizacion W4A4 con correccion SVD |
| Parametros totales | 2.741.607.616 parametros de pesos completos (metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A4 (pesos y activaciones a 4 bits) con correccion SVD de rango 16 en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de 2,90 GB del transformer cuantizado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer de difusion de Wan2.2-TI2V-5B, orientado a generar video a partir de texto. Sobre esa base, huawei-csl aplica dos tecnicas de compresion: MACaQ, un metodo de cuantizacion calibrada y agnostico al modelo para pesos y activaciones de baja precision (W4A4), y Diff4Diff, una cuantizacion diferencial de activaciones especifica para transformers de difusion. Para compensar el error introducido por los 4 bits, se anade una correccion SVD de rango 16 en BF16.

El checkpoint distribuido contiene solo el transformer cuantizado; el codificador de texto, tokenizer, VAE y scheduler se cargan automaticamente desde Wan-AI/Wan2.2-TI2V-5B-Diffusers. La inferencia fusionada esta activada por defecto y Diff4Diff junto con la correccion SVD se restauran automaticamente al cargar el checkpoint. No se publican en la informacion disponible detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO, ya que se trata de un modelo derivado por cuantizacion y no de un entrenamiento nuevo.

## Capacidades

- Generacion de video texto-a-video mediante difusion, con resoluciones habituales como 512x896 y 49 fotogramas a 16 fps en el ejemplo de la model card.
- Control de generacion mediante prompt, altura, anchura, numero de fotogramas, pasos de difusion, guidance, semilla y fps.
- Inferencia cuantizada W4A4 con restauracion automatica de Diff4Diff y correccion SVD al cargar el checkpoint.
- Mayor eficiencia de memoria respecto al modelo base al reducir el transformer a 2,90 GB.
- Soporte de ejecucion con el adaptador MACaQ sobre Diffusers.
- No se documentan capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso, propias de modelos de lenguaje; este es un modelo de generacion de video.

## Casos de uso

- Generacion de clips de video a partir de prompts de texto: el modelo permite producir videos de 49 fotogramas a 512x896 y 16 fps con 30 pasos, adecuado para prototipado creativo en entornos con VRAM limitada.
- Investigacion en cuantizacion de modelos generativos: sirve como referencia reproducible para evaluar W4A4 con MACaQ y Diff4Diff frente al modelo Wan2.2-TI2V-5B sin cuantizar.
- Despliegue en GPUs de consumo o de gama media: al ocupar 2,90 GB el transformer, es posible ejecutar generacion de video en hardware con menos memoria que el requerido por el modelo completo.
- Creacion de contenido para redes y demostraciones: permite generar clips cortos a partir de descripciones textuales con control de semilla para reproducibilidad.
- Integracion en pipelines automatizados de generacion de video: mediante la CLI de Diffusers del repositorio MACaQ se pueden lanzar generaciones por lotes cambiando prompt, semilla y nombre de salida.
- Evaluacion de calidad de cuantizacion: util para comparar la fidelidad visual de las salidas cuantizadas frente al modelo original y decidir si la perdida compensa la reduccion de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El transformer cuantizado ocupa 2,90 GB, lo que reduce considerablemente la VRAM necesaria frente al modelo base, aunque la model card no especifica la VRAM total requerida.
- Ademas del transformer hay que cargar el codificador de texto, tokenizer, VAE y scheduler del modelo original, que consumen memoria adicional no cuantificada.
- No se indican GPU recomendadas concretas (A100, H100, RTX 4090, etc.).
- No se especifica si cabe en GPUs de consumo ni en cuales, aunque el tamano del checkpoint sugiere que es viable en tarjetas de gama media-alta; falta confirmacion oficial.
- Despliegue mediante el repositorio huawei-csl/MACaQ con Diffusers, usando la CLI `diffusers/cli.py run`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo de video.
- No se proporcionan datos de latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4 | 2.741.607.616 (pesos completos) | W4A4, correccion SVD rango 16 BF16 | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 2 likes |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | no disponible en la informacion | Sin cuantizar (BF16/FP) | no disponible | Apache 2.0 (segun licencia retenida) | Hugging Face (modelo base) |
| Otros modelos texto-a-video de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva; no se dispone de datos de benchmarks ni de especificaciones de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A4 introduce perdida de precision; la correccion SVD de rango 16 mitiga el error, pero puede haber degradacion visual frente al modelo base sin cuantizar.
- El checkpoint solo contiene el transformer cuantizado; es imprescindible disponer del modelo original Wan-AI/Wan2.2-TI2V-5B-Diffusers para cargar codificador de texto, VAE y scheduler.
- Requiere el repositorio MACaQ y sus dependencias de Diffusers; no es un checkpoint generico cargable en cualquier pipeline estandar.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, pero al ser un modelo generativo de video puede producir contenido poco realista o no fiel al prompt.
- No se especifican idiomas soportados ni limitaciones de contexto; la informacion de entrada esta en ingles y no se indica cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Wan2.2 y las condiciones del proyecto oficial.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta, por lo que su validacion por la comunidad es minima.
- En la model card se pide dar estrella al repositorio GitHub de MACaQ si se descarga o usa el modelo; es una peticion del autor, no una obligacion legal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huawei-csl/Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
- Guia Wan con Diff4Diff: https://github.com/huawei-csl/MACaQ/tree/main/diffusers#wan-with-diff4diff
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Paper Diff4Diff: https://arxiv.org/abs/2611.36272
- Proyecto oficial Wan2.2: https://github.com/Wan-Video/Wan2.2
