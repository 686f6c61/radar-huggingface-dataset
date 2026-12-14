# litert-community/granite-4.0-micro

## Resumen

`litert-community/granite-4.0-micro` es la conversión al formato LiteRT-LM (`.litertlm`) del modelo IBM Granite-4.0-Micro, un transformer denso decoder-only de 3.402.836.480 parámetros orientado a instrucciones, asistentes y agentes que usan herramientas. La conversión la mantiene la comunidad litert-community para ejecutar el modelo en el runtime LiteRT-LM de Google, pensado para inferencia on-device y en el borde (móviles Android, Apple Silicon, etc.).

El modelo base de IBM tiene 40 capas, hidden size 2560, 40 cabezas de atención con 8 cabezas KV (GQA), vocabulario de 100.352 tokens con embeddings atados y una ventana de contexto original de 128K tokens; en estos ficheros LiteRT-LM el contexto está limitado a 4096 tokens. IBM declara soporte para doce idiomas, desde inglés hasta chino.

La relevancia de esta conversión es práctica: ofrece dos ficheros cuantizados (int8 de 3,77 GB e int4 de 2,20 GB) con grafo GPU-composite, medidos en Mac M4 Max, Galaxy S26 y Pixel 8a, con resultados de GSM8K (n=100) de 84-90 puntos según configuración, lo que permite ejecutar un modelo de 3B con calidad razonable de razonamiento directamente en dispositivos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (GQA, RoPE, SwiGLU, RMSNorm); 40 capas, hidden size 2560, 40 cabezas de atención y 8 cabezas KV |
| Parametros totales | 3.402.836.480 |
| Parametros activos | No aplica (modelo denso, sin expertos) |
| Longitud de contexto | 128K en el modelo IBM original; 4096 tokens en los ficheros LiteRT-LM |
| Tipos de cuantizacion | int8 dynamic en lineales con activaciones float (3,77 GB); int4 blockwise-32 + OCTAV en lineales con embedding int8 (2,20 GB); referencia bf16 en transformers |
| Idiomas soportados | 12 idiomas declarados por IBM (de inglés a chino); la model card de la conversión no detalla la lista |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors en `ibm-granite/granite-4.0-micro` |

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only con atención por grupos de consultas (GQA), codificación posicional rotatoria (RoPE), activación SwiGLU y normalización RMSNorm. Cuenta con 40 capas, dimensión oculta de 2560, 40 cabezas de atención y 8 cabezas KV, vocabulario de 100.352 tokens con embeddings atados y un total de 3.402.836.480 parámetros. IBM lo publica bajo la clase hybrid-MoE con 40 capas de atención y sin expertos; la conversión lo reescribe a la clase Granite estándar antes de exportar, sin cambiar los pesos.

Granite-4.0-Micro es un ajuste fino de instrucciones derivado de Granite-4.0-Micro-Base, con mejoras en seguimiento de instrucciones y tool calling según IBM. La model card de la conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. En la conversión LiteRT-LM se aplican dos recetas de cuantización: int8 dinámico en capas lineales con activaciones float y tabla de embeddings en sección separada, e int4 blockwise-32 con OCTAV en lineales y embedding int8; ambos ficheros incluyen grafo GPU-composite y tabla de embeddings aislada en una sección de 265.343.328 bytes.

## Capacidades

- Generación de texto y razonamiento paso a paso (la evaluación de GSM8K usa instrucción de razonamiento paso a paso).
- Seguimiento de instrucciones y tool calling, según la descripción de IBM del modelo base.
- Uso en asistentes y agentes que invocan herramientas.
- Capacidad multilingüe declarada por IBM para 12 idiomas.
- Ejecución on-device en CPU y GPU mediante LiteRT-LM (acelerador OpenCL en Android; Metal en Mac).
- Conversaciones multi-turno verificadas en CPU y GPU (pruebas de tres turnos en la model card).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes on-device en Android: el fichero int4 (2,20 GB) se ejecuta en GPU OpenCL en Pixel 8a y Galaxy S26; en Galaxy S26 completa 1024 tokens de prefill más 256 de decodificación en 16,70 s, adecuado para asistentes locales sin conexión.
- Extracción de datos estructurados en el dispositivo: la model card muestra el ejemplo de extraer fechas de un texto; con 4096 tokens de contexto y tool calling puede alimentar formularios o pipelines locales de extracción.
- Agentes con herramientas en el borde: el ajuste de IBM mejora el tool calling, lo que permite construir agentes que consulten APIs locales o del sistema desde el propio dispositivo.
- Automatización de tareas de razonamiento matemático ligero: con 84-90 puntos en GSM8K (n=100) en las versiones cuantizadas, es viable para cálculo guiado y verificación de operaciones en aplicaciones educativas o financieras básicas.
- Prototipado en Mac con Apple Silicon: el fichero int4 en GPU M4 Max completa el workload de referencia en 3,04 s, útil para desarrollo y pruebas locales antes de desplegar en móvil.
- Atención al cliente o FAQ multilingüe en dispositivos empotrados: los 12 idiomas declarados y la ventana de 4096 tokens permiten conversaciones multi-turno con contexto moderado en terminales sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: los datos de precisión y latencia por backend (int8 vs int4, CPU vs GPU) permiten elegir el fichero según el hardware objetivo en un pipeline de despliegue.

