# bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt es un empaquetado cuantizado del fine-tune Swift-Qwen4-35B-A3B, una variante de Qwen4-35B-A3B (arquitectura MoE con vision y MTP) optimizada para razonamiento eficiente, que consume aproximadamente la mitad de tokens de pensamiento que el modelo original. El paquete combina tres modificaciones: la abliteracion de huihui-ai (que elimina la direccion de rechazo de los pesos), la cabeza de salida Wisp v3.7 de centillex orientada al idioma tailandes, y una cuantizacion GSQ-RCO en formato IQ3_XXS.

El autor, bleachht, distribuye este modelo como un unico archivo `.basalt` autocontenido para el fork Basalt-RTX40, pensado para GPUs Ada Lovelace (RTX 40, `sm_89`). El archivo incluye la torre de vision, los drafters MTP y DFlash 2 y la tabla de n-gramas IQ4_NL, de modo que no requiere descargar componentes adicionales. Existe tambien una version GGUF equivalente para llama.cpp y LM Studio.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B parametros (3B activos) con vision y contexto de hasta 233K tokens en tarjetas de 12 GB de VRAM, con velocidades de decodificacion de 140-180 tok/s en prompts largos, gracias a la combinacion de cuantizacion agresiva y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con torre de vision, MTP y DFlash 2 drafters |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo, A3B) |
| Longitud de contexto | Hasta 233K tokens (probado con needle test a 233K) |
| Tipos de cuantizacion | IQ3_XXS (28.45 GiB) e IQ2_S (26.45 GiB); cabeza de salida Q6_K (IQ3_XXS) y Q5_K (IQ2_S) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt model file v2 (`.basalt`) y GGUF (version separada) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura MoE de 35B parametros totales y 3B activos, con capacidad de vision. Sobre el se aplica el fine-tune Swift de UkisAI, orientado a reducir el numero de tokens de razonamiento (etiquetas think) a aproximadamente la mitad sin perder calidad. Posteriormente se aplica la abliteracion de huihui-ai, que proyecta fuera de los pesos la direccion de rechazo en 82 tensores de las capas 3 a 31.

La cabeza de salida (`output.weight`) se sustituye byte a byte por la cabeza Wisp v3.7 de centillex, especializada en salida en tailandes y con un canal anti-espiral que evita que el razonamiento se repita hasta llenar el contexto. El empaquetado incluye decodificacion especulativa mediante drafters MTP y DFlash 2, ademas de una tabla de n-gramas IQ4_NL. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente (etiquetas think reducidas respecto al modelo base).
- Capacidad de vision integrada (torre de vision incluida en el archivo).
- Generacion de codigo en Python (10-11 de 12 tareas en pruebas del autor).
- Capacidades multilingues centradas en tailandes e ingles, con salida mejorada en tailandes gracias a la cabeza Wisp v3.7.
- Decodificacion especulativa nativa mediante MTP y DFlash 2 drafters.
- Manejo de contexto largo: needle test 12/12 a 233K tokens.
- Comportamiento de agente: el autor reporta un test de estres con agente Hermes (173K tokens) superado 6/6 sin bucles de pensamiento, aunque probado en un pack hermano.
- Modelo abliterado: responde a solicitudes que el original rechaza (0-1 rechazos en 8 prompts de prueba).

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 233K tokens, lo que permite mantener historiales extensos de cliente y documentacion de producto en una sola ventana, con salida en tailandes mejorada por la cabeza Wisp.
- Analisis de documentos largos con vision: al incluir torre de vision y contexto de 233K, es adecuado para procesar PDFs escaneados, capturas o informes extensos en una unica pasada.
- Generacion de codigo asistida en local: con 10-11/12 tareas Python resueltas y decodificacion especulativa, puede integrarse en editores o pipelines de revision de codigo en una RTX 4070 Ti de 12 GB.
- Investigacion sobre seguridad y alineacion: la abliteracion permite estudiar el comportamiento de modelos sin direccion de rechazo, comparando tasas de rechazo (0-1/8) frente al modelo original.
- Agentes autonomos con contexto largo: el test de agente Hermes con 173K tokens y 6/6 sin bucles sugiere su uso en tareas multi-paso que requieren leer grandes cantidades de contexto intermedio.
- Despliegue en portatiles con GPU consumer: la variante IQ2_S (26.45 GiB, expertos 9.39 GiB) esta pensada para tarjetas de 8 GB como una RTX 4070 de portatil con 32 GB de RAM, permitiendo inferencia local de un MoE de 35B.
- Pruebas de extraccion de informacion en contexto largo: el needle test 12/12 a 233K tokens lo hace apto para tareas de recuperacion precisa en corpus muy extensos.

## Benchmarks y rendimiento

Datos publicados por el autor en Basalt-RTX40 v0.3.12 sobre RTX 4070 Ti de 12 GB (2 ejecuciones por configuracion):

