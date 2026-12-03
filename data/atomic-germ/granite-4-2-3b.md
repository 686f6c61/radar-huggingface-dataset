# Atomic-Germ/Granite-4.2-3B

## Resumen

Granite-4.2-3B es un modelo de lenguaje de 3.660 millones de parámetros desarrollado originalmente por IBM (repositorio base `ibm-granite/granite-4.2-3b`) y distribuido en este repositorio por el usuario Atomic-Germ como una recopilación de cuantizaciones en formato GGUF. El modelo pertenece a la familia Granite 4.2, orientada a generación de texto, razonamiento con modo thinking y tool calling, y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Se trata de un modelo de tamaño compacto pensado para despliegue en hardware modesto, incluyendo GPUs de consumo, y con soporte declarado para doce idiomas (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino). Su relevancia actual radica en la combinación de un contexto moderno, capacidades de razonamiento explícito y tool calling en un peso que cabe en tarjetas de gama media.

Este repositorio concreto no contiene los pesos originales en safetensors completos, sino cuantizaciones GGUF derivadas (i1-Q4_1 e i1-Q6_K, generadas por mradermacher) más los archivos de configuración de transformers, con un tamaño total de repositorio de 42,9 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Granite 4.2 de IBM); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 3.659.737.600 (3,66 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | GGUF i1-Q4_1 (2,4 GB) e i1-Q6_K (3,1 GB); cuantizaciones i1 con imatrix |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el repositorio base de IBM emplea safetensors |

## Arquitectura y entrenamiento

La información disponible identifica el modelo como un transformer decoder-only de la familia Granite 4.2 de IBM, con 3,66 mil millones de parámetros. No se detalla en la información proporcionada la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Tampoco se especifican innovaciones arquitectónicas concretas (atención lineal, decodificación especulativa, capas híbridas, etc.).

Las etiquetas del repositorio indican explícitamente soporte de razonamiento con modo thinking (etiquetas think) y tool calling, lo que sugiere que el modelo base fue entrenado o ajustado para emitir cadenas de razonamiento antes de la respuesta final y para invocar funciones externas. Las cuantizaciones incluidas emplean el esquema i1 de mradermacher con matrices de importancia (imatrix), orientado a preservar calidad en tamaños reducidos. No hay más detalles técnicos verificables en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito mediante modo thinking (etiquetas think), según las etiquetas del repositorio.
- Tool calling / function calling, indicado en las etiquetas del modelo.
- Capacidades multilingües en doce idiomas: inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible, aunque es habitual en la familia Granite; no se aportan datos concretos.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente más allá de la etiqueta de tool calling.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistentes conversacionales en local: con 3,66 B de parámetros y cuantización Q4_1 de 2,4 GB, el modelo puede ejecutarse en portátiles con GPU de consumo o incluso en CPU, ofreciendo conversaciones multi-turno sin depender de la nube.
- Automatización de soporte al cliente en varios idiomas: el soporte declarado de doce idiomas permite atender consultas en español, inglés, alemán, francés, etc., desde una única instancia desplegada.
- Integración en pipelines de agentes con tool calling: el modelo puede invocar APIs y funciones externas, lo que lo hace adecuado para flujos de automatización que requieran consultar bases de datos, servicios web o sistemas internos.
- Razonamiento asistido con modo thinking: para tareas que se beneficien de una cadena de razonamiento previa (clasificación compleja, resolución de problemas paso a paso), el modo thinking permite obtener trazas intermedias auditables.
- Prototipado rápido y evaluación de modelos: al ser Apache 2.0 y con cuantizaciones ligeras, es una opción de bajo coste para investigadores que necesiten comparar comportamientos o construir demos sin infraestructura dedicada.
- Despliegue en entornos con restricciones de privacidad: al poder ejecutarse íntegramente en local mediante llama.cpp u Ollama, los datos no salen del perímetro de la organización, lo que encaja en sectores regulados.
- Generación de texto y resúmenes en aplicaciones de escritorio: el tamaño reducido permite empaquetar el modelo en aplicaciones de escritorio o móviles de gama alta con requisitos de memoria moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB con la cuantización i1-Q4_1 y 3,1 GB con i1-Q6_K, más overhead de contexto y caché KV (no cuantificado en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_1 (por ejemplo, GTX 1650, RTX 3050); para Q6_K se recomienda al menos 6 GB (RTX 3060, RTX 4060). En GPUs de datacenter (A100, H100) el modelo es sobredimensionado para su tamaño y no aprovecharía su capacidad.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs modernas con 4-6 GB de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (recomendado para Q6_K según la model card), OpenFlowLM (recomendado para Q4_1), Ollama y cualquier runtime compatible con GGUF. vLLM y TGI requerirían los pesos en safetensors del repositorio base de IBM, no incluidos aquí.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Granite-4.2-3B (este repo) | 3,66 B | no disponible | Apache 2.0 | GGUF (i1-Q4_1, i1-Q6_K) | Multilingüe (12 idiomas), thinking y tool calling |
| Modelos comparables de ~3-4 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada para establecer una comparación rigurosa |

No se dispone de información suficiente en la documentación proporcionada para comparar con alternativas concretas de la misma categoría (por ejemplo, otros modelos de 3-4 B de parámetros con licencia permisiva). Se recomienda consultar la model card del repositorio base `ibm-granite/granite-4.2-3b` para obtener datos comparativos oficiales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; como todo modelo entrenado con datos web, es previsible que herede sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no cuantificado en la información disponible; debe asumirse el riesgo habitual en modelos de este tamaño.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el soporte de doce idiomas está declarado pero no se aportan métricas de calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene verificar la licencia del modelo base de IBM y de las cuantizaciones (atribución correspondiente).
- Este repositorio es una recopilación de cuantizaciones de terceros (Atomic-Germ, quants de mradermacher), no los pesos oficiales de IBM; para producción conviene validar la calidad de la cuantización frente al modelo base.
- El repositorio no incluye pesos en safetensors completos para servir con vLLM o TGI; solo GGUF, lo que limita el despliegue a runtimes compatibles con ese formato.
- No hay información sobre latencia, throughput ni requisitos exactos de memoria para contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atomic-Germ/Granite-4.2-3B
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Cuantización i1-Q4_1: https://huggingface.co/mradermacher/granite-4.2-3b-i1-GGUF/resolve/main/granite-4.2-3b.i1-Q4_1.gguf
- Cuantización i1-Q6_K: https://huggingface.co/mradermacher/granite-4.2-3b-i1-GGUF/resolve/main/granite-4.2-3b.i1-Q6_K.gguf
