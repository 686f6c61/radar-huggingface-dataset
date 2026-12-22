# aiqlick-ab/vega-sonata-2.0-w4a16

## Resumen

Vega Sonata 2.0 W4A16 es una compilación cuantizada a 4 bits (pesos en int4, activaciones en 16 bits) del modelo base aiqlick-ab/vega-sonata-2.0, desarrollado por aiqlick-ab. Se trata de un modelo multimodal de tipo image-text-to-text orientado a generación de texto conversacional, especializado en el dominio de recursos humanos y reclutamiento, con soporte para sueco (sv) e inglés (en). La model card lo describe como una publicación de archivo ("archive release") de dos builds tempranas, sustituidas posteriormente por vega-sonata-2.0-awq y por la generación actual vega-symphony-3.0.

El repositorio incluye dos variantes de cuantización: la rama `main`, con 10,95 GB de pesos, y la rama `compact`, con 8,29 GB, diseñada para caber en una GPU de 16 GB junto a un segundo modelo pequeño. El modelo deriva de la arquitectura Qwen3.5 (licencia Apache-2.0) y se sirve con vLLM 0.28 o superior, con una longitud máxima de contexto configurable de hasta 32 768 tokens. Los pesos están en formato safetensors y usan el formato compressed-tensors.

Su relevancia radica en ser un ejemplo de cuantización W4A16 aplicada a un modelo multimodal de dominio específico (RR. HH.), con consideraciones explícitas sobre privacidad de datos de entrenamiento y cumplimiento del Reglamento de IA de la UE en el ámbito de empleo. No obstante, al ser una versión archivada y con cero descargas registradas, su interés es principalmente de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal image-text-to-text); detalles internos no disponibles |
| Parámetros totales | no disponible (la model card indica que el modelo base de la familia es de 9B, pero no confirma el tamaño exacto de esta build) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32 768 tokens (configurado con `--max-model-len 32768` en vLLM) |
| Tipos de cuantización | int4 W4A16 (pesos 4 bits, activaciones 16 bits), formato compressed-tensors; dos builds: main (10,95 GB) y compact (8,29 GB) |
| Idiomas soportados | sueco (sv) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura deriva de Qwen3.5, un transformer multimodal con capacidad image-text-to-text, según las etiquetas del repositorio. Esta build concreta es una cuantización W4A16 del modelo base vega-sonata-2.0: los pesos se almacenan en int4 y las activaciones se mantienen en 16 bits, lo que reduce el tamaño del checkpoint a 10,95 GB (rama `main`) o 8,29 GB (rama `compact`) frente al modelo original. Los ajustes exactos de cuantización están documentados en el archivo `recipe.yaml` de cada build, que no se incluye en la información disponible.

Los datos de entrenamiento del modelo base no se han publicado. Según la model card, se entrenó con documentos en sueco e inglés del ámbito de reclutamiento: CV sintéticos, anuncios de empleo y documentos de RR. HH. generados para el proyecto, conjuntos de datos con licencia abierta (JobTech Sweden, Djinni, resume-atlas, Resume-Dataset, EMSCAD, ESCO, TechWolf) y CV y anuncios reales procedentes de la plataforma AIQLick y de una colección sueca de CV. Algunas etiquetas de entrenamiento fueron generadas por modelos de lenguaje de pesos abiertos y, para los datos de parsing tempranos, por modelos Claude. La model card advierte que pueden aparecer datos personales reales (nombres, correos, teléfonos) en el texto de entrenamiento. No se detalla si hubo RLHF, DPO u otras etapas de alineación en esta build.

## Capacidades

- Generación de texto conversacional en sueco e inglés.
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto), según las etiquetas del repositorio.
- Tareas de dominio de recursos humanos y reclutamiento: parsing de CV, análisis de anuncios de empleo y documentos de RR. HH.
- Modo de razonamiento con etiquetas think: la model card indica "Allow room to think and cap it in the server", lo que implica que el modelo puede emitir razonamiento interno que debe limitarse en el servidor.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documenta soporte de audio ni otras modalidades distintas de imagen y texto.

## Casos de uso

