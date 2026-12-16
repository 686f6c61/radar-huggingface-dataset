# litert-community/MNN-Pocket-0.3B

## Resumen

MNN-Pocket-0.3B es un modelo de lenguaje conversacional de aproximadamente 300 millones de parametros desarrollado por el equipo de MNN (Taobao) y redistribuido por la comunidad litert-community en formato LiteRT-LM para su ejecucion en dispositivos. Se trata de un transformer denso de 28 capas con hidden size de 896 y 14 cabezas de atencion que comparten 2 cabezas key-value (GQA), disenado especificamente para asistentes on-device, extraccion de datos y pipelines agenticos ligeros.

La relevancia de esta version concreta radica en su empaquetado para LiteRT-LM 0.19.1: incluye variantes int8 para CPU y GPU, y variantes optimizadas para la NPU de Qualcomm (Snapdragon SM8850), con velocidades de decodificacion de hasta 158 tokens/s en un Galaxy S26 tras un prefill de 1.024 tokens y creacion del motor en 0,27 s. El modelo base esta entrenado en ingles y chino con un vocabulario de 65.536 tokens y embeddings de entrada y salida compartidos.

El modelo no dispone de modo de razonamiento separado ni capacidades de vision o audio, y sus propios autores lo desaconsejan para tareas intensivas en razonamiento como matematicas avanzadas o generacion de codigo de largo alcance. Su interes esta en el despliegue en movil con latencias muy bajas y huella de memoria reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (estilo Qwen3), 28 capas, hidden size 896, 14 cabezas de atencion con 2 cabezas KV (GQA) |
| Parametros totales | ~300 M (0,3 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (variante `int8.litertlm`); 2.048 tokens (variantes `ekv2048` y NPU) |
| Tipos de cuantizacion | int8 con una escala por canal de salida y activaciones float (GPU en fp16); int8 con activaciones enteras de 16 bits en la variante NPU |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base tambien se distribuye en int4 para MNN y en GGUF |
| Vocabulario | 65.536 tokens (chino e ingles), embeddings de entrada y salida compartidos |
| Backends soportados | CPU, GPU y NPU (Qualcomm Snapdragon) |
| Runtime minimo | LiteRT-LM 0.19.1 |
| Formato de chat | ChatML con definiciones de herramientas |
| Tamano del repo | 2,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 28 capas con dimension oculta de 896 y 14 cabezas de atencion, de las cuales solo 2 son cabezas key-value, lo que reduce el coste de la cache KV en inferencia. Los embeddings de entrada y salida estan atados (tied), lo que ahorra parametros en un modelo de este tamano. El vocabulario cubre 65.536 tokens para chino e ingles.

La model card de esta conversion no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base. Se sabe que el modelo esta instruido para conversacion en formato ChatML con soporte de definiciones de herramientas, y que no incluye bloque de razonamiento separado (etiquetas think declaradas como no soportadas). Los autores publican un informe tecnico en arXiv (2611.12311) con los detalles del entrenamiento original. La cuantizacion de esta version es post-entrenamiento: pesos int8 con una escala por canal de salida y activaciones en punto flotante (fp16 en GPU); en la variante NPU las activaciones se cuantizan a enteros de 16 bits, con rangos calibrados sobre 48 prompts (32 de GSM8K en formato 4-shot y 16 prompts de calibracion de litert-torch).

## Capacidades

- Generacion de texto conversacional en ingles y chino con formato ChatML.
- Soporte de definiciones de herramientas (tool calling) en el formato de chat.
- Pipelines agenticos ligeros de uno o varios pasos.
- Extraccion de datos estructurados a partir de texto.
- Ejecucion en CPU, GPU y NPU de dispositivos moviles mediante LiteRT-LM.
- Sin modo de razonamiento (no se declaran etiquetas think; control "never").
- Sin capacidades de vision ni audio.
- Sin soporte de decodificacion especulativa documentado en esta conversion.

## Casos de uso

- Asistente on-device en movil: el modelo puede gestionar conversaciones multi-turno con hasta 4.096 tokens de contexto (prompt y respuesta combinados) en la variante `int8.litertlm`, con decodificacion de ~105 tokens/s en GPU y creacion de motor en 0,27 s, adecuado para asistentes integrados en aplicaciones Android.
- Extraccion de datos estructurados en el dispositivo: con tool calling y formato ChatML, el modelo puede convertir texto libre en campos estructurados (por ejemplo, parsear direcciones o entidades) sin enviar datos a la nube, lo que reduce latencia y coste de privacidad.
- Pipelines agenticos ligeros en edge: con definiciones de herramientas y respuestas cortas, puede orquestar llamadas a funciones locales (calendario, contactos, ajustes del sistema) en un telefono con NPU Snapdragon, donde la variante SM8850 alcanza ~158 tokens/s.
- Clasificacion y enrutado de intenciones en aplicaciones moviles: su tamano de 0,3 B y su baja huella de memoria permiten mantenerlo residente en memoria en telefonos de gama alta (Pixel 11 Pro, Galaxy S26) para decidir a que modulo derivar una peticion del usuario.
- Autocompletado y sugerencias de texto en teclados o formularios: la latencia de decodificacion (~105-158 tokens/s) y el contexto de 2.048-4.096 tokens son suficientes para sugerencias cortas en tiempo real sin salir del dispositivo.
- Traduccion y resumen bilingue en/zh en el dispositivo: el vocabulario de 65.536 tokens cubre chino e ingles, por lo que puede resumir o traducir mensajes cortos en aplicaciones de mensajeria sin conexion.
- Prototipado de agentes en macOS: la variante int8 con backend GPU para macOS permite probar flujos agenticos localmente antes de portarlos a Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son de velocidad de inferencia en hardware concreto:

| Metrica | Valor | Hardware | Fecha |
|---|---|---|---|
| Decodificacion (variante SM8850 NPU) | ~158 tokens/s tras prefill de 1.024 tokens | Galaxy S26 (Snapdragon SM8850) | 2026-11-07 |
| Creacion de motor (variante SM8850 NPU) | ~0,27 s | Galaxy S26 (Snapdragon SM8850) | 2026-11-07 |
| Decodificacion (variante NPU generica) | ~147 tokens/s | Galaxy S26 (Snapdragon SM8850) | 2026-11-07 |
| Decodificacion (variante int8 4.096, GPU) | ~105 tokens/s | No especificado | 2026-11-18 |
| Penalizacion de la variante 4.096 frente a la 2.048 (CPU) | 2 % (Galaxy S26) y 7 % (Pixel 11 Pro) mas lenta | CPU de movil | 2026-11 |
| Memoria pico adicional de la variante 4.096 | ~0,76 GB | CPU de movil | 2026-11 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los ficheros `.litertlm` ocupan entre 320 MB (int8 CPU/GPU) y 380 MB (NPU SM8850), por lo que la memoria de pesos es inferior a 0,4 GB; la variante de 4.096 tokens anade ~0,76 GB de memoria pico respecto a la de 2.048 en CPU de movil.
- GPU recomendadas: no se especifican GPU de escritorio; el backend GPU esta validado en Android (Pixel 11 Pro con PowerVR y Galaxy S26 con Adreno SM8850) y en macOS.
- NPU: variantes especificas para la NPU de Qualcomm Snapdragon SM8850 (Galaxy S26); la variante generica de NPU requiere compilacion en el dispositivo al crear el motor, mientras que la SM8850 viene compilada ahead-of-time con QAIRT 2.47.0.260601.
- Cabe en GPU de consumo: si, dado que el modelo pesa ~0,3-0,4 GB en int8; no se documentan pruebas en RTX 4090 u otras GPU de escritorio.
- Opciones de despliegue: LiteRT-LM 0.19.1 (runtime minimo) con backends CPU, GPU y NPU; el modelo base esta disponible tambien en MNN (int4) y en GGUF para llama.cpp/Ollama.
- Latencia y throughput: ~158 tokens/s en NPU SM8850, ~147 tokens/s en NPU generica, ~105 tokens/s en GPU con la variante de 4.096 tokens; creacion de motor en ~0,27 s en SM8850.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MNN-Pocket-0.3B (esta conversion) | ~300 M | 2.048-4.096 | Apache 2.0 | LiteRT-LM, MNN, GGUF | En/zh, tool calling, sin thinking |
| Qwen3-0.6B | ~600 M | no disponible en la informacion | Apache 2.0 | Hugging Face | Referencia de la familia Qwen3 en la que se inspira el tag |
| Modelos edge de ~0,3-0,5 B (p. ej. Gemma 3 270M) | ~270 M | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Los propios autores desaconsejan su uso para tareas intensivas en razonamiento, como matematicas avanzadas o generacion de codigo de largo alcance.
- No dispone de modo de razonamiento (etiquetas think no declaradas, control "never"); no debe esperarse chain-of-thought explicito.
- Sin capacidades de vision ni audio.
- Solo soporta ingles y chino; no hay datos sobre otros idiomas.
- La variante NPU generica no se abre con el backend CPU de LiteRT-LM 0.19.1 y requiere compilacion en el dispositivo al crear el motor; la variante SM8850 solo esta compilada para el chip Snapdragon SM8850.
- La variante de 4.096 tokens consume ~0,76 GB mas de memoria pico y decodifica entre un 2 % y un 7 % mas lento en CPU de movil que la de 2.048.
- Riesgo de alucinacion inherente a un modelo de 0,3 B; no se han publicado evaluaciones de fidelidad.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de los componentes de terceros (LiteRT-LM, QAIRT) empleados en la compilacion.
- El modelo base puede tener sesgos derivados de sus datos de entrenamiento en ingles y chino; no se documentan analisis de sesgo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/MNN-Pocket-0.3B
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Build int4 para MNN: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-MNN
- Ficheros GGUF: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-GGUF
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.12311
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
