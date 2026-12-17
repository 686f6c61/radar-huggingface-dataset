# litert-community/granite-4.0-micro

## Resumen

Granite-4.0-Micro en formato LiteRT-LM es la conversión del modelo denso de IBM `ibm-granite/granite-4.0-micro` (3.400 millones de parámetros) al formato `.litertlm` de Google, pensado para ejecución en dispositivo (on-device) y en el borde (edge) mediante el runtime LiteRT-LM. La conversión la mantiene la comunidad `litert-community` y se publica bajo licencia Apache 2.0, con dos variantes cuantizadas: int8 (3,77 GB) e int4 (2,20 GB).

El modelo original es un transformer decoder-only denso con GQA, RoPE, SwiGLU y RMSNorm, de 40 capas, dimensión oculta 2560, 40 cabezas de atención con 8 cabezas KV, vocabulario de 100.352 tokens con embeddings atados y una ventana de contexto nativa de 128K tokens (recortada a 4096 en estos ficheros). IBM lo describe como un modelo instruct de contexto largo afinado para asistentes y agentes que usan herramientas, con doce idiomas declarados.

Su relevancia radica en que permite desplegar un modelo de 3B con soporte de tool calling y contexto largo directamente en móviles Android (Pixel 8a, Galaxy S26) y portátiles Apple Silicon, sin depender de la nube. La model card incluye mediciones propias de latencia, precisión en GSM8K y verificación funcional en GPU OpenCL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GQA, RoPE, SwiGLU, RMSNorm) |
| Parametros totales | 3.402.836.480 |
| Parametros activos | No aplica (modelo denso, sin expertos) |
| Longitud de contexto | 128K en el modelo base; 4096 en los ficheros LiteRT-LM |
| Tipos de cuantizacion | int8 dinamico en lineales con activaciones float; int4 blockwise-32 + OCTAV con embeddings int8 |
| Idiomas soportados | 12 segun IBM (la model card no los enumera; la metadata de HF no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el base en safetensors |
| Capas | 40 |
| Dimension oculta | 2560 |
| Cabezas de atencion | 40 (8 cabezas KV) |
| Vocabulario | 100.352 tokens, embeddings atados |
| Tamano de ficheros | int8: 3,77 GB; int4: 2,20 GB |
| Runtime | LiteRT-LM 0.18.0 (probado en Mac y Android) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 40 capas con atención por grupos de consultas (GQA: 40 cabezas de consulta y 8 de clave/valor), RoPE para codificación posicional, SwiGLU en las capas feed-forward y RMSNorm. El vocabulario es de 100.352 tokens con matriz de embeddings atada a la de salida. IBM lo publicó bajo la clase "hybrid-MoE" con 40 capas de atención y cero expertos; la conversión reescribió el checkpoint a la clase Granite estándar sin modificar los pesos.

La model card de la conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La información disponible indica que Granite-4.0-Micro se afinó desde Granite-4.0-Micro-Base para mejorar el seguimiento de instrucciones y el uso de herramientas. En la conversión a LiteRT-LM se introdujo un grafo GPU-composite (desde el 16 de octubre de 2026) que reduce el tiempo de ejecución en dos de las tres GPU medidas, y se separó la tabla de embeddings en una sección propia de 265.343.328 bytes.

## Capacidades

- Generación de texto en modo instruct, con seguimiento de instrucciones mejorado respecto al modelo base.
- Razonamiento matemático de varios pasos (evaluado en GSM8K con instrucción paso a paso).
- Tool calling y function calling, orientado a asistentes y agentes que invocan herramientas.
- Conversaciones multi-turno (verificadas con conversaciones de tres turnos en CPU y GPU).
- Capacidad multilingüe: IBM declara 12 idiomas, aunque la model card de la conversión no los enumera.
- Ejecución on-device en Android (acelerador OpenCL) y Apple Silicon (GPU Metal), además de CPU con XNNPACK.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido ("thinking") en la información disponible.

## Casos de uso

- Asistente de voz o chat en móvil Android sin conexión: el fichero int4 (2,20 GB) cabe en la memoria de un Pixel 8a y responde en torno a 48 segundos a una carga de 1024 tokens de prefill más 256 de decodificación; útil para asistentes locales con privacidad de datos.
- Agente de automatización con tool calling en el borde: el modelo está afinado para invocar funciones, por lo que puede orquestar acciones locales (calendario, ficheros, APIs del dispositivo) dentro de una app Android.
- Extracción de fechas y entidades en documentos: la propia model card propone la tarea de extracción de fechas como ejemplo de prompt; es adecuado para procesar formularios o correos en el dispositivo sin enviar datos a la nube.
- Resolución de problemas matemáticos de primaria/secundaria offline: con GSM8K en torno a 84-90 según backend, sirve para tutores educativos en dispositivos sin red.
- Prototipado rápido en portátil Mac: con 3,04 segundos (int4 GPU) o 3,61 segundos (int8 GPU) para el workload de referencia en un M4 Max, es viable iterar prompts y evaluar calidad localmente antes de portar a móvil.
- Clasificación y resumen de texto en aplicaciones de borde con requisitos de latencia moderados: el int8 en CPU de Mac resuelve el workload de referencia en 17,30 segundos, suficiente para tareas por lotes en segundo plano.
- Evaluación comparativa de cuantizaciones en pipelines de CI: los scripts de verificación publicados (`verify_quality.py`) permiten comprobar que una conversión mantiene la calidad (8/8 en el chequeo de 8 preguntas).

## Benchmarks y rendimiento

Precisión en GSM8K (n=100, instrucción paso a paso, greedy, máximo 1024 tokens de salida, proceso nuevo por pregunta, litert-lm 0.18.0):

| Configuracion | GSM8K (n=100) |
|---|---|
| bf16 referencia (transformers, MPS) | 86 |
| int8, litert-lm CPU | 84 |
| int8, litert-lm Mac GPU | 90 |
| int4, litert-lm Mac GPU | 84 |

Los autores advierten que estos números solo son comparables dentro de esta tabla y no con el 85,45 de IBM (protocolo de 8-shot distinto). IFEval-lite no se ejecutó para este modelo.

Tiempo para 1024 tokens de prefill más 256 de decodificación a contexto 2048 (segundos):

| Configuracion | Mac M4 Max | Galaxy S26 | Pixel 8a |
|---|---|---|---|
| int4 GPU | 3,04 | 16,70 | 47,92 |
| int8 GPU | 3,61 | 21,83 | no disponible |
| int8 CPU | 17,30 | 42,25 | 157,45 |
| int4 CPU | 20,84 | 46,03 | 167,05 |

El int4 es más rápido en todas las GPU y el int8 en todas las CPU. El grafo GPU-composite reduce el tiempo un 17 % (int4) y un 16 % (int8) en la GPU del Mac, y un 13 % (int4) en la GPU del Galaxy S26, a costa de un time-to-first-token mayor. En el Pixel 8a la mejora es marginal (dentro del 2 %). No se midió en iOS porque la sección principal de pesos del int8 supera los 2 GiB.

## Requisitos de hardware

- VRAM/RAM: aproximadamente 2,5-3 GB para el fichero int4 y 4-4,5 GB para el int8 en ejecución.
- GPU de escritorio: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el int4; el int8 requiere en torno a 5 GB.
- Consumer GPU: cabe en portátiles Apple Silicon (M4 Max medido), en GPUs con 4-6 GB y en móviles Android de gama alta (Pixel 8a, Galaxy S26).
- Despliegue: runtime LiteRT-LM (binario Android precompilado y API Python), con delegación GPU vía OpenCL en Android y Metal en Mac; CPU mediante XNNPACK. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en el formato `.litertlm`.
- Latencia y throughput: ver tabla de benchmarks; en Mac M4 Max el int4 GPU completa el workload de referencia en 3,04 s y en Pixel 8a en 47,92 s.
- iOS: no medido; el int8 podría no cargar por el límite de 2 GiB por sección.
- Almacenamiento: 3,77 GB (int8) o 2,20 GB (int4) en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Formato on-device |
|---|---|---|---|---|---|
| granite-4.0-micro (LiteRT-LM) | 3,4B denso | 4096 en estos ficheros (128K base) | 84-90 (n=100, protocolo propio) | Apache 2.0 | `.litertlm` |
| granite-4.1-3b (LiteRT-LM) | no disponible | no disponible | no disponible | no disponible | `.litertlm` |
| ibm-granite/granite-4.0-micro (base) | 3,4B denso | 128K | 85,45 (8-shot) | Apache 2.0 | safetensors |

La model card menciona la conversión `litert-community/granite-4.1-3b` como referencia para la separación de la tabla de embeddings en iOS, pero no aporta sus especificaciones. No se dispone de datos de otros modelos comparables de 3B on-device en la información proporcionada.

## Limitaciones y advertencias

- El contexto en los ficheros LiteRT-LM es de 4096 tokens, muy inferior a los 128K del modelo base; las tareas que requieran ventanas largas no son viables con esta conversión.
- Solo se han publicado mediciones en GSM8K y un chequeo de 8 preguntas; IFEval-lite no se ejecutó, por lo que el seguimiento de instrucciones y el tool calling no están cuantificados en esta conversión.
- El score GSM8K depende del backend (84 en CPU frente a 90 en GPU para int8) y del protocolo; no es comparable con el 85,45 de IBM.
- La cuantización int4 reduce el tamaño un 41,6 % pero en GPU obtiene 84 frente a 90 del int8; en CPU el int4 es más lento que el int8 en todas las plataformas medidas.
- No se ha medido en iOS y el int8 podría fallar por el límite de 2 GiB por sección; el soporte en dispositivos Apple móviles no está garantizado.
- La model card no enumera los 12 idiomas declarados por IBM ni ofrece evaluación multilingüe; el rendimiento fuera del inglés no está verificado.
- Riesgo de alucinación inherente a modelos de 3B; no se documentan mitigaciones específicas.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de IBM.
- El tiempo hasta el primer token empeora con el grafo GPU-composite en el Galaxy S26, lo que puede afectar a aplicaciones interactivas sensibles a la latencia inicial.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/granite-4.0-micro
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Conversión relacionada: https://huggingface.co/litert-community/granite-4.1-3b
- Script de verificación de calidad: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py
