# IteraCompute/Molmo3-8B-MXFP4

## Resumen

Molmo3-8B-MXFP4 es una cuantización de 4 bits en formato OCP MXFP4 del modelo multimodal allenai/Molmo3-8B, publicada por IteraCompute. El modelo base, desarrollado por el Allen Institute for AI (AllenAI), es un modelo de imagen-a-texto de 8.695 millones de parámetros orientado a tareas de conversación multimodal, incluyendo grounding visual y localización espacial. La cuantización reduce el peso del checkpoint de 32,39 GiB a 9,95 GiB, un 69,3% menos, manteniendo intactas las cabezas de visión, conector y localización.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de 8B en hardware de consumo y aceleradores con soporte de FP4, como Blackwell, Hopper/Ampere vía Marlin y AMD ROCm. El formato OCP MXFP4 con group_size=32 y escalas E8M0 es un estándar abierto, lo que facilita la portabilidad entre proveedores de hardware. La licencia Apache-2.0 del modelo base se mantiene.

El resultado es un checkpoint de 10,7 GB en safetensors con 877 tensores distribuidos en 3 shards, verificado con SHA256SUMS, que conserva precisión nativa en los subsistemas críticos de visión y grounding mientras comprime solo las 144 matrices del backbone del transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + conector + LLM backbone) |
| Parametros totales | 8.695.178.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4, group_size=32, escalas E8M0 con seleccion MSE entre 3 candidatas; pesos empaquetados mxfp4-pack-quantized |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 3 shards, 877 tensores |

## Arquitectura y entrenamiento

El modelo base Molmo3-8B es un sistema multimodal compuesto por un codificador de visión (model.vit.*), un conector (model.connector.*) y un backbone de transformer de lenguaje (model.transformer.blocks.*). Incluye cabezas especializadas de grounding, subpatch, máscara y localización espacial, además de embeddings de tokens (wte) y cabeza de salida (lm_head). La cuantización MXFP4 actúa únicamente sobre las 144 matrices lineales del backbone, que ocupan 3,44 GiB, mientras que los 6,52 GiB restantes corresponden a subsistemas protegidos que se mantienen en precisión nativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta publicación es la cuantización MXFP4 con escalas E8M0 seleccionadas por error cuadrático medio entre tres candidatas, que logra un SQNR medio de reconstrucción lineal de 18,920 dB (mínimo 17,99 dB, RMSE relativo aproximado del 11,32%). El checkpoint es compatible con decodificación Marlin en Blackwell, Hopper y Ampere, y con ROCm en AMD.

## Capacidades

- Generación de texto e imagen-a-texto en formato conversacional multi-turno.
- Comprensión visual: descripción de imágenes, respuesta a preguntas sobre contenido visual.
- Grounding visual y localización espacial mediante cabezas dedicadas de subpatch, máscara y localización.
- Razonamiento multimodal combinando contexto visual y textual.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistencia visual conversacional: el modelo puede mantener diálogos multi-turno sobre imágenes, respondiendo preguntas de seguimiento y manteniendo el contexto visual entre turnos, gracias a su pipeline image-text-to-text.
- Grounding y localización de objetos: las cabezas de subpatch y localización, conservadas en precisión nativa, permiten señalar regiones concretas de una imagen, útil en anotación automática de datasets y verificación de contenido.
- Despliegue en hardware de consumo: con 9,95 GiB de pesos cuantizados, el modelo cabe en GPUs consumer con 12-16 GB de VRAM, lo que habilita prototipado local de aplicaciones multimodales sin infraestructura de centro de datos.
- Inferencia en aceleradores AMD: la compatibilidad con ROCm permite ejecutar el modelo en GPUs AMD, ampliando las opciones de despliegue frente a alternativas dependientes de CUDA.
- Procesamiento de documentos con imágenes: extracción de información de capturas, formularios o diagramas combinando el codificador de visión con el backbone de lenguaje.
- Evaluación comparativa de cuantizaciones: al existir una versión gemela NVFP4, este checkpoint sirve para medir el impacto de MXFP4 frente a NVFP4 en tareas multimodales sobre el mismo modelo base.
- Servicio de inferencia con vLLM: el formato compressed-tensors y el soporte Marlin permiten desplegar el modelo en servidores vLLM con kernels optimizados para FP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento reportado es la métrica de reconstrucción de la cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio de reconstruccion lineal | 18,920 dB |
| SQNR minimo | 17,99 dB |
| RMSE relativo aproximado | 11,32% |
| Reduccion de tamano del checkpoint | 69,3% (32,39 GiB a 9,95 GiB) |
| Matrices cuantizadas | 144 (backbone del transformer) |
| Subsistemas en precision nativa | vit, connector, cabezas de grounding, wte, lm_head, norms |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GiB solo para pesos; con overhead de activaciones y contexto, se recomienda 12-16 GB para uso práctico.
- GPUs recomendadas: NVIDIA Blackwell (soporte nativo FP4), Hopper y Ampere vía kernels Marlin (A100, H100), y GPUs AMD con ROCm.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más de VRAM, como RTX 3060 12GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: vLLM con soporte compressed-tensors y Marlin; llama.cpp y Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Molmo3-8B-MXFP4 | 8,695B | no disponible | MXFP4 (4 bits) | Apache-2.0 | Hugging Face |
| IteraCompute/Molmo3-8B-NVFP4 | 8,695B (base) | no disponible | NVFP4 (4 bits) | Apache-2.0 | Hugging Face |
| allenai/Molmo3-8B | 8,695B | no disponible | BF16/FP16 nativo | Apache-2.0 | Hugging Face |

La comparación se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de rendimiento frente a otros modelos multimodales de tamaño similar. La diferencia principal entre MXFP4 y NVFP4 es el formato de cuantización: MXFP4 es un estándar abierto OCP con escalas E8M0 por grupo de 32, mientras que NVFP4 es el formato de NVIDIA.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de precisión en el backbone: SQNR medio de 18,920 dB y RMSE relativo del 11,32%, que puede degradar tareas sensibles a matices finos del lenguaje.
- Riesgo de alucinación inherente al modelo base; la cuantización puede amplificarlo en generaciones largas o razonamientos complejos.
- No se dispone de información sobre sesgos conocidos, cobertura idiomática ni limitaciones de contexto del modelo base en la documentación proporcionada.
- El soporte de tool calling, agentes y modo thinking no está confirmado; no asumir estas capacidades en producción sin validación.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base allenai/Molmo3-8B antes de uso comercial.
- El despliegue óptimo requiere kernels específicos (Marlin, ROCm); en hardware sin soporte FP4 la inferencia puede recurrir a de-cuantización con penalización de rendimiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Molmo3-8B-MXFP4
- Modelo base: https://huggingface.co/allenai/Molmo3-8B
- Version gemela NVFP4: https://huggingface.co/IteraCompute/Molmo3-8B-NVFP4
- Coleccion HF de cuantizaciones: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio del toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio de IteraCompute: https://iteracompute.com/
