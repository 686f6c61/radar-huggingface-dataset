# Kimokiki333/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4 es la versión cuantizada en NVFP4 del modelo vision-lenguaje Nemotron 3.5 Super VL de NVIDIA, publicado por el usuario Kimokiki333 como derivado del checkpoint BF16 original. Combina capas intercaladas de Mamba-2, Mixture-of-Experts (MoE) y atención, junto con un codificador visual C-RADIO y un conector visión-lenguaje, lo que le permite procesar texto, imágenes y vídeo como entrada y generar texto.

El modelo cuenta con 120.000 millones de parámetros totales y 12.000 millones activos por token, y soporta contextos de hasta 1 millón de tokens. La cuantización NVFP4 reduce los requisitos de memoria del checkpoint BF16 mediante destilación con conciencia de cuantización, lo que facilita su despliegue en hardware como una DGX Spark, una RTX PRO 6000, una H200, dos H100 o una GB200.

Su relevancia actual reside en que ofrece capacidades de razonamiento, generación de código, uso de herramientas, comprensión de documentos y vídeo en un formato de pesos de 8 bits (modelopt_mixed) compatible con endpoints de transformers, con decodificación especulativa nativa mediante Multi-Token Prediction (MTP) y un modo de razonamiento configurable a través de la plantilla de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + Transformer con Mixture-of-Experts y codificador visual C-RADIO |
| Parámetros totales | 120B |
| Parámetros activos | 12B (MoE) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantización | NVFP4 (pesos cuantizados en precisión mixta); el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en los tags) |
| Formato de pesos | safetensors (librería transformers, custom_code, 8-bit, modelopt_mixed) |

## Arquitectura y entrenamiento

La arquitectura es un híbrido de Mamba-2, capas de atención y Mixture-of-Experts, con un codificador visual C-RADIO y un conector visión-lenguaje que integra las representaciones visuales en el espacio del modelo de lenguaje. El modelo incorpora Multi-Token Prediction (MTP), que habilita decodificación especulativa nativa y permite servir el modelo con un modelo borrador (por ejemplo, NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-LiLiCorr) y varios tokens especulativos por paso.

