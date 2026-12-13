# jesdga/Qwen4-35B-A3B-Basalt

## Resumen

Qwen4-35B-A3B-Basalt es un artefacto de inferencia publicado por el desarrollador independiente jesdga (responsable del motor Basalt) que empaqueta el modelo Qwen4-35B-A3B de Alibaba en un unico fichero autocontenido optimizado para GPUs NVIDIA Blackwell (sm_120). No es un modelo nuevo entrenado desde cero: es una conversion cuantizada del checkpoint oficial BF16 de Qwen, con pesos, tokenizador, protocolo de chat, torre de vision, cabezal de salida y dos drafters de decodificacion especulativa embebidos.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token (top-8 sobre 256 expertos enrutados por capa), e incorpora innovaciones propias de la familia Qwen4 como las conexiones hiperbolicas (hyper-connections), las capas GDN y QSA, y una tabla n-gram por capa de 20.500 millones de parametros que se consulta por hash de los ultimos tres tokens. La ventana de contexto alcanza 1.048.576 tokens.

Su relevancia practica es que permite ejecutar un MoE de 35B con vision, tool calling y contexto de un millon de tokens en una sola tarjeta Blackwell de 32 GB (o incluso de 16 GB, dejando parte de los expertos en RAM del sistema), con hasta 64 peticiones concurrentes y una API compatible con OpenAI y Anthropic. La licencia Apache 2.0 y la disponibilidad de dos cuantizaciones (NVFP4 y MXFP8) lo convierten en una opcion atractiva para despliegue local en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hyper-connections, GDN, QSA y tabla n-gram por capa; torre de vision integrada |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B-A3B) |
| Parametros activos | 3.000 millones por token (top-8 de 256 expertos enrutados por capa) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 calibrado (expertos), int8 (proyecciones densas, cabezal de salida), IQ4_NL (tabla n-gram), Q8_0 (embeddings), FP8 E4M3 (hyper-connections), Q2_0 (expertos del drafter MTP) |
| Idiomas soportados | No disponible (la model card no detalla lista de idiomas; el conjunto de calibracion incluye filas no inglesas de aya_dataset) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero propietario del motor Basalt); no hay safetensors ni GGUF publicados en este repo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa y activacion top-8, lo que da 3.000 millones de parametros activos sobre 35.000 millones totales. Incorpora varias innovaciones arquitectonicas: hyper-connections con 4 flujos y rango 256, capas GDN (probablemente una variante de atencion lineal o gated) y QSA, ademas de una tabla n-gram por capa de 20.500 millones de parametros que se indexa mediante hash de los ultimos tres tokens en 16 cabezales de unos 10 millones de filas cada uno. Esta tabla no es una multiplicacion matricial sino una consulta de filas, por lo que puede residir fuera de la VRAM (en RAM del sistema o directamente en SSD).

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card: no se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La model card de esta conversion solo describe el proceso de cuantizacion: los expertos enrutados se redondearon a NVFP4 con escalas ponderadas por la media cuadratica de las entradas de cada columna y retroalimentacion de error GPTQ, usando conversaciones de calibracion de smoltalk, filas no inglesas de aya_dataset y self-oss-instruct-sc2. Se incluyen dos drafters de decodificacion especulativa: el MTP propio del modelo (con pesos actualizados el 2026-12-07) y el DFlash 2 de RadixArk, que propone bloques de 7 tokens por pasada. Los tokens redactados se verifican, por lo que la salida codiciosa es identica bit a bit con o sin drafting.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento y matematicas: el conjunto de evaluacion incluye conversaciones de razonamiento con top-1 del 97,79 % frente a BF16.
- Generacion de codigo con alta fidelidad de cuantizacion (top-1 del 97,62 % en el conjunto de codigo).
- Vision: procesa imagenes de hasta 16.384 tokens fusionados y video de 12.288 tokens por defecto (hasta 262.144 con `--video-max-tokens`).
- Tool calling y function calling: el conjunto de evaluacion incluye conversaciones de herramientas con top-1 del 96,45 %.
- Capacidades multilingues: el conjunto de evaluacion incluye conversaciones multilingues, aunque con la fidelidad mas baja (top-1 del 91,19 %).
- Decodificacion especulativa con dos drafters (MTP y DFlash 2) y verificacion de tokens.
- Servidor de inferencia con API compatible con OpenAI y Anthropic, hasta 64 peticiones concurrentes.
- Soporte de cache KV en int8 (`--kv int8`) para reducir memoria.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta un millon de tokens, lo que permite mantener historiales largos de cliente sin truncar. La API compatible con OpenAI facilita la integracion con frameworks existentes.
- Generacion de codigo en produccion: con top-1 del 97,62 % frente a BF16 en el conjunto de codigo, es adecuado para asistentes de programacion y pipelines de CI/CD que requieran tool calling y salida fiable.
- Analisis de documentos largos: la ventana de 1.048.576 tokens permite procesar libros completos, expedientes o bases de codigo extensas en una sola pasada, con la tabla n-gram en RAM o SSD para no consumir VRAM.
- Procesamiento de imagenes y video: la torre de vision integrada admite imagenes de hasta 16.384 tokens y video de hasta 262.144 tokens, util para moderacion de contenido, analisis de documentos escaneados o resumen de grabaciones.
- Despliegue local en estaciones de trabajo con GPU Blackwell: el fichero NVFP4 de 34,4 GB cabe en una tarjeta de 32 GB con todos los expertos en VRAM, o en una de 16 GB dejando el resto en RAM, lo que permite inferencia privada sin conexion.
- Agentes autonomos multi-paso: el soporte de tool calling y la decodificacion especulativa con verificacion permiten construir agentes que encadenan llamadas a herramientas manteniendo la fidelidad de la salida del modelo BF16.
- Servicio de inferencia multiusuario: hasta 64 peticiones concurrentes con API compatible con OpenAI y Anthropic lo hacen adecuado para backends de aplicaciones internas o prototipos de producto.

