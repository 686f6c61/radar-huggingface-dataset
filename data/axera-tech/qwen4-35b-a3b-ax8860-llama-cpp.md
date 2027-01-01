# AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp

## Resumen

Qwen4-35B-A3B-AX8860-llama.cpp es una distribucion cuantizada y optimizada del modelo Qwen4-35B-A3B (base de Qwen), publicada por AXERA-TECH para su ejecucion en el acelerador NPU AX8860 / AX8860P mediante llama.cpp y la capa ggml-axera. El paquete se distribuye como GGUF "todo en uno" con pesos en formato NVFP4/Q4E compatible con la NPU, e incorpora de serie decodificacion especulativa sin perdida (DFlash2), concurrencia multiusuario (de 1 a 16 vias mediante `-np`), cache de prefijos de multiples turnos (LCP) y una pila de servicio compatible con la API de OpenAI.

El modelo base es un transformer de tipo Mixture-of-Experts con 256 expertos y 8 activos por token, capaz de procesar texto e imagen (pipeline `image-text-to-text`) con una ventana de contexto maxima de 256K tokens. La distribucion esta pensada para despliegue en dispositivo: el repo ocupa 72,7 GB, pero el runtime de AX8860 permite operar en configuraciones de 32 GB de memoria total (con PLE en SSD) o de 64 GB o mas (con PLE residente en CMM), manteniendo 16 conexiones concurrentes dentro de unos 28 GiB de CMM.

Su relevancia actual radica en que demuestra inferencia de un MoE de gran tamano con entrada multimodal a velocidades de decodificacion superiores a 200 t/s (hasta 222,4 t/s en matematicas con DFlash2) sobre hardware no-GPU, con un servidor OpenAI-compatible listo para produccion y una licencia del modelo base que en la informacion disponible aparece como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (256 expertos, 8 activos) segun tags; entrada multimodal texto + imagen |
| Parametros totales | 56.376.731.520 (~56,4 mil millones) segun metadatos del Hub |
| Parametros activos | Aproximadamente 3 mil millones segun el sufijo "A3B" del nombre (no verificado en la informacion proporcionada) |
| Longitud de contexto | 256K tokens (262.144) |
| Tipos de cuantizacion | GGUF con cuantizacion Q4E/NVFP4 optimizada para AX8860; no se detallan otros tipos |
| Idiomas soportados | Chino (zh) y ingles (en) segun la model card |
| Licencia | No disponible |
| Formato de pesos | GGUF (unico archivo, carga directa con llama.cpp + ggml-axera) |
| Requisitos de plataforma | AX8860 / AX8860P con SDK V0.9.0 o superior |
| Concurrencia | 1, 4, 8 y 16 vias (`-np`) |
| Decodificacion especulativa | DFlash2 sin perdida, activada por defecto, incluye modo "auto" y modo desactivado (`MTP=0`) |
| Despliegue | llama.cpp con backend ggml-axera, servidor OpenAI-compatible, integracion con `ax-model-manager` |
| Memoria | Modo PLE residente en CMM (64 GB+) o PLE en SSD (desde 32 GB totales) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 256 expertos con activacion de 8 expertos por token, orientado a tareas conversacionales y multimodales (texto e imagen) con ventana de 256K. La distribucion de AXERA no altera la arquitectura, sino que cuantiza los pesos para el formato NVFP4/Q4E de la NPU y activa un conjunto de optimizaciones de inferencia: decodificacion especulativa DFlash2 que propone varios tokens por paso sin alterar la salida (verificacion exacta), con `n_max` por defecto en 7 y esquemas adaptativos en concurrencia (`8×4 ↔ 8×8`, `16×4 ↔ 16×8`), cache de prefijos por turno (LCP) con tasa de acierto reportada del 95,2% en cargas de tool calling a 8 vias, y gestion de memoria PLE (probablemente capa de embeddings posicionales o de "prefill/layout embeddings") refrigerada en RAM o en SSD.

