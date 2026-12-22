# aiqlick-ab/vega-sonata-2.2-awq

## Resumen

Vega Sonata 2.2 AWQ es la variante cuantizada a 4 bits del modelo Vega Sonata 2.2, desarrollado por aiqlick-ab y especializado en documentos de recursos humanos: CV, ofertas de empleo y textos de reclutamiento en sueco e inglés. Se publica como release de archivo, es decir, una versión antigua conservada por referencia; el propio autor recomienda usar vega-symphony-3.0 o vega-sonata-2.6-awq para trabajo nuevo.

El modelo deriva de la arquitectura Qwen3.5 (licencia Apache-2.0) y se distribuye en formato compressed-tensors W4A16 (INT4, grupo de 128, simétrico), con unas 256 filas de calibración y un tamaño en memoria de aproximadamente 7,9 GiB. La model card indica que la familia Sonata de 9B es la base, aunque la ficha de Hugging Face no verifica el recuento de parámetros y advierte de no inferir el tamaño a partir de él.

Su relevancia es acotada: es un modelo de nicho para procesamiento de documentos de selección de personal, con advertencias explícitas sobre el Reglamento de IA de la UE (el empleo es un área de alto riesgo), datos personales potencialmente presentes en el corpus de entrenamiento y ausencia de evaluación de equidad demográfica. Aun así, su cuantización AWQ lo hace desplegable en hardware modesto con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer; detalles concretos no disponibles) |
| Parametros totales | No disponible (la ficha advierte de no inferir el tamaño de los pesos; la familia Sonata se describe como de 9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de vLLM de la model card) |
| Tipos de cuantizacion | AWQ W4A16, INT4, group size 128, simétrico, compressed-tensors |
| Idiomas soportados | Sueco (sv) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es una cuantización de vega-sonata-2.2, que a su vez deriva de Qwen3.5 (Apache-2.0). La model card no detalla la arquitectura interna más allá de la referencia a Qwen3.5 y de la etiqueta `qwen3_5` en los metadatos de Hugging Face; tampoco se especifican el número de capas, la dimensión del modelo ni si emplea atención lineal u otras innovaciones. La cuantización se realizó con compressed-tensors en formato W4A16 (pesos en INT4, activaciones en 16 bits), grupo de 128 y 256 filas de calibración, con un peso cargado de aproximadamente 7,9 GiB. La model card advierte de que el coste de calidad frente a BF16 no se midió.

Los datos de entrenamiento no se publican. Según la model card, el modelo se entrenó con documentos en sueco e inglés del ámbito de reclutamiento: CV sintéticos, anuncios de empleo y documentos de RRHH generados para el proyecto, conjuntos de datos con licencia abierta (JobTech Sweden CC0, Djinni MIT, resume-atlas MIT, Resume-Dataset Apache-2.0, EMSCAD CC0, frases de habilidades de ESCO y TechWolf CC BY 4.0) y CV y anuncios reales procedentes de la plataforma AIQLick y de una colección sueca de CV. Por tanto, pueden aparecer datos personales (nombres, correos, teléfonos) en el texto de entrenamiento. Las etiquetas supervisadas fueron escritas en parte por modelos de pesos abiertos ejecutados por el autor (Qwen3.8-27B, gpt-oss-120b, DeepSeek e Inkling-2-Mini), por versiones anteriores de Sonata, por personas, por conjuntos públicos y por 70 filas escritas a mano por un modelo Claude. La model card no menciona RLHF ni DPO para esta versión; sí indica que las versiones 2.3 y 2.4 introdujeron entrenamiento con refuerzo.

## Capacidades

- Generación de texto conversacional en sueco e inglés, orientada a documentos de RRHH.
- Procesamiento de imagen y texto según la etiqueta `image-text-to-text` del repositorio (la model card no describe en detalle esta capacidad).
- Razonamiento con modo de pensamiento: la model card recomienda "dejar espacio para pensar y limitarlo en el servidor", lo que implica etiquetas think gestionadas por el servidor.
- Extracción y análisis de información de CV, anuncios de empleo y documentos de reclutamiento.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a sueco e inglés.

## Casos de uso

