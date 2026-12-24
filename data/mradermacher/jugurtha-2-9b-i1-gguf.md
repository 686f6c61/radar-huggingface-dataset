# mradermacher/Jugurtha-2-9B-i1-GGUF

## Resumen
Jugurtha-2-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo Jugurtha-2-9B, desarrollado por agbalu y distribuida por mradermacher. Se trata de un modelo de lenguaje causal de 9.197 millones de parametros, afinado para instrucciones, con soporte de razonamiento (etiquetas think) y orientado a un caso de uso poco habitual: la IA soberana y el procesamiento del idioma cabileño (taqbaylit, variante del bereber), una lengua de bajos recursos.

El modelo esta disenado para generacion de texto conversacional en cabileño, ingles y frances, con enfasis en tareas de razonamiento e instrucciones. Su relevancia radica en que cubre un nicho practicamente desatendido por los grandes laboratorios: modelos abiertos con calidad util para una lengua minoritaria del norte de Africa, empaquetados ademas en cuantizaciones GGUF que reducen el requisito de memoria hasta unos 4-6 GB en configuraciones de 4 bits.

Esta ficha cubre la variante i1-GGUF (cuantizaciones con imatrix) publicada el 29 de octubre de 2026 y actualizada el 23 de diciembre de 2026, que acumula 5501 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S a Q6_K (imatrix i1): Q2_K, IQ2_XXS, Q2_K_S, IQ2_XS, Q2_M, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Cabileño (kab), ingles (en), frances (fr) |
| Licencia | agbalu-community-model-1.0 (categoria "other" en el Hub) |
| Formato de pesos | GGUF (repo i1-GGUF); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento
El modelo base es un transformer causal de 9,197 mil millones de parametros (agbalu/Jugurtha-2-9B), afinado para instrucciones y con capacidades de razonamiento activadas mediante etiquetas think. La model card y los metadatos no detallan la configuracion interna (capas, cabezas de atencion, dimension oculta) ni datos concretos de entrenamiento como numero de tokens, composicion del dataset o uso de RLHF/DPO. La model card indica que se trata de un modelo "instruction-tuned", "reasoning" y "thinking", lo que sugiere al menos una fase de ajuste supervisado y posiblemente optimizacion con preferencias, pero no se especifica cuales.

La variante i1-GGUF ha sido cuantizada por mradermacher con tecnicas de importance matrix (imatrix), lo que permite preservar mas calidad en cuantizaciones bajas (IQ3, IQ4) que las cuantizaciones estaticas equivalentes. Una nota de la model card advierte que se trata de un "vision model" y que los archivos mmproj (si los hay) se encontrarian en el repositorio estatico mradermacher/Jugurtha-2-9B-GGUF; esto es un aviso generico del proceso de cuantizacion y no confirma capacidades de vision en la model card base.

## Capacidades
- Generacion de texto conversacional e instrucciones en cabileño, ingles y frances.
- Modo de razonamiento mediado por etiquetas think, orientado a tareas de logica y resolucion de problemas en varios pasos.
- Afinado para seguimiento de instrucciones (instruction-tuned), segun las etiquetas del Hub.
- Categorizado por el autor bajo la etiqueta "reasoning" y "sovereign-ai", orientado a casos de IA independiente y de baja dependencia externa.
- Compatible con endpoints del Hub (tag endpoints_compatible) y con el stack transformers.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni otras modalidades.