Sobre entrenamiento no se aportan datos en la informacion proporcionada: no se específica numero de tokens, composicion del dataset, uso de RLHF/DPO ni etapa de alineacion. Tampoco se detalla el mecanismo de vision del modelo base ni la longitud maxima de secuencias de imagen. El paquete incluye un modo de razonamiento configurable (`REASONING=on/off`, `REASONING_EFFORT=low/auto`) que activa las etiquetas think del modelo base, pero no se ha documentado la fuente de esa etapa de alineacion.

## Capacidades

- Generacion de texto en ingles y chino con calidad tecnica contrastada (matematicas, codigo, prosa tecnica en ingles).
- Razonamiento matematico paso a paso: la model card muestra derivacion de series de Maclaurin y resumen de resultados con un throughput alto (222,4 t/s con DFlash2).
- Generacion de codigo: el ejemplo de la model card incluye animacion SVG, con throughput de 168,3 t/s.
- Modo de razonamiento configurable: desactivado por defecto (rapido y con menos tokens), modo "low" para agentes y modo "auto" para activacion bajo demanda.
- Entrada multimodal texto + imagen (pipeline `image-text-to-text`): descripcion de imagenes, p. ej. `sh run.sh -i bus.jpg "请描述这张图片。" 256`.
- Tool calling / function calling: soporte indicado para clientes MCP y agentes de codigo, con preset dedicado (`agent-think-low`) y `REASONING=on REASONING_EFFORT=low`.
- Razonamiento multi-paso y agentes: hasta 16 clientes concurrentes con tool calls (pico de 280,5 t/s a 8 vias y 459,6 t/s a 16 vias, segun la model card).
- Cache de prompts multiusuario (LCP) con reutilizacion de prefijos entre turnos.
- Concurrencia multimodal: cubetas mixtas `1×VLM + 15×Text` con hasta 356,2 t/s.
- Recuperacion de informacion en contextos largos: pruebas de "aguijada en un pajar" (needle-in-a-haystack) exactas a 128K y 200K segun la model card.
- Servicio HTTP compatible con la API de OpenAI (`/v1/chat/completions`).
- No se documenta soporte de audio ni de video.

## Casos de uso

- Atencion al cliente automatizada multiusuario: con 16 conexiones concurrentes y KV compartido de 128K, el modelo puede gestionar 16 sesiones simultaneas de multi-turno con cache de prefijos por turno (95,2% de acierto LCP reportado a 8 vias), lo que reduce el recomputo de prompt en conversaciones largas.
- Agente de codigo / IDE asistido: el preset `agent-think-low` con 128K de contexto y modo de razonamiento "low" esta pensado para tool calling de varios pasos y clientes MCP, con hasta 168,3 t/s en generacion de codigo, suficiente para autocompletado y edicion de archivos en专班 de desarrollo.
- Documento tecnico grande: analisis de especificaciones, manuales y papers de hasta 200K tokens, con recuperacion exacta comprobada a 128K y 200K; util para revision de contratos o auditorias de codigo en un solo pase.
- Soporte de vision industrial: el pipeline `image-text-to-text` resulta adecuado para describir fotografias de sensores industriales con `run.sh -i`, y la model card demuestra un cubeto mixto de 1 cliente VLM + 15 clientes texto a 356,2 t/s.
- Enrutado y clasificacion en pipelines batch: con `MTP=0 NP=16` el modelo ofrece decodificacion nativa a 233,4 t/s de base sin especulacion, adecuada para clasificar o resumir en lote durante horas sin mostrar picos de memoria.
- Razonamiento matematico en tiempo real para tutoria: con DFlash2, la generacion de series de Maclaurin se logra a 222,4 t/s, de modo que una respuesta de 2K tokens parte en unos 0,05 s de decodificacion, factible para interfaces interactivas de tutoria.
- Despliegue en hardware no-GPU con presupuesto de 32 GB: con PLE en SSD y CMM de 22,2 a 24,2 GiB, el servicio soporta un usuario a 128K o 4 conexiones a 128K en un dispositivo de 6 GiB de RAM del sistema operativo + 26 GiB de CMM, lo que amplia el abanico a dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

