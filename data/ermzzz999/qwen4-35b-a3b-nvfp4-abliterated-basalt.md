# Ermzzz999/Qwen4-35B-A3B-NVFP4-Abliterated-Basalt

## Resumen

Qwen4-35B-A3B-NVFP4-Abliterated-Basalt es un empaquetado en formato Basalt (`.basalt`, v2) del checkpoint cuantizado en NVFP4 `satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated`, publicado por el usuario Ermzzz999. Se trata de una conversion de formato, no de un ajuste fino: el modelo subyacente no se ha modificado y los expertos enrutados en NVFP4 son identicos byte a byte al checkpoint de origen. El modelo original es una variante "abliterated" (v3 Ultra-Low Refusal) del Qwen4-35B-A3B de Qwen, con la alineacion de seguridad sustancialmente reducida.

Arquitectonicamente es un transformer de tipo Mixture-of-Experts (MoE) con 35B parametros totales y 3B activos, 40 capas y 256 expertos enrutados por capa, con torre de vision incluida (`mmproj`) y pipeline `image-text-to-text`. El empaquetado anade decodificacion especulativa mediante un drafter DFlash 2 (5 capas, bloque 8, capas objetivo 19/23/27/31/35) y una capa MTP, y declara una ventana de contexto de hasta 1.048.576 tokens.

