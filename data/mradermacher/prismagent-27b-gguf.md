# mradermacher/PrismAgent-27B-GGUF

## Resumen

PrismAgent-27B es un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) desarrollado por flintglass y especializado en tareas de agente: function calling, tool use, salida estructurada conforme a JSON Schema y text-to-SQL. Esta ficha corresponde a la versión GGUF publicada por mradermacher, que ofrece cuantizaciones estáticas listas para su uso con llama.cpp y derivados (Ollama, LM Studio, etc.), lo que permite desplegar el modelo en hardware de consumo sin necesidad de infraestructura de datacenter.

El modelo parte de una base con etiqueta qwen3_5 en los tags de la model card, lo que sugiere una arquitectura transformer derivada de la familia Qwen 3.5, aunque no se detallan en la información disponible ni la composición exacta del dataset de preentrenamiento ni la longitud de contexto. El entrenamiento posterior se realizó mediante RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO sobre el dataset flintglass/PrismAgent-RLVR-Dataset, un enfoque que refuerza comportamientos verificables como la correcta invocación de herramientas o la generación de SQL válido.

Su relevancia actual radica en la combinación de tres factores: licencia Apache 2.0 (permite uso comercial sin restricciones adicionales), soporte multilingüe declarado para inglés, chino, coreano, español, francés, alemán, japonés y multilingüe en general, y una orientación explícita hacia flujos agénticos con salida estructurada, un nicho donde muchos modelos generalistas requieren prompting elaborado para producir JSON válido. El repo GGUF ocupa 192,3 GB e incluye cuantizaciones desde Q2_K hasta Q8_0, además de ficheros mmproj para entrada multimodal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5 según tags; detalles no disponibles) |
| Parámetros totales | 27.320.697.856 (≈27,3 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 (estáticas); imatrix en repo i1-GGUF |
| Idiomas soportados | en, zh, ko, es, fr, de, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base flintglass/PrismAgent-27B) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de los tags qwen3_5 y transformers, que apuntan a un transformer decoder-only de la familia Qwen 3.5. El modelo base flintglass/PrismAgent-27B se entrenó con RLVR (Reinforcement Learning with Verifiable Rewards) usando GRPO sobre el dataset flintglass/PrismAgent-RLVR-Dataset. Este esquema de RL recompensa respuestas cuya corrección es comprobable de forma automática (por ejemplo, la validez sintáctica y semántica de una llamada a función o de una consulta SQL), lo que explica la orientación del modelo hacia tool use y salida estructurada.

No se especifican en la información proporcionada el número de tokens de preentrenamiento, la composición del dataset de RLVR, ni si hubo fases adicionales de SFT o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La model card de la versión GGUF se limita a describir el proceso de cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) y a listar los ficheros generados; las cuantizaciones ponderadas con imatrix se publican en un repositorio separado (mradermacher/PrismAgent-27B-i1-GGUF).

## Capacidades

- Generación de texto conversacional multi-turno en ocho idiomas declarados (inglés, chino, coreano, español, francés, alemán, japonés y multilingüe).
- Function calling y tool use: invocación de herramientas externas con argumentos estructurados.
- Salida estructurada conforme a JSON Schema, útil para pipelines que exigen respuestas parseables.
- Text-to-SQL: generación de consultas SQL a partir de lenguaje natural, reforzada mediante RLVR.
- Generación de código en general (tag code).
- Comportamiento agéntico multi-paso: el entrenamiento con RLVR sobre tareas verificables favorece la planificación y ejecución de secuencias de acciones.
- Entrada multimodal: el repo incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de proyección visual en el modelo base, aunque no se detallan las capacidades de visión en la información disponible.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integración con APIs compatibles con OpenAI.

## Casos de uso

