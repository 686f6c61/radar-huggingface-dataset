# corcoder/Swift-Qwen4-35B-A3B-GSQ-RCO-BF16-router-8bit-engram-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-BF16-router-8bit-engram-GGUF es un reempaquetado en GGUF de un modelo MoE derivado de Qwen4-35B-A3B, publicado por el usuario corcoder sobre el checkpoint cuantizado de UkisAI. El modelo emplea una arquitectura de mezcla de expertos (MoE) con 35B de parámetros totales y aproximadamente 3B activos por token, y se distribuye en un formato mixto de precisión: cuerpo IQ3_XXS (3,25 bits por peso), routers MoE en BF16 y una tabla de engramas PLE (n-gram) en Q8_0. El pipeline declarado es image-text-to-text, por lo que incluye un proyector de visión opcional.

La relevancia de este reempaquetado reside en la optimización de espacio y en la fidelidad de los routers: los tensores `ffn_gate_inp.weight` se almacenan en BF16 sin redondeo (los 40 routers objetivo más el router MTP separado), y la tabla PLE se sustituye por la versión Q8_0, lo que reduce el tamaño en disco en 19,20 GB respecto a la tabla BF16 original. El repo ocupa 38,2 GB repartidos en dos ficheros GGUF divididos, más un `mmproj` de visión de 0,90 GB. Está pensado para ejecutarse con el runtime Splash en Apple silicon, con streaming de la tabla PLE y de los expertos enrutados desde SSD.

