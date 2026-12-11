# Algohash-inc/DeepHash-V5

## Resumen

DeepHash-V5 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Algohash-inc, publicado en Hugging Face bajo licencia Apache 2.0 y con acceso restringido (gated). Con 14.404.786.224 parámetros totales (aproximadamente 14,4 mil millones) y un tamaño de repositorio de 19,2 GB, se distribuye en formato safetensors con cuantización de 8 bits generada mediante NVIDIA ModelOpt, e incluye pesos en NVFP4 para despliegue optimizado en vLLM. La arquitectura es de tipo Mixture of Experts (MoE), según indican las etiquetas del repositorio, aunque no se detalla el número de parámetros activos.

El modelo está orientado a flujos agénticos y a la integración mediante tool calling y function calling, capacidades que aparecen de forma explícita en sus etiquetas. Su pipeline principal es image-text-to-text, lo que indica que acepta entradas combinadas de imagen y texto y genera respuestas textuales. Los idiomas declarados son chino (zh) e inglés (en), sin que se mencione el español entre los soportados.

La relevancia de DeepHash-V5 radica en su combinación de multimodalidad, arquitectura MoE y cuantizaciones de bajo bit (8 bits y NVFP4) pensadas para inferencia eficiente en vLLM. No obstante, el repositorio no incluye model card con detalles de entrenamiento, benchmarks ni especificaciones completas de contexto, por lo que buena parte de los datos técnicos debe marcarse como no disponible. El acceso requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal imagen-texto-a-texto |
| Parametros totales | 14.404.786.224 (aprox. 14,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (ModelOpt), NVFP4 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con variantes cuantizadas 8-bit y NVFP4) |

## Arquitectura y entrenamiento

DeepHash-V5 emplea una arquitectura Mixture of Experts (MoE) con capacidad multimodal de entrada imagen-texto, según las etiquetas del repositorio (`moe`, `image-text-to-text`). La naturaleza MoE implica que, en cada paso de inferencia, solo se activa un subconjunto de los parámetros totales, lo que permite desacoplar la capacidad del modelo del coste computacional por token. Sin embargo, el repositorio no especifica el número de expertos, el número de parámetros activos por token ni la configuración del router.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Las etiquetas hacen referencia a varios identificadores arXiv (2510.06303, 2509.24389, 2508.15487, 2502.09992, 2505.19223), que probablemente documentan componentes o metodologías relacionadas, pero el contenido de dichos papers no se ha proporcionado y no puede atribuirse con certeza al modelo. Tampoco se detalla ninguna innovación técnica específica más allá del uso de cuantización NVFP4 y 8-bit ModelOpt para el despliegue.

## Capacidades

- Generación de texto conversacional multimodal: acepta entradas de imagen y texto y produce respuestas textuales, según el pipeline `image-text-to-text`.
- Soporte de tool calling y function calling, indicado explícitamente en las etiquetas del modelo.
- Orientación a flujos agénticos (`agent`), lo que sugiere capacidad para razonamiento multi-paso y orquestación de herramientas.
- Multilingüismo limitado a chino e inglés según los idiomas declarados.
- Cuantización de 8 bits y NVFP4 para inferencia eficiente en vLLM.
- No se ha documentado soporte de audio, thinking mode ni otras capacidades especiales en la información disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o imágenes enviadas por el usuario junto con texto para resolver incidencias, gracias a su pipeline image-text-to-text y su naturaleza conversacional.
- Automatización de soporte técnico con herramientas: mediante tool calling, puede consultar APIs internas, abrir tickets o recuperar información de sistemas externos dentro de un flujo agéntico.
- Análisis de documentos escaneados: extracción y resumen de información a partir de imágenes de facturas, formularios o informes, combinando entrada visual y generación textual.
- Asistentes de compra o e-commerce: interpretación de imágenes de productos y generación de descripciones o recomendaciones en chino e inglés.
- Pipelines de agentes con vLLM: al distribuirse con pesos NVFP4 y 8-bit optimizados para vLLM, es adecuado para despliegues de alta concurrencia en los que se requiere tool calling y razonamiento multi-paso.
- Moderación de contenido visual: clasificación y descripción de imágenes con texto asociado en entornos donde se requiere procesamiento conjunto de ambas modalidades.
- Investigación en modelos MoE multimodales: su licencia Apache 2.0 y su formato safetensors permiten fine-tuning e inspección de la arquitectura, aunque el acceso es restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 14,4 B parámetros en 8 bits, se requieren aproximadamente 15-16 GB solo para pesos, más overhead de activaciones y caché KV; con NVFP4 el requisito de pesos baja a unos 8-9 GB, aunque el total depende de la longitud de contexto (no disponible).
- GPU recomendadas: para 8-bit, GPUs con 24 GB o más (RTX 4090, L40S, A100 40 GB); para NVFP4, GPUs Blackwell (B200, RTX 5090) que soportan nativamente ese formato.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización 8-bit para contextos moderados; en GPUs con menos VRAM requeriría cuantizaciones adicionales no publicadas.
- Opciones de despliegue: vLLM es la librería declarada y el formato NVFP4 está optimizado para ella; no se confirma soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| DeepHash-V5 | 14,4 B (MoE) | no disponible | Apache 2.0 | Si (imagen-texto) | Acceso gated, cuantizacion NVFP4/8-bit |
| Qwen2.5-VL-7B | 7 B | 32k (tipico) | Apache 2.0 | Si | Referencia multimodal open source |
| InternVL2.5-8B | 8 B | 32k+ | Apache 2.0 (segun variante) | Si | Alternativa multimodal |
| Mixtral 8x7B | 46,7 B (12,9 B activos) | 32k | Apache 2.0 | No | Referencia MoE texto |

La comparativa es orientativa: no se dispone de datos de rendimiento de DeepHash-V5 que permitan una comparación cuantitativa. Los modelos alternativos se incluyen por categoría y licencia, no por resultados medidos frente a DeepHash-V5.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar la reproducibilidad y el uso en entornos automatizados.
- Idiomas limitados a chino e inglés: no se declara soporte de español, por lo que su uso en castellano no está garantizado.
- Ausencia de model card detallada: no hay información sobre datos de entrenamiento, sesgos, alineación ni evaluación, lo que dificulta la auditoría.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks publicados no puede acotarse su magnitud.
- Contexto no documentado: se desconoce la ventana máxima, lo que impide planificar despliegues con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales de uso.
- La cuantización NVFP4 requiere hardware compatible (Blackwell); en GPUs anteriores habrá que usar la variante 8-bit.
- No se documentan limitaciones específicas de sesgo ni de robustez multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/Algohash-inc/DeepHash-V5
- Referencias arXiv citadas en las etiquetas (contenido no verificado en esta ficha):
  - https://arxiv.org/abs/2510.06303
  - https://arxiv.org/abs/2509.24389
  - https://arxiv.org/abs/2508.15487
  - https://arxiv.org/abs/2502.09992
  - https://arxiv.org/abs/2505.19223
