# cortex-ai-nova/NOVA-Judex-4.8-Omni-ft

## Resumen

NOVA-Judex-4.8-Omni-ft es un ajuste fino (fine-tuning) del modelo multimodal LiquidAI/LFM3-Omni-2B, publicado por el usuario cortex-ai-nova en Hugging Face. Se trata de un modelo de 2.166.928.384 parámetros (aproximadamente 2,17 mil millones) orientado a la tarea image-text-to-text, es decir, generación de texto condicionada por entradas de imagen y texto. El ajuste se realizó mediante LoRA con rango 8, posteriormente fusionado en los pesos base en precisión BF16.

El modelo se distribuye con la librería transformers y requiere código personalizado (trust_remote_code), además de estar disponible en formato safetensors y GGUF. La model card indica que el ajuste se centró en la salida de texto; la generación de voz no fue objeto de entrenamiento. Esta distinción es relevante porque el modelo base LFM3-Omni-2B es un modelo ómnimodal (texto, imagen y audio) y el ajuste podría haber degradado parcialmente las capacidades no textuales.

La relevancia de este modelo es limitada y muy específica: es una variante experimental de un modelo pequeño, con escasa tracción (356 descargas y 1 like en el momento de la consulta) y una model card escasa y parcialmente inconsistente (el título interno menciona "NOVA-Spark-4" y una ruta de ejemplo distinta a la del repositorio). Resulta útil como ejemplo de fine-tuning ligero sobre una arquitectura ómnimodal compacta, pero no debe considerarse una opción madura para producción sin una evaluación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM3 Omni (transformers, código personalizado); detalles internos no disponibles |
| Parámetros totales | 2.166.928.384 (aproximadamente 2,17 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | safetensors en BF16; GGUF (según tags del repositorio); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0; license: other) |
| Formato de pesos | safetensors y GGUF |
| Modelo base | LiquidAI/LFM3-Omni-2B |
| Modalidades | imagen, texto y audio (base ómnimodal); el ajuste afecta a la salida de texto |
| Tamaño del repositorio | 9,1 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-Omni-2B, un modelo ómnimodal de la familia LFM3 de Liquid AI. La información disponible no detalla la arquitectura interna del modelo base (si es un transformer convencional, híbrido o con componentes de espacio de estados), por lo que este dato debe considerarse no disponible. Lo que sí se conoce es que el ajuste fino se aplicó mediante LoRA con rango 8 y posteriormente se fusionó en los pesos base en BF16, lo que implica un coste de entrenamiento bajo y un cambio acotado en los pesos originales.

Los datos de entrenamiento declarados son tres conjuntos: yahma/alpaca-cleaned (instrucciones generales en inglés), mlabonne/FineTome-100k (mezcla de instrucciones de alta calidad) y hf-internal-testing/librispeech_asr_dummy (un conjunto de prueba de ASR, de tamaño mínimo y pensado para tests, no para entrenamiento real). Esta combinación sugiere un ajuste orientado a instrucciones textuales con un componente menor de audio, sin que se documenten número de tokens, composición exacta ni uso de RLHF o DPO. No se declaran innovaciones técnicas propias más allá de la herencia del modelo base.

## Capacidades

