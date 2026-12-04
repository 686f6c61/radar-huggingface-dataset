# Chungulus/Qwen4-35B-A3B-MTP-GGUF

## Resumen

Qwen4-35B-A3B-MTP-GGUF es una cuantizacion GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Chungulus. El paquete combina tres componentes: el modelo objetivo cuantizado en Q4_K_M, una cabeza nativa de prediccion multi-token (MTP) en Q8_0 que actua como modelo borrador para decodificacion especulativa, y un proyector de vision en F16. El objetivo es ofrecer una distribucion lista para usar con `llama.cpp` que acelere la generacion mediante decodificacion especulativa sin sacrificar la calidad del modelo objetivo.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para tareas de imagen-a-texto y conversacion. Esta cuantizacion mantiene la licencia Apache 2.0 del original y esta pensada para desarrolladores que quieren desplegar el modelo en hardware local con `llama.cpp`.

La relevancia de esta ficha radica en que integra en un solo repositorio el modelo objetivo, el borrador MTP y el proyector de vision, con instrucciones de uso concretas. El repositorio tiene 38,4 GB y, segun los datos de safetensors del modelo base, este cuenta con 55.518.065.792 parametros reales, lo que sugiere que el nombre comercial "35B-A3B" no refleja el conteo exacto de parametros almacenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y cabeza de prediccion multi-token (MTP) |
| Parametros totales | 55.518.065.792 (dato real de safetensors del modelo base); nombre comercial 35B |
| Parametros activos | 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo objetivo), Q8_0 (cabeza MTP), F16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 38,4 GB |
| Pipeline | image-text-to-text |
| Libreria | gguf |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos, con 3.000 millones de parametros activos por token sobre un total almacenado de 55.518.065.792 parametros. La cuantizacion publicada integra una cabeza nativa de prediccion multi-token (MTP) que se usa como modelo borrador en decodificacion especulativa: el modelo objetivo genera tokens candidatos y el borrador MTP los valida, reduciendo el numero de pasos de decodificacion. El comando de ejemplo usa `--spec-type draft-mtp --spec-draft-n-max 3`, lo que indica que se proponen hasta tres tokens por paso especulativo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. El proyector de vision en F16 permite el procesamiento de imagenes, coherente con el pipeline image-text-to-text. La cuantizacion Q4_K_M del objetivo y Q8_0 del borrador buscan un equilibrio entre tamano en disco y fidelidad de la decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento de imagen a texto (image-text-to-text) mediante proyector de vision en F16.
- Decodificacion especulativa con cabeza MTP nativa para acelerar la inferencia.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Razonamiento con modo controlable mediante el flag `--reasoning off` en `llama.cpp`.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o capacidades multilingues especificas.

## Casos de uso

- Despliegue local de un modelo multimodal MoE: el paquete GGUF permite ejecutar Qwen4-35B-A3B en estaciones de trabajo con `llama.cpp`, usando el proyector de vision F16 para tareas de imagen a texto sin necesidad de infraestructura en la nube.
- Aceleracion de inferencia en produccion: la cabeza MTP Q8_0 actua como borrador en decodificacion especulativa, lo que reduce la latencia en generacion de texto largo cuando se configura `--spec-draft-n-max 3`.
- Prototipado de asistentes conversacionales: el modelo objetivo Q4_K_M mantiene calidad suficiente para dialogos multi-turno en entornos de desarrollo y pruebas.
- Procesamiento de documentos con imagenes: al soportar image-text-to-text, puede usarse para extraer descripciones o responder preguntas sobre capturas, diagramas o documentos escaneados.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio sirve como banco de pruebas para comparar el rendimiento de la cabeza MTP frente a decodificacion autoregresiva estandar en `llama.cpp`.
- Integracion en pipelines de CI/CD para pruebas de modelos: al ser un GGUF autocontenido con instrucciones de descarga y ejecucion, facilita la automatizacion de pruebas de regresion de calidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 38,4 GB en disco; con Q4_K_M del objetivo y Q8_0 del borrador, se requiere al menos ~40 GB de VRAM para cargar ambos en GPU, o menos si se usa offloading parcial a CPU.
- GPU recomendadas: A100 80 GB, H100 80 GB para carga completa en GPU; RTX 4090 (24 GB) solo permite carga parcial con offloading.
- Cabe en consumer GPU: no de forma completa; requiere offloading a RAM del sistema en GPUs de 24 GB o menos.
- Opciones de despliegue: `llama.cpp` (con soporte Qwen4, build commit 59b7165), `llama-cli`; no se mencionan vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; la decodificacion especulativa con MTP deberia reducir la latencia frente a decodificacion estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTP-GGUF (este) | 55.518.065.792 totales, 3B activos | no disponible | Apache 2.0 | GGUF | Incluye borrador MTP y proyector de vision |
| Qwen/Qwen4-35B-A3B (base) | 55.518.065.792 totales, 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Chungulus/Qwen4-35B-A3B-Q4_K_M-GGUF | mismos | no disponible | Apache 2.0 | GGUF | Cuantizacion Q4_K_M sin cabeza MTP separada |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo base en safetensors; la calidad puede degradarse en tareas sensibles.
- El modelo base es un MoE con 55.518.065.792 parametros almacenados, lo que exige hardware con suficiente memoria; el etiquetado "35B" puede inducir a error sobre los requisitos reales.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y las condiciones del modelo base.
- El soporte de Qwen4 en `llama.cpp` requiere un build especifico (commit 59b7165); versiones anteriores pueden no cargar el modelo correctamente.
- El autor indica que el objetivo y el borrador superaron una prueba corta de generacion; no se aportan evaluaciones exhaustivas de calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Cuantizacion Q4_K_M relacionada: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Q4_K_M-GGUF
- Build de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
