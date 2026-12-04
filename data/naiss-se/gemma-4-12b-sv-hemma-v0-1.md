# naiss-se/gemma-4-12b-sv-hemma-v0.1

## Resumen

Hemma sobre Gemma 4 12B (identificador `naiss-se/gemma-4-12b-sv-hemma-v0.1`) es un ajuste fino supervisado del modelo `google/gemma-4-12B-it` orientado a mejorar el rendimiento en sueco. Lo desarrolla naiss-se a partir de la receta de posentrenamiento Hemma de Renaissance Labs, pensada para ejecutarse en Apple Silicon con `mlx-lm`. El objetivo es convertir un modelo base multilingue en un asistente conversacional con sueco de calidad nativa, sin necesidad de infraestructura de GPU dedicada.

El modelo parte de la variante cuantizada a 4 bits `mlx-community/gemma-4-12B-it-4bit` y aplica un QLoRA de rango 16 durante 2.000 pasos, con un total de 679.900 tokens supervisados. El entrenamiento completo se realizó en un único MacBook con chip M5 y 32 GB de memoria unificada en aproximadamente 1 hora y 40 minutos. El resultado se distribuye como pesos MLX fusionados a 4 bits, listos para inferencia en Apple Silicon, junto con los adaptadores LoRA sin fusionar.

La relevancia del checkpoint radica en su enfoque de bajo coste: demuestra que es posible mejorar de forma medible el comportamiento lingüístico de un modelo de 12.000 millones de parámetros con recursos de consumo. La evaluación incluida reporta una mejora de 7,8 puntos porcentuales en Sv-BLiMP y una reducción de la pérdida de validación de 4,319 a 1,059, aunque el rendimiento en hechos factuales suecos se mantiene sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), ajuste fino QLoRA sobre variante MLX 4-bit |
| Parametros totales | 11.907.350.272 (11,9 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX); adaptadores LoRA sin fusionar incluidos |
| Idiomas soportados | Sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), adaptadores LoRA en `adapters.safetensors` |
| Parametros entrenables | 21,86 millones (0,184 % del total) |
| Tamano del repositorio | 6,8 GB |
| Libreria de inferencia | `mlx-lm` |
| Dataset de entrenamiento | `RenaissanceLabsEU/hemma-sv-sft-v0.2` (27.119 filas) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Gemma 4 12B en su variante instruct (`google/gemma-4-12B-it`), una arquitectura transformer decoder-only densa. El posentrenamiento se realizó mediante QLoRA de 4 bits con `mlx-lm`, aplicando adaptadores de rango 16 y escala 32 con dropout de 0,05 sobre las 16 capas superiores del modelo. El número de parámetros entrenables asciende a 21,86 millones, es decir, el 0,184 % del total.

El entrenamiento se ejecutó durante 2.000 pasos con `batch_size=1` y acumulación de gradiente de 8, una tasa de aprendizaje de 1e-5 con decaimiento coseno y 100 pasos de calentamiento. Se aplicó enmascaramiento del prompt (`mask_prompt=true`) y checkpointing de gradiente. El conjunto de datos, `hemma-sv-sft-v0.2`, contiene 27.119 filas con licencias abiertas (CC0, CC BY 4.0 y Apache 2.0) y está estrictamente disjunto de los conjuntos de evaluación `Tarnyd/sv-blimp` y `liu-nlp/swedish-facts-v1`, lo que evita contaminación en la medición. El proceso completo consumió 679.900 tokens supervisados y se completó en un MacBook con M5 y 32 GB de memoria unificada, con un throughput aproximado de 115 tokens por segundo.

## Capacidades

- Generación de texto conversacional en sueco e inglés, con registro mejorado hacia un sueco claro y natural (`klarspråk`).
- Razonamiento y respuesta a preguntas en sueco, con mejora medida en fenómenos gramaticales (Sv-BLiMP).
- Generación de código con comentarios en sueco limpio, según la evaluación cualitativa del autor.
- Capacidades heredadas del modelo base Gemma 4 12B instruct, incluyendo instrucciones multi-turno.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Modo thinking o etiquetas think: no confirmado en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles en esta variante.
- Despliegue optimizado para Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistencia administrativa en sueco: el modelo puede redactar y revisar textos oficiales con un registro claro y correcto, aprovechando la mejora en gramática y estilo medida en Sv-BLiMP. Adecuado para entornos de gobierno y sector público sueco.
- Atención al cliente en sueco: conversaciones multi-turno con respuestas naturales y coherentes, desplegable en estaciones de trabajo con chip Apple M-series sin GPU dedicada.
- Generación de documentación técnica bilingüe sueco-inglés: el modelo mantiene ambos idiomas y puede producir comentarios de código en sueco limpio, útil para equipos de desarrollo nórdicos.
- Prototipado rápido en local: investigadores y desarrolladores pueden ejecutar el modelo en un MacBook de 32 GB para experimentar con ajustes o evaluaciones sin coste de nube.
- Educación y tutoría lingüística: explicaciones en sueco sencillo sobre conceptos legales o administrativos, como el ejemplo de la model card sobre la diferencia entre ley y reglamento.
- Investigación en NLP sueco: punto de partida para estudiar el efecto de QLoRA de bajo coste sobre modelos de 12B, con adaptadores y registros de evaluación incluidos en el repositorio.

