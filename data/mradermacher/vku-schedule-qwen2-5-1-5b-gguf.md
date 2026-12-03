# mradermacher/vku-schedule-qwen2.5-1.5b-GGUF

## Resumen

`mradermacher/vku-schedule-qwen2.5-1.5b-GGUF` es una coleccion de cuantizaciones GGUF estaticas del modelo `conanWinner/vku-schedule-qwen2.5-1.5b`, un ajuste fino de Qwen2.5-1.5B orientado a la generacion de horarios academicos en formato JSON estructurado. El modelo base parte de la familia Qwen2.5 de Alibaba, de la que hereda la arquitectura transformer decoder-only y el tokenizador multilingue, y ha sido especializado para el dominio de planificacion de horarios (scheduling) en el contexto de la VKU (Vietnam-Korea University of Information and Communication Technology), segun indican las etiquetas del repositorio.

El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos open source, que en este caso ofrece once variantes de cuantizacion entre Q2_K y f16. El modelo cuenta con 1.543.714.304 parametros totales (aproximadamente 1,5 mil millones), lo que lo situa en la gama de modelos pequenos desplegables en hardware de consumo. Su proposito es servir como motor de generacion de salidas JSON validas para problemas de asignacion de horarios, un caso de uso donde la estructura de la salida importa tanto como el contenido.

La relevancia de esta ficha radica en que ejemplifica el patron de modelos pequenos especializados y cuantizados para tareas de dominio muy concreto, con licencia Apache 2.0 y pesos en formato GGUF listos para llama.cpp u Ollama. No obstante, la informacion publicada por el autor es muy escasa: no hay model card detallada del modelo base, no se documentan datos de entrenamiento ni benchmarks, y el unico idioma declarado es el vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen2.5-1.5B, por lo que la arquitectura subyacente es un transformer decoder-only con atencion causal, normalizacion RMSNorm y las mejoras introducidas en la familia Qwen2.5 (RoPE, atencion con query/key/value bias, tokenizador BPE multilingue). El repositorio cuantizado no aporta detalles adicionales sobre la arquitectura mas alla de la herencia del modelo base.

No se dispone de informacion sobre el proceso de entrenamiento del ajuste fino: no se documentan el numero de tokens utilizados, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Las etiquetas del repositorio (`vku`, `scheduling`, `json`, `structured-output`) sugieren que el ajuste se realizo sobre pares instruccion-respuesta donde la salida es un objeto JSON que describe un horario, pero esta inferencia no esta confirmada por la model card. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en vietnamita, con especializacion en el dominio de planificacion de horarios academicos.
- Generacion de salidas JSON estructuradas, segun las etiquetas `json` y `structured-output` del repositorio.
- Formato conversacional (etiqueta `conversational`), lo que sugiere soporte de plantillas de chat.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), orientada a despliegue como servicio de inferencia.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas al vietnamita segun el campo `language` del repositorio.

## Casos de uso

- Generacion automatica de horarios academicos: el modelo recibe restricciones (asignaturas, aulas, profesores, franjas horarias) y devuelve un objeto JSON con la asignacion, aprovechando su especializacion en `scheduling` y `structured-output`.
- Validacion y reparacion de horarios existentes: dado un JSON de horario con conflictos, el modelo puede proponer una version corregida manteniendo el formato estructurado.
- Integracion en sistemas de gestion universitaria: al ser un modelo de 1,5B cuantizado a Q4_K_M (1,1 GB), puede ejecutarse en el mismo servidor que el backend de la aplicacion sin GPU dedicada.
- Prototipado rapido de asistentes de planificacion: gracias a su reducido tamano, permite iterar sobre prompts y plantillas de salida en local con llama.cpp u Ollama antes de escalar a un modelo mayor.
- Despliegue en entornos con recursos limitados: las variantes Q2_K (0,8 GB) y Q3_K_S (0,9 GB) permiten ejecucion en CPU o en GPUs integradas para tareas de baja concurrencia.
- Extraccion de estructura a partir de texto libre: convertir una descripcion en lenguaje natural de un horario deseado en un JSON normalizado que alimente un planificador determinista.
- Filtrado previo en pipelines de planificacion: usar el modelo como primer paso para generar candidatos de horario que luego se validan con un solver de restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q4_K_M (1,1 GB de pesos), 0,8 GB para Q2_K, 1,7 GB para Q8_0 y 3,2 GB para f16, mas el overhead de la cache KV segun la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre para las cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor throughput. En el segmento profesional, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3050, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles. Para un modelo de 1,5B en Q4_K_M se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| vku-schedule-qwen2.5-1.5b (este) | 1,5B | no disponible | Apache 2.0 | GGUF | Horarios academicos, JSON |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | safetensors, GGUF | Proposito general |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | safetensors, GGUF | Codigo y JSON |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (segun documentacion de Hugging Face) | Apache 2.0 | safetensors, GGUF | Proposito general |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de datos de rendimiento del modelo evaluado para comparar resultados de benchmarks.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su calidad en generacion de JSON valido ni en resolucion de restricciones de horarios.
- Model card practicamente vacia: el autor no documenta datos de entrenamiento, hiperparametros ni proceso de evaluacion, lo que dificulta la reproducibilidad.
- Idiomas limitados: el campo `language` solo declara vietnamita; su rendimiento en castellano o ingles no esta verificado y probablemente sea deficiente.
- Riesgo de alucinacion estructural: al ser un modelo pequeno especializado en JSON, puede generar objetos sintacticamente validos pero semanticamente incorrectos (conflictos de horario, asignaciones imposibles).
- Longitud de contexto desconocida: no se puede garantizar el manejo de entradas largas con muchas restricciones.
- Sesgos: no documentados, pero al ser un ajuste sobre datos de una institucion concreta (VKU) puede reflejar sesgos de ese dominio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- No hay garantia de mantenimiento: el repositorio tiene 1 solo like y fue creado en noviembre de 2026, sin historial de actualizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/vku-schedule-qwen2.5-1.5b-GGUF
- Modelo base: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-1.5b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#vku-schedule-qwen2.5-1.5b-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
