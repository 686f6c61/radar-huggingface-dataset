# mradermacher/kw5-109M-instruct-GGUF

## Resumen

kw5-109M-instruct es un modelo de lenguaje de pequeno tamano (109,5 millones de parametros) especializado en swahili (kiswahili), desarrollado originalmente por regnant-io y publicado en esta ficha como una coleccion de cuantizaciones GGUF por mradermacher. El modelo parte de una base preentrenada y se ha ajustado con instrucciones mediante LoRA, usando los conjuntos de datos regnant-io/swahili-instruction-22k y Benjamin-png/swahili-instruction-mix, lo que lo orienta a tareas conversacionales y de generacion de texto en swahili.

Su relevancia actual reside en la escasez de modelos ligeros y abiertos para lenguas africanas de bajos recursos: con licencia Apache 2.0, pesos en GGUF listos para llama.cpp y un tamano que cabe en cualquier dispositivo, permite desplegar asistentes en swahili en entornos con hardware modesto, incluso en el borde (edge) o en movil. No es un modelo de proposito general ni compite en razonamiento o codigo con modelos multilingues grandes; su valor es la especializacion linguistica y la eficiencia.

La ficha cubre la version cuantizada; el modelo base original esta disponible en regnant-io/kw5-109M-instruct. La informacion publica sobre arquitectura detallada, contexto y datos de entrenamiento es limitada, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla la configuracion exacta en la informacion disponible) |
| Parametros totales | 109.529.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | swahili (sw) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 109,5 millones de parametros. Segun los metadatos de la model card, el ajuste instruccional se realizo mediante LoRA sobre una base preentrenada, con dos conjuntos de datos en swahili: regnant-io/swahili-instruction-22k y Benjamin-png/swahili-instruction-mix. No se especifican en la informacion disponible el numero de tokens de preentrenamiento, la composicion exacta del corpus, ni si hubo etapas de RLHF o DPO.

Esta ficha corresponde a las cuantizaciones estaticas generadas por mradermacher a partir de los pesos en formato Hugging Face, con conversion a GGUF y sin cuantizaciones ponderadas por imatrix en el momento de la publicacion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en swahili, orientada por ajuste de instrucciones.
- Respuesta a instrucciones y dialogos multi-turno basicos en kiswahili.
- Generacion de texto general (resumenes, redaccion breve, reformulaciones) dentro de las limitaciones de un modelo de 109M.
- Capacidad multilingue limitada al swahili; no se documenta soporte funcional de otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking).
- Ejecutable en CPU y en hardware de bajos recursos gracias a su tamano y a los formatos GGUF.

## Casos de uso

- Asistentes conversacionales en swahili para movil o web: el modelo puede gestionar dialogos sencillos y respuestas a preguntas frecuentes con un coste computacional minimo, adecuado para despliegues en servidores pequenos o en el dispositivo.
- Atencion al cliente de bajo coste en kiswahili: respuestas automatizadas a consultas rutinarias (horarios, tramites, preguntas frecuentes) en un chatbot que corre en CPU.
- Procesamiento de texto en swahili en pipelines locales: clasificacion, extraccion de entidades o reformulacion de textos breves en entornos con recursos limitados.
- Educacion y aprendizaje de idiomas: generacion de ejercicios, ejemplos de frases y respuestas guiadas en swahili para aplicaciones educativas offline.
- Prototipado rapido de aplicaciones NLP para lenguas africanas: base ligera para experimentar con ajuste fino adicional o para evaluar tecnicas de despliegue en GGUF sin grandes inversiones en GPU.
- Investigacion en modelos pequenos y multilingues: punto de comparacion reproducible (Apache 2.0) para estudiar el rendimiento de modelos de ~100M en lenguas de bajos recursos.
- Despliegue en el borde (edge): integracion en dispositivos con poca memoria (Raspberry Pi, moviles) para funciones de texto en swahili sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; aproximadamente 0,2 GB para Q2_K a Q8_0 y 0,3 GB para f16, segun los tamanos de archivo publicados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo esta pensado para CPU y no requiere GPU dedicada. Funciona en A100, H100, RTX 4090 y en GPUs de gama baja.
- Cabe en cualquier GPU de consumo, incluida la gama integrada, y en CPU convencional.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, llama-cpp-python), asi como servidores compatibles con GGUF. El modelo base puede cargarse con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia muy rapida en CPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kw5-109M-instruct (esta ficha) | 109,5M | no disponible | sw | Apache 2.0 | GGUF, safetensors |
| Modelos multilingues pequenos tipo Qwen2.5-0.5B | ~500M | 32K (segun version) | multilingue | Apache 2.0 | safetensors, GGUF |
| Modelos especializados en lenguas africanas de ~100M-1B | variable | no disponible | variable | variable | variable |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas; la comparativa anterior es orientativa por categoria y tamano, no por rendimiento medido.

## Limitaciones y advertencias

- Modelo de 109M parametros: capacidad limitada de razonamiento, conocimiento factual y coherencia en respuestas largas; no apto para tareas complejas.
- Riesgo alto de alucinacion en preguntas factuales, especialmente fuera del dominio de entrenamiento.
- Cobertura linguistica restringida al swahili; el rendimiento en otros idiomas no esta garantizado.
- Longitud de contexto no documentada; puede truncar conversaciones largas.
- Posibles sesgos derivados de los conjuntos de datos de instrucciones utilizados, no auditados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento del modelo base.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- No se documentan medidas de seguridad, filtrado de contenido ni alineacion adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/kw5-109M-instruct-GGUF
- Modelo base: https://huggingface.co/regnant-io/kw5-109M-instruct
- Dataset de instrucciones: https://huggingface.co/datasets/regnant-io/swahili-instruction-22k
- Dataset de instrucciones (mezcla): https://huggingface.co/datasets/Benjamin-png/swahili-instruction-mix
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#kw5-109M-instruct-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
