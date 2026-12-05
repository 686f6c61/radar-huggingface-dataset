# HigherElement/a1-multimodal-json-v2

## Resumen

Agent A1 V2 es un adaptador LoRA multimodal (imagen + texto) desarrollado por Higher Element Robotics sobre el modelo base `mistralai/Ministral-3-14B-Instruct-2512-BF16`, en su variante multimodal con procesador de visión Pixtral. Su función es la extracción de información estructurada en formato JSON a partir de imágenes de escenarios de ingeniería y descripciones textuales, identificando entidades como brazos robóticos junto con su fabricante, modelo, cantidades, ubicaciones, relaciones y evidencia asociada.

La versión V2 amplía la V1 incorporando comprensión visual mediante el procesador de imágenes Pixtral (tamaño de parche 14, borde máximo 1540 píxeles), lo que permite procesar conjuntamente parches visuales y tokens de texto. El adaptador se distribuye como un repositorio PEFT de 1,3 GB, con pesos en safetensors y dependencias completamente públicas, sin necesidad de repositorios privados.

Se trata de un modelo de nicho, entrenado con un conjunto muy reducido de 125 ejemplos multimodales, orientado a flujos de trabajo de ingeniería robótica. Su relevancia es acotada: sirve como demostración de extracción estructurada multimodal sobre un modelo Mistral de 14B, pero no está pensado para producción sin evaluación independiente y revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Mistral 3 (variante Pixtral); módulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros totales | No disponible (adaptador LoRA con rank 16 sobre base de 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El ejemplo oficial usa cuantización 4-bit NF4 con doble cuantización (BitsAndBytes); el adaptador en sí se distribuye en BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Mistral3ForConditionalGeneration`, la variante multimodal del modelo Mistral 3 de 14B, que combina un transformer de lenguaje con un codificador visual compatible con el procesador Pixtral. El adaptador LoRA emplea rank 16, alpha 16, dropout 0.0 y se aplica a los módulos de atención (q, k, v, o) y a los módulos MLP (gate, up, down) del modelo base.

El entrenamiento se realizó con 125 ejemplos multimodales (pares imagen + texto) con una división 90/10 de entrenamiento y validación, durante 3 épocas y 126 pasos (detenido antes de completar), con tasa de aprendizaje 2e-4, scheduler coseno con 20 pasos de calentamiento, tamaño de lote 1 y acumulación de gradiente 4. Se habilitaron BF16 y checkpointing de gradiente, con un tiempo de ejecución de aproximadamente 1,3 horas en CUDA. La pérdida final de entrenamiento fue de 0,1626. Las imágenes se preprocesan con el procesador Pixtral (parche 14, borde máximo 1540, normalización con estadísticas de ImageNet). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Extracción de información estructurada en JSON a partir de imágenes y texto de escenarios de ingeniería.
- Identificación de entidades (brazos robóticos) con propiedades como fabricante y modelo.
- Extracción de cantidades, ubicaciones, relaciones entre entidades y evidencia asociada.
- Comprensión visual conjunta con texto mediante integración de parches de imagen y tokens de texto.
- Generación de salida JSON conforme a un esquema predefinido (A1 output schema).
- Procesamiento multimodal: acepta imágenes, texto o ambos combinados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento ni capacidades de audio.

## Casos de uso

- Inventario de equipos en celdas de trabajo robóticas: a partir de una fotografía de una celda, el modelo extrae en JSON los brazos robóticos presentes con fabricante y modelo, útil para auditorías de planta.
- Digitalización de documentación técnica: procesar imágenes de placas de identificación o etiquetas junto con descripciones textuales para generar registros estructurados de equipamiento.
- Población de bases de datos de ingeniería: convertir descripciones e imágenes no estructuradas en registros JSON listos para ingestión en sistemas de gestión de activos.
- Verificación de relaciones entre equipos: extraer relaciones y ubicaciones de componentes en una imagen de instalación para validar la topología de una celda.
- Asistencia a técnicos de campo: subir una foto de un equipo y obtener un JSON con entidad, fabricante y modelo como borrador para revisión humana.
- Prototipado de pipelines de extracción multimodal: servir como adaptador de referencia para experimentar con extracción JSON sobre Mistral 3 multimodal antes de entrenar un modelo propio con más datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la pérdida final de entrenamiento (0,1626) y el tiempo de ejecución (aproximadamente 1,3 horas en CUDA), sin métricas de evaluación como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El ejemplo oficial carga el modelo base en 4-bit NF4 con doble cuantización en BF16, lo que reduce sustancialmente los requisitos de VRAM frente a la carga en BF16 completa.
- GPU con soporte CUDA y BF16 recomendada; el adaptador se ha probado en CUDA con PyTorch 2.14.0+ (CUDA 13.0).
- VRAM estimada: no disponible de forma explícita; con cuantización 4-bit de un modelo de 14B más el adaptador, se requiere una GPU de gama alta (por ejemplo, A100 o H100) o una consumer de gran capacidad; no se confirma que quepa en GPUs consumer de 24 GB en la configuración documentada.
- Opciones de despliegue: carga mediante `transformers` + `peft` con `Mistral3ForConditionalGeneration` y `AutoProcessor`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA multimodales para extracción JSON) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El JSON generado puede ser incorrecto o no estar respaldado por la evidencia; la validación de esquema no garantiza corrección factual.
- La extracción de fabricante y modelo no está verificada de forma independiente.
- La calidad de imagen e iluminación afectan a la precisión del reconocimiento visual.
- Requiere revisión humana antes de cualquier uso downstream.
- El conjunto de entrenamiento (125 filas) está marcado para revisión conductual y factual según el seguimiento del proyecto.
- El autor indica explícitamente que no debe usarse para decisiones autónomas ni en producción sin evaluación independiente y revisión humana.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- El entrenamiento se detuvo antes de completar las épocas previstas (126 pasos), lo que puede limitar la convergencia.

## Enlaces

- Hugging Face: https://huggingface.co/HigherElement/a1-multimodal-json-v2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