- Parsing de CV: el modelo puede extraer y estructurar información de currículums en sueco e inglés, aprovechando su entrenamiento específico en documentos de reclutamiento y su capacidad image-text-to-text para CV en formato imagen.
- Análisis de anuncios de empleo: extracción de requisitos, habilidades y condiciones a partir de ofertas de trabajo, con validación humana obligatoria por el riesgo regulatorio del ámbito de empleo.
- Asistencia conversacional a reclutadores: generación de borradores de descripciones de puesto, correos de contacto y resúmenes de candidatos en sueco e inglés, con revisión humana antes de cualquier acción.
- Clasificación y etiquetado de documentos de RR. HH.: categorización de documentos internos mediante prompts, con contexto de hasta 32 768 tokens para documentos extensos.
- Búsqueda semántica sobre corpus de CV y ofertas: generación de representaciones o resúmenes para indexar y recuperar candidatos, siempre como componente de un sistema con control humano.
- Prototipado de pipelines de RR. HH. en entornos con GPU de 16 GB: la rama `compact` (8,29 GB) permite desplegar el modelo junto a un segundo modelo pequeño en una tarjeta de 16 GB para pruebas de concepto.
- Evaluación de arquitecturas de cuantización: como referencia para comparar W4A16 frente a AWQ en modelos multimodales de dominio específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes para esta build. El único dato empírico reportado corresponde al modelo hermano Vega Base 2.1 (0,8B) en una prueba de extracción de datos de entrenamiento: completó correctamente la dirección de correo exacta en 111 de 446 documentos donde el texto la revelaba, en 13 de 220 donde faltaban de una a tres letras y en 0 de 212 donde faltaban cuatro o más (control Qwen3.5-0.8B-Base: 1, 0 y 0). Para números de teléfono: 12 de 600 frente a 6 de 600 del control, diferencia no significativa. La memorización de los modelos de 9B de la familia no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 10,95 GB de pesos en la rama `main` y 8,29 GB en la rama `compact`, más memoria para el KV cache y activaciones; con contexto de 32 768 tokens, el total supera holgadamente el tamaño de los pesos.
- GPU recomendadas: la model card menciona explícitamente una GPU de 16 GB para la rama `compact` junto a un segundo modelo pequeño. Para la rama `main` y contextos largos se requiere más de 16 GB; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: la rama `compact` está diseñada para una tarjeta de 16 GB; la rama `main` (10,95 GB de pesos) probablemente no cabe con contexto largo en 16 GB, pero no se confirma.
- Opciones de despliegue: vLLM 0.28 o superior, con el comando `vllm serve aiqlick-ab/vega-sonata-2.0-w4a16 --max-model-len 32768`. No se documentan otras opciones (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| aiqlick-ab/vega-sonata-2.0-w4a16 | no disponible (familia 9B) | 32 768 tokens | Apache-2.0 | Archivado, sustituido |
| aiqlick-ab/vega-sonata-2.0-awq | no disponible | no disponible | Apache-2.0 | Sustituye a esta build |
| aiqlick-ab/vega-sonata-2.6-awq | no disponible | no disponible | Apache-2.0 | Última release 2.x, 4 bits |
| aiqlick-ab/vega-symphony-3.0 | no disponible | no disponible | no disponible | Modelo actual de la familia |

La model card indica que vega-sonata-2.0-awq reemplazó a ambas builds W4A16 y que vega-symphony-3.0 es el modelo actual. No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha realizado evaluación de equidad demográfica; el modelo refleja el lenguaje, el formato y los estereotipos de los CV, anuncios y textos generados por profesores presentes en sus datos de entrenamiento.
- Riesgo de alucinación: puede afirmar hechos que no están en la entrada; la model card recomienda validar la salida contra la fuente.
- Inyección de prompts: los textos de CV, correos y anuncios los escriben terceros y pueden contener instrucciones; nunca debe permitirse que la salida del modelo dispare acciones sin validación y aprobación.
- Privacidad: los datos de entrenamiento no se publican y pueden contener datos personales reales; esta build no se ha probado para extracción de datos de entrenamiento (la prueba se hizo en el hermano de 0,8B). No debe usarse para intentar recuperar datos personales.
- Idiomas: solo sueco e inglés.
- Regulación: el reclutamiento es un ámbito de alto riesgo bajo el Reglamento de IA de la UE (empleo); el modelo es un componente, no un tomador de decisiones: no debe clasificar, rechazar ni puntuar a personas a partir de su salida sin supervisión humana y registros.
- Licencia: Apache-2.0, sin restricciones comerciales conocidas; los pesos derivan de Qwen3.5 (Apache-2.0).
- Estado del modelo: es una publicación de archivo con builds tempranas; para nuevos desarrollos la model card recomienda vega-symphony-3.0 o vega-sonata-2.6-awq.
- Modo de razonamiento: las etiquetas think deben limitarse en el servidor para evitar generaciones excesivamente largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aiqlick-ab/vega-sonata-2.0-w4a16
- Modelo base: https://huggingface.co/aiqlick-ab/vega-sonata-2.0
- Modelo actual de la familia: https://huggingface.co/aiqlick-ab/vega-symphony-3.0
- Última release 2.x: https://huggingface.co/aiqlick-ab/vega-sonata-2.6-awq
- Build AWQ que sustituye a esta: https://huggingface.co/aiqlick-ab/vega-sonata-2.0-awq
- Modelo base de la familia (9B, no asistente): https://huggingface.co/aiqlick-ab/vega-sonata-base-2.0
