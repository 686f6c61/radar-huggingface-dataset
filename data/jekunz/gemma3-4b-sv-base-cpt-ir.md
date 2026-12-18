# jekunz/Gemma3-4B-sv-Base-CPT-IR

## Resumen

Gemma3-4B-sv-Base-CPT-IR es una adaptación al sueco del modelo Gemma 3 de 4.000 millones de parámetros, publicada por el usuario jekunz en Hugging Face. Se construye en dos fases: primero, un preentrenamiento continuado (CPT) del checkpoint base `google/gemma-3-4b-pt` sobre 3 millones de contextos de texto en sueco extraídos del dataset FineWeb2; después, se aplica una "instrucción residual", es decir, se suma a los pesos la diferencia entre los checkpoints instruction-tuned y base de Google (`θ(gemma-3-4b-it) − θ(gemma-3-4b-pt)`) con α = 1.

El modelo forma parte de un estudio comparativo sobre cómo recuperar la capacidad de seguir instrucciones tras un preentrenamiento continuado en un idioma distinto del original, comparando tres estrategias: residuos de instrucción, ajuste fino con datos de instrucciones traducidos automáticamente y CPT sobre el modelo ya instruction-tuned. Es relevante porque propone una técnica ligera (una simple suma de pesos) para adaptar modelos multilingües a idiomas con menos recursos sin perder el alineamiento conversacional.

La arquitectura subyacente es Gemma 3, un transformer multimodal (image-text-to-text) de 4.300 millones de parámetros, con licencia Gemma y pesos en formato safetensors. El repositorio ocupa 17,2 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), image-text-to-text |
| Parámetros totales | 4.300.079.472 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/otros no indicadas) |
| Idiomas soportados | Sueco (sv); el modelo base es multilingüe |
| Licencia | Gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-4b-pt`, un transformer de 4.300 millones de parámetros con capacidad de procesamiento de imagen y texto. Sobre ese checkpoint se realiza un preentrenamiento continuado (CPT) con 3 millones de contextos de texto en sueco procedentes de FineWeb2 (`HuggingFaceFW/fineweb-2`). No se especifican en la información disponible el número total de tokens, la composición detallada del dataset ni si hubo etapas de RLHF o DPO adicionales.

La innovación técnica principal es la aplicación de "residuos de instrucción": tras el CPT, se calcula el vector de diferencia de pesos entre `google/gemma-3-4b-it` y `google/gemma-3-4b-pt` y se suma al modelo adaptado al sueco con α = 1. Esta operación pretende restaurar el comportamiento de seguimiento de instrucciones del modelo original sin necesidad de un nuevo ajuste supervisado, y se compara en el estudio con alternativas como el ajuste fino sobre datos de instrucciones traducidos automáticamente o el CPT directamente sobre el modelo instruction-tuned.

## Capacidades

- Generación de texto en sueco, con el alineamiento conversacional heredado del modelo instruction-tuned de Google.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado de la arquitectura Gemma 3.
- Razonamiento y respuesta a instrucciones en formato conversacional.
- Capacidad multilingüe residual del modelo base Gemma 3, aunque el idioma objetivo declarado es el sueco.
- Compatible con Text Generation Inference (TGI) y endpoints de Hugging Face.
- No se documentan en la información disponible capacidades específicas de tool calling, agentes, modo de razonamiento con etiquetas think ni audio.

## Casos de uso

- Generación de texto en sueco para contenidos editoriales: el modelo puede producir artículos, resúmenes y descripciones en sueco aprovechando el CPT sobre 3 millones de contextos de FineWeb2, lo que mejora la fluidez frente al modelo base original.
- Asistentes conversacionales en sueco: al incorporar el residuo de instrucción del checkpoint `gemma-3-4b-it`, el modelo mantiene la capacidad de seguir instrucciones multi-turno, adecuada para chatbots de atención al cliente en ese idioma.
- Procesamiento de documentos con imágenes en sueco: el pipeline image-text-to-text permite extraer y describir información de capturas, formularios o gráficos acompañados de texto en sueco.
- Evaluación de técnicas de adaptación lingüística: el modelo sirve como referencia reproducible para investigadores que comparen residuos de instrucción frente a ajuste fino con datos traducidos o CPT sobre el modelo instruction-tuned.
- Prototipado de aplicaciones en idiomas de recursos medios: al estar basado en Gemma 3 de 4B, puede desplegarse en entornos con GPU de gama media para experimentar con adaptación al sueco antes de escalar a modelos mayores.
- Generación de datos sintéticos en sueco: el modelo puede emplearse para crear corpus de instrucciones o pares pregunta-respuesta en sueco que alimenten posteriores ajustes finos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia general para un modelo de 4.300 millones de parámetros en safetensors, los pesos en precisión completa ocupan aproximadamente 17 GB, por lo que se requiere cuantización para caber en GPUs de consumo.
- GPU recomendadas: no disponible. Por tamaño del modelo, cabría esperar viabilidad en GPUs con 24 GB o más (por ejemplo, RTX 4090, A10, L4) en cuantización de 8 o 4 bits, aunque el autor no lo documenta.
- Cabe en GPU de consumo: no confirmado en la información disponible; dependerá de la cuantización aplicada.
- Opciones de despliegue: transformers, Text Generation Inference (TGI) y endpoints de Hugging Face (según los tags del repositorio). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma3-4B-sv-Base-CPT-IR | 4.300.079.472 | No disponible | Sueco | Gemma | Hugging Face (jekunz) |
| google/gemma-3-4b-pt | 4.300.079.472 (aprox.) | No disponible | Multilingüe | Gemma | Hugging Face (Google) |
| google/gemma-3-4b-it | 4.300.079.472 (aprox.) | No disponible | Multilingüe | Gemma | Hugging Face (Google) |

No se dispone en la información proporcionada de datos de rendimiento comparativos entre estas variantes ni de otros modelos ajustados al sueco.

## Limitaciones y advertencias

- El modelo se ha adaptado específicamente al sueco; su rendimiento en otros idiomas puede degradarse respecto al Gemma 3 original.
- La técnica de residuos de instrucción con α = 1 no está validada en la información disponible con métricas públicas; el comportamiento conversacional puede diferir del checkpoint `gemma-3-4b-it` original.
- Riesgo de alucinación inherente a los modelos de 4B parámetros; no se documentan evaluaciones de fidelidad.
- La licencia Gemma impone condiciones de uso (incluidas restricciones para uso comercial y obligaciones de atribución) que deben revisarse antes de desplegar el modelo en producción.
- No se especifican sesgos conocidos ni evaluación de seguridad en la información disponible.
- El repositorio no registra descargas ni "likes", por lo que no hay evidencia comunitaria de uso o validación independiente.
- No se documentan longitudes de contexto máximas ni requisitos de hardware verificados por el autor.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jekunz/Gemma3-4B-sv-Base-CPT-IR
- Colección del estudio (Instruction Residuals): https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Modelo instruction-tuned de referencia: https://huggingface.co/google/gemma-3-4b-it
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