- Generación de texto conversacional a partir de instrucciones, heredada del ajuste sobre alpaca-cleaned y FineTome-100k.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), con salida textual.
- Capacidades de audio heredadas del modelo base LFM3-Omni-2B, aunque la model card no garantiza su calidad tras el ajuste.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; los datasets de ajuste son mayoritariamente en inglés.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Prototipado de asistentes multimodales ligeros: el modelo puede recibir una imagen y una pregunta textual y devolver una respuesta en texto, lo que permite construir demos de descripción de imágenes o respuesta a preguntas visuales en entornos con recursos limitados, dado su tamaño de aproximadamente 2,17 mil millones de parámetros.
- Experimentación académica con fine-tuning LoRA: sirve como referencia reproducible de cómo ajustar un modelo ómnimodal compacto con LoRA r=8 y fusionar los pesos, útil para investigar el impacto del ajuste en las capacidades no textuales.
- Evaluación de la degradación multimodal: al haberse ajustado solo la salida de texto, es un caso de estudio para medir cuánto se pierde en audio e imagen tras el fine-tuning, comparándolo con el modelo base.
- Generación de texto asistida por imagen en inglés: para tareas de captioning o respuesta a preguntas sobre imágenes en contextos donde el inglés sea aceptable y no se requiera alta precisión.
- Base para pipelines de investigación en visión-lenguaje: integrable en transformers con AutoModelForMultimodalLM, adecuado para entornos de experimentación con código personalizado.
- Despliegue en local con GGUF: la disponibilidad de pesos GGUF permite probar el modelo en estaciones de trabajo con GPU de consumo, aunque el rendimiento real no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,3 GB solo para pesos (2,17 mil millones de parámetros × 2 bytes), más overhead de activaciones y del procesador multimodal; en la práctica, se recomienda al menos 8 GB de VRAM.
- VRAM estimada en cuantización GGUF de 8 bits: alrededor de 2,2 GB para pesos; en 4 bits, alrededor de 1,1 GB, más overhead.
- GPU recomendadas: tarjetas de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 pueden alojar el modelo; para producción, A100 o H100 son sobredimensionadas para este tamaño, pero válidas para lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más en BF16 y en GPU con 4-6 GB usando GGUF cuantizado.
- Opciones de despliegue: transformers con trust_remote_code (vía AutoModelForMultimodalLM y AutoProcessor); llama.cpp u Ollama para los pesos GGUF, siempre que la arquitectura LFM3 Omni esté soportada por esas herramientas; vLLM y TGI no está confirmado que soporten esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-Judex-4.8-Omni-ft | 2,17 mil millones | no disponible | imagen, texto, audio | LFM Open License v1.0 | Hugging Face, safetensors y GGUF |
| LiquidAI/LFM3-Omni-2B (base) | aproximadamente 2 mil millones | no disponible | imagen, texto, audio | LFM Open License v1.0 | Hugging Face |
| Alternativas de tamaño similar (por ejemplo, Qwen2-VL-2B o SmolVLM) | aproximadamente 2 mil millones | no disponible en esta ficha | imagen y texto | licencias propias de cada modelo | Hugging Face |

La comparación con alternativas de la misma categoría no puede completarse con datos verificados en la información proporcionada; los modelos citados se incluyen solo como referencia de categoría y sus especificaciones deben consultarse en sus respectivas fichas.

## Limitaciones y advertencias

- La model card es escasa e inconsistente: el título interno dice "NOVA-Spark-4" y la ruta de ejemplo apunta a "cortex-ai-nova/NOVA-Spark-4-Omni", distinta del ID real del repositorio.
- El ajuste solo cubre la salida de texto; las capacidades de audio e imagen pueden haberse degradado respecto al modelo base y no se han documentado evaluaciones.
- Los datasets de ajuste son mayoritariamente en inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de 2 mil millones de parámetros ajustados con instrucciones; no hay evaluaciones publicadas que lo cuantifiquen.
- La licencia LFM Open License v1.0 impone condiciones específicas para uso comercial; debe revisarse el enlace de licencia antes de cualquier despliegue en producción.
- Requiere trust_remote_code, lo que implica ejecutar código del autor del modelo; conviene auditar el código antes de usarlo en entornos sensibles.
- El conjunto librispeech_asr_dummy es un conjunto de prueba, no de entrenamiento, lo que sugiere un ajuste de audio poco riguroso.
- Sin datos de benchmarks, contexto ni idiomas, no es recomendable para producción sin una evaluación propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Judex-4.8-Omni-ft
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LICENSE
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset mlabonne/FineTome-100k: https://huggingface.co/datasets/mlabonne/FineTome-100k
- Dataset hf-internal-testing/librispeech_asr_dummy: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