- Extracción estructurada de CV: el modelo puede convertir CV en texto libre a campos estructurados (experiencia, formación, habilidades) gracias a su entrenamiento específico en documentos de selección y a una ventana de 32.768 tokens que permite procesar documentos largos completos.
- Redacción y análisis de ofertas de empleo: generación de descripciones de puesto y comparación con perfiles de candidatos, aprovechando el corpus de anuncios suecos e ingleses con el que se entrenó.
- Búsqueda semántica de candidatos: generación de resúmenes y representaciones textuales de CV para indexación y recuperación en un ATS, con la ventaja de que el modelo entiende terminología de RRHH en sueco e inglés.
- Asistente interno de RRHH: conversaciones multi-turno sobre políticas de contratación o interpretación de documentos internos, con contexto de hasta 32.768 tokens.
- Preprocesamiento en pipelines de selección: clasificación y normalización de documentos antes de pasarlos a sistemas posteriores, desplegado con vLLM 0.28 o superior en un servidor con GPU moderada gracias a la cuantización INT4 de 7,9 GiB.
- Evaluación asistida con supervisión humana: generación de borradores de informes de idoneidad que un reclutador revisa, siempre con registro de auditoría y sin que la salida del modelo decida por sí sola (el empleo es área de alto riesgo según el Reglamento de IA de la UE).
- Análisis de habilidades frente a marcos de competencias: comparación de habilidades de un CV con taxonomías tipo ESCO, dado que el entrenamiento incluyó frases de habilidades de ESCO y TechWolf.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que la cuantización superó una prueba de carga y de humo en vLLM, y que el coste de calidad frente a BF16 no se midió.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,9 GiB de pesos cargados en formato W4A16, más memoria para el contexto (hasta 32.768 tokens) y el overhead del servidor; el total real no está medido en la model card.
- GPU recomendadas: no disponibles en la información proporcionada; el autor solo indica que se sirve con vLLM 0.28 o superior.
- ¿Cabe en GPU de consumo? Con 7,9 GiB de pesos, es plausible en tarjetas de 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), pero no hay confirmación del autor.
- Opciones de despliegue: vLLM 0.28 o superior (comando de la model card: `vllm serve aiqlick-ab/vega-sonata-2.2-awq --max-model-len 32768`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Estado |
|---|---|---|---|---|---|
| vega-sonata-2.2-awq | No disponible (familia 9B) | 32.768 tokens | AWQ INT4 W4A16 | Apache-2.0 | Release de archivo |
| vega-sonata-2.6-awq | No disponible | No disponible | 4 bits | Apache-2.0 | Última release 2.x, recomendada por el autor |
| vega-symphony-3.0 | No disponible | No disponible | No disponible | No disponible | Modelo actual recomendado por el autor |
| vega-sonata-2.2 (BF16) | No disponible | No disponible | BF16 | Apache-2.0 | Modelo base de esta cuantización |

No se dispone de datos de benchmarks ni de parámetros verificados para establecer una comparación cuantitativa con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El empleo es un área de alto riesgo según el Reglamento de IA de la UE: el modelo es un componente, no un tomador de decisiones; no debe usarse para clasificar, rechazar o puntuar a personas a partir de su salida sin revisión humana y registro.
- No se ha realizado evaluación de equidad demográfica; el modelo refleja el lenguaje, el formato y los estereotipos de los CV, anuncios y salidas de modelos docentes de su corpus.
- Riesgo de alucinación: puede afirmar hechos que no están en la entrada; hay que validar la salida contra la fuente.
- Riesgo de inyección de prompts: los CV, correos y anuncios los escriben terceros y pueden contener instrucciones; nunca deben dispararse acciones a partir de la salida sin validación y aprobación.
- Idiomas limitados a sueco e inglés.
- Datos personales: el corpus de entrenamiento incluye CV y anuncios reales, por lo que pueden aparecer nombres, correos y teléfonos. El modelo no se ha probado para extracción de datos de entrenamiento; su hermano menor Vega Base 2.1 sí, con memorización parcial de correos (111 de 446 documentos con pistas suficientes) y sin diferencia significativa en teléfonos. No debe usarse para intentar recuperar datos personales.
- Restricciones por licencias de modelos docentes: parte de las respuestas supervisadas las escribió Inkling-2-Mini, cuya licencia incluye una política de uso aceptable sobre decisiones automatizadas de empleo; hay que revisar los términos antes de uso comercial.
- El coste de calidad de la cuantización AWQ frente a BF16 no se midió.
- Es una release de archivo: el autor recomienda migrar a vega-symphony-3.0 o vega-sonata-2.6-awq.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aiqlick-ab/vega-sonata-2.2-awq
- Modelo base: https://huggingface.co/aiqlick-ab/vega-sonata-2.2
- Modelo actual recomendado: https://huggingface.co/aiqlick-ab/vega-symphony-3.0
- Última release 2.x recomendada: https://huggingface.co/aiqlick-ab/vega-sonata-2.6-awq
- vega-sonata-2.5-nvfp4: https://huggingface.co/aiqlick-ab/vega-sonata-2.5-nvfp4
- vega-sonata-2.4 / 2.4-awq: https://huggingface.co/aiqlick-ab/vega-sonata-2.4 y https://huggingface.co/aiqlick-ab/vega-sonata-2.4-awq
- vega-sonata-2.3-awq / 2.3-adapter: https://huggingface.co/aiqlick-ab/vega-sonata-2.3-awq y https://huggingface.co/aiqlick-ab/vega-sonata-2.3-adapter
- vega-sonata-2.1 / 2.1-awq: https://huggingface.co/aiqlick-ab/vega-sonata-2.1 y https://huggingface.co/aiqlick-ab/vega-sonata-2.1-awq
- vega-sonata-2.0 / 2.0-awq / 2.0-w4a16: https://huggingface.co/aiqlick-ab/vega-sonata-2.0, https://huggingface.co/aiqlick-ab/vega-sonata-2.0-awq y https://huggingface.co/aiqlick-ab/vega-sonata-2.0-w4a16
- Modelo base de la familia: https://huggingface.co/aiqlick-ab/vega-sonata-base-2.0
