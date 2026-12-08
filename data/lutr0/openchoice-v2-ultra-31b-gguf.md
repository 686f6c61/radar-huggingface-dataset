# Lutr0/OpenChoice-v2-Ultra-31B-GGUF

## Resumen

OpenChoice v2 Ultra 31B GGUF es una cuantización en formato GGUF del modelo denso baselabs/bison-1, que a su vez deriva de Google Gemma 4 31B IT. No se trata de un modelo nuevo entrenado desde cero, sino de un port orientado a CPU que expone el modelo base a través de la API OpenChoice para devolver probabilidades sobre decisiones de tipo Choice, Score y Noul. El autor es Lutr0 y el artefacto está pensado para ejecutarse en el runtime OpenChoice v2.0.0, no como un asistente conversacional genérico.

El modelo cuenta con 32.106.631.740 parámetros totales (aproximadamente 32,1 mil millones) y se distribuye como un archivo Q4_K_M de 19,12 GiB, con embeddings de tokens y tensor de salida en Q8_0 y sin importance matrix. Incluye un proyector de visión F16 procedente de Unsloth para entrada multimodal. El repositorio ocupa 21,8 GB y está etiquetado para inglés, CPU y endpoints compatibles.

Su relevancia radica en que empaqueta un modelo de 31B en un formato que puede ejecutarse íntegramente en CPU con al menos 32 GB de RAM del sistema, manteniendo un checksum SHA-256 que coincide exactamente con el binario evaluado en el benchmark OpenChoice v2.0.0. La licencia es una combinación de MIT y Apache-2.0 según los componentes heredados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 31B IT, según model card) |
| Parametros totales | 32.106.631.740 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (embeddings de tokens y tensor de salida en Q8_0) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT y Apache-2.0 (licencia compuesta; ver LICENSE y NOTICE) |
| Formato de pesos | GGUF (archivo de 19,12 GiB) más proyector de visión F16 |
| Modelo base | baselabs/bison-1 (relación: quantized) |
| Origen último | google/gemma-4-31B-it |
| Checksum SHA-256 | eb621a74684f1348558c10e8c4075c4acf06a41b0fc31ac5c19ed865ebd2f6f3 |
| Runtime requerido | OpenChoice v2.0.0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso correspondiente a Gemma 4 31B IT, según indica la model card. El autor no aporta detalles adicionales sobre número de capas, dimensiones ocultas, mecanismo de atención ni innovaciones específicas más allá de la naturaleza densa del modelo. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

El artefacto es una cuantización, no un entrenamiento nuevo: se aplica Q4_K_M con embeddings de tokens y tensor de salida en Q8_0 y sin importance matrix. Se incluye un proyector de visión F16 procedente de Unsloth para habilitar entrada de imágenes. La model card advierte explícitamente que el modelo base incluyó conjuntos de benchmarks públicos en su post-entrenamiento, por lo que las tareas de evaluación no pueden certificarse como no vistas. El runtime OpenChoice es necesario para la lectura de decisiones, que no está disponible en interfaces de chat genéricas.

## Capacidades

- Lectura de decisiones: devuelve probabilidades para decisiones de tipo Choice, Score y Noul a través de la API OpenChoice.
- Entrada multimodal: soporta visión mediante el proyector F16 incluido, con peticiones de imagen vía HTTP.
- Ejecución en CPU: diseñado para inferencia sin GPU con al menos 32 GB de RAM del sistema.
- Compatibilidad con endpoints: etiquetado como endpoints_compatible.
- Conversacional: etiquetado como conversational, aunque la model card aclara que no es un asistente de chat.
- Idioma: únicamente inglés.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales: no se documentan modos de pensamiento, audio ni otras modalidades además de visión.

## Casos de uso

- Clasificación de decisiones binarias o múltiples: el modelo devuelve probabilidades para opciones Choice, lo que permite integrarlo en sistemas de enrutamiento o selección donde se necesita una distribución de probabilidad sobre alternativas en lugar de texto libre.
- Puntuación de candidatos (Score): útil para rankear respuestas, propuestas o elementos según una puntuación probabilística, por ejemplo en sistemas de recomendación o filtrado.
- Detección de rechazo o abstención (Noul): permite identificar cuándo el modelo no debe decidir, adecuado para pipelines donde la abstención es preferible a una respuesta errónea.
- Inferencia en servidores sin GPU: al ejecutarse en CPU con 32 GB de RAM, encaja en entornos de despliegue con hardware limitado o en estaciones de trabajo sin acelerador.
- Procesamiento multimodal ligero: con el proyector de visión F16 puede recibir imágenes junto a texto para tareas de decisión sobre contenido visual, siempre que se use el runtime OpenChoice.
- Evaluación y reproducción de benchmarks: el checksum idéntico al binario evaluado permite reproducir los resultados del benchmark JevBench-231 en entornos controlados.
- Integración en servicios HTTP: el servidor OpenChoice expone endpoints para peticiones de texto e imagen, lo que facilita su incorporación en arquitecturas de microservicios.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado | Intervalo de confianza (Wilson 95%) |
|---|---|---|---|
| JevBench-231 (legacy, tareas públicas congeladas) | auto_nc + fast2 | 220/231 (95,24%) | 91,68–97,32% |
| JevBench-231 (legacy, tareas públicas congeladas) | auto_nc sin pooling | 218/231 (94,37%) | 90,61–96,68% |

