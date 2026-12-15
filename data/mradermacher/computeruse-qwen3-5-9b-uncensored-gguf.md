# mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-GGUF

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo ComputerUse-Qwen3.5-9B-Uncensored, un modelo de lenguaje multimodal (VLM) de 9.000 millones de parametros derivado de la familia Qwen3.5 y ajustado para uso en tareas de computer use (interaccion con interfaces graficas y entornos de escritorio). El modelo original ha sido sometido a un proceso de abliteration y post-entrenamiento orientado a eliminar rechazos (zero-refusal), de modo que responde a practicamente cualquier peticion sin negativas. Esta version GGUF ha sido generada por mradermacher para permitir su ejecucion en llama.cpp y otros motores compatibles con GGUF.

El modelo esta pensado para desarrolladores que necesitan un asistente multimodal capaz de razonar sobre capturas de pantalla, generar codigo y automatizar tareas de escritorio, con la particularidad de que el alineamiento de seguridad ha sido eliminado deliberadamente. El repositorio ofrece un amplio abanico de cuantizaciones estaticas (desde Q2_K hasta f16) junto con los ficheros mmproj necesarios para el soporte multimodal.

La fecha de creacion del repositorio (diciembre de 2026) y su naturaleza derivada lo sitúan como una pieza especializada dentro del ecosistema Qwen3.5, con licencia Apache 2.0 y soporte declarado para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3.5, multimodal VLM) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para multimodal) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna en la documentacion disponible. Por los metadatos se trata de un modelo multimodal (VLM) derivado de Qwen3.5 con aproximadamente 9.000 millones de parametros, por lo que cabe esperar un transformer con encoder visual acoplado, aunque la model card no lo confirma explicitamente. El modelo base (master-is-six/ComputerUse-Qwen3.5-9B-Uncensored) ha sido sometido a abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y a un post-entrenamiento orientado a zero-refusal y dual-mode-uncensored, segun las etiquetas del repositorio.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica verificable en este repositorio es el proceso de cuantizacion estatica realizado por mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf), que produce las distintas variantes GGUF listadas. Existe tambien una version con cuantizaciones ponderadas/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Capacidades multimodales (VLM): procesamiento de imagenes y capturas de pantalla mediante los ficheros mmproj.
- Orientado a computer use: razonamiento sobre interfaces graficas y automatizacion de tareas de escritorio.
- Generacion de codigo y razonamiento tecnico (capacidad heredada de la familia Qwen3.5, aunque no se detalla en la model card).
- Modo sin rechazos (zero-refusal / uncensored): el modelo no aplica politicas de negativa en sus respuestas.
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se menciona modo de razonamiento extendido (etiquetas think) ni capacidades de audio.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede recibir capturas de pantalla y decidir la siguiente accion sobre la interfaz, lo que lo hace adecuado para agentes de computer use que operan aplicaciones de escritorio o navegadores.
- Testing de interfaces graficas: puede analizar capturas y generar descripciones o detectar elementos de UI, util en pipelines de QA visual.
- Generacion de codigo de automatizacion de escritorio: a partir de una descripcion de tarea, producir scripts de automatizacion (por ejemplo, con bibliotecas de control de raton y teclado).
- Asistencia conversacional sin filtros de contenido: entornos de investigacion donde se necesita estudiar el comportamiento de modelos sin alineamiento de seguridad, con fines academicos o de red-teaming.
- Procesamiento de documentos con imagenes en ingles y chino: extraccion de informacion de capturas o imagenes en ambos idiomas.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones Q4_K_M (5,8 GB) y Q5_K_M (6,6 GB), puede ejecutarse en GPUs consumer para prototipado rapido sin depender de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio permite comparar la calidad de distintas cuantizaciones (Q2_K a f16) sobre un mismo modelo base para estudios de trade-off entre tamano y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos): Q2_K aproximadamente 4,0 GB; Q3_K_S 4,4 GB; Q3_K_M 4,8 GB; Q3_K_L 5,1 GB; IQ4_XS 5,4 GB; Q4_K_S 5,5 GB; Q4_K_M 5,8 GB; Q5_K_S 6,4 GB; Q5_K_M 6,6 GB; Q6_K 7,5 GB; Q8_0 9,6 GB; f16 18,0 GB. A esto hay que sumar el fichero mmproj (0,7 GB en Q8_0 o 1,0 GB en f16) si se usa la capacidad multimodal, mas el espacio para la cache KV.
- GPU recomendadas: no se especifican en la model card. Por tamano, un modelo de 9B en Q4_K_M cabe en GPUs consumer de 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070); las cuantizaciones Q8_0 y f16 requieren GPUs de 12-24 GB (RTX 4090, A100, H100) o descarga a CPU.
- Cabe en GPU consumer: si, en cuantizaciones Q4_K_M o inferiores con GPUs de 8 GB o mas; las cuantizaciones altas requieren 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF (koboldcpp, LM Studio). Los ficheros mmproj permiten el uso multimodal en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos Qwen3.5 de 9B en formato GGUF, pero no hay datos verificables para una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored-GGUF | ~9B | no disponible | Apache 2.0 | GGUF | Multimodal, uncensored, computer use |
| Qwen3.5-9B (base) | ~9B | no disponible | no disponible | no disponible | Modelo base de la familia, sin datos en esta ficha |
| Otros GGUF de 9B | ~9B | no disponible | variable | GGUF | No hay datos comparativos disponibles |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration y post-entrenamiento zero-refusal: no aplica politicas de seguridad, lo que implica riesgos significativos de generar contenido danino, ilegal o eticamente problematico. No es apto para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como todo modelo de 9B, puede inventar contenido, especialmente en tareas de computer use con imagenes ambiguas.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas de computer use con historiales largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden conllevar obligaciones adicionales no detalladas; conviene revisar la licencia del modelo base.
- El repositorio ocupa 83,5 GB en total por incluir todas las cuantizaciones; descargar solo la variante necesaria.
- No hay informacion sobre soporte de tool calling ni agentes, lo que limita su uso en pipelines que dependan de esas capacidades.
- Los ficheros mmproj son necesarios para el modo multimodal; sin ellos el modelo funciona solo como LLM de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
