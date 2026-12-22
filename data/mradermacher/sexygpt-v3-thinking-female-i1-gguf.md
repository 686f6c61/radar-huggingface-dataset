# mradermacher/SexyGPT-v3-Thinking-Female-i1-GGUF

## Resumen

SexyGPT-v3-Thinking-Female-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base ross-dev/SexyGPT-v3-Thinking-Female, un modelo de aproximadamente 27.320 millones de parametros orientado a roleplay, personajes y razonamiento conversacional. El modelo base deriva de la familia Qwen (segun los tags de la model card) y ha sido ajustado mediante tecnicas de entrenamiento con refuerzo (GRPO, segun los tags) sobre una variante sin censura del modelo. El autor de las cuantizaciones aplica el metodo de cuantizacion con imatrix (weighted/imatrix quants), que preserva mejor la perplejidad en modelos grandes.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~27B en hardware de consumo mediante cuantizaciones que van desde 11,0 GB (i1-Q2_K) hasta 22,5 GB (i1-Q6_K), con opciones intermedias de 15,9-16,9 GB (Q4_K_S / Q4_K_M) que caben en GPUs de 24 GB. El modelo incorpora un modo de razonamiento (etiquetas think) y esta marcado como not-for-all-audiences, lo que condiciona su uso a contextos de roleplay adulto y conversacion de personaje.

La model card no proporciona datos de contexto, idiomas adicionales ni benchmarks; la ficha refleja esa ausencia de informacion de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, segun tags); detalles de capas y atencion no disponibles |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) segun la model card; no se declaran otros |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en transformers/safetensors |
| Tamano del repo | 218,6 GB (incluye todos los quants) |
| Modelo base | ross-dev/SexyGPT-v3-Thinking-Female |
| Metodo de cuantizacion | weighted/imatrix (mradermacher, quantize_version 2, output_tensor_quantised 1) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base pertenece a la familia Qwen (tag "Qwen") y que fue afinado con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo, segun los tags "grpo" y "unsloth". La model card del cuantizador no detalla el numero de capas, dimensiones de atencion, tipo de atencion (estandar o lineal) ni la composicion del dataset de entrenamiento. Tampoco se especifica el numero de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO mas alla del GRPO citado.

La innovacion tecnica destacable en esta ficha es la cuantizacion con imatrix, que utiliza una matriz de importancia calculada sobre un corpus de calibracion para asignar mas bits a los tensores mas sensibles. El autor indica que las variantes IQ suelen superar a las Q de tamano similar (por ejemplo, i1-IQ3_S "beats Q3_K*" segun la tabla de la model card). El modelo base incorpora un modo de razonamiento mediante etiquetas think, lo que permite separar el proceso interno de razonamiento de la respuesta final.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y personajes (tags "roleplay", "character", "persona").
- Modo de razonamiento (thinking) mediante etiquetas think, segun el tag "thinking" y "reasoning".
- Modelo sin censura (tag "Uncensored"), disenado para responder sin filtros de contenido en contextos de roleplay adulto.
- Conversacion multi-turno (tag "conversational").
- Capacidad multilingue: no disponible; la model card solo declara ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el modo thinking sugiere capacidad de razonamiento interno.
- Capacidades de vision, audio o multimodal: no disponibles.

## Casos de uso

