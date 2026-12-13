# mradermacher/VLM-R1-Qwen2.5VL-3B-OVD-0321-GGUF

## Resumen

VLM-R1-Qwen2.5VL-3B-OVD-0321-GGUF es la versión cuantizada en formato GGUF del modelo multimodal VLM-R1-Qwen2.5VL-3B-OVD-0321, desarrollado por el grupo omlab y publicado originalmente en abril de 2025. El autor de esta conversión es mradermacher, un conocido mantenedor de cuantizaciones GGUF en Hugging Face. El modelo base parte de Qwen2.5-VL-3B, un transformer multimodal de aproximadamente 3.086 millones de parámetros que combina un codificador visual con un decodificador de lenguaje, y ha sido ajustado específicamente para tareas de detección de objetos (object detection, OVD, open-vocabulary detection).

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de visión-lenguaje de 3B en hardware de consumo mediante cuantización GGUF, algo poco habitual en modelos multimodales. El ajuste sobre el dataset OVDEval sugiere un enfoque en detección de vocabulario abierto, una tarea donde los modelos generalistas suelen fallar. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

El repositorio ocupa 27,9 GB e incluye múltiples variantes de cuantización, desde Q2_K hasta f16, lo que permite adaptar el despliegue a distintos presupuestos de VRAM. La información pública disponible sobre el proceso de entrenamiento y los benchmarks es limitada; esta ficha lo indica explícitamente donde corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen2.5-VL-3B |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-VL-3B, un transformer multimodal que integra un codificador visual con un decodificador de lenguaje. El ajuste específico (VLM-R1-Qwen2.5VL-3B-OVD-0321) ha sido realizado por omlab sobre el dataset OVDEval, orientado a detección de objetos de vocabulario abierto. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal de esta variante es el ajuste específico para OVD (open-vocabulary detection), que permite al modelo localizar objetos descritos en lenguaje natural sin un vocabulario cerrado predefinido. La cuantización GGUF realizada por mradermacher preserva esta capacidad en formatos comprimidos, aunque con la pérdida de precisión inherente a cada nivel de cuantización. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes y prompts textuales.
- Detección de objetos de vocabulario abierto (OVD): localización de objetos descritos en lenguaje natural.
- Comprensión de imágenes y respuesta a preguntas visuales (VQA) heredada de Qwen2.5-VL.
- Capacidades conversacionales multi-turno (etiqueta conversational en el Hub).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Detección de objetos en imágenes industriales: el ajuste sobre OVDEval permite localizar componentes o defectos descritos en lenguaje natural sin reentrenar el modelo, útil en control de calidad automatizado.
- Análisis de imágenes médicas o científicas: con 3B de parámetros y cuantización Q4_K_M (~2 GB), puede desplegarse en estaciones de trabajo con GPU modesta para tareas de identificación visual asistida.
- Procesamiento de documentos escaneados: combinación de comprensión visual y generación de texto para extraer información de facturas, formularios o imágenes.
- Robótica y visión embebida: el tamaño reducido y las cuantizaciones Q2_K/Q3 permiten ejecución en dispositivos con recursos limitados para tareas de percepción visual.
- Moderación de contenido visual: clasificación y localización de elementos en imágenes mediante descripciones textuales, aprovechando la detección de vocabulario abierto.
- Prototipado rápido de aplicaciones VLM: gracias a los múltiples formatos GGUF y a la compatibilidad con llama.cpp/Ollama, permite validar ideas sin infraestructura de GPU dedicada.
- Investigación en detección de vocabulario abierto: el ajuste específico sobre OVDEval lo convierte en una referencia para experimentos académicos en OVD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: ~1,4 GB de pesos, ~2-3 GB de VRAM total con contexto.
  - Q4_K_M: ~2,0 GB de pesos, ~3-4 GB de VRAM total.
  - Q8_0: ~3,4 GB de pesos, ~5-6 GB de VRAM total.
  - f16: ~6,3 GB de pesos, ~8-9 GB de VRAM total.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para f16; A100/H100 solo necesarias para lotes grandes o contexto extendido.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más usando Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con soporte Qwen2.5-VL.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| VLM-R1-Qwen2.5VL-3B-OVD-0321 (este) | ~3,09 B | no disponible | Apache 2.0 | GGUF / safetensors | Detección OVD |
| Qwen2.5-VL-3B (base) | ~3,09 B | no disponible | Apache 2.0 | safetensors | VLM generalista |
| Modelos VLM de 2-4B (p. ej. Florence-2, PaliGemma) | 0,2-3 B | variable | variable | safetensors | Visión-lenguaje general |

La comparación con alternativas concretas es limitada porque no se dispone de benchmarks publicados para este ajuste. El modelo base Qwen2.5-VL-3B es la referencia natural, y el ajuste OVD lo especializa en detección de vocabulario abierto. Florence-2 y PaliGemma son alternativas de tamaño similar, pero con licencias y enfoques distintos; no se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés; el rendimiento en castellano no está garantizado.
- Sesgos: heredados del dataset de entrenamiento de Qwen2.5-VL y de OVDEval; no documentados explícitamente.
- Riesgo de alucinación: presente como en cualquier VLM; la detección de objetos puede producir falsos positivos en vocabulario abierto.
- Contexto: no se especifica la longitud máxima; verificar antes de usar en documentos largos.
- Cuantización: las variantes Q2_K y Q3_K_M tienen calidad reducida según el propio autor; para producción se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-VL y del dataset OVDEval.
- Soporte de tool calling y agentes no confirmado; no asumir su disponibilidad en producción.
- El repositorio tiene pocas descargas (230) y un solo like, lo que sugiere validación comunitaria limitada.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/mradermacher/VLM-R1-Qwen2.5VL-3B-OVD-0321-GGUF
- Modelo base: https://huggingface.co/omlab/VLM-R1-Qwen2.5VL-3B-OVD-0321
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/VLM-R1-Qwen2.5VL-3B-OVD-0321-i1-GGUF
- Página de overview del autor: https://hf.tst.eu/model#VLM-R1-Qwen2.5VL-3B-OVD-0321-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- GitHub de mradermacher: https://github.com/mradermacher
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