## Benchmarks y rendimiento

La model card no incluye benchmarks clasicos (MMLU, HumanEval, GSM8K), pero si una evaluacion de fidelidad de cuantizacion frente al mismo modelo en vLLM a BF16, con teacher forcing sobre 417 conversaciones (205.459 tokens de asistente puntuados), `--kv int8` y `--ple-io ram`:

| Tipo | Tokens | KLD medio | Top-1 | Ratio PPL |
|---|---:|---:|---:|---:|
| Chat | 92.124 | 0,0962 | 91,36 % | 1,066 |
| Multilingue | 33.823 | 0,1236 | 91,19 % | 1,080 |
| Codigo | 59.558 | 0,0144 | 97,62 % | 1,009 |
| Razonamiento | 10.732 | 0,0187 | 97,79 % | 1,011 |
| Herramientas | 5.211 | 0,0549 | 96,45 % | 1,029 |
| Contexto largo | 4.011 | 0,0558 | 94,32 % | 1,042 |
| **Total** | 205.459 | **0,0711** | **93,67 %** | 1,047 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: fichero NVFP4 de 34,4 GB (32,0 GiB) con todos los expertos en una tarjeta de 32 GB; fichero MXFP8 de 61,9 GB (57,6 GiB) requiere una tarjeta de 96 GB para mantener todos los expertos en VRAM.
- En tarjetas de 16 GB, los expertos que no caben permanecen en RAM del sistema.
- La tabla n-gram (unos 11 GiB en este fichero) puede residir en RAM (`--ple-io ram`, mas rapido) o leerse directamente del SSD (por defecto).
- GPU: exclusivamente NVIDIA Blackwell (sm_120). No hay soporte indicado para generaciones anteriores ni para AMD.
- Opciones de despliegue: motor Basalt (version 0.7.0 o superior para NVFP4, 0.7.2 o superior para MXFP8), con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este fichero.
- Concurrencia: hasta 64 peticiones simultaneas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt (NVFP4) | 35B | 3B | 1.048.576 | Apache 2.0 | `.basalt`, motor Basalt, solo Blackwell |
| Qwen4-35B-A3B (BF16 oficial) | 35B | 3B | No disponible en la informacion | Apache 2.0 | safetensors, vLLM y otros |
| Qwen4-35B-A3B-MXFP8 (mismo autor) | 35B | 3B | 1.048.576 | Apache 2.0 | `.basalt`, motor Basalt, tarjetas de 96 GB |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento absoluto con alternativas de otros fabricantes; la unica comparacion disponible es la fidelidad frente al BF16 del mismo modelo (top-1 global del 93,67 %).

## Limitaciones y advertencias

- Dependencia exclusiva de GPUs NVIDIA Blackwell (sm_120); no funciona en generaciones anteriores ni en hardware AMD.
- El formato `.basalt` es propietario del motor Basalt; no hay conversion a GGUF ni safetensors publicada en este repositorio, lo que limita la portabilidad.
- La fidelidad de cuantizacion es mas baja en chat y multilingue (top-1 en torno al 91 %), por lo que en esos dominios la salida puede diferir del BF16 con mas frecuencia.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en la model card.
- No se detalla la lista de idiomas soportados ni sesgos conocidos del modelo base.
- La tabla n-gram requiere almacenamiento adicional (unos 11 GiB en RAM o acceso a SSD); el rendimiento depende de la velocidad del SSD si no se usa `--ple-io ram`.
- La model card advierte de que el fichero NVFP4 necesita Basalt 0.7.0 o superior y el MXFP8 Basalt 0.7.2 o superior; versiones anteriores no son compatibles.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los drafters (DFlash 2 es Apache 2.0) antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
- Sitio web de Basalt: https://basaltllm.com
