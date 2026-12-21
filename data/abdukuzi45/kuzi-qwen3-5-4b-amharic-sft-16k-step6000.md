# abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000

## Resumen

Kuzi Qwen3.5-4B-Amharic-SFT-16K-Step6000 es un checkpoint intermedio de ajuste supervisado (SFT) desarrollado por el usuario abdukuzi45 sobre una base derivada de Qwen3.5-4B. El modelo está orientado a conversación multimodal (texto e imagen) en amárico e inglés, con especial énfasis en la mejora del amárico mediante una fase previa de preentrenamiento continuado sobre el modelo base.

Se trata de un modelo de aproximadamente 4.740 millones de parámetros publicado como checkpoint autónomo (incluye pesos, tokenizador y plantilla de chat, sin necesidad de descargar adaptadores ni el modelo base). Su relevancia radica en ser uno de los pocos modelos abiertos que combinan capacidades multimodales de la familia Qwen3.5 con soporte real de amárico, un idioma escasamente cubierto en el ecosistema open source.

El autor advierte explícitamente de que el entrenamiento SFT quedó inacabado por pérdida de acceso al entorno de entrenamiento (GPU de 96 GB VRAM en Molab) tras un uso prolongado. Por tanto, debe considerarse un artefacto experimental o de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, texto e imagen); detalles internos no disponibles |
| Parametros totales | 4.741.785.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la longitud de secuencia de entrenamiento SFT fue de 16.384 tokens) |
| Tipos de cuantizacion | GGUF (varias precisiones; Q4_K_M recomendada como punto de partida) y safetensors en precisión completa |
| Idiomas soportados | am (amárico), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal) y GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Qwen3.5 y se distribuye con pipeline `image-text-to-text`, lo que implica una torre de visión acoplada a un modelo de lenguaje. El checkpoint publicado es un ajuste supervisado (SFT) sobre `abdukuzi45/Qwen3.5-4B-Amharic-CPT-Full`, un modelo que a su vez pasó por una fase de preentrenamiento continuado (CPT) en amárico. No se dispone de detalles sobre el número de capas, atención, mecanismos de decodificación especulativa ni otras innovaciones internas de la arquitectura.

El entrenamiento SFT se realizó con el dataset `abdukuzi45/qwen35-4b-advanced-sft-16k-v1`, con una longitud de secuencia de 16.384 tokens, y se detuvo en el paso 6000 por restricciones de acceso al hardware. Según la model card, los pesos de visión se heredaron del modelo base y no se entrenaron durante esta etapa de SFT. No se especifica el volumen total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en amárico e inglés.
- Procesamiento de imágenes junto con texto (pipeline `image-text-to-text`), aunque la torre de visión no fue ajustada en esta etapa.
- Razonamiento y respuesta a instrucciones derivados del modelo base Qwen3.5.
- Capacidades de código y matemáticas heredadas del modelo base (no verificadas específicamente en amárico).
- Soporte de conversación multi-turno mediante la plantilla de chat incluida.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación lingüística en amárico: evaluación de modelos abiertos para idiomas de bajos recursos, comparando la calidad del amárico antes y después de las fases CPT y SFT.
- Prototipado de asistentes conversacionales en amárico: el modelo puede gestionar diálogos multi-turno con la plantilla de chat incluida, útil para experimentar con interfaces de atención al cliente en amárico antes de invertir en un modelo más grande.
- Traducción asistida amárico-inglés: como base para pipelines de traducción o generación de datos sintéticos en amárico, verificando siempre las salidas por las limitaciones de fluidez señaladas por el autor.
- Experimentos de visión-lenguaje: al incluir la torre de visión heredada, permite probar tareas de descripción de imágenes o VQA con instrucciones en inglés y amárico, aunque sin garantías de calidad en amárico para la parte visual.
- Fine-tuning posterior: al ser un checkpoint intermedio con licencia Apache-2.0, sirve como punto de partida para continuar el SFT con más datos o más pasos, aprovechando que ya incorpora la fase CPT en amárico.
- Despliegue en entornos con recursos limitados: la versión GGUF (Q4_K_M) permite ejecutar el modelo en equipos de consumo para demos y pruebas de concepto con llama.cpp u Ollama.
- Generación de material educativo en amárico: borradores de textos, preguntas y respuestas o resúmenes que después revisa un hablante nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 9,5 GB solo para pesos, más overhead de contexto y activaciones; se recomienda al menos 16 GB.
- Con cuantización GGUF Q4_K_M: aproximadamente 3 GB de pesos, más el `mmproj` F32 para visión; cabe en GPUs de consumo de 8 GB o superiores.
- GPU recomendadas: para precisión completa, RTX 4090 (24 GB), A100 o H100; para cuantización Q4_K_M, RTX 3060/4060 (8-12 GB) o superiores.
- Entrenamiento: el autor utilizó una GPU con 96 GB de VRAM (entorno Molab), lo que da una referencia del requisito para SFT con secuencias de 16.384 tokens.
- Opciones de despliegue: transformers (repo principal con safetensors), llama.cpp y Ollama (repo GGUF), así como servidores compatibles con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- Latencia y throughput: no disponibles; el autor sugiere temperature 0,6-0,7 y entre 1.024 y 2.048 tokens de salida como configuración inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Kuzi Qwen3.5-4B-Amharic-SFT-16K-Step6000 | 4,74 B | no disponible | am, en | Apache-2.0 | Checkpoint intermedio, SFT inacabado |
| Qwen3.5-4B (base original) | ~4 B | no disponible en la informacion | multilingüe (según Qwen) | Apache-2.0 (según Qwen) | Modelo oficial completo |
| abdukuzi45/Qwen3.5-4B-Amharic-CPT-Full | ~4 B | no disponible | am, en | Apache-2.0 | Fase CPT previa al SFT |

No se dispone de datos de benchmarks que permitan comparar el rendimiento efectivo frente a alternativas; la comparativa se limita a parámetros, licencia y estado de entrenamiento.

## Limitaciones y advertencias

- El SFT está explícitamente inacabado: el entrenamiento se interrumpió en el paso 6000 por pérdida de acceso al hardware.
- La fluidez en amárico ha mejorado, pero no es consistentemente nativa según el propio autor.
- La autoidentificación del modelo puede ser incorrecta; no debe confiarse en sus respuestas sobre su propia identidad.
- Riesgo de alucinación: el autor recomienda verificar de forma independiente la información importante.
- Riesgo de repetición en la generación; el autor sugiere detener la generación y reiniciar la conversación si aparece.
- La torre de visión no fue entrenada en esta etapa: los pesos visuales son los heredados del modelo base y su comportamiento en amárico no está garantizado.
- Licencia Apache-2.0: permite uso comercial, pero el estado de entrenamiento incompleto desaconseja su uso en producción sin validación previa.
- No hay información sobre sesgos, cobertura de contextos largos ni evaluación cuantitativa de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000
- Versión GGUF: https://huggingface.co/abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000-GGUF
- Modelo base (CPT en amárico): https://huggingface.co/abdukuzi45/Qwen3.5-4B-Amharic-CPT-Full
- Dataset de SFT: https://huggingface.co/datasets/abdukuzi45/qwen35-4b-advanced-sft-16k-v1
- Notas técnicas de la release: https://huggingface.co/abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000/blob/main/provenance/detailed-release-notes.md
- Licencia: https://huggingface.co/abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000/blob/main/LICENSE
