# mradermacher/Halos-Safety-Reasoner-GGUF

## Resumen

Halos-Safety-Reasoner es un modelo de lenguaje desarrollado originalmente por NVIDIA, orientado a la evaluación de seguridad en conducción autónoma y simulación. La versión aquí descrita es una cuantización estática en formato GGUF realizada por mradermacher a partir del modelo base nvidia/Halos-Safety-Reasoner, lo que permite su ejecución en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo cuenta con aproximadamente 8.950 millones de parámetros (8,95 B) según los pesos en safetensors del modelo base, lo que lo sitúa en la gama de modelos de tamaño medio. Su especialización declarada es la evaluación de seguridad (safety-evaluation) en escenarios de conducción autónoma y simulación, lo que lo diferencia de los modelos de propósito general. Está etiquetado exclusivamente para inglés y se distribuye bajo la licencia OpenMDW 1.1.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo especializado de seguridad vial en entornos locales, con múltiples niveles de cuantización que van desde Q2_K (4,0 GB) hasta f16 (18,0 GB). No obstante, la información pública disponible sobre arquitectura interna, entrenamiento y benchmarks es muy limitada, por lo que muchos apartados técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: transformer, segun tags de transformers) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base nvidia/Halos-Safety-Reasoner en la informacion proporcionada. Los tags de Hugging Face lo clasifican como modelo de tipo transformers y conversacional, con soporte multimodal (la presencia de ficheros mmproj en la cuantizacion indica componentes de proyeccion para entrada visual). No se especifica si emplea atencion lineal, decodificacion especulativa ni otras innovaciones tecnicas.

Respecto al entrenamiento, no se detallan el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Las etiquetas autonomous-driving, simulation y safety-evaluation sugieren un ajuste orientado a tareas de evaluacion de riesgos y seguridad en escenarios de conduccion, pero no se aportan datos verificables sobre el proceso. Toda esta seccion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag conversational.
- Evaluacion de seguridad (safety-evaluation) en contextos de conduccion autonoma y simulacion.
- Procesamiento multimodal: la presencia de ficheros mmproj-Q8_0 y mmproj-f16 indica soporte de entrada visual (imagenes), aunque no se detalla su alcance.
- Razonamiento orientado a escenarios de simulacion y analisis de riesgos viales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (tag language: en).
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Evaluacion de seguridad en simulacion de conduccion autonoma: el modelo puede analizar descripciones de escenarios viales y emitir juicios de seguridad, integrandose en pipelines de validacion de sistemas ADAS antes de pruebas en carretera.
- Analisis de incidentes y casos limite (edge cases): dado su enfoque en safety-evaluation, puede emplearse para clasificar y razonar sobre situaciones de riesgo extraidas de registros de simulacion, apoyando la priorizacion de escenarios de prueba.
- Generacion de informes de evaluacion de riesgos: el modelo puede redactar resumenes estructurados en ingles sobre el comportamiento de un agente en un escenario simulado, util para documentacion de cumplimiento interno.
- Asistencia a ingenieros de validacion: como asistente conversacional especializado, permite consultar criterios de seguridad y comparar escenarios mediante dialogo multi-turno.
- Prototipado local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_S y Q4_K_M (5,5-5,8 GB), puede ejecutarse en GPU de consumo para experimentacion rapida sin depender de la nube.
- Integracion en pipelines de CI de simulacion: al ser GGUF, puede desplegarse con llama.cpp en contenedores para evaluar automaticamente lotes de escenarios generados por un simulador.
- Analisis multimodal de capturas de simulacion: con los ficheros mmproj, puede procesar imagenes de escenarios renderizados junto a texto descriptivo, aunque la profundidad de esta capacidad no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~4,0 GB; Q3_K_S ~4,4 GB; Q4_K_S ~5,5 GB; Q4_K_M ~5,8 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB. Añadir el suplemento multimodal mmproj (0,7-1,0 GB) si se usa vision.
- GPU recomendadas: para cuantizaciones Q4-Q5, una RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB son suficientes; para Q8_0 o f16 se recomienda A100 40 GB, H100 o RTX 4090 con cuidado en el caso de f16.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q2 a Q5 con GPUs de 8-16 GB; Q6_K y Q8_0 requieren 8-12 GB o mas; f16 necesita 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI a traves de herramientas de servicio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (evaluacion de seguridad en conduccion autonoma) en la documentacion proporcionada. Como referencia generica de tamano, podria compararse con modelos densos de ~8-9 B, pero no se aportan datos de rendimiento que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Halos-Safety-Reasoner (GGUF) | 8,95 B | no disponible | openmdw-1.1 | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado solo para ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Especializacion estrecha: orientado a safety-evaluation en conduccion autonoma; su uso como modelo generalista puede dar resultados pobres.
- Riesgo de alucinacion: no se documentan medidas de mitigacion ni evaluaciones de fidelidad; en dominios de seguridad critica, cualquier salida debe validarse por expertos.
- Sesgos: no se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Licencia OpenMDW 1.1: es necesario revisar los terminos exactos para uso comercial y redistribucion; la ficha no aclara restricciones especificas.
- Cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente el razonamiento; para evaluacion de seguridad se recomienda Q4_K_M o superior.
- No se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion, lo que puede afectar la calidad relativa frente a otras alternativas.
- Ausencia de benchmarks publicos: imposible verificar el rendimiento real frente a alternativas.
- El modelo base es de NVIDIA; esta version es una cuantizacion de terceros (mradermacher), por lo que la responsabilidad sobre posibles degradaciones recae en el proceso de cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Halos-Safety-Reasoner-GGUF
- Modelo base: https://huggingface.co/nvidia/Halos-Safety-Reasoner
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Halos-Safety-Reasoner-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
