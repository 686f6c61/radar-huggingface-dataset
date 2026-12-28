# HLDKNotFound/SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-original-pmc

## Resumen

SMART-Med Qwen3VL4B TokAlign 10GB V2 Full original PMC es un checkpoint de investigación de tipo imagen-texto a texto, publicado por el usuario HLDKNotFound en Hugging Face. Se trata de un ajuste fino del modelo base Qwen/Qwen3-VL-4B-Instruct (4.437.815.808 parámetros) que incorpora un experimento de alineación de tokenizador en el dominio médico, concretamente orientado a vocabulario clínico y a tareas de preguntas y respuestas sobre imágenes médicas. Según la model card, corresponde a la "Stage 7: training" del pipeline experimental y se distribuye con los pesos completos fusionados (full merged weights) para permitir un ajuste fino posterior.

El modelo conserva la arquitectura multimodal de Qwen3-VL (procesador de imagen integrado, plantilla de chat y tokenizador propio) y se carga mediante `AutoProcessor` y `Qwen3VLForConditionalGeneration`. Su relevancia radica en documentar una adaptación de tokenizador basada en anclas relativas de GloVe y recuperación progresiva con LoRA sobre un corpus médico (PMC-VQA, usando únicamente `train_2.csv`), aunque los propios autores recalcan que es un checkpoint de investigación y no un sistema clínico validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (modelo multimodal de tipo vision-language, familia transformer) |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva directamente de Qwen/Qwen3-VL-4B-Instruct, un modelo multimodal de 4.437.815.808 parámetros que procesa entradas de imagen y texto y genera texto. El checkpoint conserva el procesador de imagen, el tokenizador y la plantilla de chat del modelo base, e incluye los pesos completos fusionados tras la fase de entrenamiento.

Según la model card, el método se inspira en el trabajo de alineación de tokenizador publicado en ACL 2025 (enlace `https://aclanthology.org/2025.acl-long.207/`), empleando anclas relativas de GloVe y una recuperación progresiva con LoRA, sin ser una reproducción exacta. El entrenamiento de PMC-VQA utiliza únicamente `train_2.csv`. El ajuste fino sobre PathVQA, VQA-RAD y SLAKE se pospone a una fase posterior. No se detalla el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Comprensión de imágenes y respuesta a preguntas visuales en el dominio médico (VQA clínico, según la intención del experimento).
- Conversación multiturno mediante el modo `conversational`.
- Integración con la librería `transformers` (`Qwen3VLForConditionalGeneration` y `AutoProcessor`).
- Compatibilidad con endpoints (`endpoints_compatible` según las etiquetas del Hub).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigación en alineación de tokenizadores: el checkpoint sirve como material de estudio para reproducir o comparar técnicas de adaptación de tokenizador con anclas GloVe y LoRA sobre un modelo multimodal (Qwen3-VL-4B-Instruct).
- Exploración de VQA médica en entornos de laboratorio: permite evaluar cómo afecta el vocabulario clínico adaptado a tareas de preguntas y respuestas sobre imágenes médicas, partiendo de PMC-VQA (`train_2.csv`).
- Ajuste fino posterior (downstream fine-tuning): al distribuirse con pesos completos fusionados y procesador integrado, puede reentrenarse sobre nuevos datasets médicos como PathVQA, VQA-RAD o SLAKE en fases previstas por los autores.
- Punto de partida para experimentos de recuperación progresiva: equipos de NLP pueden reutilizar el pipeline de LoRA progresivo descrito en la model card y aplicarlo a otros dominios.
- Evaluación de benchmarks multimodales de carácter académico: útil para laboratorios que comparan modelos de 4B parámetros con adaptación de vocabulario frente al modelo base.
- Clasificación y descripción asistida de material biomédico en entornos de investigación: el modelo recibe pares imagen-texto y devuelve descripciones o respuestas conversacionales, siempre fuera de un uso clínico validado según los propios avisos del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los manifiestos del repositorio de datasets (`https://huggingface.co/datasets/HLDKNotFound/smart-med-base-model-tokalign-10gb-balanced-v2-full`) para consultar la procedencia de los datos, exclusiones y resultados de evaluación medidos, que no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en los pesos de precisión originales (unos 4.437.815.808 parámetros en safetensors, ~8,9 GB de tamaño de repo, más activaciones y procesador de imagen).
- GPU recomendadas: placas con 16-24 GB de VRAM como RTX 4090, RTX 4080, A10, L4 o superiores; en A100 y H100 sobra capacidad.
- GPU de consumo: cabe en RTX 4090/4080 y en GPUs de 12 GB si se cuantiza a 8 bits; no disponible confirmación de soporte de cuantización específico para esta variante.
- Opciones de despliegue: `transformers` con `Qwen3VLForConditionalGeneration` y `AutoProcessor` (único método confirmado por la model card); vLLM, llama.cpp, Ollama o TGI: no disponibles en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-original-pmc | 4.437.815.808 | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | no disponible | no disponible | no disponible en la información | Hugging Face |
| Adaptaciones médicas comparables | no disponible | no disponible | no disponible | no disponible |

La única referencia directa es el modelo base Qwen3-VL-4B-Instruct, que comparte arquitectura y de él que este checkpoint deriva mediante ajuste de tokenizador y entrenamiento adicional. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: la propia model card indica "Research checkpoint, not a validated clinical system"; no debe utilizarse en decisiones clínicas.
- Riesgo de alucinación: al ser un modelo generativo multimodal de 4B parámetros sin resultados de evaluación publicados, no hay garantías de fiabilidad sobre contenido biomédico.
- Sesgos conocidos: no disponibles; los derivados del modelo base Qwen3-VL y del corpus PMC no están documentados en la información proporcionada.
- Idiomas soportados: no disponibles.
- Entrenamiento parcial: el ajuste de PMC-VQA se limita a `train_2.csv`, lo que puede introducir sesgo de muestreo y cobertura limitada del dominio.
- Fases incompletas: PathVQA, VQA-RAD y SLAKE quedan para una fase posterior, por lo que su rendimiento en esas tareas no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y avisos de licencia; deben cumplirse además las condiciones de la licencia del modelo base Qwen3-VL-4B-Instruct.
- Adopción comunitaria: 0 descargas y 0 likes en el Hub, por lo que no hay evidencia externa de robustez en producción.
- Reproducibilidad: el método se describe como inspirado en ACL 2025 sin ser una reproducción exacta; conviene revisar los manifiestos del run para trazabilidad.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/HLDKNotFound/SMART-Med-Qwen3VL4B-TokAlign-10GB-V2-Full-original-pmc
- Repositorio de datasets del experimento: https://huggingface.co/datasets/HLDKNotFound/smart-med-base-model-tokalign-10gb-balanced-v2-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Referencia del método (ACL 2025): https://aclanthology.org/2025.acl-long.207/