## Casos de uso
- Procesamiento de lenguaje cabileño en aplicaciones culturales y educativas: redaccion, resumen y traduccion entre taqbaylit y frances o ingles, cubriendo una lengua con tan pocos recursos que los modelos generalistas de referencia practicamente no dominan.
- Atencion al ciudadano en comunidades cabileñas: chats y formularios en taqbaylit con respuesta en la misma lengua, despliegue en servidores propios o en el borde gracias a las cuantizaciones GGUF de 4-6 GB.
- IA soberana en administracion local: inferencia en infraestructura propia sin dependencia de APIs externas, un caso habilitado por el empaquetado GGUF y la licencia comunitaria.
- Generacion de contenido digital en bereber: guiones, articulos y material divulgativo para medios locales, con el modelo como asistente de redaccion en kab, en o fr.
- Asistencia a investigadores de lenguas bajos recursos: generacion de datos sinteticos o preanotaciones que luego se revisan manualmente, en un nicho donde las alternativas abiertas son escasas.
- Prototipos de razonamiento multilingue: uso del modo think para tareas de logica intermedia en ingles y frances, con la utilidad adicional de comparar rendimiento entre ingles/ frances y cabileño en un mismo modelo.
- Integracion como endpoint local en pipelines de texto: alojado con llama.cpp o Ollama en una estacion de trabajo para tareas de clasificacion, resumen o reescritura en entornos sin GPU de datacenter.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card y los metadatos del Hub no incluyen tablas con MMLU, HumanEval, GSM8K ni evaluaciones equivalentes, ni comparaciones con modelos de referencia.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4,0-4,6 GB en cuantizaciones Q2_K a IQ3_S; en torno a 5,6-5,9 GB para Q4_K_S y Q4_K_M (recomendada); 6,7-7,7 GB para Q5_K_M a Q6_K. Hay que anadir margen para el contexto y el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090) puede ejecutar con comodidad las cuantizaciones Q4 y superiores. En tarjetas con 6 GB es viable con IQ4_XS o Q4_K_S y contexto corto. Para servicio en produccion con concurrencia, se recomiendan A10, L4, A100 o H100.
- Si cabe en GPU consumer: si, con cuantizaciones Q4_K_M (5,9 GB) en GPUs de 8 GB o superiores; las cuantizaciones IQ3 (4,6 GB) abren la puerta a tarjetas de 6 GB.
- Opciones de despliegue: llama.cpp (nativo para GGUF), Ollama (importando el GGUF), llama-cpp-python, y servidores basados en llama.cpp como endpoints compatibles. vLLM y TGI no soportan GGUF de forma nativa; para estos seria necesario partir del modelo base agbalu/Jugurtha-2-9B en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El tamaño de las cuantizaciones (4-6 GB) es compatible con decenas de tokens por segundo en GPUs consumer recientes, pero no se aportan cifras verificadas.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de parametros y cobertura linguistica similares, ni datos de rendimiento para establecer comparativas.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados. Al estar afinado sobre un corpus de bajos recursos para cabileño, cabe esperar variabilidad entre dialectos y registros, pero no hay evaluaciones publicadas.
- Riesgo de alucinacion: no cuantificado. Como todo modelo generativo sin evaluacion factual publicada, puede producir contenido plausible pero incorrecto, especialmente en kabileño, donde los datos de entrenamiento son escasos.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; se desaconsejan cargas que asuman ventanas largas sin verificacion empirica. Los idiomas soportados son kab, en y fr; fuera de estos el comportamiento no esta garantizado.
- Restricciones de licencia: la licencia es agbalu-community-model-1.0 ("other"), con enlace a LICENSE-MODEL en el repositorio base. No se dispone del texto de la licencia en la informacion proporcionada, por lo que debe revisarse antes de cualquier uso comercial, y en particular de la redistribucion de cuantizaciones o del uso en productos derivados.
- Caveats para produccion: la cuantizacion introduce perdida de calidad frente al modelo completo; las variantes Q2 y Q3 (Ollama/Q3_K_S, IQ2_*) degradan notablemente la fidelidad y no se recomiendan para tareas donde el matiz linguistico importe. La model card advierte que es un "vision model" y remite a mmproj en el repositorio estatico; si se requiere vision, hay que verificar que existan dichos archivos, porque no se confirma en los metadatos revisados.
- No hay evaluaciones publicadas de rendimiento ni de seguridad, por lo que conviene realizar una evaluacion propia del dominio antes de desplegar.

## Enlaces
- Hugging Face (repositorio i1-GGUF): https://huggingface.co/mradermacher/Jugurtha-2-9B-i1-GGUF
- Modelo base: https://huggingface.co/agbalu/Jugurtha-2-9B
- Licencia del modelo base: https://huggingface.co/agbalu/Jugurtha-2-9B/resolve/main/LICENSE-MODEL
- Cuantizaciones estaticas (repositorio GGUF): https://huggingface.co/mradermacher/Jugurtha-2-9B-GGUF
- Pagina de descargas de cuantizaciones: https://hf.tst.eu/model#Jugurtha-2-9B-i1-GGUF
- FAQ / peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (grafica de ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia sobre GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- nethype GmbH (infraestructura empleada en la cuantizacion): https://www.nethype.de/
