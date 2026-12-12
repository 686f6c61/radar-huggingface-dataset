# mradermacher/LiveDeck-27B-SFT-i1-GGUF

## Resumen

LiveDeck-27B-SFT-i1-GGUF es una cuantizacion en formato GGUF del modelo LiveDeck-27B-SFT, desarrollado por NJURuizeMa y cuantizado por mradermacher. Se trata de un modelo de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) orientado a tareas de agente, uso de herramientas (tool-use) y generacion de presentaciones, segun las etiquetas declaradas en su model card. La arquitectura de referencia se asocia a la familia Qwen (etiqueta qwen3_5), e incluye capacidades de vision segun la propia model card del cuantizador.

El modelo ha sido sometido a un proceso de SFT (supervised fine-tuning) sobre una base de la familia Qwen, lo que lo posiciona como un modelo conversacional especializado en flujos de agente y generacion de contenido estructurado como presentaciones. Su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales significativas.

Esta ficha documenta la variante i1-GGUF, que emplea cuantizaciones ponderadas con imatrix para preservar la calidad en tamanos reducidos. El repositorio ocupa 40,2 GB e incluye una amplia gama de tipos de cuantizacion, desde IQ1_S hasta Q6_K, lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores con multiples aceleradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, etiqueta qwen3_5); vision model segun model card |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S (cuantizaciones ponderadas con imatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base LiveDeck-27B-SFT emplea una arquitectura transformer de la familia Qwen (etiqueta qwen3_5 en la model card) con aproximadamente 27,3 mil millones de parametros. Segun la informacion disponible, se trata de un modelo de vision que ha pasado por un proceso de supervised fine-tuning (SFT) sobre una base preentrenada, orientado especificamente a tareas de agente, uso de herramientas y generacion de presentaciones. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales como RLHF o DPO.

La variante documentada aqui es una cuantizacion i1 (imatrix) generada por mradermacher. Las cuantizaciones i1 utilizan una matriz de importancia (importance matrix) calculada a partir de datos de calibracion para ponderar la cuantizacion de los tensores, lo que en la practica preserva mejor la perplejidad en comparacion con cuantizaciones estaticas del mismo tamano. La model card indica que los archivos mmproj (necesarios para las capacidades de vision) se encuentran en el repositorio estatico hermano, no en este repositorio i1.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Uso de herramientas y function calling (etiquetas agent y tool-use).
- Razonamiento multi-paso orientado a agentes.
- Generacion de presentaciones (etiqueta presentations), presumiblemente con estructura de diapositivas y contenido organizado.
- Capacidades de vision segun la model card del cuantizador (requiere archivos mmproj del repositorio estatico).
- Soporte de inferencia compatible con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Generacion automatizada de presentaciones: el modelo puede producir el contenido estructurado de una presentacion (titulos, secciones, puntos clave) a partir de una descripcion textual, aprovechando su entrenamiento especifico en la tarea de presentations.
- Agentes autonomos con uso de herramientas: gracias a su soporte de tool calling, puede integrarse en pipelines donde el modelo decida que herramienta invocar (busqueda, calculo, APIs) y encadene varios pasos para resolver una tarea.
- Asistentes conversacionales en ingles y chino: adecuado para productos dirigidos a esos dos mercados, con conversaciones multi-turno y contexto gestionado por el orquestador.
- Automatizacion de flujos de trabajo documentales: el modelo puede transformar notas o esquemas en borradores de documentos estructurados, apoyandose en su capacidad de seguir instrucciones detalladas.
- Prototipado de agentes en local: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en una sola GPU de consumo, lo que facilita el desarrollo y las pruebas de agentes sin infraestructura en la nube.
- Extraccion y sintesis de informacion con vision: si se cargan los archivos mmproj del repositorio estatico, el modelo puede procesar imagenes junto con texto para tareas de descripcion o analisis de contenido visual.
- Integracion en pipelines de CI/CD para generacion de documentacion tecnica: el modelo puede redactar secciones de documentacion a partir de descripciones de cambios, con la ventaja de su licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Las variantes Q4_K_M e IQ4_XS de un modelo de ~27 B suelen requerir en torno a 16-18 GB de VRAM; Q6_K se aproxima a 22-24 GB; las variantes IQ2/IQ3 permiten bajar a rangos de 10-14 GB con perdida de calidad.
- GPU recomendadas: NVIDIA A100 (40/80 GB) o H100 para las cuantizaciones mayores y para servir con concurrencia; RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K en un solo dispositivo; RTX 3090 (24 GB) como alternativa de consumo.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4-Q6, y en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la etiqueta endpoints_compatible sugiere integracion con endpoints de inferencia. Para vision es necesario cargar el mmproj del repositorio estatico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LiveDeck-27B-SFT-i1-GGUF | ~27,3 B | no disponible | apache-2.0 | GGUF (i1/imatrix) | Especializado en agentes, tool-use y presentaciones; vision |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | ~30 B (MoE, ~3 B activos) | no disponible | no disponible | GGUF | Misma familia Qwen, orientado a uso general; variante abliterated |
| LiveDeck-27B-SFT-GGUF (mradermacher, estatico) | ~27,3 B | no disponible | apache-2.0 | GGUF (estatico) | Misma base, cuantizaciones estaticas y archivos mmproj |

La comparacion con alternativas de la misma categoria queda limitada por la ausencia de datos publicos de rendimiento del modelo. El modelo base comparte familia con Qwen3, por lo que es razonable esperar un comportamiento cualitativamente similar en tareas generales, aunque el SFT especifico lo orienta a agentes y presentaciones.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos de ~27 B, especialmente en tareas de generacion de contenido factual.
- No se dispone de datos sobre sesgos conocidos ni sobre evaluaciones de seguridad del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden imponer condiciones adicionales no documentadas en esta ficha.
- Las capacidades de vision requieren archivos mmproj que no estan en este repositorio i1, sino en el repositorio estatico; un despliegue que ignore esto perdera la funcionalidad multimodal.
- Las cuantizaciones IQ1/IQ2 pueden degradar notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- No hay informacion publica sobre la longitud de contexto efectiva, lo que dificulta planificar cargas con ventanas largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/mradermacher/LiveDeck-27B-SFT-i1-GGUF
- Repositorio estatico (incluye mmproj): https://huggingface.co/mradermacher/LiveDeck-27B-SFT-GGUF
- Modelo base: https://huggingface.co/NJURuizeMa/LiveDeck-27B-SFT
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#LiveDeck-27B-SFT-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del cuantizador: https://github.com/mradermacher