Ambas ejecuciones se realizaron sin errores de ejecución. La model card advierte que no se trata de una puntuación oficial, actual o sellada de JevBench, y que el modelo base incluyó conjuntos de benchmarks públicos en su post-entrenamiento, por lo que estas tareas no pueden certificarse como no vistas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- RAM del sistema: al menos 32 GB para inferencia en CPU, según la model card.
- VRAM: no aplica en el modo CPU documentado; no se especifica VRAM para ejecución en GPU.
- GPU recomendadas: no disponible; el artefacto está orientado a CPU (etiqueta cpu y flag `--gpu off` en el ejemplo de arranque).
- GPU de consumo: no se documenta compatibilidad con GPU de consumo.
- Almacenamiento: 21,8 GB de repositorio; el archivo Q4_K_M ocupa 19,12 GiB.
- Despliegue: runtime OpenChoice v2.0.0 sobre llama.cpp compilado para CPU; servidor HTTP propio en el puerto configurado (ejemplo con `--threads 8 --port 8768`).
- Herramientas de compilación: Git, uv, Make y compilador C++17 en Linux.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| OpenChoice v2 Ultra 31B GGUF | 32,1B (denso) | no disponible | GGUF Q4_K_M | MIT + Apache-2.0 | Decisiones probabilísticas vía API OpenChoice, CPU |
| baselabs/bison-1 | no disponible | no disponible | safetensors (base) | Apache-2.0 (base) + MIT (modificaciones) | Modelo base del que deriva esta cuantización |
| google/gemma-4-31B-it | no disponible | no disponible | safetensors | no disponible en la información | Modelo instruct original de Google |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un asistente conversacional: la model card lo describe explícitamente como un modelo de decisión, no de chat.
- Requiere el runtime OpenChoice v2.0.0; no funciona en interfaces de chat genéricas ni en lectores GGUF estándar sin la capa de lectura de decisiones.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Riesgo de contaminación de benchmarks: el modelo base incluyó conjuntos públicos en su post-entrenamiento, por lo que las puntuaciones de JevBench-231 no pueden considerarse sobre datos no vistos.
- Los resultados de visión proceden de una prueba de humo HTTP y cuatro comprobaciones sintéticas de imagen, no de un benchmark de visión.
- Licencia compuesta (MIT y Apache-2.0) con requisitos de atribución a Base Labs y Google Gemma; es necesario revisar LICENSE, LICENSE-APACHE-2.0 y NOTICE antes de uso comercial.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; al derivar de un modelo de lenguaje, es esperable en tareas generativas, aunque el uso previsto es de decisión probabilística.
- Longitud de contexto: no especificada, lo que impide planificar cargas con entradas largas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.
- Es imprescindible mantener juntos el manifiesto, el modelo, el procesador y el proyector para garantizar la coherencia del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Lutr0/OpenChoice-v2-Ultra-31B-GGUF
- Repositorio OpenChoice v2.0.0: https://github.com/lutr0/openchoice/releases/tag/v2.0.0
- README de OpenChoice v2.0.0: https://github.com/lutr0/openchoice/blob/v2.0.0/README.md
- Resumen del benchmark: https://github.com/lutr0/openchoice/blob/v2.0.0/results/v2/bison1_q4_auto_nc_merged_231_summary.json
- Ledger del benchmark: https://github.com/lutr0/openchoice/blob/v2.0.0/results/v2/bison1_q4_auto_nc_231_merged_ledger.jsonl
- Modelo base baselabs/bison-1: https://huggingface.co/baselabs/bison-1/tree/bf8350b2c59eb6c36e95d02a2af870aec18724a7
- Modelo original google/gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
- Proyector de visión Unsloth: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF/blob/c1ac76e99d5513b141e8adde7288b85c3f9c32ec/mmproj-F16.gguf
