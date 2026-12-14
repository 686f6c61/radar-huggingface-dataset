# ITLL/granite-4.2-30b

## Resumen

Granite-4.2-30B es un modelo de lenguaje de tipo decoder-only dense transformer desarrollado por el equipo Granite de IBM, publicado el 25 de agosto de 2026 bajo licencia Apache 2.0. Se trata del modelo insignia de la familia Granite 4.2 y está afinado a partir de Granite-4.1-30B-Base. Su principal novedad es la incorporación de razonamiento nativo mediante cadenas de pensamiento (etiquetas think), lo que mejora el desempeño en matematicas, programacion, logica multi-paso y flujos agénticos con tool calling.

El modelo cuenta con aproximadamente 29.276 millones de parametros (30B nominales) en precision bfloat16, una ventana de contexto nativa de 128K tokens extensible hasta 512K, y soporte para 12 idiomas: inglés, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino. Incorpora modos de pensamiento flexibles (completo, sin pensamiento y de bajo esfuerzo) que permiten equilibrar profundidad de razonamiento y latencia por consulta.

Su relevancia actual radica en que combina razonamiento explicito, contexto largo y licencia permisiva en un unico modelo de 30B, lo que lo posiciona como una alternativa abierta para despliegues empresariales y de investigacion que requieren control total sobre la infraestructura y sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only dense transformer (GraniteForCausalLM) |
| Parametros totales | 29.276.770.304 (~30B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128K nativo, extensible a 512K |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Granite-4.2-30B emplea una arquitectura transformer densa solo-decoder con 64 capas, tamano de embedding de 4096 y cabeza de atencion de 128. La atencion utiliza Grouped Query Attention (GQA) con 32 cabezas de atencion y 8 cabezas KV, lo que reduce el coste de memoria del KV cache en inferencia. Las posiciones se codifican mediante Rotary Position Embedding (RoPE) con theta = 10.000.000, valor que habilita la extension de contexto hasta 512K. La capa feed-forward es un MLP con activacion SwiGLU y tamano oculto de 32768, con normalizacion RMSNorm (epsilon = 1e-5) y embeddings de entrada y salida separados (no atados).

El modelo parte de Granite-4.1-30B-Base y ha sido afinado para incorporar razonamiento nativo mediante etiquetas think, tool calling aumentado por razonamiento y modos de pensamiento conmutables. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos figuran como no disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en 12 idiomas.
- Razonamiento explicito mediante cadenas de pensamiento (etiquetas think) antes de emitir la respuesta final.
- Modos de pensamiento conmutables: completo (por defecto), sin pensamiento y de bajo esfuerzo, para ajustar latencia y profundidad por consulta.
- Generacion de codigo y resolucion de problemas de programacion.
- Razonamiento matematico y logica multi-paso.
- Tool calling y function calling con razonamiento sobre que herramienta invocar y por que.
- Flujos agénticos multi-paso y orquestacion de herramientas.
- Procesamiento de documentos largos y conversaciones extensas gracias a la ventana de 128K-512K tokens.
- Capacidades multilingues en los 12 idiomas declarados; otros idiomas pueden funcionar pero no han sido probados exhaustivamente.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 128K tokens nativos, manteniendo el hilo de incidencias complejas y consultando historiales extensos sin truncamiento.
- Generacion de codigo en produccion: soporta tool calling y razonamiento previo a la emision de codigo, lo que permite integrarlo en pipelines de CI/CD para revision de parches, generacion de tests y correccion de errores con justificacion paso a paso.
- Agentes autonomos con herramientas: su tool calling aumentado por razonamiento le permite decidir que API invocar y en que orden en flujos multi-paso, adecuado para orquestacion de tareas empresariales.
- Analisis de documentacion tecnica extensa: con contexto de hasta 512K tokens puede procesar manuales, contratos o expedientes completos y responder preguntas concretas sobre ellos.
- Asistencia en investigacion y sintesis: razonamiento explicito para resumir literatura cientifica, contrastar fuentes y generar hipotesis con trazabilidad del razonamiento.
- Soporte multilingue empresarial: cubre 12 idiomas declarados, util para organizaciones con presencia en multiples mercados que necesitan un unico modelo para atencion, traduccion asistida y generacion de contenido.
- Educacion y tutoria: el modo de bajo esfuerzo permite respuestas rapidas para consultas simples y el modo completo para problemas matematicos o de logica que requieren desarrollo detallado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 58,6 GB solo para pesos, mas el KV cache; se recomienda un minimo de 80 GB para contexto moderado.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para contexto largo; el KV cache crece con la ventana utilizada.
- Cabe en GPU de consumo: no en bfloat16; en cuantizaciones de 4 bits podria ajustarse en GPUs de 24-48 GB, aunque los tipos de cuantizacion no estan documentados en la informacion disponible.
- Opciones de despliegue: transformers de forma nativa; vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Granite-4.2-30B | ~30B densos | 128K (512K extendido) | Apache 2.0 | Razonamiento nativo, tool calling, 12 idiomas |
| Granite-4.1-30B-Base | ~30B densos | no disponible | Apache 2.0 | Modelo base sin afinado de razonamiento |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; como todo modelo entrenado con datos web, puede reproducir sesgos presentes en el corpus.
- Riesgo de alucinacion en tareas factuales y en razonamientos largos; el modo de pensamiento completo no elimina este riesgo.
- El soporte de idiomas fuera de los 12 declarados no ha sido probado y puede degradarse.
- El contexto de 512K es una extension; el rendimiento en ventanas muy largas puede degradarse respecto al contexto nativo de 128K.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero se recomienda verificar la procedencia de los datos de entrenamiento para cumplimiento normativo.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que sugiere escasa validacion comunitaria; conviene evaluar el modelo en el caso de uso concreto antes de llevarlo a produccion.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre soporte verificado en motores de inferencia distintos de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/granite-4.2-30b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-30b-base
- Coleccion Granite 4.2: https://huggingface.co/collections/ibm-granite/granite-42-language-models
- Blog tecnico: https://huggingface.co/blog/ibm-granite/granite-4-2
- Repositorio GitHub: https://github.com/ibm-granite/granite-4.2-language-models
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