## Benchmarks y rendimiento

GSM8K (preguntas de test 0-99, instrucción paso a paso, greedy, máximo 1024 tokens de salida, proceso nuevo por pregunta, litert-lm 0.18.0):

| Configuración | GSM8K (n=100) |
|---|---|
| bf16 referencia (transformers, MPS) | 86 |
| int8, litert-lm CPU | 84 |
| int8, litert-lm Mac GPU | 90 |
| int4, litert-lm Mac GPU | 84 |

Tiempo para 1024 tokens de prefill más 256 decodificados con contexto 2048 (segundos):

| Configuración | Mac M4 Max | Galaxy S26 | Pixel 8a |
|---|---|---|---|
| int4 GPU | 3,04 | 16,70 | 47,92 |
| int8 GPU | 3,61 | 21,83 | no disponible |
| int8 CPU | 17,30 | 42,25 | 157,45 |
| int4 CPU | 20,84 | 46,03 | 167,05 |

La model card advierte que los resultados solo son comparables dentro de esta tabla y no con el 85,45 de IBM (protocolo 8-shot distinto). IFEval-lite no se ejecutó. En la comprobación de corrección de 8 preguntas, tanto int8 como int4 obtuvieron 8/8 en CPU y GPU, igual que bf16 en transformers.

## Requisitos de hardware

- VRAM/almacenamiento: fichero int8 de 3,77 GB e int4 de 2,20 GB; la sección de embeddings ocupa 265.343.328 bytes en ambos.
- GPU probadas: Apple M4 Max (Metal), Galaxy S26 (OpenCL) y Pixel 8a (OpenCL); el grafo GPU-composite reduce el tiempo un 17 % (int4) y un 16 % (int8) en Mac GPU y un 13 % (int4) en Galaxy S26 GPU frente a los ficheros de 2026-10-13, con mayor tiempo hasta el primer token.
- Consumer GPU: cabe en dispositivos móviles de gama alta (Pixel 8a, Galaxy S26) y en Apple Silicon; no hay datos publicados para GPU de escritorio tipo RTX 4090, A100 o H100.
- iOS: no medido; la sección principal del fichero int8 supera los 2 GiB, lo que según la model card es problemático en iOS.
- Despliegue: runtime LiteRT-LM (`litert-lm run`), con API Python y binario Android; probado con litert-lm 0.18.0.
- Latencia y throughput: ver tabla de tiempos arriba; int4 es más rápido en GPU y int8 más rápido en CPU en todas las plataformas medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (n=100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.0-micro (LiteRT-LM, int4/int8) | 3,40B | 4096 (128K en el original) | 84-90 | Apache 2.0 | Hugging Face (litert-community) |
| granite-4.1-3b (LiteRT-LM) | no disponible | no disponible | no disponible | no disponible | Hugging Face (litert-community) |
| ibm-granite/granite-4.0-micro (base) | 3,40B | 128K | 85,45 (8-shot, protocolo IBM) | Apache 2.0 | Hugging Face (IBM) |

No se dispone de datos de benchmarks de granite-4.1-3b ni de otros modelos comparables en la información proporcionada; la comparación con el modelo base solo es válida cualitativamente porque los protocolos de evaluación difieren.

## Limitaciones y advertencias

- La ventana de contexto en los ficheros LiteRT-LM está recortada a 4096 tokens frente a los 128K del modelo IBM original; no sirve para tareas que requieran contexto largo.
- La cuantización int4 pierde precisión: 84 en GSM8K frente a 86 de bf16; el int8 en CPU también baja a 84.
- Riesgo de alucinación inherente a un modelo de 3B; no hay datos de evaluación de factualidad en la información disponible.
- Sesgos conocidos: no documentados en la model card; IBM declara 12 idiomas pero no se detalla el rendimiento por idioma.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de atribución.
- No medido en iOS; el fichero int8 puede no cargar en dispositivos Apple móviles por el tamaño de su sección principal.
- IFEval-lite no se ejecutó; el seguimiento de instrucciones no está cuantificado en esta conversión.
- Los datos de rendimiento dependen del runtime litert-lm 0.18.0 y de los dispositivos concretos probados; no hay garantías para otros hardware.
- La model card advierte que los resultados solo son comparables dentro de su tabla y no con los benchmarks oficiales de IBM.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/granite-4.0-micro
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Conversión granite-4.1-3b (referencia de la sección de embeddings): https://huggingface.co/litert-community/granite-4.1-3b
- Script de verificación de calidad: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py
