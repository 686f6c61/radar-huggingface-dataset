# LTM-Lab/Inkling-2-Mini-Uncensored-V19-Unbound-Tess-FPSolve-Loop5

## Resumen

Inkling-2-Mini-Uncensored-V19-Unbound-Tess-FPSolve-Loop5 es un checkpoint experimental publicado por LTM-Lab que fusiona tres modelos bajo una arquitectura recurrente y multimodal denominada Inkling 2 Loop. El modelo parte del núcleo de 12 capas recurrentes de Inkling 2 Mini (originalmente de Thinking Machines Lab, licencia Apache-2.0) y lo ejecuta cinco veces por defecto, incorporando además el lector de memoria persistente V19 y soporte de entrada de texto e imagen. Los pesos publicados corresponden a la fusión de tres modelos (TinyAya-DPO con el adaptador Unbound v3, Inkling-2-Mini-Unbound y Tess-4.5-26B-A3B) tras la calibración FP-Solve, antes del experimento GSPO posterior.

El modelo resuelve el problema de razonamiento matemático y multimodal en un rango de 26.000 millones de parámetros con mezcla de expertos (MoE) y pesos cuantizados en NVFP4/MXFP8. Su relevancia actual radica en que demuestra una mejora sustancial en GSM8K (de 10,94% a 53,13% en una muestra de 64 preguntas) mediante una técnica de calibración de matrices de control sobre las pasadas recurrentes, adaptada del método FP-Solve de Ex0bit. Es un checkpoint de investigación, no un modelo de producción estable.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face; muchos datos técnicos (idiomas, benchmarks amplios, requisitos de hardware) no están publicados y se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con mezcla de expertos (MoE), multimodal (image-text-to-text), con lector de memoria persistente y núcleo recurrente de 12 capas ejecutado 5 veces |
| Parámetros totales | 26.391.585.970 (~26,4 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Pesos nativos en NVFP4/MXFP8 (modelopt, 8-bit); conversión a BF16 para inferencia |
| Idiomas soportados | no disponible |
| Licencia | other (los modelos upstream declaran Apache-2.0; los datos de entrenamiento incluyen Tiny Aya CC BY-NC 4.0 y OpenHermesPreferences-roleplay con términos dependientes de la fuente) |
| Formato de pesos | safetensors (packed, NVFP4/MXFP8), custom_code |
| Tamaño del repositorio | 20,2 GB |
| Tag de pipeline | image-text-to-text |
| Librería | transformers (build específico Loop-aware) |

## Arquitectura y entrenamiento

El modelo se construye sobre el núcleo recurrente de 12 capas de Inkling 2 Mini, que se ejecuta cinco veces por defecto (Loop5). Incorpora un lector de memoria persistente V19 que permite guardar y recuperar texto o imágenes entre sesiones mediante una API de banco de memoria (`model.open_memory`). La arquitectura es MoE y multimodal, con soporte de entrada de imagen y texto, y utiliza operadores fusionados con implementación `grouped_mm` para los expertos.

El entrenamiento no es un preentrenamiento desde cero, sino una fusión de tres checkpoints con coeficientes iniciales estimados a partir de distribuciones next-token sobre 48 prompts de calibración: TinyAya-DPO con adaptador Unbound v3 (42,55%), Inkling-2-Mini-Unbound (44,59%) y Tess-4.5-26B-A3B (12,86%). La fusión emplea Baryon-W y Atlas-W para operadores individuales, búsqueda funcional de ensamblado para los expertos MoE y búsqueda espectral para pesos densos divergentes; los pesos de expertos se decodificaron antes de la fusión y se recodificaron a NVFP4/MXFP8. Posteriormente, FP-Solve ajustó 168 matrices de control usando activaciones de la tercera pasada como objetivo para las pasadas cuarta y quinta, aplicando la mitad de la actualización tras verificar el alineamiento en quinta pasada y la deriva en tercera. El primer padre aportó el lector de memoria V19 y los pesos del draft MTP. No se especifican el número de tokens de entrenamiento ni la composición completa del dataset más allá de las fuentes citadas.

## Capacidades

- Generación de texto y razonamiento multi-paso mediante cinco pasadas del núcleo recurrente.
- Razonamiento matemático (evaluado en GSM8K con el grader de Loopers).
- Entrada multimodal image-text-to-text (procesa imágenes junto a texto).
- Memoria persistente entre sesiones: guarda y recupera texto o imágenes mediante `open_memory` con un banco identificado.
- Modo de razonamiento configurable mediante `reasoning_effort` en la plantilla de chat (valores como "none" y "high").
- Decodificación MTP (multi-token prediction) con pesos draft incluidos.
- Conversacional multi-turno.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada (los datos de entrenamiento incluyen Tiny Aya, que es multilingüe, y pares en chino tradicional, pero no se detallan idiomas soportados).
- Capacidades de audio: no disponibles.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas aritméticos de varios pasos aprovechando las cinco pasadas recurrentes y el modo de alto esfuerzo de razonamiento; adecuado para prototipos de tutores o verificadores de cálculos, aunque su precisión en GSM8K (53,13%) exige validación humana.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, puede extraer información de capturas, diagramas o formularios combinados con instrucciones textuales, integrándose en pipelines de procesamiento documental.
- Asistentes con memoria entre sesiones: la API de memoria persistente permite construir chatbots que recuerdan texto e imágenes de conversaciones previas, útil en atención al cliente o asistentes personales con contexto acumulado.
- Investigación en arquitecturas recurrentes: sirve como banco de pruebas para estudiar el efecto del número de pasadas del núcleo recurrente y de la calibración FP-Solve en tareas de razonamiento.
- Generación de código y explicaciones técnicas: el modelo base Tess y el linaje Inkling incluyen capacidad de código, por lo que puede emplearse en asistentes de programación, siempre con revisión y sin garantías de producción.
- Experimentación con modelos sin censura: al estar etiquetado como "Uncensored", puede usarse en investigación sobre alineamiento y filtrado de contenido, con las salvaguardas y advertencias éticas correspondientes.
- Evaluación comparativa de fusiones de modelos: útil para investigadores que estudien técnicas de merge (Baryon-W, Atlas-W) y su impacto en benchmarks como GSM8K.

## Benchmarks y rendimiento

Evaluación sobre las mismas 64 preguntas del split de test oficial de GSM8K, con decodificación greedy en SGLang, cinco pasadas del núcleo, plantilla de alto esfuerzo de razonamiento y límite de 1.536 tokens generados por pregunta, puntuado con el grader de Loopers:

| Checkpoint | Correctas | Precisión |
|---|---:|---:|
| Base TinyAya-DPO con fix Unbound v3 | 7/64 | 10,94% |
| Tres modelos fusionados + FP-Solve (esta release) | 34/64 | 53,13% |
| Checkpoint GSPO posterior | 29/64 | 45,31% |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint empaquetado ocupa 20,2 GB y la model card advierte de que hay que reservar memoria adicional para la conversión a BF16 y la caché de generación.
- GPU recomendadas: no especificadas; por el tamaño (26,4 mil millones de parámetros) y la conversión a BF16, se requiere una GPU con al menos 48-80 GB de VRAM, como A100 80GB o H100, aunque este dato no está confirmado en la documentación.
- ¿Cabe en GPU de consumo? No confirmado; con 26,4 mil millones de parámetros y pesos NVFP4/MXFP8 podría intentarse en GPUs de 24 GB, pero la conversión a BF16 y la caché lo hacen improbable en configuraciones de consumo estándar.
- Opciones de despliegue: Transformers con build Loop-aware (versión de referencia 5.24.0.dev0), PyTorch 2.10.0, Accelerate, Pillow y Safetensors; SGLang se usó en la evaluación. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Loop5) | ~26,4 mil M | no disponible | 53,13% (64 preguntas) | other (upstream Apache-2.0) | Hugging Face, 43 descargas |
| TinyAya-DPO + Unbound v3 (base) | no disponible | no disponible | 10,94% (64 preguntas) | Apache-2.0 (según card upstream) | Hugging Face |
| Inkling-2-Mini-Unbound | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Tess-4.5-26B-A3B | ~26 mil M (A3B) | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks de los donantes individuales más allá del resultado del base en GSM8K.

