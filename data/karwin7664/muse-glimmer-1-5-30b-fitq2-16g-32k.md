# karwin7664/Muse-Glimmer-1.5-30B-FITQ2-16G-32k

## Resumen
Muse-Glimmer-1.5-30B-FITQ2-16G-32k es una cuantización de precisión reducida del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario karwin7664 en Hugging Face. El checkpoint emplea el formato FITQ 2.0 (versión 2.0.1), un esquema de cuantización trellis de 15 códigos, con un objetivo de tamaño de 16 GB de VRAM y una ventana de contexto declarada en el nombre de 32K. El pipeline declarado es image-text-to-text, por lo que el modelo base combina procesamiento de texto e imagen.

El interés práctico de esta ficha radica en que permite ejecutar un modelo de aproximadamente 30B en GPUs consumer de 16 GB, reduciendo el peso total de las GPU a 13,04 GiB (incluyendo 1,35 GiB correspondientes a la parte de visión en fq6), con 11,69 GiB para la parte solo de texto. El repositorio ocupa 14,0 GB en disco y la cuantización se sitúa en torno a 3,24 bits por peso (bpw). La licencia Apache-2.0 se conserva del modelo base.

La relevancia actual es alta por su aplicación a despliegues locales de modelos multimodales de tamaño medio-grande, aunque debe tenerse en cuenta que el fichero solo se puede ejecutar con el motor CUDAXceed (y sus forks), que no existe soporte documentado en llama.cpp, vLLM u Ollama, y que los requisitos concretos de hardware y los benchmarks no se han publicado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles finos no disponibles |
| Parametros totales | 4.510.993.808 según metadatos del Hub (etiquetado como 30B en el nombre y modelo base); discrepancia no aclarada en la model card |
| Parametros activos | No disponible |
| Longitud de contexto | 32K declarada en el nombre; la model card menciona rango de caché KV 32K–128K sin especificar límite oficial |
| Tipos de cuantizacion | FITQ 2.0 (v2.0.1), trellis de 15 códigos, ~3,24 bpw; visión en fq6 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (LICENSE preservado del modelo base) |
| Formato de pesos | safetensors (formato FITQ 2.0, contenedor v2) |

## Arquitectura y entrenamiento
La arquitectura corresponde a la del modelo base meta-models/Muse-Glimmer-1.5-30B, de la que la model card no detalla tipo de transformer, atención, capas ni composición del dataset de entrenamiento. El pipeline declarado es image-text-to-text, lo que supone un componente de visión integrado en el modelo; la cuantización presenta explícitamente 1,35 GiB de pesos de visión en fq6 y 11,69 GiB de pesos de texto.

La innovación técnica del checkpoint es la cuantización FITQ 2.0 (Morrowmake/fitq v2.0.1), que aplica redondeo trellis con `H_out` de dos lados y una comprobación de curación de escalas de fila con `--heal` (+0 B). El autor indica que la cuantización se evaluó directamente contra el modelo BF16 original mediante `fitq eval`, pero no se han publicado los resultados numéricos de esa evaluación en la información disponible. No hay datos sobre uso de RLHF/DPO ni sobre innovaciones de entrenamiento del modelo base.

## Capacidades
- Generación de texto y diálogo conversacional (pipeline conversational en los tags).
- Procesamiento de imagen y texto (image-text-to-text) mediante el componente de visión en fq6.
- Cuantización optimizada para GPUs de 16 GB con margen para caché KV de 32K a 128K.
- Ejecución con aceleración Tensor Core nativa en el motor CUDAXceed (NVIDIA sm_61 a sm_121a).
- Soporte en los forks de CUDAXceed: VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed.
- Compatibilidad declarada con Sm_70, sm_75, sm_80/86, sm_89, sm_90a, sm_100a/103a/120a/121a según el fork.
- No se han documentado en la model card capacidades de tool calling, agentes, matemáticas o razonamiento multietapa.
- No se ha documentado modo thinking ni etiquetas think.
- No se ha documentado la lista de idiomas soportados.

