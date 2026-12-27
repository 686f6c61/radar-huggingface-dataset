# litert-community/MNN-Pocket-0.3B

## Resumen

MNN-Pocket-0.3B es un modelo de lenguaje conversacional de unos 300 millones de parametros disenado para inferencia en dispositivo (on-device), desarrollado por el equipo MNN de Taobao y distribuido en este repositorio por litert-community como conversion al formato LiteRT-LM de Google. Resuelve el problema de ejecutar un asistente de chat local en telefonos Android, portatiles con Apple Silicon y chips NPU de Qualcomm sin depender de la nube, con un peso de aproximadamente 0,31-0,32 GB por variante int8.

La arquitectura es un transformer denso de 28 capas con hidden size 896, 14 cabezas de atencion con 2 cabezas key-value compartidas (GQA) y embeddings de entrada y salida ligados. El vocabulario cubre 65.536 tokens para chino e ingles, y el modelo conversa en formato ChatML con definiciones de herramientas. Las variantes publicadas en este repo ofrecen ventanas de contexto de 2.048 y 4.096 tokens segun el archivo elegido.

Es relevante ahora porque demuestra que un modelo de 0,3B cuantizado a int8 puede alcanzar velocidades de decodificacion superiores a 100-150 tokens/s en hardware movil de gama alta (Galaxy S26 con Snapdragon SM8850, Pixel 11 Pro), con tiempos de creacion de motor inferiores a 0,3 s, lo que lo hace viable para asistentes embebidos, extraccion de datos y pipelines agenticos ligeros en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), 28 capas, hidden size 896, GQA con 14 cabezas Q y 2 cabezas KV |
| Parametros totales | Aproximadamente 300 millones (0,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens en las variantes `ekv2048`; 4.096 tokens en `MNN-Pocket-0.3B_int8.litertlm` |
| Tipos de cuantizacion | Int8 (pesos con una escala por canal de salida, activaciones float, fp16 en GPU); el proyecto base publica tambien int4 en MNN y GGUF |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base ofrece MNN int4 y GGUF |
| Vocabulario | 65.536 tokens (en/zh) |
| Embeddings | Entrada y salida ligados (tied) |
| Backends soportados | CPU, GPU (Android, macOS) y NPU (Qualcomm Snapdragon SM8850) |
| Libreria | `litert-lm` |
| Version minima de runtime | LiteRT-LM 0.19.1 (0.20.0 para la variante Mac `v0200`) |
| Estado del modelo | `stateful: false` |

## Arquitectura y entrenamiento

El modelo sigue un diseno transformer decoder-only propio de la familia Qwen3, con 28 capas, dimension oculta de 896 y atencion con query grouping: 14 cabezas de consulta que comparten solo 2 cabezas key-value, lo que reduce el tamano del cache KV y favorece la inferencia en memoria limitada. Los embeddings de entrada y salida estan ligados para ahorrar parametros, y el vocabulario de 65.536 tokens cubre ingles y chino.

La model card de este repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden al informe tecnico del autor original (arXiv:2611.12311), no incluido en la informacion proporcionada. Lo que si se documenta es el proceso de conversion: el checkpoint `taobao-mnn/MNN-Pocket-0.3B` se cuantiza a int8 con una escala por canal de salida y se exporta a LiteRT-LM con firmas de prefill de 128 y 1.024 tokens, cache KV de 2.048 tokens y variantes como la Mac `v0200`, que calcula la atencion de cada token nuevo con dos productos matriciales en lugar de un solo operador. El modelo no emplea bloque de razonamiento separado (etiquetas think declaradas como `false`, control `never`).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Dialogo en formato ChatML, con soporte de definiciones de herramientas (tool definitions) en el prompt.
- Capacidad basica de aritmetica elemental y recuperacion de conocimiento comun, aunque con errores frecuentes (ver limitaciones).
- Integracion con LiteRT-LM para ejecucion en CPU, GPU y NPU de dispositivos Android y GPU de macOS.
- Soporte de prefill por lotes (firmas de 128 y 1.024 tokens) para reducir la latencia del primer token.
- Sin capacidades de vision (`vision: false`) ni audio (`audio: false`).
- Sin modo de razonamiento extendido: el modelo no emite etiquetas think.
- Sin llamada a funciones nativa fuera del formato ChatML: el tool calling se gestiona a nivel de prompt y parseo en la aplicacion.

## Casos de uso

- Asistente conversacional offline en Android: el modelo cabe en 0,32 GB y decodifica a mas de 100 tokens/s en GPU de Pixel 11 Pro o Galaxy S26, por lo que puede gestionar conversaciones multi-turno de hasta 2.048 o 4.096 tokens sin conexion.
- Extraccion de datos estructurados en el dispositivo: con ChatML y definiciones de herramientas en el prompt, se puede pedir al modelo que devuelva JSON con campos extraidos de notas, mensajes o formularios, procesando los datos localmente por privacidad.
- Autocompletado y resumen de mensajes en aplicaciones de mensajeria: la ventana de 2.048 tokens y el bajo consumo de memoria permiten resumir hilos de conversacion en tiempo real en el telefono.
- Pipelines agenticos ligeros en el borde: la model card del autor lo orienta a pipelines agenticos sencillos, donde el modelo decide que herramienta invocar y genera los argumentos en formato ChatML para que la app ejecute la accion.
- Clasificacion y enrutado de intenciones en asistentes de voz o texto: con respuestas cortas y baja latencia de primer token gracias a las firmas de prefill de 128 tokens, es adecuado para decidir la intencion del usuario antes de llamar a un servicio mayor.
- Prototipado y pruebas de LiteRT-LM: al ser una conversion de referencia con variantes para CPU, GPU y NPU, sirve para validar el rendimiento de LiteRT-LM 0.19.1-0.21.0 en dispositivos concretos antes de desplegar modelos mayores.
- Traduccion y generacion bilingue ingles-chino en aplicaciones locales: el vocabulario de 65.536 tokens y el entrenamiento en ambos idiomas cubren tareas basicas de traduccion y redaccion en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento documentados son mediciones de velocidad y latencia del propio repositorio:

| Medicion | Dispositivo / condicion | Resultado |
|---|---|---|
| Decodificacion, archivo SM8850 (NPU, compilado AOT) | Galaxy S26 (Snapdragon SM8850), prefill de 1.024 tokens, 2026-11-07 | ~158 tokens/s |
| Decodificacion, archivo NPU generico | Galaxy S26 (Snapdragon SM8850), 2026-11-07 | ~147 tokens/s |
| Creacion de motor, archivo SM8850 | Galaxy S26, 2026-11-07 | ~0,27 s |
| Decodificacion, archivo de 4.096 tokens | GPU (dispositivo no especificado), 2026-11-18 | ~105 tokens/s |
| Velocidad relativa, archivo Mac `v0200` | Apple M5 Max, LiteRT-LM 0.21.0, contexto 2.048 | 1,15x respecto a `ekv2048` |
| Prueba cualitativa | Galaxy S26 y Pixel 9 Pro, LiteRT-LM 0.21.0, contexto 2.048 | "Capital de Francia" correcta; "17 + 25" incorrecta (respondio 32, igual que el modelo base en float32) |

## Requisitos de hardware

- Memoria: cada variante int8 ocupa 0,31-0,32 GB en disco, por lo que la inferencia cabe holgadamente en menos de 1 GB de RAM/VRAM incluyendo cache KV de 2.048 o 4.096 tokens.
- GPU de escritorio: cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) con un uso de VRAM inferior a 1 GB; sin embargo, el repositorio no incluye binarios LiteRT-LM para escritorio Windows/Linux con GPU.
- Apple Silicon: la variante `MNN-Pocket-0.3B_int8_ekv2048_mac_gpu_v0200.litertlm` esta pensada para la GPU de Mac (medida en M5 Max) con LiteRT-LM 0.20.0 o superior.
- Android: variantes recomendadas para flagships como Pixel 11 Pro (PowerVR, backend CPU) y Galaxy S26 (Adreno, SM8850, backend GPU o NPU).
- NPU: dos archivos especificos para el NPU de Qualcomm Snapdragon SM8850 (`qualcomm_npu` y `qualcomm_sm8850`), ambos con contexto de 2.048 tokens.
- Opciones de despliegue: LiteRT-LM (runtime principal, versiones 0.19.1 a 0.21.0); el modelo base de Taobao esta disponible en runtime MNN (int4) y en GGUF, lo que permite despliegue alternativo con llama.cpp u Ollama sobre el modelo original, no sobre esta conversion.
- Latencia y throughput: hasta ~158 tokens/s en NPU SM8850, ~105 tokens/s en GPU con el archivo de 4.096 tokens y ~0,27 s de inicializacion de motor en Galaxy S26; no hay mediciones de latencia de primer token publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / notas |
|---|---|---|---|---|
| MNN-Pocket-0.3B (esta conversion, LiteRT-LM) | ~0,3B denso | 2.048 o 4.096 | Apache-2.0 | LiteRT-LM, CPU/GPU/NPU; int8, ~0,32 GB |
| taobao-mnn/MNN-Pocket-0.3B (base) | ~0,3B denso | No disponible | Apache-2.0 | Checkpoint fuente; variantes MNN int4 y GGUF en repositorios hermanos |
| taobao-mnn/MNN-Pocket-0.3B-MNN | ~0,3B denso | No disponible | Apache-2.0 | Empaquetado int4 para el runtime MNN |
| taobao-mnn/MNN-Pocket-0.3B-GGUF | ~0,3B denso | No disponible | Apache-2.0 | Archivos GGUF para llama.cpp u otros motores compatibles |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de otros modelos de 0,3B de terceros para una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores aritmeticos: la propia model card documenta que el modelo responde mal a "17 + 25" (devuelve 32), igual que el modelo base en float32 en transformers; no debe usarse para calculo fiable.
- Razonamiento limitado: la model card del autor lo desaconseja explicitamente para tareas de razonamiento intensivo como matematicas avanzadas o generacion de codigo de horizonte largo.
- Sin modo de pensamiento: no existe bloque de razonamiento separado (etiquetas think no declaradas), por lo que no se puede activar un modo de cadena de pensamiento controlado.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta documentado y no esta soportado oficialmente.
- Contexto reducido: las variantes mas rapidas (NPU, `ekv2048`) limitan el contexto a 2.048 tokens; solo `MNN-Pocket-0.3B_int8.litertlm` llega a 4.096, con menor velocidad (~105 tokens/s en GPU).
- Compatibilidad de runtime: cada archivo exige una version minima concreta de LiteRT-LM (0.19.1 o 0.20.0); la variante Mac `v0200` solo esta recomendada para LiteRT-LM 0.20 o 0.21 y conviene cronometrar ambos archivos antes de elegirla.
- Los archivos NPU estan compilados especificamente para el Snapdragon SM8850; no son portables a otros chips.
- Licencia Apache-2.0: permite uso comercial sin restricciones copyleft, pero conviene conservar los avisos de atribucion.
- El repositorio tiene un tamano total de 2,7 GB por incluir varias variantes; en produccion solo debe descargarse el archivo necesario.
- Los campos `checked: []` de los manifiestos indican que las variantes no tienen verificaciones registradas en el manifiesto; la validacion en dispositivo es responsabilidad del integrador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/MNN-Pocket-0.3B
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Variante int4 para MNN: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-MNN
- Archivos GGUF: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-GGUF
- LiteRT-LM (runtime): https://github.com/google-ai-edge/LiteRT-LM
- Informe tecnico: https://arxiv.org/abs/2611.12311
- Archivo int8 (contexto 4.096): https://huggingface.co/litert-community/MNN-Pocket-0.3B/blob/main/MNN-Pocket-0.3B_int8.litertlm
- Archivo int8 con cache de 2.048: https://huggingface.co/litert-community/MNN-Pocket-0.3B/blob/main/MNN-Pocket-0.3B_int8_ekv2048.litertlm
- Archivo para GPU de Mac: https://huggingface.co/litert-community/MNN-Pocket-0.3B/blob/main/MNN-Pocket-0.3B_int8_ekv2048_mac_gpu_v0200.litertlm
