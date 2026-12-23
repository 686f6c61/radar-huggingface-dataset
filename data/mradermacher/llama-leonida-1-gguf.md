# mradermacher/Llama-Leonida-1-GGUF

## Resumen

Llama-Leonida-1 es un modelo de traducción automática orientado a lenguas griegas de bajos recursos, con especial atención al tsakonio, una variedad del griego moderno en peligro de extinción. El modelo fue desarrollado por jgchaparro y publicado originalmente como `jgchaparro/Llama-Leonida-1_old`; los archivos GGUF que aquí se documentan son cuantizaciones estáticas producidas por mradermacher a partir de ese modelo base.

El modelo cuenta con aproximadamente 8.200 millones de parámetros y se distribuye en formato GGUF con cuantizaciones que van desde Q2_K (3,4 GB) hasta f16 (16,5 GB), lo que facilita su despliegue en hardware diverso. La model card del autor del modelo base menciona entrenamiento con GRPO y la herramienta Unsloth, una combinación poco habitual en tareas de traducción orientadas a lenguas de bajos recursos.

Su relevancia actual radica en que buena parte de los modelos multilingües generales rinden de forma deficiente en lenguas con muy pocos recursos. Un modelo de 8B cuantizado que cubra el tsakonio y el griego puede integrarse en proyectos de documentación lingüística, preservación cultural o archivística sin depender de infraestructura de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers (familia Llama, segun los tags del repo) |
| Parametros totales | 8.202.227.776 (~8,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | Griego (`el`) segun la model card; tsakonio como caso de uso declarado |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (repo cuantizado); modelo base en formato transformers |
| Tamano del repo | 73,5 GB |
| Pipeline | translation |
| Descargas | 2.780 |
| Fecha de creacion | 2026-12-20 |
| Fecha de actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

La arquitectura es de tipo transformer, heredada de la familia Llama, según los tags del repositorio y la filiación declarada al modelo base `jgchaparro/Llama-Leonida-1_old`. No hay información detallada sobre la configuración de capas, la dimensión oculta, el número de cabezas de atención ni el mecanismo de atención empleado.

En cuanto al entrenamiento, la model card únicamente etiqueta el proceso con GRPO (Group Relative Policy Optimization) y Unsloth, lo que sugiere una fase de ajuste con aprendizaje por refuerzo para una tarea de traducción. No se especifican el volumen de tokens de entrenamiento, la composición del dataset, el procedimiento de instrucción ni si hubo fases de RLHF o DPO adicionales. Tampoco se detalla ninguna innovación técnica concreta más allá del método de optimización mencionado.

## Capacidades

- Traducción automática orientada a griego y tsakonio, con foco declarado en lenguas en peligro de extinción.
- Generación de texto y modo conversacional (tag `conversational`).
- Procesamiento de lenguas de bajos recursos, categoría declarada explícitamente en los tags.
- Compatibilidad con endpoints estándar del Hub (`endpoints_compatible`).
- Cuantizaciones GGUF para ejecución local con llama.cpp y derivados.
- No se documentan capacidades de código, matemáticas, visión, audio, tool calling ni agentes.
- Capacidades multilingües amplias: no disponibles; solo se declara `el`.

## Casos de uso

- Documentación y preservación del tsakonio: transcripción y traducción asistida de textos y grabaciones en tsakonio para archivos etnolingüísticos, aprovechando que el modelo está entrenado específicamente para esa variedad.
- Traducción griego–castellano en entornos editoriales: apoyo a la traducción de artículos, poemas o documentos administrativos griegos con revisión humana posterior, al ser un 8B cuantizado desplegable en servidores modestos.
- Digitalización de archivos históricos griegos: normalización de texto y traducción de lotes de documentos escaneados dentro de un pipeline de OCR seguido de inferencia con llama.cpp.
- H1: Proyectos de museos y patrimonio cultural: generación de cartelas y textos multilingües para exposiciones sobre comunidades griegas, con la ventaja de que el modelo puede ejecutarse en local sin enviar material sensible a la nube.
- Herramientas educativas para el griego moderno y sus dialectos: ejercicios y glosas de apoyo en plataformas de aprendizaje, usando la cuantización Q4_K_M por su equilibrio entre calidad y tamaño (5,1 GB).
- Investigación en lingüística computacional: evaluación de transferencia en lengua de bajos recursos con un modelo base de 8B, como referencia frente a modelos multilingües generales de mayor tamaño.
- Traducción en entornos con recursos limitados: uso en servidores sin GPU de gama alta con la cuantización Q3_K_M (4,2 GB) o Q2_K (3,4 GB) para pruebas de concepto y demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas BLEU, chrF, MMLU ni human eval, ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,15 veces el tamaño del archivo GGUF. Según la cuantización: Q2_K (3,4 GB) requiere ~4 GB; Q4_K_M (5,1 GB) requiere ~6 GB; Q8_0 (8,8 GB) requiere ~10 GB; f16 (16,5 GB) requiere ~18–20 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4090, A10G, L4 o A100 40 GB para Q8_0 y f16.
- Cabe en GPU de consumo: sí, desde una GPU con al menos 6–8 GB de VRAM usando Q4_K_S o Q4_K_M; Q2_K y Q3_K_S permiten ejecución con 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. La model card referencia los README de TheBloke para el manejo de GGUF y la concatenación de archivos multiparte.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.
- Nota: las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicación según el autor de las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-Leonida-1-GGUF | ~8,2B | No disponible | llama3.1 | GGUF en HF | Especializado en griego/tsakonio |
| Llama 3.1 8B instruct | ~8B | 128K (según documentación oficial de Llama 3.1) | llama3.1 | Pesos originales y múltiples GGUF | Modelo general, rendimiento no documentado en tsakonio |
| Modelos de traducción NLLB / M2M-100 | Variables (hasta 54B) | Limitado | NLLB/MIT y CC-BY-NC respectivamente | Pesos en HF | Cobertura amplia pero clases para lenguas de muy bajos recursos |

No se han encontrado modelos comparables específicamente entrenados para tsakonio en la información disponible. La comparación con Llama 3.1 8B se basa en el tamaño y la licencia, no en resultados de traducción, que no están publicados.

## Limitaciones y advertencias

- No hay métricas de calidad publicadas: no es posible verificar el rendimiento real en tsakonio o griego frente a alternativas.
- Riesgo de alucinación: al ser un modelo conversacional ajustado sobre una variante lingüística de bajos recursos, puede generar texto plausible pero incorrecto en lenguas que conoce pobremente.
- Sesgos conocidos: no documentados; los modelos de lenguas de bajos recursos heredan los sesgos del corpus empleado, pero no se describe su origen.
- Contexto e idiomas: no se especifica la longitud de contexto, lo que limita el uso en documentos largos o conversaciones multi-turno extensas.
- Licencia llama3.1: impone condiciones de uso comercial y de redistribución. Es necesario revisar los términos de la Llama 3.1 Community License antes de usarlo en producción.
- Modelo base marcado como `_old`: el repositorio `jgchaparro/Llama-Leonida-1_old` sugiere que existe o existirá una versión más reciente; conviene verificar la vigencia antes de adoptarlo.
- Sin cuantizaciones weighting/imatrix: las opciones de cuantización disponibles son estáticas, con calidad potencialmente inferior en las cuantizaciones pequeñas.
- La model card es automation generada por mradermacher y no aporta detalles del entrenamiento original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-Leonida-1-GGUF
- Modelo base: https://huggingface.co/jgchaparro/Llama-Leonida-1_old
- Pagina de cuantizaciones del autor: https://hf.tst.eu/model#Llama-Leonida-1-GGUF
- README de TheBloke sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guia sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ de peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora de las cuantizaciones: https://www.nethype.de/