El modelo se publica bajo licencia Apache-2.0, soporta inglés y chino, y está orientado a conversación multimodal (texto e imagen) con capacidades de razonamiento y agentes propias de la familia Qwen4. No obstante, el autor advierte explícitamente de que la validación se limitó a un arnés Linux y que la inferencia real en Metal, la visión y el rendimiento en un Mac de 24 GB no están verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con tabla PLE de engramas n-gram y proyector de visión opcional |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Cuerpo IQ3_XXS (3,25 bpw mixto), routers MoE en BF16, tabla PLE en Q8_0, proyector de visión BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF dividido en 2 ficheros (`-00001-of-00002.gguf` de 15,49 GB y `-00002-of-00002.gguf` de 21,76 GB) más `mmproj-Qwen4-35B-A3B-BF16.gguf` de 0,90 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B de parámetros totales y aproximadamente 3B activos por token. Incluye una tabla PLE (engramas n-gram) de 160.003.584 filas de 128 valores, almacenada en Q8_0 en este reempaquetado, y un router MTP (multi-token prediction) separado además de los 40 routers de capa. El checkpoint original proviene de UkisAI, que a su vez parte de Qwen4-35B-A3B y reutiliza la asignación de expertos GSQ-RCO de ISTA-DASLab.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable de este reempaquetado es la conservación exacta de los valores BF16 en los routers (sin redondeo respecto al original en F32) y la sustitución de la tabla PLE BF16 por Q8_0, con bloques GGUF estándar en lugar de códigos afines de MLX. El runtime Splash soporta streaming de la tabla PLE y de los expertos enrutados desde SSD, lo que permite ejecutar el modelo sin cargar los 37,26 GB combinados en RAM.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de visión opcional `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Razonamiento y capacidades de agente propias de la familia Qwen4 (no detalladas en la información disponible).
- Decodificación especulativa mediante el draft Qwen4 DFlash2 que Splash cachea automáticamente en modo local, o mediante un draft externo pasado con `--draft-model`.
- Ejecución con streaming de memoria: la tabla PLE y los expertos enrutados pueden transmitirse desde SSD, consultable en el endpoint `/status` (`streamed_table`, `streamed_experts`, contexto efectivo).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el runtime Splash en Apple silicon.
- No se documentan en la información disponible capacidades de tool calling, function calling ni audio.

## Casos de uso

- Asistente conversacional multimodal local en Apple silicon: el modelo puede gestionar diálogos con imagen y texto usando el proyector de visión opcional, con streaming de la tabla PLE y de los expertos desde SSD para ajustarse a la memoria disponible en equipos de 24 GB o superiores.
- Prototipado de aplicaciones de visión-lenguaje en local: al incluir `mmproj-Qwen4-35B-A3B-BF16.gguf`, permite describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados sin depender de APIs en la nube.
- Evaluación de técnicas de cuantización mixta: el reempaquetado sirve como banco de pruebas para comparar routers BF16 frente a F32 y tabla PLE Q8_0 frente a BF16 en términos de calidad y tamaño en disco (ahorro de 19,20 GB).
- Investigación sobre decodificación especulativa con draft DFlash2: el runtime Splash usa un draft emparejado de Qwen4, lo que permite medir aceleración en generación local con modelos MoE.
- Despliegue en entornos con memoria limitada mediante streaming: el soporte de `--ple-memory auto` y `--expert-memory auto` permite servir el modelo con 37,26 GB en disco sin requerir esa cantidad de RAM, útil en estaciones de trabajo con SSD rápido.
- Conversación bilingüe inglés-chino: el modelo declara soporte de ambos idiomas, adecuado para asistentes o herramientas de traducción y resumen en esos dos idiomas.
- Integración en pipelines de chat compatibles con GGUF: el tag `conversational` y la plantilla de chat sin cambios respecto al original permiten cargarlo en runtimes que acepten GGUF con MoE y tabla PLE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que la model card original de UkisAI describe los benchmarks del lanzamiento upstream, no pruebas de este reempaquetado, y que el rendimiento en un Mac de 24 GB no está verificado.

## Requisitos de hardware

- Tamaño en disco: 37,26 GB combinados (15,49 GB del cuerpo IQ3_XXS con routers BF16 + 21,76 GB de la tabla PLE Q8_0), más 0,90 GB del proyector de visión opcional. El repo completo ocupa 38,2 GB.
- VRAM/RAM: el autor advierte de que los 37,26 GB combinados no son un requisito de RAM, ya que Splash puede transmitir la tabla PLE y los expertos enrutados desde SSD. Aun así, el draft, el contexto, las cachés, los buffers de trabajo y la torre de visión opcional necesitan memoria adicional.
- GPU recomendadas: no se especifican GPU concretas en la información disponible. El autor menciona Apple silicon y un Mac de 24 GB como escenario de referencia no verificado.
- Cabe en GPU de consumo: no disponible; no hay datos sobre RTX 4090 u otras GPU de consumo en la información proporcionada.
- Opciones de despliegue: Splash (`splash serve --model "corcoder/Swift-Qwen4-35B-A3B-GSQ-RCO-BF16-router-8bit-engram-GGUF:IQ3_XXS"`), con streaming de tabla PLE y expertos. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La validación del autor se realizó en un arnés Linux con lector de ficheros Linux, no en Metal, y no incluye pruebas de generación, visión ni rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| corcoder/Swift-Qwen4-35B-A3B-GSQ-RCO-BF16-router-8bit-engram-GGUF | 35B totales / ~3B activos (MoE) | No disponible | IQ3_XXS + routers BF16 + PLE Q8_0 | Apache-2.0 | GGUF en HF, runtime Splash |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos (MoE) | No disponible | IQ3_XXS + tabla PLE BF16 (40,96 GB) | Apache-2.0 | GGUF en HF, modelo base de este repack |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos (MoE) | No disponible | GSQ-RCO (asignación de expertos reutilizada) | No disponible | GGUF en HF |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos (MoE) | No disponible | Pesos originales | No disponible | HF |

La comparativa se limita a los modelos enlazados en la información proporcionada; no se dispone de datos de benchmarks ni de contexto para establecer diferencias de rendimiento entre ellos. La diferencia principal de este reempaquetado frente a su modelo base es el ahorro de 19,20 GB en disco por el uso de la tabla PLE Q8_0 y la conservación exacta de los routers en BF16.

## Limitaciones y advertencias

- Validación incompleta: el autor indica que la validación se hizo en un arnés Linux con lector de ficheros Linux, no en Metal, y que la generación, la visión y el rendimiento en un Mac de 24 GB no están verificados.
- Sin benchmarks propios: no hay resultados de evaluación publicados para este reempaquetado; los benchmarks de la model card original corresponden al lanzamiento upstream, no a esta versión.
- Idiomas limitados: solo inglés y chino declarados; no hay soporte documentado para español ni otros idiomas.
- Contexto no especificado: no se indica la longitud de contexto en la información disponible, por lo que no puede planificarse su uso en tareas de contexto largo sin verificación previa.
- Dependencia del runtime Splash: las ventajas de streaming de tabla PLE y expertos, así como la decodificación especulativa con draft DFlash2, están ligadas a Splash; otros runtimes GGUF pueden no soportar estos mecanismos.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos de lenguaje; no hay datos de evaluación que permitan cuantificarlo.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de los modelos base (Qwen4-35B-A3B y los checkpoints de UkisAI e ISTA-DASLab) según sus respectivas licencias.
- Repositorio recién creado: 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/corcoder/Swift-Qwen4-35B-A3B-GSQ-RCO-BF16-router-8bit-engram-GGUF
- Modelo base (UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Checkpoint concreto de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/e7d39139c8de44ba535ae9b10c56bfa34870f160
- Tabla PLE Q8_0 de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/e7d39139c8de44ba535ae9b10c56bfa34870f160/ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf_file
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Asignación GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Documentación de streaming de Splash: https://github.com/incoai/splash/blob/main/docs/server.md#ple-table-streaming