Su relevancia es limitada y muy especifica: sirve para investigacion de mecanismos de rechazo, red-teaming y estudio de cuantizacion NVFP4 en MoE. No es un modelo recomendable para produccion general, dado su caracter abliterated y su licencia de uso condicionada por el comportamiento resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados por capa) con torre de vision, hyper-connections y capa MTP |
| Parametros totales | 35B (denominacion del modelo) |
| Parametros activos | 3B (denominacion "A3B") |
| Longitud de contexto | Hasta 1.048.576 tokens (ejemplo de servicio con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, bloques de 64 valores), Q6_K / Q8_0 (proyecciones de atencion, GDN y expertos compartidos), IQ4_NL (tabla n-gram PLE), int8 `hc8` (hyper-connections), Q8_0 (cabeza de salida), Q2_0 (expertos de la capa MTP) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt `.basalt` v2 (fichero unico de 35.684.546.372 B / 33,23 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas y 256 expertos enrutados por capa, de los cuales solo una fraccion se activa por token (3B activos sobre 35B totales). Incluye proyecciones de atencion, GDN (gated delta network) y expertos compartidos, ademas de hyper-connections en precision int8 (`hc8`). La torre de vision va incluida en el paquete (`mmproj`) y el protocolo de chat es `qwen4`. La capa MTP y el drafter DFlash 2 (5 capas, bloque 8, capas objetivo 19/23/27/31/35) habilitan decodificacion especulativa.

No se dispone de datos de entrenamiento en la informacion proporcionada: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La unica informacion sobre el proceso es que el checkpoint de origen fue sometido a una "abliteration" (v3 Ultra-Low Refusal) por parte de satellitedown, que reduce la alineacion de seguridad, y que la cuantizacion NVFP4 original la realizo Integral Inference. El empaquetado Basalt no introduce cambios en los pesos: los expertos NVFP4 conservan codigos, escalas y colas identicos al origen, y la tabla PLE en IQ4_NL presenta una similitud coseno de 0,9968 frente a la tabla BF16 oficial en 128 filas muestreadas.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B parametros activos.
- Procesamiento de imagen y texto (`image-text-to-text`), con torre de vision incluida en el paquete.
- Contexto largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa mediante drafter DFlash 2 y capa MTP, orientada a reducir latencia en generacion.
- Protocolo de chat `qwen4` y tabla n-gram PLE para modelado de lenguaje a nivel de n-gramas.
- No se documenta soporte de tool calling, function calling, agentes o modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento "uncensored": el checkpoint de origen responde a peticiones que el modelo original rechazaria.

## Casos de uso

- Investigacion de mecanismos de rechazo: el modelo permite estudiar como se comporta un MoE abliterated frente a prompts que el Qwen4 original rechaza, comparando tasas de cumplimiento y calidad de respuesta.
- Red-teaming y evaluacion de seguridad: util como objetivo controlado para probar clasificadores, filtros y sistemas de moderacion en pipelines de evaluacion de riesgos.
- Estudio de cuantizacion NVFP4 en MoE: al conservar los expertos NVFP4 identicos al checkpoint de origen, sirve para medir el impacto de la cuantizacion de 4 bits en calidad y latencia frente a BF16.
- Analisis de decodificacion especulativa: el drafter DFlash 2 y la capa MTP incluidos permiten evaluar ganancias de throughput con y sin drafters en un MoE de 35B.
- Procesamiento de documentos largos con vision: la ventana de hasta 1M tokens y la torre de vision permiten tareas de extraccion y resumen sobre documentos extensos con imagenes, en entornos de investigacion.
- Despliegue local de un MoE grande en hardware limitado: la combinacion de 3B activos y cuantizacion mixta (NVFP4, Q6_K, Q8_0, IQ4_NL) reduce los requisitos frente a un modelo denso de 35B, util para experimentos en una sola GPU.
- Benchmarking de formatos de empaquetado: el fichero `.basalt` v2 con verificacion SHA-256 por seccion sirve para comparar rendimiento de carga y servicio frente a GGUF o safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 33,23 GiB (35,7 GB), por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos; con cache KV en int8 y contexto reducido (por ejemplo 262.144 tokens) el consumo adicional depende del batch y del contexto efectivo.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de pesos, encajan GPU con 40-80 GB de VRAM (A100 80 GB, H100 80 GB, A6000 48 GB) o configuraciones multi-GPU.
- Cabe en GPU consumer: no en tarjetas de 24 GB con el paquete completo; requeriria hardware de 32 GB o mas (por ejemplo RTX 5090 de 32 GB) o descarga parcial, no documentada.
- Opciones de despliegue: Basalt v0.7.3 o superior mediante `basalt serve <fichero>.basalt --port 8080 --kv int8 --max-context 262144`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles. La presencia de DFlash 2 y MTP sugiere mejoras de latencia por decodificacion especulativa, pero no se aportan cifras.
- Parametros de muestreo por defecto del checkpoint: temperature 1.0, top-p 0.95, top-k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ermzzz999/Qwen4-35B-A3B-NVFP4-Abliterated-Basalt | 35B totales / 3B activos | Hasta 1.048.576 tokens | Apache 2.0 | Basalt `.basalt` v2 | Empaquetado con DFlash 2 y MTP; abliterated |
| satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated | 35B totales / 3B activos | No disponible | Apache 2.0 | Checkpoint NVFP4 (origen) | Checkpoint fuente, sin drafter ni empaquetado Basalt |
| Integral-Inference/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | No disponible | Apache 2.0 | NVFP4 | Cuantizacion NVFP4 original, sin abliteration |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Apache 2.0 | Pesos originales | Modelo base con alineacion de seguridad intacta |

## Limitaciones y advertencias

- El checkpoint de origen esta abliterated: la alineacion de seguridad esta sustancialmente reducida y el modelo cumplira peticiones que el Qwen4 original rechazaria. Apto solo para investigacion, red-team y estudio de mecanismos de rechazo.
- Riesgo elevado de generar contenido danino o inapropiado; el autor declara que el usuario es responsable del uso y de las salidas.
- No se dispone de datos de benchmarks, por lo que no hay evidencia publicada de calidad, razonamiento o codigo frente al modelo base.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- El formato `.basalt` v2 solo es compatible con Basalt v0.7.3 o superior; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- La cuantizacion mixta agresiva (NVFP4 en expertos, Q2_0 en MTP, IQ4_NL en PLE) puede degradar la calidad frente a BF16, aunque la tabla PLE conserva una similitud coseno de 0,9968.
- El contexto maximo declarado (1.048.576 tokens) no garantiza calidad en toda la ventana; el ejemplo de servicio usa 262.144 tokens.
- La licencia Apache 2.0 cubre los pesos, pero el comportamiento del modelo abliterated puede incumplir politicas de uso de plataformas y legislacion aplicable segun el pais.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Ermzzz999/Qwen4-35B-A3B-NVFP4-Abliterated-Basalt
- Modelo base (checkpoint abliterated): https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Cuantizacion NVFP4 original: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
