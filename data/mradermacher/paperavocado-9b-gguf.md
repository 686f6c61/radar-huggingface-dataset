# mradermacher/PaperAvocado-9B-GGUF

## Resumen

PaperAvocado-9B es un modelo de lenguaje especializado en la generacion de graficos vectoriales SVG, con enfasis en diagramas academicos e ilustracion cientifica. El modelo original ha sido desarrollado por 0xMarkQ y esta disponible bajo licencia Apache 2.0. Esta ficha describe la version cuantizada en formato GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo parte de una base Qwen3.5, segun indica la model card, y cuenta con 9.197.093.888 parametros totales (aproximadamente 9,2 mil millones). Esta orientado a la tarea text-to-SVG: recibe una descripcion textual y produce codigo SVG estructurado, lo que lo hace util para generar diagramas de flujo, arboles de contenedores, esquemas cientificos e ilustraciones tecnicas de forma programatica.

La relevancia actual del modelo radica en su especializacion: frente a modelos generalistas que generan SVG de forma aproximada, PaperAvocado-9B ha sido entrenado sobre el dataset Text2SVG de 0xMarkQ, lo que lo posiciona como una herramienta concreta para pipelines de publicacion academica, documentacion tecnica y generacion automatizada de figuras. La version GGUF de mradermacher ofrece 13 cuantizaciones distintas, desde Q2_K hasta f16, ademas de los suplementos multimodales mmproj.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, segun tags de la model card) |
| Parametros totales | 9.197.093.888 (aprox. 9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo base como Qwen3.5, lo que sugiere una arquitectura transformer decoder-only derivada de la familia Qwen. No se especifican en la informacion disponible el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. El modelo cuenta con 9,2 mil millones de parametros, un tamano que lo situa en la gama media y permite cuantizaciones que caben en GPUs de consumo.

El entrenamiento se ha realizado sobre el dataset Text2SVG de 0xMarkQ, orientado a la generacion de graficos vectoriales a partir de texto. La model card referencia el paper arXiv:2612.11037, que presumiblemente documenta el metodo de entrenamiento, aunque su contenido no se detalla en la informacion proporcionada. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La presencia de ficheros mmproj (suplementos multimodales) indica que el modelo base admite entrada multimodal, probablemente vision, aunque no se detalla su funcionamiento.

## Capacidades

- Generacion de codigo SVG a partir de descripciones textuales, con enfasis en diagramas academicos e ilustracion cientifica.
- Generacion de diagramas de tipo container-tree, utiles para representar jerarquias y estructuras.
- Produccion de graficos vectoriales estructurados y editables, adecuados para publicaciones y documentacion.
- Soporte multimodal: los ficheros mmproj sugieren capacidad de procesar entradas visuales ademas de texto, aunque no se detalla el alcance.
- Conversacional: la etiqueta "conversational" indica que el modelo puede mantener dialogos multi-turno.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su integracion en servicios de inferencia.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Generacion automatizada de figuras para articulos academicos: el modelo recibe la descripcion de un diagrama (por ejemplo, un flujo de experimentos) y devuelve el SVG correspondiente, que el autor puede insertar directamente en LaTeX o en un procesador de textos.
- Documentacion tecnica de software: a partir de la descripcion de la arquitectura de un sistema, el modelo genera diagramas de componentes o arboles de contenedores para incluir en manuales y wikis.
- Creacion de ilustraciones cientificas: investigadores pueden describir un esquema biologico, fisico o quimico y obtener un SVG editable para ajustar detalles en Inkscape o Illustrator.
- Pipelines de publicacion automatizada: integrado en un flujo de CI/CD documental, el modelo puede generar figuras a partir de metadatos o descripciones almacenadas en repositorios, reduciendo el trabajo manual.
- Generacion de diagramas de flujo para documentacion de procesos: el modelo produce SVGs de flujos de trabajo que pueden embeberse en paginas web o documentacion interna.
- Prototipado rapido de graficos vectoriales: disenadores y desarrolladores pueden obtener borradores SVG a partir de descripciones textuales y refinarlos posteriormente, acelerando el ciclo de diseno.
- Educacion y material didactico: generacion de esquemas y diagramas para apuntes, presentaciones y material de clase a partir de descripciones textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K approx. 4,1 GB; Q3_K_S approx. 4,5 GB; Q3_K_M approx. 4,9 GB; Q3_K_L approx. 5,3 GB; IQ4_XS approx. 5,5 GB; Q4_K_S approx. 5,6 GB; Q4_K_M approx. 5,9 GB; Q5_K_S approx. 6,6 GB; Q5_K_M approx. 6,8 GB; Q6_K approx. 7,7 GB; Q8_0 approx. 9,9 GB; f16 approx. 18,5 GB. Los suplementos mmproj anaden 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU recomendadas: para cuantizaciones Q4 y Q5, una RTX 3060 de 12 GB o superior es suficiente; para Q8_0, se recomienda una RTX 4070 Ti o superior con 12-16 GB; para f16, una RTX 4090 (24 GB) o una A100/H100.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones hasta Q8_0 caben en GPUs de consumo con 8-12 GB de VRAM. La version f16 requiere una GPU de gama alta o profesional.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Los ficheros mmproj permiten el uso multimodal en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| PaperAvocado-9B (este) | 9,2 B | no disponible | Text-to-SVG, diagramas academicos | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-Coder-7B | 7,6 B | 128 K | Codigo general | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-V2-Lite | 16 B (2,4 B activos, MoE) | 128 K | Codigo general | DeepSeek License | safetensors, GGUF |
| Llama-3.1-8B | 8 B | 128 K | Proposito general | Llama 3.1 Community | safetensors, GGUF |

La comparativa es orientativa: no se dispone de datos de rendimiento de PaperAvocado-9B frente a estos modelos en tareas de generacion SVG, por lo que la comparacion se limita a parametros, contexto y licencia. PaperAvocado-9B se distingue por su especializacion en SVG, mientras que los alternativos son modelos generalistas o de codigo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre un dataset especifico de SVG, puede reflejar sesgos de estilo o de contenido presentes en dicho dataset.
- Riesgo de alucinacion: como todo modelo generativo, puede producir SVG sintacticamente invalidos o graficos que no correspondan fielmente a la descripcion; se recomienda validacion automatica del SVG generado.
- Limitaciones de contexto o idioma: el modelo esta orientado al ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior. La longitud de contexto no se especifica.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial, modificacion y redistribucion con atribucion. No obstante, conviene verificar la licencia del modelo base y del dataset Text2SVG.
- Caveats para produccion: la version GGUF es una cuantizacion; las cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar la calidad del SVG generado. Para produccion se recomienda Q4_K_M o superior. No se dispone de informacion sobre latencia ni throughput para dimensionar infraestructura.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/PaperAvocado-9B-GGUF
- Modelo base: https://huggingface.co/0xMarkQ/PaperAvocado-9B
- Dataset Text2SVG: https://huggingface.co/datasets/0xMarkQ/Text2SVG
- Paper de referencia: https://arxiv.org/abs/2612.11037
- Pagina de resumen de cuantizaciones de mradermacher: https://hf.tst.eu/model#PaperAvocado-9B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