## Benchmarks y rendimiento

| Metrica | Gemma 4 12B base | Hemma v0.1 | Delta |
|---|---:|---:|---:|
| Pérdida de validación (30 batches) | 4,319 (paso 1) | 1,059 (paso 2.000) | −3,260 |
| Sv-BLiMP (16 fenómenos gramaticales) | 56/64 (87,5 %) | 61/64 (95,3 %) | +7,8 pp |
| Swedish Facts (30 preguntas) | 2/30 (6,7 %) | 2/30 (6,7 %) | 0,0 pp |
| Sueco cualitativo y código | Fuerte | Registro nativo, sin bucles degenerados, comentarios limpios | Mejora cualitativa |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos a 4 bits ocupan aproximadamente 6,8 GB; se recomienda al menos 16 GB de memoria unificada para inferencia cómoda y 32 GB para entrenamiento o contexto amplio.
- Hardware de referencia: Apple M5 con 32 GB de memoria unificada, con throughput aproximado de 115 tokens por segundo durante el entrenamiento.
- GPU dedicadas: no se documenta soporte para CUDA en esta variante; los pesos son MLX y están pensados para Apple Silicon.
- GPU de consumo: cabe en equipos Apple con chip M-series de 16 GB o más; no se garantiza en GPUs NVIDIA/AMD sin conversión previa.
- Opciones de despliegue: `mlx-lm` (recomendado, con `uvx --from mlx-lm mlx_lm.generate`); otras herramientas como vLLM, llama.cpp o TGI requerirían conversión de formato no documentada.
- Latencia: no disponible de forma desagregada; el autor reporta unos 115 tokens por segundo en M5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/gemma-4-12b-sv-hemma-v0.1` | 11,9B | No disponible | Apache 2.0 | Ajuste fino sueco en MLX 4-bit | Hugging Face, 23 descargas |
| `google/gemma-4-12B-it` | 12B | No disponible | Gemma (términos propios) | Modelo base instruct multilingue | Hugging Face |
| `mlx-community/gemma-4-12B-it-4bit` | 12B | No disponible | Gemma (términos propios) | Cuantización MLX 4-bit del base | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos ajustados al sueco en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en hechos factuales suecos no mejora: Swedish Facts se mantiene en 2/30 (6,7 %), lo que indica que el ajuste no corrige el conocimiento factual del modelo base.
- La evaluación es de escala reducida (64 + 30 preguntas más 4 pruebas cualitativas), por lo que las mejoras reportadas deben interpretarse con cautela.
- Riesgo de alucinación inherente al modelo base; el ajuste supervisado no lo mitiga y puede incluso reforzar respuestas fluidas pero incorrectas.
- Longitud de contexto no documentada en la información disponible; conviene verificarla antes de usos con documentos largos.
- Soporte limitado a sueco e inglés; no se garantiza un comportamiento adecuado en otros idiomas.
- La licencia Apache 2.0 se declara en el repositorio, pero el modelo base Gemma tiene sus propios términos de uso que deben respetarse en producción comercial.
- Orientado a Apple Silicon con MLX; el despliegue en infraestructura CUDA requiere conversión no documentada.
- Repositorio con muy poca tracción (23 descargas, 0 likes) y creado recientemente; no hay evidencia de validación externa.
- El autor indica que los conjuntos de evaluación son disjuntos del entrenamiento, pero no se aporta auditoría independiente de esa separación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/gemma-4-12b-sv-hemma-v0.1
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante MLX 4-bit de partida: https://huggingface.co/mlx-community/gemma-4-12B-it-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/RenaissanceLabsEU/hemma-sv-sft-v0.2
- Skill de entrenamiento: https://skills.renaissancelabs.eu/skill/train-at-home/
- Dataset de evaluación Sv-BLiMP: https://huggingface.co/datasets/Tarnyd/sv-blimp
- Dataset de evaluación Swedish Facts: https://huggingface.co/datasets/liu-nlp/swedish-facts-v1
