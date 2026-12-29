# karwin7664/Muse-Glimmer-1.5-30B-FITQ2-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-4.5bpw es un checkpoint cuantizado del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario karwin7664. Se trata de una cuantización de tipo trellis (FITQ 2.0, versión v2.0.1) con una tasa efectiva de 4,50 bits por peso (bpw), pensada para ejecutar el modelo en GPU de 24 GB de VRAM manteniendo una precisión alta. El pipeline declarado en el Hub es `image-text-to-text`, por lo que el modelo base es un modelo de lenguaje con capacidad de visión.

El problema que resuelve es el de desplegar un modelo de 30B parámetros (5.504.723.856 parámetros registrados en los metadatos del Hub para este checkpoint) en hardware de consumo o estaciones de trabajo con 24 GB, sin recurrir a cuantizaciones de 4 bits estándar (GPTQ, AWQ) que degradan más la precisión. Según la model card, los pesos totales en GPU ocupan 16,74 GiB (17,97 GB), incluyendo 1,35 GiB para la parte de visión en formato `fq6`; solo el texto ocupa 15,39 GiB.

Es relevante ahora porque combina dos piezas poco comunes: el formato FITQ 2.0, un cuantizador trellis de 15 códigos desarrollado en el repositorio `Morrowmake/fitq`, y el ecosistema CUDAXceed, una familia de motores de inferencia nativos para GPUs NVIDIA desde Volta (`sm_70`) hasta Blackwell (`sm_121a`). La licencia Apache-2.0 se mantiene del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline `image-text-to-text`); detalles internos no disponibles |
| Parametros totales | 5.504.723.856 (metadatos del Hub); el nombre del modelo indica 30B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona margen para "long-context KV cache", sin cifra) |
| Tipos de cuantizacion | FITQ 2.0 (trellis, 15 codigos, redondeo trellis bilateral `H_out`), tasa efectiva 4,50 bpw; vision en `fq6` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | FITQ 2.0 sobre safetensors, 6 shards; tamano del repo 18,0 GB |

## Arquitectura y entrenamiento

El checkpoint deriva de `meta-models/Muse-Glimmer-1.5-30B` mediante cuantizacion post-entrenamiento con FITQ 2.0 (v2.0.1), un cuantizador trellis de 15 codigos que emplea redondeo trellis bilateral con `H_out`. La cuantizacion se evaluo directamente contra el modelo BF16 original mediante `fitq eval`, segun indica la model card, aunque no se publican los resultados numericos de esa evaluacion. El checkpoint se distribuye en 6 shards safetensors y ocupa 18,0 GB en el repositorio.

No se dispone de informacion sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones arquitectonicas internas (atencion, MoE, decodificacion especulativa). La model card del checkpoint cuantizado se centra exclusivamente en el proceso de cuantizacion y en el ecosistema de motores de ejecucion compatible. Conviene senalar que la libreria declarada en el Hub es `trellis`, no `transformers`, lo que implica que la carga del modelo requiere el ecosistema CUDAXceed o el evaluador de referencia de `fitq`.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Procesamiento de imagen y texto combinados (`image-text-to-text`), con una parte de vision cuantizada en `fq6` de 1,35 GiB.
- Razonamiento visual basico derivado de su naturaleza multimodal; el alcance exacto no esta documentado en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; el Hub no lista idiomas.
- Modo de razonamiento explicito con etiquetas think: no documentado en la informacion disponible.

## Casos de uso