Los unicos datos de benchmarks son los autopublicados por el autor del modelo (AXERA-TECH), medidos en AX8860 / AX8860P con `--reasoning off` y temperatura 0. No proceden de MMLU, HumanEval, GSM8K ni evaluaciones externas, por lo que no hay resultados de calidad publicados en la informacion disponible; se muestran solo las cifras de throughput.

| Escenario (un usuario) | Sin especulacion | DFlash2 (por defecto) | Aceleracion |
|---|---:|---:|---:|
| Matematicas (series de Maclaurin) | 67,2 t/s | 222,4 t/s | 3,31x |
| Codigo (animacion SVG) | 66,8 t/s | 168,3 t/s | 2,52x |
| Preguntas tecnicas en chino | 68,4 t/s | 96,7 t/s | 1,41x |
| Prosa tecnica en ingles (conservador) | 68,7 t/s | 71,3 t/s | 1,04x |

| Escenario | Prefill | Decode |
|---|---:|---:|
| 4K | 4.384 t/s | 70,1 t/s |
| 8K | 3.499 t/s | no informado |
| 32K | 3.308 t/s | no informado |
| 128K | 2.654 t/s | no informado |
| 128K / 200K | — | recuperacion exacta en prueba de aguja |

| Concurrencia (`-np`) | Matematicas (pico total / por usuario) | Pico agregado | Carga mixta | Sin especulacion |
|---|---:|---:|---:|---:|
| 4 | 442,8 / 115,3 t/s | 265,9 t/s | no informado | no informado |
| 8 | 663,9 / 83,3 t/s | 343,9 t/s | 261,4 t/s | 185,5 t/s |
| 16 | 760,0 / 53,1 t/s | 372,6 t/s | 350,0 t/s (356,2 con multimodal) | 233,4 t/s |

Otros datos: pico de 280,5 t/s en 8 vias de agentes con llamadas de herramientas (LCP 95,2%), 459,6 t/s en 16 vias, y tiempo de arranque en frio de 27,8 s (14,9 a 23,6 s con PLE en SSD). El resto de los benchmarks (calidad, MMLU, HumanEval, GSM8K) no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- Plataforma obligatoria: AX8860 / AX8860P de AXERA (no es ejecutable en GPU convencional; estos pesos cuantizados y el backend ggml-axera son especificos de esa NPU). SDK V0.9.0 o superior.
- Memoria total: perfil minimo de 32 GB (6 GiB OS + 26 GiB CMM) con PLE en SSD y `CACHE_RAM=1024` o menos; perfil recomendado de 64 GB o mas (8 GiB OS + 56 GiB CMM con 20,3 GiB de PLE residentes en CMM).
- Consumo aproximado: 22,2 GiB de CMM para un usuario a 32K, 24,2 GiB para 1 o 4 conexiones a 128K, 23,3 GiB para 8 conexiones a 64K, y 28,0 GiB de CMM con PLE en SSD y 16 conexiones a 256K.
- Almacenamiento: recomendado NVMe SSD, ya que los pesos (72,7 GB de repo) y el modo PLE en SSD requieren lectura de alto rendimiento.
- No cabe en GPU de consumo convencional (RTX 4090, etc.) porque el formato GGUF/NVFP4 y el binario `ggml-axera` son especificos de la NPU AX8860; la informacion no menciona compatibilidad con GPU o CPU genericas.
- Opciones de despliegue: llama.cpp con backend ggml-axera (scripts `run.sh`, `bench.sh`), servidor HTTP compatible con la API de OpenAI en el puerto 8080, y `ax-model-manager` >= v0.8.5 con 8 perfiles preconfigurados.
- Latencia y throughput: ver la seccion de benchmarks; la decodificacion base es de 66,8 a 70,1 t/s en un usuario, con hasta 222,4 t/s con DFlash2; el prefill llega a 4.384 t/s a 4K y 2.654 t/s a 128K; el arranque en frio es de 27,8 s (14,9 a 23,6 s con PLE en SSD).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AX8860-llama.cpp (AXERA) | ~56,4 B totales / ~3 B activos (segun nombre) | 256K | Hasta 222,4 t/s (DFlash2) y 760,0 t/s con 16 vias en AX8860; sin benchmarks de calidad publicados | No disponible | Hugging Face, solo para AX8860 / AX8860P |
| Qwen/Qwen4-35B-A3B (base) | ~56,4 B totales / ~3 B activos | 256K | No disponible | No disponible | Hugging Face; pesos base sin la optimizacion de AXERA |
| Llamafiles GGUF de Qwen4-35B-A3B de terceros | ~56,4 B totales / ~3 B activos | Hasta 256K segun configuracion | No disponible en la informacion proporcionada | No disponible | No listados en la informacion proporcionada |
| Alternativas de la misma categoria (MoE ~35 a 60 B con vision y 256K) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa es limitada: no hay modelos equivalentes verificados en la informacion proporcionada que se ejecuten sobre la misma NPU. La diferencia clave frente a la version base es la cuantizacion Q4E/NVFP4 y el conjunto DFlash2 + LCP + multi-`-np` propio de AX8860.

