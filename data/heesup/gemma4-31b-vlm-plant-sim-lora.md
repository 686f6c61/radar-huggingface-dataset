# heesup/gemma4-31b-vlm-plant-sim-lora

## Resumen

El modelo `heesup/gemma4-31b-vlm-plant-sim-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por Heesup Yun y colaboradores, pensado para convertir imágenes de parcelas de caupí (cowpea) en configuraciones JSON de simulación vegetal para Helios 3D, un motor de simulación funcional-estructural de plantas (FSPM). Se construye sobre el modelo base multimodal `unsloth/gemma-4-31B-it-unsloth-bnb-4bit`, una variante cuantizada a 4 bits de Gemma 4 de 31 000 millones de parámetros en su versión instruct, y se entrena mediante QLoRA supervisado con Unsloth.

El problema que aborda es la brecha entre la observación visual de un cultivo en campo y la parametrización de un simulador agronómico: generar manualmente un fichero de configuración Helios exige experiencia en el dominio y es lento. Este adaptador aprende, a partir de pares imagen-configuración, a producir directamente ese JSON, lo que lo convierte en una herramienta de interés para investigación agronómica, fenotipado de alto rendimiento y modelización de cultivos.

Es relevante porque demuestra el uso de modelos de visión-lenguaje de gran tamaño como generadores de artefactos estructurados de dominio científico, con una ventana de contexto de 8192 tokens que permite incluir ejemplos en contexto (in-context learning). El repositorio solo contiene los pesos del adaptador (0,6 GB), no el modelo completo, y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (VLM) Gemma 4 31B instruct; tarea CAUSAL_LM |
| Parametros totales | No disponible para el adaptador; modelo base de 31 000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq_length de entrenamiento) |
| Tipos de cuantizacion | Entrenado en QLoRA 4 bits (load_in_4bit=True); el adaptador en safetensors se puede fusionar y recuantizar |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere fusion para exportar checkpoint completo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 4 31B instruct, un transformer multimodal con torre de visión, en su variante cuantizada a 4 bits distribuida por Unsloth. El ajuste se realizó con QLoRA (`r=16`, `lora_alpha=16`, `lora_dropout=0`, `bias="none"`, `task_type="CAUSAL_LM"`) y el pipeline `vision` con `finetune_type=all`, durante 3 épocas, con tasa de aprendizaje `2e-4`, scheduler lineal y AdamW de 8 bits. Se conservó el checkpoint `checkpoint-336` por ser el de mejor pérdida de validación, y los ficheros publicados son solo de inferencia (sin estados de optimizador ni scheduler).

Los datos provienen del conjunto `heesup/vlm-plant-sim`, con parcelas sintéticas de caupí de las camas 9 a 40 (80 % entrenamiento, 20 % validación), dejando las camas 1 a 8 estrictamente reservadas para test. La innovación principal no está en la arquitectura sino en el enfoque: usar aprendizaje en contexto sobre un VLM para mapear imagen de cultivo a configuración de simulación estructurada, un caso de generación de artefactos de dominio científico descrito en el artículo arXiv:2603.08930.

## Capacidades

- Generación de configuraciones JSON de simulación Helios 3D a partir de imágenes de parcelas de caupí.
- Comprensión de imágenes (visión) heredada del modelo base Gemma 4 31B instruct.
- Generación de texto y razonamiento general, limitados por el ajuste específico del adaptador.
- Aprendizaje en contexto: la ventana de 8192 tokens permite incluir ejemplos de pares imagen-configuración en el prompt.
- Salida estructurada en formato JSON apta para consumo programático.
- Capacidades multilingües del modelo base no garantizadas tras el ajuste; la model card declara solo inglés.
- Soporte de tool calling y agentes: no documentado en la información disponible para este adaptador.

## Casos de uso

- Fenotipado agronómico automatizado: dado un conjunto de fotografías de parcelas de caupí, el adaptador genera las configuraciones Helios correspondientes para alimentar simulaciones sin intervención manual.
- Modelización de cultivos a escala: integración en pipelines que procesan lotes de imágenes de campo y producen ficheros JSON listos para el motor Helios 3D, reduciendo el cuello de botella de parametrización experta.
- Investigación en FSPM: generación rápida de configuraciones de partida que el investigador revisa y refina, acelerando experimentos de simulación funcional-estructural.
- Docencia y transferencia de conocimiento agronómico: uso como asistente que traduce observaciones visuales en parámetros de simulador, útil para formar a nuevos investigadores en el manejo de Helios.
- Validación cruzada imagen-simulación: comparar la configuración generada con la real para detectar discrepancias en la caracterización del dosel o la arquitectura de la planta.
- Prueba de concepto de VLMs como generadores de artefactos científicos estructurados: servir de base metodológica para adaptar el enfoque a otros cultivos o simuladores mediante nuevos adaptadores LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,6 GB, pero la inferencia requiere cargar el modelo base Gemma 4 31B; en 4 bits el peso del modelo base ronda los 16-18 GB de VRAM, más overhead de activaciones y caché KV.
- GPU recomendadas: A100 40/80 GB o H100 para servicio en precisión completa o con lotes grandes; en 4 bits puede caber en una RTX 4090 (24 GB) con contexto moderado y lote pequeño.
- Cabe en GPU de consumo (RTX 4090, RTX 3090 de 24 GB) solo con cuantización 4 bits y secuencias cortas; no cabe en GPUs de 16 GB o menos sin cuantización agresiva adicional.
- Opciones de despliegue: `peft` + `transformers` para uso directo; fusión con `merge_and_unload()` o `scripts/merge_lora_weights.py` para servir con vLLM; llama.cpp/Ollama requerirían conversión a GGUF tras la fusión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heesup/gemma4-31b-vlm-plant-sim-lora | Base 31B (adaptador LoRA) | 8192 | VLM especializado en simulación vegetal | Apache 2.0 | Hugging Face (22 descargas) |
| unsloth/gemma-4-31B-it-unsloth-bnb-4bit | 31B | No disponible | VLM generalista instruct, 4 bits | Segun modelo base | Hugging Face |
| Gemma 4 31B instruct (original) | 31B | No disponible | VLM generalista | Segun model card de Google | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente con parcelas sintéticas de caupí de las camas 9 a 40; su generalización a imágenes reales de campo o a otros cultivos no está validada.
- Las camas 1 a 8 se reservaron para test, pero no se publican métricas de ese conjunto en la información disponible.
- Idioma limitado al inglés según la model card; no se garantiza un comportamiento correcto en castellano.
- Riesgo de alucinación en la generación de JSON: puede producir claves o valores no válidos para Helios 3D, por lo que se recomienda validación programática del esquema antes de usar la salida en producción.
- El adaptador no incluye el modelo base; es necesario descargar `unsloth/gemma-4-31B-it-unsloth-bnb-4bit` y cumplir su licencia además de la Apache 2.0 del adaptador.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base Gemma y de los datos de entrenamiento.
- Contexto de 8192 tokens: prompts con muchas imágenes o ejemplos en contexto pueden truncarse.
- Repositorio con muy poca tracción (22 descargas, 0 likes) y publicado en noviembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heesup/gemma4-31b-vlm-plant-sim-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-31B-it-unsloth-bnb-4bit
- Dataset: https://huggingface.co/datasets/heesup/vlm-plant-sim
- Codigo: https://github.com/heesup/vlm-plant-sim
- Paper (arXiv): https://arxiv.org/abs/2603.08930
- PDF: https://arxiv.org/pdf/2603.08930
- DOI: https://doi.org/10.48550/arXiv.2603.08930
- Helios 3D: https://github.com/PlantSimulationLab/Helios
