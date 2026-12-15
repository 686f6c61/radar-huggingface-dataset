# MooreMuaMu/Qwen3.5-27B-Ancient-SFT227

## Resumen

Qwen3.5-27B-Ancient-SFT227 es un checkpoint de ajuste supervisado (SFT) completo del modelo Qwen3.5-27B de Qwen, publicado por el usuario MooreMuaMu. Se trata de un SFT interno (paso 227) empleado como base para experimentos de aprendizaje por refuerzo (RL) orientados a lenguas antiguas, según indica la model card. No es el modelo upstream sin modificar ni un checkpoint de RL.

El modelo tiene 27.356.728.560 parámetros (aproximadamente 27,4 mil millones) en pesos safetensors, con arquitectura Qwen3_5ForConditionalGeneration, que corresponde a un modelo multimodal de tipo image-text-to-text. El repositorio ocupa 54,7 GB e incluye los 12 shards de pesos, tokenizer, processor, configuración y plantilla de chat.

Su relevancia es limitada y muy específica: se publica como base interna para reproducir experimentos de RL sobre lenguas antiguas y para que los repositorios LoRA asociados (r32 step100/200/250) puedan cargarse correctamente. No hay información pública sobre licencia, idiomas soportados ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 27.356.728.560 (~27,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (12 shards) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, la clase de modelo condicional de Qwen3.5, que en los tags del Hub aparece como image-text-to-text, lo que indica capacidad multimodal de entrada de imagen y texto. El checkpoint contiene 12 shards de pesos, tokenizer, processor, configuración y plantilla de chat, lo que confirma que se distribuye como un modelo completo listo para cargar con `transformers`.

El entrenamiento corresponde a un SFT interno en el paso 227, según la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La model card indica explícitamente que no es un checkpoint de RL y que no incluye estado del optimizador. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El autor advierte que la verificación de subida comprueba la integridad de los archivos mediante SHA256SUMS.json, no la calidad del modelo ni su preparación para entrenamiento en GPU.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Procesamiento multimodal de imagen y texto (tag image-text-to-text, arquitectura Qwen3_5ForConditionalGeneration).
- Ajuste específico orientado a lenguas antiguas (tag ancient-language, SFT).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Investigación en lenguas antiguas: el modelo está ajustado mediante SFT sobre datos de lenguas antiguas, por lo que puede emplearse como punto de partida para experimentos de traducción, transliteración o análisis filológico de textos históricos.
- Reproducción de experimentos de RL: la model card indica que los repositorios LoRA asociados (r32 step100/200/250) requieren este SFT base, por lo que su uso principal es servir de punto de partida reproducible para dichos experimentos.
- Evaluación comparativa de checkpoints SFT: al conservar los 21 archivos originales con hashes SHA256 verificados, permite auditar la integridad de los pesos en estudios de reproducibilidad.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede emplearse para tareas que combinen OCR o descripción de imágenes con texto, siempre que la calidad del ajuste SFT no degrade estas capacidades del modelo base.
- Fine-tuning adicional: al ser un checkpoint completo en safetensors con tokenizer y processor incluidos, puede cargarse en `transformers` para continuar el ajuste con LoRA o SFT completo en pipelines de investigación.
- Despliegue experimental vía endpoints compatibles: el tag endpoints_compatible sugiere que puede servirse en infraestructuras compatibles con la API de Hugging Face, aunque no hay datos de latencia ni throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de ~27,4B parámetros en safetensors (16 bits), se requerirían aproximadamente 55 GB de VRAM en precisión completa; en cuantización de 8 bits rondaría 27-30 GB y en 4 bits unos 14-16 GB, pero estos valores son estimaciones genéricas y no están confirmados por el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: `transformers` (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-27B-Ancient-SFT227 | ~27,4B | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) | SFT interno paso 227, base para RL en lenguas antiguas |
| Qwen/Qwen3.5-27B | no disponible | no disponible | no disponible | Hugging Face (modelo base upstream) | Modelo original sin ajuste; referencia directa |
| LoRA r32 step100/200/250 (MooreMuaMu) | no disponible | no disponible | no disponible | Hugging Face | Adaptadores LoRA que requieren este SFT base |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que no es el modelo upstream sin modificar ni un checkpoint de RL; su comportamiento puede diferir del Qwen3.5-27B original.
- La verificación de integridad (SHA256SUMS.json) no garantiza la calidad del modelo ni su preparación para entrenamiento en GPU.
- No se incluye estado del optimizador, por lo que no es reanudable directamente para entrenamiento.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas soportados no disponibles: no se puede confirmar el alcance multilingüe.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un SFT interno sin evaluación pública, el riesgo es desconocido.
- Longitud de contexto no disponible, lo que impide planificar cargas de contexto largo.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- El ajuste SFT sobre lenguas antiguas puede degradar capacidades generales del modelo base si el dataset es reducido o sesgado.

## Enlaces

- Hugging Face: https://huggingface.co/MooreMuaMu/Qwen3.5-27B-Ancient-SFT227
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorios LoRA relacionados (r32 step100/200/250): no se proporcionan URLs en la información disponible.