## Limitaciones y advertencias

- Checkpoint experimental de investigación: los pesos publicados son una fusión calibrada antes del experimento GSPO, y el autor seleccionó qué checkpoint publicar tras comparar resultados en test, lo que introduce riesgo de sobreajuste a esa muestra de 64 preguntas.
- Precisión matemática limitada: 53,13% en GSM8K sobre 64 preguntas no es suficiente para uso en producción sin validación.
- Etiqueta "Uncensored": puede generar contenido sin los filtros habituales, con implicaciones éticas y de cumplimiento.
- Licencia "other": aunque los upstream declaran Apache-2.0, los datos de entrenamiento incluyen Tiny Aya (CC BY-NC 4.0, no comercial) y OpenHermesPreferences-roleplay con términos dependientes de la fuente; el uso comercial requiere revisión legal.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe amplia.
- Longitud de contexto no publicada; no se recomienda para tareas que requieran ventanas largas sin verificación previa.
- Requiere un build específico de Transformers (Loop-aware, versión dev) y `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- Riesgo de alucinación no cuantificado; no hay estudios de sesgos publicados.
- Solo 43 descargas y 0 likes en el momento de la consulta: comunidad y validación externa mínimas.
- La memoria persistente almacena texto e imágenes entre sesiones, con implicaciones de privacidad si se usa en producción.

## Enlaces

- Hugging Face: https://huggingface.co/LTM-Lab/Inkling-2-Mini-Uncensored-V19-Unbound-Tess-FPSolve-Loop5
- Modelo base DPO: https://huggingface.co/LTM-Lab/Inkling-2-Mini-Uncensored-V19-DPO/tree/a707f05e5b7d16652f998ea55e0fe48f108eb077
- Adaptador Unbound v3: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/a67880aeacf6cb7f86f48be0d8e93da071df1568/lora-v3-fix
- Inkling-2-Mini-Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Tess-4.5-26B-A3B: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Inkling 2 Mini (upstream): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Inkblot-2-mini (Ex0bit): https://huggingface.co/Ex0bit/Inkblot-2-mini
- Implementación Recursive-Self-Improving-Loopers: https://github.com/eelbaz/Recursive-Self-Improving-Loopers/tree/765453d13878804c49876a656f39b57a4384dca4
- Revisión de Transformers usada: https://github.com/huggingface/transformers/commit/be48e7a0b63d2ff22ce1ebccbccbd0374c1592ef
- GSM8K (revisión): https://github.com/openai/grade-school-math/tree/3101c7d5072418e28b9008a6636bde82a006892c
- Tiny Aya data card: https://huggingface.co/datasets/CohereLabs/tiny-aya-l2-thinker-multilingual-reasoning
- OpenHermesPreferences-roleplay data card: https://huggingface.co/datasets/vicgalle/OpenHermesPreferences-roleplay
- Ejemplo de API de memoria V19: https://huggingface.co/LTM-Lab/Inkling-2-Mini-Uncensored-V19#quick-start