- Roleplay conversacional de personaje: el modelo esta afinado especificamente para mantener una persona y un personaje coherentes en conversaciones multi-turno, con el modo thinking para planificar respuestas antes de emitirlas. Adecuado por su entrenamiento GRPO orientado a este dominio.
- Simulacion de personajes para videojuegos o ficcion interactiva: puede integrarse en un motor de dialogo local con llama.cpp u Ollama usando cuantizaciones Q4_K_M (16,9 GB) en una GPU de 24 GB, manteniendo coherencia de personaje sin depender de APIs externas.
- Generacion de narrativa adulta y ficcion no censurada: el tag "not-for-all-audiences" y "Uncensored" indican que el modelo no aplica filtros, lo que lo hace util para escritura creativa adulta en entornos controlados.
- Investigacion sobre modelos sin censura y seguridad: permite estudiar el comportamiento de modelos sin alineacion de contenido y comparar su tasa de rechazo frente a modelos alineados.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ3_S (12,7 GB) y Q4_K_S (15,9 GB) permiten ejecutar el modelo en GPUs consumer de 16-24 GB con llama.cpp, util para prototipos de chatbot de personaje.
- Evaluacion de cuantizaciones: el repositorio incluye el fichero imatrix (0,1 GB) y multiples niveles de cuantizacion, lo que permite comparar calidad frente a tamano en un modelo de ~27B, un caso de uso tecnico para quien estudia el impacto de la cuantizacion.
- Fine-tuning posterior o adaptacion de personaje: al estar bajo licencia Apache 2.0, el modelo puede adaptarse con LoRA sobre el modelo base en transformers para personajes especificos, aunque el acceso al modelo base requiere solicitud (gated).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye MMLU, HumanEval, GSM8K ni metricas de perplejidad comparativas; solo menciona un grafico externo de ikawrakow sobre calidad relativa de tipos de cuantizacion, sin valores numericos para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 11,0 GB (i1-Q2_K), 12,7 GB (i1-IQ3_S), 15,9 GB (i1-Q4_K_S), 16,9 GB (i1-Q4_K_M), 19,6 GB (i1-Q5_K_M), 22,5 GB (i1-Q6_K). Hay que anadir el overhead de la cache KV, que depende de la longitud de contexto no disponible.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) equivalente; A100 40/80 GB y H100 para Q6_K con contexto largo; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) para IQ3_S o Q4_K_S con contexto moderado.
- Cabe en GPU consumer: si, en GPUs de 16 GB o mas con cuantizaciones IQ3/Q4; en GPUs de 12 GB solo con Q2_K o IQ3_S y contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles. Dependen de la GPU, la cuantizacion y la longitud de contexto, ninguno de los cuales se especifica.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas (contexto, arquitectura detallada) para comparar con rigor. La tabla siguiente recoge solo los datos verificables de esta ficha y marca como no disponible lo que no se conoce de los comparables.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SexyGPT-v3-Thinking-Female-i1-GGUF | ~27,3B | no disponible | apache-2.0 | GGUF (imatrix) | Roleplay/uncensored, modo thinking, base Qwen, GRPO |
| Modelo base ross-dev/SexyGPT-v3-Thinking-Female | ~27,3B | no disponible | apache-2.0 | safetensors (transformers) | Acceso gated; origen de las cuantizaciones |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables con datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Contenido para adultos: el tag "not-for-all-audiences" y la naturaleza "Uncensored" implican que el modelo puede generar contenido sexual o explicito; no es apto para uso general ni para entornos sin control de edad.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo sin censura y afinado para roleplay, es previsible que reproduzca sesgos de genero y estereotipos de personaje, pero no hay documentacion al respecto.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni evaluaciones publicadas, no se puede estimar su fiabilidad factual. El modo thinking no garantiza correccion.
- Limitaciones de contexto e idioma: solo se declara ingles; el contexto maximo no se especifica, lo que impide planificar despliegues con conversaciones largas.
- Restricciones de licencia: la licencia declarada es apache-2.0, pero el modelo base tiene acceso restringido (gated) con aceptacion de terminos y descargo de responsabilidad del autor; el uso comercial de un modelo "not-for-all-audiences" puede incumplir politicas de plataformas y legislacion sobre contenido adulto.
- Caveat de produccion: las cuantizaciones de baja precision (Q2_K, IQ3) degradan la calidad; para produccion se recomienda Q4_K_M o superior. El repo completo ocupa 218,6 GB, por lo que conviene descargar solo el fichero GGUF necesario.
- El modelo base no es un modelo de proposito general: su entrenamiento GRPO orientado a roleplay lo hace menos adecuado para tareas tecnicas, codigo o matematicas que modelos generalistas del mismo tamano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/SexyGPT-v3-Thinking-Female-i1-GGUF
- Modelo base: https://huggingface.co/ross-dev/SexyGPT-v3-Thinking-Female
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/SexyGPT-v3-Thinking-Female-GGUF
- Pagina de resumen y descargas: https://hf.tst.eu/model#SexyGPT-v3-Thinking-Female-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- nethype GmbH: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