## Casos de uso
- Atención al cliente multimodal en local: con 32K de contexto declarado y pesos de 13,04 GiB, el modelo puede gestionar conversaciones de varias vueltas con imágenes en una GPU de 16 GB.
- Análisis de capturas y documentos: el pipeline image-text-to-text permite enviar capturas de pantalla, diagramas o fotografías y obtener descripciones o respuestas en formato texto, con 1,35 GiB de componente de visión en fq6.
- Prototipos de asistentes visuales en una sola RTX 4090 o RTX 5080: el tamaño de 16 GB de VRAM lo hace ejecutable en GPUs consumer de gama alta con margen para la caché KV (0,48 GiB FP16 o 0,24 GiB INT8 a 32K).
- Despliegue en Vast.ai o RunPod mediante los enlaces de 1-Click de la model card, útil para evaluar el modelo sin adquirir hardware.
- Investigación sobre cuantización trellis: comparar el comportamiento de FITQ 2.0 frente al modelo BF16 original con `fitq eval`.
- Evaluación en GPUs de generaciones diversas (Volta, Turing, Ampere, Ada, Hopper y Blackwell) usando los forks de CUDAXceed según la arquitectura disponible.
- Generación de descripciones de imágenes en entornos con privacidad de datos, al ejecutarse en infraestructura propia con CUDAXceed.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica que la cuantización se evaluó contra el modelo BF16 original con `fitq eval`, pero no incluye los números de dicha evaluación.

## Requisitos de hardware
- VRAM estimada: 13,04 GiB de pesos totales en GPU (1,35 GiB de visión en fq6); 11,69 GiB si se ejecuta solo texto. Añadir 0,48 GiB de caché KV FP16 o 0,24 GiB INT8 para 32K de contexto.
- GPU recomendadas: cualquier NVIDIA compatible con CUDAXceed (sm_61 a sm_121a). Por generación: V100/Titan V (VoltaXceed-Dense), T4/2080 Ti/Quadro RTX (TuringXceed-Dense), A100/RTX 30 (AmpereXceed-Dense), RTX 40/L40S/RTX 6000 Ada (AdaXceed-Dense), H100/H200/GH200 (HopperXceed-Dense), B200/B300/RTX 50/RTX PRO 6000 (BlackwellXceed-Dense).
- Cabe en GPU consumer de 16 GB (RTX 4090, RTX 5080, RTX 4060 Ti 16 GB siempre que la arquitectura esté soportada por el fork correspondiente).
- Opciones de despliegue: CUDAXceed y sus forks por arquitectura; no se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor de ejecución |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2-16G-32k | 4.510.993.808 (metadatos Hub); etiquetado 30B | 32K (nombre) | Apache-2.0 | CUDAXceed y forks |
| meta-models/Muse-Glimmer-1.5-30B (BF16 original) | No disponible en la información | No disponible | Apache-2.0 | Motores estándar de transformers, no confirmado |
| Otras cuantizaciones del mismo modelo base | No disponibles | No disponible | Apache-2.0 | No disponible |

No se dispone de información de benchmarks ni de otros checkpoints cuantizados que permitan una comparativa de rendimiento. La comparativa se limita a la relación con el modelo base BF16 y a las diferencias de formato y motor de ejecución.

## Limitaciones y advertencias
- Motor de ejecución restringido: el formato FITQ 2.0 solo es compatible con CUDAXceed y sus forks; no hay soporte documentado en llama.cpp, vLLM, Ollama ni TGI.
- Discrepancia en el número de parámetros: el nombre del modelo y el modelo base indican 30B, mientras que los metadatos del Hub registran 4.510.993.808 parámetros; esta diferencia no se aclara en la model card y debe verificarse antes de producción.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- No hay benchmarks publicados: el autor indica evaluación con `fitq eval` frente a BF16, pero no publica los resultados, por lo que el impacto de la cuantización en calidad no se puede cuantificar.
- Licencia Apache-2.0 conservada del modelo base, con LICENSE incluido en el repositorio; se debe mantener el aviso de licencia y la atribución al modelo original.
- Repositorio de autor individual (karwin7664) y no de la organización meta-models: conviene revisar la trazabilidad y la fecha de actualización (2026-12-30) antes de usar en producción.
- La cuantización trellis a ~3,24 bpw puede degradar tareas de precisión (matemáticas, código, razonamiento largo) respecto al BF16 original; no hay datos que midan dicha degradación.
- Riesgo de alucinación no evaluado en la información disponible.
- El contexto de 32K del nombre puede diferir del límite real del modelo base; la model card menciona rangos de caché KV de 32K a 128K sin confirmar el máximo oficial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ2-16G-32k
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- CUDAXceed (integración de inferencia FITQ 2.0): https://github.com/wjsghk7664/CUDAXceed
- Forks de CUDAXceed: https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización FITQ (Morrowmake/fitq): https://github.com/Morrowmake/fitq
- Forks Dense de CUDAXceed: https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantillas de despliegue en nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FMuse-Glimmer-1.5-30B-FITQ2-16G-32k
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- X (Twitter) del proyecto: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
