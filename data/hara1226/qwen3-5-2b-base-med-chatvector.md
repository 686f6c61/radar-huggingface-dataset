# hara1226/Qwen3.5-2B-Base-MED-ChatVector

## Resumen

Qwen3.5-2B-Base-MED-ChatVector es un checkpoint de 2.213.241.664 parámetros publicado en Hugging Face por el usuario hara1226. Por el identificador y las etiquetas del Hub (qwen3_5, image-text-to-text, conversational) se deduce que se trata de una variante de la familia Qwen3.5 de 2B parámetros, adaptada aparentemente a tareas de imagen-texto y a un uso conversacional en el ámbito médico ("MED", "ChatVector"). El pipeline declarado en el Hub es image-text-to-text, lo que indica que el modelo espera entradas multimodales con imágenes y texto.

La relevancia de esta ficha es limitada: el repositorio no incluye model card informativa (la tarjeta es la plantilla genérica autogenerada de transformers, con todos los campos como "[More Information Needed]"), no declara licencia ni idiomas, no tiene descargas ni likes, y no se han publicado benchmarks, datos de entrenamiento ni detalles de arquitectura. Cualquier evaluación en producción debería tratarse con cautela hasta que el autor publique documentación.

El tamaño del repositorio es de 4,4 GB en formato safetensors, coherente con un modelo de ~2,2B parámetros en precisión de 16 bits junto con los ficheros auxiliares del tokenizador y la configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia: qwen3_5; presumiblemente transformer multimodal, no confirmado) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión no declarada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea declarada (pipeline) | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 4,4 GB |
| Region | us |
| Endpoints compatibles | si (endpoints_compatible) |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna del modelo. La etiqueta `qwen3_5` sugiere que deriva de la familia Qwen3.5 y la etiqueta `image-text-to-text` indica que incorpora un codificador visual o un adaptador multimodal, pero el autor no documenta el número de capas, la dimensión oculta, el mecanismo de atención ni la longitud de contexto. Tampoco se especifica si se trata de un transformer denso o de una arquitectura híbrida.

No se dispone de datos sobre el entrenamiento: número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO, SFT) ni proceso de construcción del "chat vector" que sugiere el nombre del checkpoint. El único dato técnico objetivo es el recuento de parámetros (2,21B) y el tamaño del repositorio (4,4 GB). La referencia `arxiv:1910.09700` presente en las etiquetas corresponde al artículo de Lacoste et al. sobre el cálculo de emisiones de carbono, citado en la plantilla de la model card, y no a un paper del modelo.

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Uso conversacional declarado mediante la etiqueta `conversational`.
- Capacidad multimodal de entrada: imágenes acompañadas de instrucciones en texto.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de pensamiento ni etiquetas think.
- Capacidades multilingües: no disponibles.
- Capacidades de código, matemáticas o visión especializada: no documentadas.

## Casos de uso

- Descripción de imágenes médicas en un prototipo de investigación: el modelo acepta pares imagen-texto, por lo que podría usarse para generar descripciones preliminares de radiografías o informes en un entorno controlado, siempre que se valide su comportamiento antes de cualquier uso clínico.
- Asistente conversacional de apoyo a la documentación clínica: el checkpoint declara la etiqueta conversational y un nombre orientado a "MED", lo que lo hace candidato para prototipos de resumen o estructuración de notas, con revisión humana obligatoria.
- Clasificación y etiquetado de imágenes en pipelines de curación de datos: al ser un modelo pequeño (2,2B parámetros) puede ejecutarse en GPU de consumo para anotar lotes de imágenes con etiquetas textuales.
- Punto de partida para fine-tuning específico de dominio: su tamaño reducido y el formato safetensors permiten adaptarlo con LoRA o QLoRA sobre un conjunto de datos propio en una sola GPU de 24 GB.
- Evaluación comparativa de modelos multimodales pequeños: útil como baseline de 2B en experimentos que midan la calidad de la conversación imagen-texto frente a modelos mayores.
- Despliegue en entornos con restricciones de memoria: al caber en cuantizaciones de 4 y 8 bits (estimación, no declarada por el autor), puede servir para demos locales con Ollama o llama.cpp una vez convertido a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 4,5-5 GB para los pesos, más overhead de activaciones y caché KV (estimación basada en 2,21B parámetros; el autor no publica requisitos).
- En cuantización de 8 bits: aproximadamente 2,5-3 GB de VRAM (estimación).
- En cuantización de 4 bits: aproximadamente 1,5-2 GB de VRAM (estimación).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A10, L4, A100, H100). En cuantización de 4 bits cabe en GPU de consumo con 4-6 GB.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más en cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles del Hub; vLLM, llama.cpp, Ollama y TGI no están confirmados por el autor y requerirían verificar la compatibilidad de la arquitectura multimodal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parámetros y disponibilidad. Los modelos alternativos citados son referencias de la misma categoría (multimodales pequeños de ~2B), no necesariamente equivalentes en tarea.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-2B-Base-MED-ChatVector (este) | 2,21B | no disponible | no disponible | Hugging Face (hara1226) |
| Qwen2-VL-2B-Instruct | ~2,2B | 32K (según documentación pública de Qwen) | Apache 2.0 (según documentación pública) | Hugging Face |
| SmolVLM-2B | ~2,2B | no verificado en esta ficha | Apache 2.0 (según documentación pública) | Hugging Face |
| PaliGemma-3B | ~3B | no verificado en esta ficha | Gemma Terms (según documentación pública) | Hugging Face |

Las filas de modelos alternativos se incluyen solo como referencia general; sus datos deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada de transformers sin información rellenada: no hay descripción, datos de entrenamiento, evaluación ni instrucciones de uso.
- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue.
- Idiomas no declarados: no se conoce el soporte multilingüe ni la calidad en castellano.
- Contexto no declarado: no se puede planificar el uso en conversaciones largas sin medirlo.
- Riesgo de alucinación desconocido: al no haber benchmarks ni evaluación, no hay evidencia de fiabilidad.
- El nombre incluye "MED", lo que sugiere un dominio médico: cualquier uso en salud debe tratarse como prototipo de investigación y no como dispositivo médico; requiere validación clínica y revisión humana.
- Sin descargas ni likes en el Hub: no hay evidencia de uso comunitario ni de mantenimiento.
- La arquitectura multimodal puede no ser compatible con todos los motores de inferencia (vLLM, llama.cpp, Ollama); verificar antes de integrar.
- No se documenta el proceso de construcción del "chat vector"; su efecto sobre el comportamiento conversacional es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hara1226/Qwen3.5-2B-Base-MED-ChatVector
- Paper citado en la plantilla de la model card (Lacoste et al., 2019, emisiones de carbono): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML citada en la model card: https://mlco2.github.io/impact#compute