## Limitaciones y advertencias

- Licencia no disponible: en la informacion proporcionada no figura la licencia del modelo base ni de esta distribucion, por lo que no se puede confirmar que el uso comercial este permitido; conviene consultar la ficha de Qwen/Qwen4-35B-A3B antes de desplegar en produccion.
- Restriccion de plataforma: es una compilacion exclusiva para AX8860 / AX8860P; no es portatil a GPU o CPU genericas, lo que bloquea la reubicacion del modelo a otro hardware.
- Idiomas: solo chino e ingles estan declarados; el rendimiento en castellano no esta respaldado por los datos de la model card (solo hay un prompt de ejemplo en chino). La traduccion a otros idiomas no se evalua.
- Riesgo de alucinacion: propios de un modelo de ~56 B con ventana de 256K; la model card no publica evaluacion de fidelidad ni de tasas de alucinacion. La cache LCP entre usuarios puede causar errores si se comparte un mismo prefijo entre peticiones con sistema distinto.
- Calidad sin evaluar: no se han publicado resultados de MMLU, HumanEval, GSM8K ni de calidad de vision; las cifras de throughput no equivalen a calidad.
- Restricciones de memoria: el modo de 32 GB implica PLE en SSD y una elevada presion de lectura; sin `CACHE_RAM` limitado puede producirse OOM del sistema operativo. El modo de 16 conexiones a 256K consume al menos 28,0 GiB de CMM.
- Version de SDK: es necesario SDK V0.9.0 o superior; con firmwares antiguos el tiempo de arranque se eleva de 27,8 s a 42-45 s.
- El servidor se expone en `127.0.0.1:8080` por defecto; si se publica en red, no se documenta autenticacion ni limites de tasa, por lo que el control de acceso y la cuota quedan a cargo del operador.
- El modo de razonamiento por defecto esta desactivado; para tareas de agentes con tool calling puede requerirse `REASONING=on` y `REASONING_EFFORT=low`, lo que aumenta el consumo de tokens y reduce el throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio AXERA-TECH/ax-config: https://github.com/AXERA-TECH/ax-config
- Repositorio AXERA-TECH/ax-model-manager: https://github.com/AXERA-TECH/ax-model-manager
- README en ingles citado en la model card: README_EN.md (relativo al repo del modelo; URL absoluta no disponible en la informacion proporcionada)
- No se han encontrado en la informacion proporcionada papers, blogs ni demos adicionales para esta distribucion.
