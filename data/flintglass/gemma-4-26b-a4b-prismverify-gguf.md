# flintglass/Gemma-4-26B-A4B-PrismVerify-GGUF

## Resumen

Gemma-4-26B-A4B-PrismVerify es un modelo de tipo Mixture of Experts (MoE) desarrollado por el usuario flintglass, especializado en la deteccion de alucinaciones contrafactuales en contextos de generacion aumentada por recuperacion (RAG). Se trata de un ajuste fino del modelo base Gemma-4-26B-A4B, con 25.233.142.046 parametros totales y aproximadamente 4.000 millones de parametros activos por token, lo que le permite operar con la velocidad de inferencia de un modelo denso de 4B pese a su tamano total.

El modelo esta disenado como verificador de fidelidad: dada una respuesta generada y el contexto recuperado, evalua si la afirmacion es consistente con las fuentes o si constituye una alucinacion contrafactual. El autor reporta un F1 del 98,31%, una precision por pares del 96,62% y una tasa de falsos positivos del 1,88% en casos dificiles de fidelidad, superando segun sus datos a lineas base densas de 27B. Esta version del repositorio contiene cuantizaciones GGUF verificadas con llama-cli, pensadas para despliegue local y en produccion.

La relevancia actual reside en que ofrece un componente de verificacion ligero y de licencia permisiva (Apache 2.0) que puede integrarse como paso de control en pipelines RAG, reduciendo respuestas no fundamentadas sin necesidad de infraestructura de GPU de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), ajuste fino de Gemma-4-26B-A4B |
| Parametros totales | 25.233.142.046 |
| Parametros activos | Aproximadamente 4.000 millones (4B-active) |
| Longitud de contexto | No disponible (los ejemplos de despliegue usan --ctx-size 8192) |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |
| Tamano del repositorio | 35,9 GB |
| Tarea declarada | Deteccion de alucinaciones contrafactuales, verificacion RAG |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma-4-26B-A4B, con 25.233 millones de parametros totales y enrutamiento disperso que activa aproximadamente 4.000 millones de parametros por token. Esta configuracion permite obtener la calidad representativa de un modelo de mayor tamano con un coste computacional por token propio de un modelo de 4B, lo que explica su viabilidad en GPUs de consumo con 24 GB de VRAM en cuantizacion Q4_K_M.

El ajuste fino se orienta a una tarea especifica de verificacion: clasificar pares (contexto recuperado, afirmacion generada) como fieles o contrafactuales. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Las cuantizaciones GGUF han sido verificadas con llama-cli, lo que garantiza que los pesos cuantizados producen inferencia funcional.

## Capacidades

- Verificacion de fidelidad: evalua si una afirmacion es consistente con el contexto recuperado y detecta alucinaciones contrafactuales.
- Deteccion de alucinaciones en pipelines RAG: actua como filtro o clasificador de salidas generadas por otro modelo.
- Clasificacion por pares: compara pares contexto-respuesta y emite un juicio de fidelidad.
- Generacion de texto conversacional: el tag "conversational" indica soporte de formato de dialogo.
- Inferencia local eficiente: gracias a su naturaleza MoE de 4B activos, ofrece velocidad propia de un modelo pequeno.
- Integracion con llama.cpp y Ollama mediante servidor compatible con endpoints.
- Soporte de plantillas Jinja para formateo de prompts (--jinja en llama-server).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Verificacion en pipelines RAG: tras recuperar documentos y generar una respuesta, el modelo actua como segundo paso que comprueba si cada afirmacion esta respaldada por el contexto, descartando o marcando las no fundamentadas antes de mostrarlas al usuario.
- Moderacion de contenido generado: en sistemas de atencion al cliente automatizada, se usa para validar que las respuestas del bot no inventen datos como precios, plazos o condiciones contractuales.
- Auditoria de bases de conocimiento: procesa pares pregunta-respuesta existentes y senala las entradas inconsistentes con la documentacion fuente, facilitando la limpieza de corpus internos.
- Control de calidad en generacion de informes: en entornos legales o financieros, verifica que los resumenes generados no introduzcan hechos no presentes en los documentos originales.
- Evaluacion de otros modelos: se emplea como juez automatico de fidelidad para comparar las salidas de distintos LLM en tareas de respuesta sobre documentos, con un coste de inferencia bajo gracias a sus 4B activos.
- Despliegue en estaciones de trabajo: con la cuantizacion Q4_K_M (16 GB) cabe en GPUs de consumo de 24 GB o en Apple Silicon, permitiendo verificacion local sin depender de APIs externas.
- Filtrado previo en sistemas de busqueda aumentada: clasifica candidatos de respuesta antes de la exposicion al usuario final, reduciendo la tasa de alucinacion percibida.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los reportados por el autor en la model card:

| Metrica | Valor reportado |
|---|---|
| F1 | 98,31% |
| Precision por pares (pairwise accuracy) | 96,62% |
| Tasa de falsos positivos en casos dificiles de fidelidad (Hard-Faithful FPR) | 1,88% (-37% frente al modelo base) |

El autor afirma que estos resultados superan a lineas base densas de 27B, pero no se proporcionan las tablas comparativas detalladas ni los conjuntos de evaluacion empleados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB para Q4_K_M y 18 GB para Q5_K_M, segun los tamanos de fichero indicados por el autor.
- GPU recomendadas: tarjetas con 24 GB de VRAM (RTX 3090, RTX 4090) o superiores (A100, H100) para mayor margen de contexto y lotes.
- GPU de consumo: si cabe en GPUs de 24 GB; en configuraciones de 16 GB el margen es ajustado y puede requerir reducir el contexto o usar offloading parcial.
- Apple Silicon: el autor indica que Q4_K_M es adecuado para Apple Silicon con memoria unificada de 24 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama, y cualquier runtime compatible con GGUF. El ejemplo del autor usa llama-server con --ctx-size 8192 y --jinja.
- Latencia y throughput: no disponibles de forma cuantificada; al activar solo aproximadamente 4B parametros por token, se espera un rendimiento propio de un modelo denso de ese tamano, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismVerify (este) | 25,2B totales / ~4B activos | No disponible | Verificacion de alucinaciones RAG | Apache 2.0 | GGUF en Hugging Face |
| Gemma-4-26B-A4B (base) | 25,2B totales / ~4B activos | No disponible | Generacion general | Segun modelo base | Disponible |
| Lineas base densas de 27B citadas por el autor | ~27B | No disponible | Verificacion | No disponible | No disponible |

El autor menciona que el modelo supera a lineas base densas de 27B en las metricas de verificacion, pero no se identifican en la informacion disponible los nombres concretos de esos modelos comparables ni sus resultados detallados.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta validado.
- Especializacion estrecha: esta optimizado para verificacion de fidelidad; su rendimiento en generacion abierta, codigo o matematicas no esta documentado.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede producir juicios erroneos, especialmente ante contextos ambiguos o contradictorios.
- Datos de entrenamiento no publicados: se desconoce la composicion del dataset, lo que dificulta evaluar sesgos y cobertura.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma-4 subyacente, cuyos terminos pueden imponer restricciones adicionales.
- Contexto: la longitud de contexto no esta especificada; los ejemplos usan 8192 tokens, lo que puede ser insuficiente para documentos largos.
- Madurez: el repositorio tiene 444 descargas y 0 likes, lo que sugiere una adopcion limitada y poca validacion independiente.
- Produccion: al ser un ajuste fino de un autor individual, se recomienda validacion propia con datos del dominio antes de desplegarlo como filtro critico.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismVerify-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismVerify
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