La versión NVFP4 se obtiene mediante destilación con conciencia de cuantización a partir del modelo BF16 original (nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información no está disponible en la documentación proporcionada. El modo de razonamiento es configurable mediante la plantilla de chat con el parámetro `enable_thinking` (valores `off`, `on (medium)` y `on`), y el muestreo recomendado es temperatura 1.0 y top_p 0.95 para texto, y temperatura 0.6 y top_p 0.95 para visión.

## Capacidades

- Generación de texto y razonamiento configurable en varios niveles (desactivado, medio y activado).
- Generación de código y uso de herramientas (tool calling), con soporte de elección automática de herramienta y parser `qwen3_coder` en vLLM.
- Comprensión de documentos e imágenes (pipeline image-text-to-text).
- Comprensión de vídeo, con parámetros de muestreo de fotogramas (fps y número de fotogramas) y tasa de poda de vídeo.
- Razonamiento multi-paso y comportamiento orientado a agentes, con parser de razonamiento `nemotron_v3`.
- Capacidades multilingües en inglés, español, francés, alemán, italiano y japonés.
- Decodificación especulativa nativa mediante Multi-Token Prediction (MTP).
- Modo de razonamiento con presupuesto de tokens ajustable a través de la plantilla de chat.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1M tokens, manteniendo el hilo de la conversación y consultando documentación extensa sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisar parches, generar pruebas o invocar herramientas externas mediante el parser `qwen3_coder`.
- Análisis de documentos técnicos y financieros: al aceptar imágenes y texto, puede extraer información de informes escaneados, tablas y gráficos, y razonar sobre ellos en varios pasos.
- Comprensión de vídeo para monitorización o análisis de contenido: con muestreo configurable de fotogramas (por ejemplo, 2 fps y 256 fotogramas) y poda de vídeo, resulta adecuado para resumir o clasificar secuencias audiovisuales.
- Asistentes de investigación multilingües: cubre seis idiomas y puede resumir, traducir y responder preguntas sobre material en inglés, español, francés, alemán, italiano y japonés.
- Agentes autónomos con razonamiento controlado: el modo `enable_thinking` permite ajustar el presupuesto de razonamiento según el coste y la precisión requeridos, útil en flujos de trabajo con múltiples pasos y llamadas a herramientas.
- Despliegue en entornos con recursos limitados: la cuantización NVFP4 y el MTP permiten servir el modelo en una DGX Spark o una RTX PRO 6000, reduciendo el coste de infraestructura frente al checkpoint BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card no proporciona cifras de VRAM y advierte que no debe inferirse el tamaño de pesos ni la VRAM a partir del recuento de parámetros.
- GPU recomendadas según la model card: 1× DGX Spark (GB10), 1× NVIDIA RTX PRO 6000, 1× H200, 2× H100 o 1× GB200.
- Compatibilidad con GPU de consumo: la model card solo menciona la DGX Spark y la RTX PRO 6000 como opciones de una sola GPU; no se confirma compatibilidad con otras GPU de consumo.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:nightly-cf5cea2da37d3dfed27d2e0aa3041c3e553c2d57`) con backend Mamba `flashinfer`, caché SSM en float16, decodificación especulativa `dflash` y 7 tokens especulativos; también se mencionan ejemplos con SGLang.
- Latencia y throughput estimados: no disponibles; la configuración de vLLM para DGX Spark usa `--max-num-seqs 1` y `--gpu-memory-utilization 0.75`, lo que sugiere un despliegue de una sola secuencia concurrente en ese hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4 | 120B totales, 12B activos | Hasta 1M tokens | OpenMDW-1.1 | Hugging Face (este repositorio) |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | 120B totales, 12B activos | Hasta 1M tokens | OpenMDW-1.1 | Hugging Face (modelo base) |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-LiLiCorr | No disponible | No disponible | No disponible | Hugging Face (modelo borrador para decodificación especulativa) |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; no disponible.
- Riesgo de alucinación: no se detalla en la documentación proporcionada; como modelo generativo de gran escala, es esperable, pero no hay una evaluación publicada en la información disponible.
- Limitaciones de contexto o idioma: el contexto máximo es de 1M tokens, pero las configuraciones de despliegue concretas pueden reducirlo; los idiomas soportados se limitan a inglés, español, francés, alemán, italiano y japonés.
- Restricciones de licencia: la licencia OpenMDW-1.1 se etiqueta como "other" en los tags; debe revisarse el texto completo en openmdw.ai antes de un uso comercial, aunque la model card indica que el modelo está listo para uso comercial o no comercial.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- El despliegue con vLLM requiere `--trust-remote-code` y código personalizado (`custom_code`), lo que implica revisar el código remoto antes de ejecutarlo en producción.
- La configuración de vLLM proporcionada está pensada específicamente para DGX Spark (GB10) con una sola secuencia concurrente; otros entornos requerirán ajustes.
- El modelo es una cuantización NVFP4 del checkpoint BF16; puede presentar degradación de precisión respecto al original, aunque la model card no cuantifica esa pérdida.

## Enlaces

- [Hugging Face: Kimokiki333/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4](https://huggingface.co/Kimokiki333/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4)
- [Modelo base BF16: nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16)
- [Modelo borrador para decodificación especulativa: nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-LiLiCorr](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-LiLiCorr)
- [Licencia OpenMDW-1.1](https://openmdw.ai/license/1-1/)
- [Página de desarrollador de Nemotron](https://developer.nvidia.com/nemotron)
- [Informe técnico de NVIDIA Nemotron 3.5 Super y Lightning](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Super-and-Lightning-Technical-Report.pdf)
- [Colección de datasets de preentrenamiento de Nemotron](https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets)
- [Discord de NVIDIA AI Developer](https://discord.gg/9xpKQtVvrk)
