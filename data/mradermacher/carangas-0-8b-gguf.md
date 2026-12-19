# mradermacher/Carangas-0.8B-GGUF

## Resumen

Carangas-0.8B-GGUF es la version cuantizada en formato GGUF del modelo base Carangueijo-Labs/Carangas-0.8B, un modelo de lenguaje de 0,8 mil millones de parametros (752.393.024 pesos segun los metadatos del Hub) orientado a conversacion y con soporte para portugues (variante de Brasil) e ingles. La cuantizacion ha sido realizada por mradermacher, un conocido mantenedor de repositorios GGUF en Hugging Face, y se distribuye bajo licencia Apache 2.0.

El modelo esta disenado para tareas conversacionales en portugues de Brasil, un nicho con relativamente pocas alternativas de codigo abierto de tamano reducido. Su principal relevancia practica radica en que, al tratarse de un modelo de menos de 1.000 millones de parametros y estar disponible en cuantizaciones desde 0,5 GB, puede ejecutarse en hardware muy modesto, incluyendo CPU, portatiles y GPUs de gama de entrada, lo que facilita el despliegue local en entornos con recursos limitados.

El repositorio incluye 12 variantes de cuantizacion GGUF (desde Q2_K hasta f16), lo que permite ajustar el equilibrio entre calidad y huella de memoria. No se dispone de informacion publica sobre la arquitectura interna, los datos de entrenamiento ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 752.393.024 (aproximadamente 0,8B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | portugues (pt, pt-br), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas derivadas del modelo base en transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Carangueijo-Labs/Carangas-0.8B en la documentacion proporcionada. Los metadatos indican que el modelo original esta en formato transformers y que la cuantizacion se ha realizado con la libreria de cuantizacion de mradermacher (quantize_version 2, convert_type hf), generando cuantizaciones estaticas sin imatrix ni weighted quants.

Tampoco se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas especificas. La unica informacion disponible sobre el entrenamiento es la orientacion linguistica declarada: portugues de Brasil e ingles, con etiquetas que sugieren un enfoque en conversacion.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles, segun las etiquetas del modelo (conversational, pt-br, brazil).
- Soporte multilingue limitado a portugues e ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido.
- No se documenta capacidad de generacion de codigo ni de matematicas de forma especifica.

## Casos de uso

- Chatbot local en portugues de Brasil: el modelo puede desplegarse en un portatil o en un servidor sin GPU mediante llama.cpp u Ollama con cuantizaciones Q4_K_M (0,6 GB), ofreciendo conversacion en portugues brasileño sin depender de servicios en la nube.
- Asistente de atencion al cliente en portugues: al ser un modelo conversacional de 0,8B, puede integrarse en sistemas de respuesta automatica para consultas frecuentes en portugues de Brasil, con coste de inferencia muy bajo.
- Prototipado rapido de aplicaciones de PLN en portugues: investigadores que necesiten un modelo ligero para experimentar con tecnicas de prompting o fine-tuning en portugues pueden usar este modelo como base con requisitos minimos de hardware.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones Q2_K y Q3_K (0,5 GB) permiten ejecutar el modelo en Raspberry Pi o dispositivos embebidos con CPU, para aplicaciones de generacion de texto sin conexion.
- Educacion y demostraciones: por su tamano reducido y licencia permisiva, es adecuado para ensenar conceptos de inferencia de LLM en entornos academicos con hardware modesto.
- Filtrado o clasificacion de texto en portugues: el modelo puede emplearse como componente de pipelines de procesamiento de texto en portugues de Brasil, por ejemplo para resumir o reescribir mensajes breves, siempre que se valide su calidad en la tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 1,6 GB (f16) solo para los pesos; el consumo total depende del contexto y del backend.
- Cabe en cualquier GPU consumer, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, y tambien en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU con al menos 2 GB de VRAM puede ejecutar la version f16, y las cuantizaciones Q4_K_M o Q5_K_M funcionan en GPUs con 1 GB o incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers, pero las cuantizaciones GGUF estan pensadas para llama.cpp y derivados. No se documenta compatibilidad con vLLM ni TGI para estas cuantizaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carangas-0.8B-GGUF | 0,8B | no disponible | pt, en | Apache 2.0 | GGUF en HF |
| Qwen2.5-0.5B | 0,5B | 32K (segun documentacion publica del modelo) | multilingue | Apache 2.0 | HF, GGUF |
| Llama 3.2 1B | 1,2B | 128K (segun documentacion publica del modelo) | multilingue | Llama 3.2 Community License | HF, GGUF |
| Gemma 2 2B | 2,6B | 8K (segun documentacion publica del modelo) | multilingue | Gemma Terms of Use | HF, GGUF |

Nota: los datos de los modelos comparativos provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa. Carangas-0.8B destaca por su enfoque especifico en portugues de Brasil y su licencia Apache 2.0, pero no hay datos de rendimiento que permitan compararlo objetivamente con estas alternativas.

## Limitaciones y advertencias

- No hay informacion publica sobre sesgos del modelo; al estar entrenado principalmente para portugues de Brasil, puede presentar sesgos culturales o linguisticos propios de esa variedad.
- Riesgo de alucinacion: como cualquier modelo de 0,8B, la probabilidad de generar contenido incorrecto o inventado es alta, especialmente en tareas factuales o de razonamiento complejo.
- Limitaciones de contexto e idioma: solo se declaran portugues e ingles; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- Caveats para produccion: no se han publicado benchmarks ni evaluaciones de calidad; se recomienda validar el modelo en la tarea concreta antes de usarlo en produccion. Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad de forma notable segun las notas del propio repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Carangas-0.8B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Carangas-0.8B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes del cuantizador: https://huggingface.co/mradermacher/model_requests