- Descripcion automatica de imagenes en catalogos de producto: el modelo acepta pares imagen-texto y puede generar descripciones a partir de fotos; con 1,35 GiB de vision y 15,39 GiB de texto cabe en una RTX 4090 de 24 GB junto con un KV cache de cierta longitud.
- Asistentes conversacionales con entrada visual: en atencion al cliente, el usuario puede adjuntar capturas o fotos y el modelo responde en texto; el pipeline `image-text-to-text` cubre ese flujo directamente.
- Analisis de documentos escaneados y graficos: extraccion de informacion de imagenes acompanadas de preguntas en texto, usando el motor CUDAXceed para inferencia de baja latencia en GPU Ampere o Ada.
- Evaluacion comparativa de metodologias de cuantizacion: investigadores que comparen FITQ 2.0 a 4,50 bpw frente a BF16 (el autor indica que se evaluo con `fitq eval`) o frente a GPTQ/AWQ, usando este checkpoint como artefacto de referencia reproducible.
- Despliegue en estaciones de trabajo con V100 o T4: el ecosistema CUDAXceed incluye forks nativos para Volta (`sm_70`) y Turing (`sm_75`), lo que permite ejecutar el checkpoint en hardware de generaciones anteriores que los stacks habituales ya no soportan.
- Prototipos de agentes autonomos con percepcion visual sobre hardware de consumo: aunque no se documenta tool calling, el modelo puede integrarse como generador en pipelines de vision-lenguaje sobre una GPU de 24 GB sin recurrir a infraestructura en la nube.
- Procesos de moderacion de contenido multimodal en entornos on-premise: al caber en 24 GB y ser Apache-2.0, puede desplegarse localmente sin dependencia de API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint fue evaluado con `fitq eval` frente al modelo BF16 original, pero no incluye ninguna cifra de precision, perplejidad ni tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,74 GiB de pesos totales en GPU (17,97 GB), de los cuales 15,39 GiB corresponden al texto y 1,35 GiB a la vision en `fq6`. Con KV cache y overhead hay que anadir la memoria proporcional a la longitud de contexto, no cuantificada en la informacion disponible.
- GPU recomendadas: RTX 4090 o RTX 6000 Ada (24 GB, `sm_89`), L40S (48 GB, `sm_89`), A100 (40/80 GB, `sm_80`), H100/H200 (`sm_90a`), B200/RTX PRO 6000/RTX 50 (`sm_100a/103a/120a/121a`).
- Cabe en GPU de consumo de 24 GB (RTX 3090, RTX 4090, RTX 5090). No cabe en GPUs de 16 GB o menos con la tasa de 4,50 bpw.
- Opciones de despliegue: CUDAXceed (hub unificado y forks por arquitectura: VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed); evaluador de referencia y verificador de `fitq`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona ejecucion a velocidad nativa de Tensor Core con CUDAXceed v1.1.0, sin cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros checkpoints cuantizados comparables del mismo modelo base ni resultados de benchmarks que permitan una comparativa cuantitativa. Como referencia estructural, el propio modelo BF16 original (`meta-models/Muse-Glimmer-1.5-30B`) seria la alternativa natural, con mayor huella de VRAM y sin cuantizacion trellis, pero no se dispone de sus cifras de memoria ni de rendimiento en la informacion disponible.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre del modelo indica 30B, pero los metadatos del Hub registran 5.504.723.856 parametros. No se aclara en la informacion disponible si el nombre se refiere al modelo base y los metadatos al checkpoint cuantizado, o si hay otro motivo.
- La cuantizacion a 4,50 bpw introduce degradacion de precision respecto al BF16; la model card no publica cifras que permitan cuantificarla.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un caveat estandar en modelos de lenguaje y vision-lenguaje.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue fiable.
- Contexto maximo no documentado: impide planificar aplicaciones que dependan de ventanas largas.
- Dependencia de toolchain: el modelo usa la libreria `trellis` y el formato FITQ 2.0; no es cargable con `transformers`, vLLM o llama.cpp estandar. El soporte nativo en CUDAXceed esta dirigido a la version v1.1, lo que introduce una dependencia de versiones concretas.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion de avisos; el fichero LICENSE se conserva en el repositorio. No obstante, el modelo base y los datos de entrenamiento no se documentan en esta ficha, por lo que las obligaciones heredadas del modelo original no pueden verificarse aqui.
- El repositorio tiene 1.816 descargas y 0 likes: senal de adopcion limitada y poca validacion por parte de la comunidad.
- El README es mayoritariamente promocional del ecosistema CUDAXceed y no incluye informacion tecnica del modelo base.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ2-4.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU de CUDAXceed: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X de CUDAXceed: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
- Cuantizador FITQ: https://github.com/Morrowmake/fitq
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed-Dense · https://github.com/wjsghk7664/TuringXceed-Dense · https://github.com/wjsghk7664/AmpereXceed-Dense · https://github.com/wjsghk7664/AdaXceed-Dense · https://github.com/wjsghk7664/HopperXceed-Dense · https://github.com/wjsghk7664/BlackwellXceed-Dense
- Forks MoE + Dense: https://github.com/wjsghk7664/VoltaXceed · https://github.com/wjsghk7664/TuringXceed · https://github.com/wjsghk7664/AmpereXceed · https://github.com/wjsghk7664/AdaXceed · https://github.com/wjsghk7664/HopperXceed · https://github.com/wjsghk7664/BlackwellXceed