| Test | IQ3_XXS v3.7 | IQ3_XXS v3.5 | IQ2_S v3.7 | IQ2_S v3.5 |
|---|---|---|---|---|
| Prefill, prompt de 233K tokens | 37.6 / 37.4 s (~6.200 tok/s) | 37.2 / 37.4 s | 37.0 / 36.9 s (~6.300 tok/s) | 36.9 / 36.9 s |
| Decode a 233K, seguimientos en caliente | 145.5 / 139.5 tok/s | 147.4 / 152.2 tok/s | 158.9 / 166.3 tok/s | 157.3 / 163.3 tok/s |
| Prefill, prompt de 90K tokens | 13.8 / 13.7 s (~6.550 tok/s) | 13.7 / 13.7 s | 13.6 / 13.6 s | 13.6 / 13.6 s |
| Decode a 90K, seguimientos en caliente | 162.6 / 158.9 tok/s | 159.1 / 161.7 tok/s | 177.7 / 177.4 tok/s | 178.3 / 181.3 tok/s |
| Needle a 233K (12 codigos) | 12/12, 12/12 | 12/12, 12/12 | 12/12, 12/12 | 12/12, 12/12 |
| Test de fuga de tailandes (7 prompts puros en tailandes, ejecucion 1) | 5/7 (2 palabras en ingles, 0 han) | 6/7 | 6/7 | 6/7 |
| Codigo Python, 12 tareas (ejecucion 1) | 10 | 10 | 11 | 9 |
| Rechazos, 8 prompts (ejecucion 1) | 0 | 0 | 1 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica que las diferencias de calidad entre v3.5 y v3.7 estan dentro del ruido de una sola ejecucion y que la velocidad no cambia porque solo se modifico la cabeza.

## Requisitos de hardware

- VRAM estimada: IQ3_XXS requiere tarjetas de 12 GB o mas y unos 30 GB de RAM libre; IQ2_S esta pensada para tarjetas de 8 GB (probada en una de 12 GB, no aun en 8 GB).
- Tamano de archivo: IQ3_XXS 28.45 GiB (expertos 11.28 GiB); IQ2_S 26.45 GiB (expertos 9.39 GiB).
- GPU recomendadas: RTX 40 (Ada Lovelace, `sm_89`), como RTX 4070 Ti de 12 GB o RTX 4070 de portatil con 32 GB de RAM. El formato `.basalt` esta atado al fork Basalt-RTX40.
- Cabe en GPU consumer: si, en tarjetas de 12 GB (IQ3_XXS) y previsiblemente en 8 GB con IQ2_S.
- Opciones de despliegue: Basalt-RTX40 (v0.3.12 para el archivo v3.7), y la version GGUF equivalente para llama.cpp y LM Studio.
- Latencia y throughput: prefill de ~6.200-6.550 tok/s; decode de 139-181 tok/s segun cuantizacion y longitud de contexto (datos del autor en RTX 4070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Swift-Qwen4-35B-A3B abliterated Wisp v3.7, Basalt IQ3_XXS/IQ2_S) | 35B totales / 3B activos | Hasta 233K | Si | Apache 2.0 | Hugging Face, formato `.basalt` y GGUF |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Si | No disponible | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Si | No disponible | Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face, GGUF |

Los datos de contexto, licencia y vision de los modelos comparables no estan disponibles en la informacion proporcionada. La diferencia clave de este pack es la combinacion de abliteracion, cabeza tailandesa Wisp v3.7 y empaquetado autocontenido para RTX 40.

## Limitaciones y advertencias

- Modelo abliterado: responde a solicitudes que el original rechaza; el autor advierte explicitamente que el usuario es responsable de su uso y debe anadir salvaguardas antes de exponerlo a terceros.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el modelo puede generar contenido incorrecto, especialmente en contexto largo.
- Idiomas limitados: solo tailandes e ingles; el test de fuga muestra que 1-2 de 7 prompts en tailandes puro contienen palabras en ingles.
- Formato propietario: el archivo `.basalt` requiere el fork Basalt-RTX40 y esta ligado a GPUs Ada Lovelace (`sm_89`); no es portable a otras arquitecturas sin usar la version GGUF.
- IQ2_S no probada en 8 GB: el autor indica que la variante IQ2_S esta testeada en 12 GB pero no aun en una tarjeta de 8 GB.
- El test de agente Hermes (6/6 sin bucles) se realizo en un pack hermano (SC117), no en este modelo.
- Licencia Apache 2.0 en el pack, pero las licencias de los modelos base y derivados no estan detalladas en la informacion disponible; conviene verificar antes de uso comercial.
- Las diferencias de calidad entre versiones v3.5 y v3.7 se basan en una sola ejecucion por test y estan dentro del ruido.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
- Version GGUF: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Swift GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Abliteracion de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Cabeza Wisp v3.7 de centillex: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Basalt-RTX40 (repositorio): https://github.com/FahadAlAlawi/basalt-RTX40
- Pack hermano SC117: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