- Atención al cliente con integración de herramientas: el modelo puede decidir cuándo consultar un CRM, un sistema de tickets o una base de conocimiento mediante function calling, y devolver la respuesta al usuario en el idioma de la conversación (soporta es, fr, de, en, entre otros).
- Generación de SQL en producción: dado un esquema de base de datos y una pregunta en lenguaje natural, el modelo produce consultas SQL; su entrenamiento RLVR sobre text-to-SQL reduce la tasa de consultas sintácticamente inválidas frente a modelos generalistas.
- Orquestación de agentes en pipelines de automatización: con salida JSON Schema estricta, el modelo puede actuar como planificador que emite pasos estructurados consumidos por un orquestador (por ejemplo, n8n, LangGraph o un backend propio).
- Extracción de datos estructurados de documentos: convertir texto libre en objetos JSON conformes a un esquema definido, útil para ingesta de facturas, currículums o informes.
- Asistente de código en IDE o CI/CD: generación de fragmentos de código y de llamadas a APIs internas con argumentos tipados, aprovechando la cuantización Q4_K_M (17,1 GB) para despliegue local en estaciones de trabajo.
- Chatbot multilingüe on-premise: al publicarse en GGUF con licencia Apache 2.0, puede desplegarse en servidores propios sin dependencia de la nube, cubriendo siete idiomas específicos más multilingüe.
- Automatización de consultas sobre bases de datos internas: un empleado formula una pregunta en español y el modelo genera la consulta SQL y la ejecuta a través de una herramienta, devolviendo el resultado en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, tamaño de fichero): Q2_K ≈11,3 GB; Q3_K_S ≈12,4 GB; Q3_K_M ≈13,8 GB; Q3_K_L ≈15,0 GB; IQ4_XS ≈15,8 GB; Q4_K_S ≈15,9 GB; Q4_K_M ≈17,1 GB; Q5_K_S ≈19,1 GB; Q5_K_M ≈19,7 GB; Q6_K ≈22,5 GB; Q8_0 ≈29,1 GB. Añadir aproximadamente 0,7–1,0 GB si se usa el proyector multimodal mmproj.
- GPU recomendadas: para Q8_0, una GPU de 32 GB o más (A100 40 GB, H100, RTX 5090 de 32 GB); para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deja margen para contexto; para Q2_K–Q3_K, GPUs de 16 GB como RTX 4080 o RTX 4060 Ti 16 GB.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q5_K_M con 24 GB; Q6_K y Q8_0 requieren 24–32 GB o descarga parcial a CPU/RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI que acepten GGUF; el tag endpoints_compatible sugiere compatibilidad directa con endpoints estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| PrismAgent-27B (esta ficha) | ≈27,3 B | no disponible | Agentes, function calling, text-to-SQL | Apache 2.0 | GGUF, safetensors |
| Qwen 3.5 (base de la que deriva) | no disponible | no disponible | Generalista | no disponible | no disponible |
| Modelos generalistas de ~27–32 B con soporte de tool calling | no disponible | no disponible | Generalista con function calling | variable | GGUF, safetensors |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible. La comparativa se limita a la categoría (modelo de ~27 B orientado a agentes, publicado en GGUF con licencia permisiva).

## Limitaciones y advertencias

- No se han publicado datos de benchmarks en la información disponible, por lo que el rendimiento real frente a alternativas no puede verificarse de forma objetiva.
- La longitud de contexto no está documentada; para tareas agénticas con historiales largos o esquemas de base de datos extensos conviene validar empíricamente el límite efectivo.
- Riesgo de alucinación inherente a los modelos de lenguaje: en text-to-SQL, una consulta sintácticamente válida puede ser semánticamente incorrecta; se recomienda validación contra el esquema y ejecución en entorno controlado.
- El entrenamiento con RLVR sobre recompensas verificables puede favorecer formatos válidos sobre contenido correcto; conviene auditar la calidad semántica de las salidas estructuradas.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen 3.5, pueden heredarse sesgos del preentrenamiento de esa familia.
- Idiomas: aunque se declaran siete idiomas más multilingüe, no se especifica el nivel de calidad por idioma; el español figura en la lista pero sin métricas.
- Licencia Apache 2.0: permite uso comercial y modificación sin restricciones adicionales, pero no exime de las obligaciones de atribución ni de las licencias de las dependencias (llama.cpp, etc.).
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; para producción con salida estructurada se recomienda Q4_K_M o superior.
- El tag qwen3_5 no confirma oficialmente la arquitectura; la información sobre el modelo base es escasa y conviene consultar la model card de flintglass/PrismAgent-27B antes de desplegar.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/PrismAgent-27B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismAgent-27B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/PrismAgent-27B-i1-GGUF
- Dataset de entrenamiento RLVR: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- Página de descargas del autor: https://hf.tst.eu/model#PrismAgent-27B-GGUF
- Guía de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
