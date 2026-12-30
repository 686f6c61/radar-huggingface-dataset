# Lampadina17/gemma-4-E4B-it-npu-hub-int4-cw-ov

## Resumen

`Lampadina17/gemma-4-E4B-it-npu-hub-int4-cw-ov` es una conversión no oficial de `google/gemma-4-E4B-it` a formato OpenVINO, con el modelo de lenguaje cuantizado en INT4 simétrico channel-wise para ejecutarse en la NPU de los procesadores Intel Core Ultra. La publica el usuario Lampadina17 como pieza del proyecto NPU-Hub, una aplicación propia que expone una interfaz de chat y API compatibles con Ollama y OpenAI.

El modelo está pensado exclusivamente para NPU-Hub: es una conversión directa sin ajuste fino, en la que solo se comprime el modelo de lenguaje mediante `nncf.compress_weights` 3.5.0 sobre la versión fp16 de OpenVINO de gemma-4-E4B-it, mientras que el resto de componentes se toman sin cambios de `OpenVINO/gemma-4-E4B-it-int4-ov`. Su relevancia es acotada: permite ejecutar localmente un modelo de la familia Gemma 4 en el motor neuronal integrado de un Core Ultra, con un rendimiento medido de entre 8 y 14 tokens por segundo.

La ficha se elabora a partir de la información disponible en Hugging Face y la model card; los datos que esta no recoge se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: google/gemma-4-E4B-it; conversión en formato OpenVINO) |
| Parametros totales | No disponible (denominación E4B del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma nominal; en las pruebas se usaron combinaciones de MAX_PROMPT_LEN + MIN_RESPONSE_LEN de hasta 8192 + 2048 (esta última con fallo del compilador NPU) |
| Tipos de cuantizacion | INT4 simétrico channel-wise (INT4_SYM, group size -1, ratio 1.0) en el modelo de lenguaje; el resto de componentes proviene del paquete int4 de OpenVINO |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (IR) |
| Tamaño del repositorio | 6,4 GB |
| Modelo base | google/gemma-4-E4B-it |
| Versión de runtime probada | OpenVINO GenAI 2027.0.0.0.dev20261222 (build nightly) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base en la documentación disponible. La model card únicamente describe el proceso de conversión: se parte de `OpenVINO/gemma-4-E4B-it-fp16-ov` y se aplica `nncf.compress_weights` 3.5.0 en modo INT4_SYM con group size -1 (channel-wise) y ratio 1.0 sobre el modelo de lenguaje, sin datos de calibración. Los demás componentes (incluido el codificador de visión) se heredan sin modificar de `OpenVINO/gemma-4-E4B-it-int4-ov`.

No hubo ajuste fino ni cambios en los pesos más allá de la cuantización. El autor indica que la configuración replica la empleada por Intel en `OpenVINO/gemma-4-E2B-it-int4-cw-ov`, aplicada aquí al modelo E4B de mayor tamaño. El codificador de audio del modelo base no está incluido en esta conversión.

## Capacidades

- Generación de texto y conversación multi-turno en modo instruct (`-it`).
- Cuantización optimizada para inferencia en NPU de Intel Core Ultra mediante OpenVINO.
- Exposición mediante API compatible con Ollama y con OpenAI a través de NPU-Hub, además de página de chat.
- Encoder de visión presumiblemente incluido (heredado del paquete int4 de OpenVINO), pero no probado según el autor.
- Encoder de audio no incluido.
- Capacidades de razonamiento, código, matemáticas, tool calling y agentes: no detalladas en la información disponible.

## Casos de uso

- Asistente conversacional local en portátiles Core Ultra: ejecutar gemma-4-E4B-it sobre la NPU libera la GPU y la CPU para otras tareas, con latencia de 8-14 tokens/s en prompts cortos y un consumo energético menor que la inferencia en CPU.
- Chat privado sin conexión: NPU-Hub ofrece una página de chat local y API compatible con OpenAI, lo que permite integrar el modelo en clientes existentes sin enviar datos a la nube.
- Backend compatible con Ollama para herramientas de desarrollo: el servidor de NPU-Hub expone una API compatible con Ollama, de modo que scripts y aplicaciones ya configurados para Ollama pueden apuntar a este modelo sin cambios de código.
- Asistente embebido en aplicaciones de escritorio: la API compatible con OpenAI permite sustituir llamadas a un proveedor remoto por el modelo local en prototipos y herramientas internas.
- Evaluación de cuantización INT4 channel-wise en NPU: útil para investigadores que quieran medir el impacto de INT4_SYM sin calibración sobre el modelo E4B en hardware Intel, comparándolo con las variantes fp16 e int4 de OpenVINO.
- Procesamiento de prompts medianos en local: con MAX_PROMPT_LEN de 3072 a 6144 tokens se mantiene un rendimiento de 12-14 tokens/s, adecuado para resúmenes o extracción de información de documentos cortos en un portátil.
- Pruebas de integración con el stack OpenVINO GenAI: el repositorio sirve como referencia para validar builds nightly del runtime y el compilador de NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que la calidad se comprobó solo con unas pocas preguntas.

Sí se publican mediciones de velocidad en un Core Ultra 7 258V con Ubuntu 24.04:

| MAX_PROMPT_LEN + MIN_RESPONSE_LEN | Resultado |
|---|---|
| 3072 + 1024 | Aproximadamente 14 tokens por segundo |
| 6144 + 2048 | Aproximadamente 12 tokens por segundo |
| 6144 + 6144 | Aproximadamente 8 tokens por segundo |
| 7168 + 512 | Falla el compilador de NPU |
| 7168 + 1024 | Falla el compilador de NPU |
| 8192 + 2048 | Falla el compilador de NPU |

Las velocidades corresponden a prompts cortos; con prompts largos el rendimiento es menor. La carga del modelo tarda entre medio minuto y un minuto porque el compilador de la NPU procesa el grafo.

## Requisitos de hardware

- Procesador Intel Core Ultra con NPU (las pruebas se realizaron en un Core Ultra 7 258V).
- Repositorio de 6,4 GB en disco; la NPU debe soportar la compilación del grafo con la configuración indicada.
- No cabe en GPU de consumo convencional en este formato: los pesos están empaquetados para NPU vía OpenVINO, no en GGUF ni safetensors estándar.
- Despliegue únicamente mediante NPU-Hub (repositorio GitHub del autor), que ofrece servidor con API compatible con Ollama y OpenAI.
- Runtime requerido: OpenVINO GenAI 2027.0.0.0.dev20261222 (build nightly); no se garantiza compatibilidad con otras versiones.
- Latencia y throughput medidos: 14 tokens/s con 3072 + 1024, 12 tokens/s con 6144 + 2048, 8 tokens/s con 6144 + 6144; carga del modelo entre 30 y 60 segundos.
- Límite práctico del compilador: configuraciones con 7168 o 8192 tokens de prompt fallan en compilación.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Licencia | Uso previsto |
|---|---|---|---|---|
| `Lampadina17/gemma-4-E4B-it-npu-hub-int4-cw-ov` | OpenVINO | INT4_SYM channel-wise | Apache 2.0 | NPU-Hub sobre NPU Intel |
| `OpenVINO/gemma-4-E4B-it-fp16-ov` | OpenVINO | FP16 | Apache 2.0 | Base de la conversión; mayor precisión, mayor peso |
| `OpenVINO/gemma-4-E4B-it-int4-ov` | OpenVINO | INT4 | Apache 2.0 | Paquete int4 oficial de Intel; fuente de los componentes no comprimidos |
| `OpenVINO/gemma-4-E2B-it-int4-cw-ov` | OpenVINO | INT4 channel-wise | Apache 2.0 | Referencia de configuración para el modelo E2B, más pequeño |

No hay datos de rendimiento comparativo entre estas variantes en la información disponible.

## Limitaciones y advertencias

- Conversión no oficial de la comunidad; no está afiliada a Google ni a Intel.
- Diseñada exclusivamente para NPU-Hub: aunque los ficheros están en formato OpenVINO estándar, el autor no da soporte a otros usos.
- Solo se ha probado generación de texto; el codificador de visión está incluido pero no verificado y el de audio no está incluido.
- La calidad no se ha evaluado con benchmarks, únicamente con unas pocas preguntas.
- Las pruebas de rendimiento se hicieron en una sola máquina (Core Ultra 7 258V, Ubuntu 24.04); el comportamiento en otros procesadores Core Ultra y sistemas operativos es desconocido.
- El compilador de NPU falla con configuraciones de prompt de 7168 y 8192 tokens, lo que limita el contexto utilizable en la práctica.
- Dependencia de un build nightly de OpenVINO GenAI, con riesgo de incompatibilidad en versiones estables.
- Al ser INT4 simétrico sin calibración, es esperable degradación de precisión frente a fp16, aunque no cuantificada en la documentación.
- Riesgo de alucinación y sesgos del modelo base: no se documentan en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lampadina17/gemma-4-E4B-it-npu-hub-int4-cw-ov
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio NPU-Hub: https://github.com/Lampadina17/NPU-Hub
- Referencia de configuración: https://huggingface.co/OpenVINO/gemma-4-E2B-it-int4-cw-ov
- Variante fp16 de partida: https://huggingface.co/OpenVINO/gemma-4-E4B-it-fp16-ov
- Variante int4 oficial: https://huggingface.co/OpenVINO/gemma-4-E4B-it-int4-ov
