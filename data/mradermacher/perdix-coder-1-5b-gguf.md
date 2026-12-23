# mradermacher/Perdix-Coder-1.5B-GGUF

## Resumen

Perdix-Coder-1.5B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Perdix-Coder-1.5B, generadas por el usuario mradermacher a partir del repositorio original de prismdata. Se trata, por tanto, de un artefacto de distribucion derivado: el modelo base es un modelo de codigo de 1.500 millones de parametros publicado por prismdata, y esta ficha corresponde a las conversiones estaticas a GGUF pensadas para su ejecucion en llama.cpp, Ollama y herramientas compatibles.

La relevancia de esta publicacion radica en el formato y el tamano: al ser un modelo de 1.5B cuantizado a Q4_K_M o inferiores, puede ejecutarse en CPU y en GPUs de consumo con muy poca memoria, lo que facilita su uso en entornos locales de generacion de codigo. La informacion disponible sobre el modelo base es muy limitada (no constan arquitectura detallada, licencia, idiomas ni datos de entrenamiento en la model card proporcionada).

No se dispone de datos sobre el pipeline, la licencia, los idiomas soportados ni resultados de evaluacion, por lo que las secciones siguientes reflejan unicamente lo que puede inferirse de los metadatos y de la lista de cuantizaciones publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer de codigo, no confirmado en la informacion) |
| Parametros totales | 1.5B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con quantize_version 2, output_tensor_quantised 1, convert_type hf) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base Perdix-Coder-1.5B en la documentacion disponible. El nombre indica un modelo orientado a codigo con 1.5B de parametros, pero no se especifica si es un transformer denso, si emplea atencion lineal, ni detalles sobre la composicion del dataset de entrenamiento, el numero de tokens vistos o si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado en la model card de esta publicacion es el proceso de conversion: se han generado cuantizaciones estaticas a partir del repositorio original prismdata/Perdix-Coder-1.5B con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica una conversion desde pesos en formato Hugging Face a GGUF con cuantizacion por tensor.

## Capacidades

- Generacion de texto y codigo: por su naturaleza de modelo coder de 1.5B, se orienta a tareas de autocompletado y generacion de codigo, aunque no hay documentacion que detalle el alcance.
- Razonamiento y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Ejecucion local en CPU y GPU de consumo gracias a las cuantizaciones GGUF publicadas.

## Casos de uso

- Autocompletado de codigo en el editor: el modelo puede integrarse mediante un servidor local compatible con la API de llama.cpp u Ollama para sugerir lineas o funciones en el IDE, con una huella de memoria muy reducida gracias a las cuantizaciones Q4_K_M y Q3_K_M.
- Generacion de codigo en entornos sin GPU: al disponer de cuantizaciones Q2_K y Q3_K_S, puede ejecutarse en CPU en portatiles y estaciones de trabajo modestas, lo que permite prototipar asistentes de codigo sin infraestructura dedicada.
- Documentacion y explicacion de fragmentos de codigo: el modelo puede recibir un bloque de codigo y generar comentarios o resumenes, una tarea adecuada para un modelo pequeno de codigo en contextos de revision automatica.
- Pruebas de pipelines de cuantizacion: este repositorio sirve como referencia para validar el proceso de conversion HF a GGUF y comparar la calidad entre cuantizaciones (x-f16 frente a Q4_K_M, Q2_K, etc.) en un modelo de 1.5B.
- Integracion en herramientas de desarrollo con Ollama: al ser GGUF, puede cargarse directamente en Ollama para crear asistentes locales de codigo con comandos simples, sin necesidad de servidores GPU.
- Evaluacion comparativa de modelos pequenos: util como baseline en experimentos academicos o internos sobre modelos de codigo de 1.5B en entornos con recursos limitados.
- Generacion de tests unitarios o snippets en scripts de CI: su baja latencia en cuantizaciones bajas permite invocarlo en tareas batch de generacion de codigo auxiliar, siempre que se valide la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en Q4_K_M (1.5B parametros a ~4 bits), alrededor de 0.6-0.8 GB en Q2_K/Q3_K_S, y en torno a 3 GB en x-f16 (1.5B a 16 bits). Estimaciones basadas en el tamano del modelo, no en mediciones publicadas.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente para las cuantizaciones bajas; RTX 3060, RTX 4060, GTX 1650 o incluso iGPU pueden ejecutar Q4_K_M. Para x-f16 se recomienda al menos 4 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas, y en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no son compatibles directamente con GGUF en la mayoria de configuraciones.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas; en un modelo de 1.5B cuantizado a Q4_K_M en CPU moderna se esperan decenas de tokens por segundo, pero es una estimacion no verificada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Perdix-Coder-1.5B-GGUF | 1.5B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Modelo base prismdata/Perdix-Coder-1.5B | 1.5B | no disponible | no disponible | safetensors (presumible, no confirmado) | Hugging Face (prismdata) |
| Alternativas de codigo de ~1.5B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar este modelo con alternativas concretas de la misma categoria; no se han documentado resultados de rendimiento ni caracteristicas del modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentacion sobre sesgos del modelo base.
- Riesgo de alucinacion: no evaluado; como modelo de codigo pequeno, es esperable que genere APIs o funciones inexistentes, pero no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: no disponible; se desconoce la ventana de contexto y los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no esta indicada en la informacion disponible, por lo que debe consultarse el repositorio original prismdata/Perdix-Coder-1.5B antes de cualquier uso en produccion o comercial.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye model card tecnica detallada; se recomienda validar la calidad de las cuantizaciones bajas (Q2_K, Q3_K_S) antes de usarlas, ya que la perdida de precision en modelos pequenos puede degradar notablemente el codigo generado.
- El proceso de cuantizacion es estatico y generado automaticamente; no consta que se hayan publicado evaluaciones de perplejidad por cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Perdix-Coder-1.5B-GGUF
- Modelo base: https://huggingface.co/prismdata/Perdix-Coder-1.5B
