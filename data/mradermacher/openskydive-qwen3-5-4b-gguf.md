# mradermacher/OpenSkydive-Qwen3.5-4B-GGUF

## Resumen

OpenSkydive-Qwen3.5-4B es un modelo multimodal de tipo full-duplex orientado a agentes de interfaz grafica (GUI) y uso de ordenador, desarrollado por Traly sobre la base de Qwen3.5-4B. La ficha que nos ocupa corresponde a la cuantizacion GGUF realizada por mradermacher, que facilita su ejecucion en entornos locales con llama.cpp y derivados. El modelo esta disenado para procesar flujos de video y entrada multimodal en tiempo real, lo que lo hace adecuado para tareas de computer-use y streaming multimodal.

Con aproximadamente 4.205 millones de parametros, se situa en la categoria de modelos compactos, lo que permite desplegarlo en GPU de consumo. La cuantizacion GGUF ofrecida abarca desde Q2_K (2,1 GB) hasta f16 (8,5 GB), con variantes recomendadas como Q4_K_M (2,8 GB) y Q8_0 (4,6 GB). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Su relevancia actual radica en la combinacion de un modelo pequeno con capacidades full-duplex y multimodal-streaming, un nicho poco cubierto por modelos de este tamano. La informacion publicada sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que muchos apartados de esta ficha se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Qwen3.5-4B, tipo transformer) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

La arquitectura concreta no esta documentada en la informacion disponible. El modelo deriva de Qwen3.5-4B, por lo que se asume una arquitectura transformer con aproximadamente 4.205 millones de parametros, pero no se especifican detalles como numero de capas, dimensiones de atencion, mecanismo de atencion o si incorpora componentes hibridos o de atencion lineal. Tampoco se detalla el proceso de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras.

Las etiquetas del modelo indican capacidades de full-duplex, gui-agent, computer-use, video-streaming y multimodal-streaming, lo que sugiere que el modelo fue adaptado o afinado especificamente para procesar entradas multimodales continuas y actuar como agente sobre interfaces graficas. No obstante, no se proporcionan detalles tecnicos sobre como se implementa el full-duplex ni sobre el mecanismo de fusion multimodal. La cuantizacion GGUF incluye archivos mmproj (multi-modal supplement) en Q8_0 y f16, lo que confirma la presencia de un componente de proyeccion multimodal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidades multimodales: procesamiento de video y streaming multimodal (segun etiquetas del modelo).
- Operacion full-duplex: capacidad de procesar entradas continuas y responder en tiempo real (segun etiquetas).
- Actuacion como agente GUI (computer-use): interaccion con interfaces graficas, segun las etiquetas del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: parcialmente implicito por la etiqueta gui-agent, sin detalles.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: streaming multimodal y full-duplex; no se mencionan modos de razonamiento extendido, audio ni vision estandar fuera del contexto de streaming.

## Casos de uso

- Agente de automatizacion de escritorio: el modelo puede integrarse en un pipeline de computer-use para interpretar capturas de pantalla y ejecutar acciones sobre interfaces graficas, aprovechando su etiqueta gui-agent y su capacidad multimodal.
- Asistente en tiempo real sobre flujos de video: gracias a la etiqueta video-streaming y full-duplex, puede emplearse en aplicaciones que requieren analisis continuo de video con respuestas de baja latencia, como soporte remoto o monitorizacion.
- Prototipado de agentes GUI en local: al estar cuantizado en GGUF con variantes desde 2,1 GB, permite experimentar con agentes de computer-use en equipos de consumo sin depender de APIs externas.
- Investigacion en modelos full-duplex: util como base para estudiar interacciones continuas multimodal en modelos de ~4B, dado su licencia Apache 2.0 y su disponibilidad abierta.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (2,8 GB) y Q4_K_S (2,7 GB) permiten ejecutar el modelo en GPU de consumo o incluso CPU, adecuado para demos y pruebas de concepto.
- Integracion en pipelines de streaming multimodal: el archivo mmproj permite conectar el modelo a entradas visuales en aplicaciones de analisis de video en tiempo real, aunque no hay documentacion sobre latencia real.
- Fine-tuning posterior: al estar bajo Apache 2.0 y disponible en transformers (modelo base), puede servir como punto de partida para ajustes especificos en tareas de agentes GUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~2,1 GB; Q3_K_S ~2,2 GB; Q3_K_M ~2,4 GB; Q3_K_L ~2,6 GB; Q4_K_S ~2,7 GB; IQ4_XS ~2,7 GB; Q4_K_M ~2,8 GB; Q5_K_S ~3,1 GB; Q5_K_M ~3,2 GB; Q6_K ~3,6 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB. A esto hay que sumar el archivo mmproj (0,5 GB en Q8_0 o 0,8 GB en f16) y el overhead de contexto y KV cache.
- GPU recomendadas: no se especifican en la informacion. Por tamano, el modelo cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090, y en GPU de datacenter como A100 o H100 sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q4 o inferiores; con Q8_0 o f16 se recomienda 8 GB o mas.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, kobold.cpp) al estar en formato GGUF; tambien transformers para el modelo base. No se menciona soporte explicito de vLLM o TGI para la version GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base Qwen3.5-4B pertenece a la familia Qwen, pero no se han proporcionado datos de rendimiento que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenSkydive-Qwen3.5-4B-GGUF | ~4,2 B | No disponible | Apache 2.0 | GGUF | Full-duplex, GUI agent |
| Qwen3.5-4B (base) | ~4,2 B | No disponible | No disponible | transformers | Modelo base del que deriva |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al estar entrenado principalmente en ingles, puede presentar sesgos linguisticos y culturales propios de ese idioma.
- Riesgo de alucinacion: no se evalua en la informacion disponible; como modelo de ~4B, es esperable un riesgo moderado-alto en tareas complejas de razonamiento.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: la ausencia de benchmarks, de documentacion de arquitectura y de datos de entrenamiento dificulta evaluar su fiabilidad en produccion. Las etiquetas de full-duplex y video-streaming no estan respaldadas por documentacion tecnica en la informacion disponible. El modelo esta orientado a ingles y a tareas de agente GUI, por lo que su uso fuera de ese nicho no esta validado.
- La cuantizacion es estatica (no weighted/imatrix), segun indica el autor de las cuantizaciones; para maxima calidad se recomienda Q8_0 o f16, con mayor coste de VRAM.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/OpenSkydive-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Traly/OpenSkydive-Qwen3.5-4B
- Pagina de descargas del autor de cuantizaciones: https://hf.tst.eu/model#OpenSkydive-Qwen3.5-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
