# GenomeOnc/Qwen4-35B-A3B-ja-DPO-LoRA

## Resumen

Qwen4-35B-A3B-ja-DPO-LoRA es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por GenomeOnc. Su objetivo es corregir un defecto concreto del modelo base: cuando responde en japones, mezcla caracteres chinos simplificados, fragmentos de hangul y vocabulario chino escrito con grafia japonesa (por ejemplo, 化療 en lugar de 化学療法, o 抗吐 en lugar de 制吐). Segun las mediciones del autor, aproximadamente el 30% de las respuestas libres en el dominio medico presentaban este tipo de contaminacion.

El adaptador no modifica el contenido medico ni el estilo de las respuestas: la senal de entrenamiento se limita a la eleccion de palabras. Para cada respuesta del modelo base se construyo un par DPO donde el ejemplo rechazado es la respuesta original y el elegido es la misma respuesta con solo las palabras contaminadas sustituidas por su equivalente correcto en japones. El adaptador ocupa aproximadamente 76 MB y se distribuye bajo licencia Apache 2.0.

El autor publica ademas una version ya fusionada y cuantizada en NVFP4 (GenomeOnc/Qwen4-35B-A3B-ja-DPO-NVFP4-nozh) que incorpora una mascara sobre el `lm_head` para impedir la generacion de caracteres exclusivos del chino simplificado y del hangul. Esta ficha se centra en el adaptador LoRA, que es el artefacto del repositorio referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B con atencion lineal |
| Parametros totales | 35B en el modelo base (no disponible el desglose exacto); adaptador LoRA con 19,17 M de parametros entrenables |
| Parametros activos | No disponible (modelo base MoE, dato no confirmado en la informacion) |
| Longitud de contexto | No disponible (el entrenamiento uso maximo 4.096 tokens) |
| Tipos de cuantizacion | El adaptador se entrena sobre BF16; el autor publica una fusion en NVFP4 |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); la version fusionada se distribuye en NVFP4 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE con atencion lineal. El LoRA tiene rango 16, alpha 32 y dropout 0.05, y se inserta en las proyecciones de la atencion lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`), en las proyecciones de autoatencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y en los expertos compartidos del MoE (`gate_proj`, `up_proj`, `down_proj`). Los expertos individuales y la capa de salida (`lm_head`) no se modifican.

El entrenamiento combina perdida sigmoid DPO (beta 0.1) con SFT sobre los ejemplos elegidos (peso 1.0), durante una epoca, con tasa de aprendizaje 5e-5, batch efectivo de 16 y longitud maxima de 4.096 tokens, sobre TSUBAME 4.0. Los pares se construyeron a partir de 1.915 preguntas medicas en japones (medicina interna, oncologia, farmacologia, hematologia y genomica), con respuestas generadas en modo de razonamiento desactivado (temperaturas 0 y 0.7) y activado. La tabla de sustituciones contiene 2.732 palabras, validada mediante dos revisores IA independientes y revision medica puntual. El conjunto final de pares fue de 1.584 (1.504 de entrenamiento y 80 de validacion, de los cuales 262 en modo de razonamiento activado). Una primera iteracion con dos epocas y peso SFT de 0.2 provoco bucles de repeticion en 3 de 90 respuestas, por lo que se redujo a una epoca y se aumento el peso de SFT.

La version nozh anade una innovacion adicional: pone a cero las filas de 33.187 tokens del `lm_head` que contienen caracteres ausentes en CP932 o exclusivos del chino simplificado, conservando caracteres medicos japoneses como 瘙, 痒 o 痤. La fusion del adaptador sobre NVFP4 se realiza sumando el diferencial B·A·alpha/r directamente a las partes BF16 (no expertos) del modelo cuantizado, sin recalcular la cuantizacion de los expertos.

## Capacidades

- Generacion de texto en japones con reduccion drastica de caracteres chinos simplificados y hangul (0/90 en modo sin razonamiento y 0/30 en modo con razonamiento en el conjunto de evaluacion medico).
- Razonamiento en dos modos: con etiquetas think activadas o desactivadas.
- Conocimiento medico en japones, incluyendo terminologia de oncologia, farmacologia, hematologia y genomica.
- Generacion de codigo a partir de instrucciones en japones (JHumanEval).
- Aritmetica y razonamiento matematico (GSM8K).
- Tool calling y function calling con parsers compatibles con Qwen4.
- Capacidades multilingues heredadas del modelo base (el adaptador solo actua sobre la salida en japones).
- En la version nozh, restriccion total de salida en chino y coreano.

## Casos de uso

- Documentacion clinica en japones: el adaptador elimina la contaminacion de caracteres chinos y hangul en informes y resumenes medicos, lo que reduce el riesgo de errores de lectura en entornos donde el texto se procesa automaticamente o se revisa por personal no especializado en chino.
- Asistentes de consulta medica en japones: el modelo mantiene el rendimiento en el examen nacional de medicina japones (86,2% sin razonamiento, 93,2% con razonamiento) mientras produce texto limpio, adecuado para interfaces de usuario orientadas a profesionales sanitarios.
- Traduccion y localizacion de contenido medico: al eliminar vocabulario chino con grafia japonesa, el texto generado requiere menos revision editorial en flujos de publicacion o traduccion de material clinico.
- Generacion de codigo con instrucciones en japones: el modelo conserva el rendimiento en JHumanEval (84,1%) y soporta tool calling, por lo que puede integrarse en asistentes de programacion para equipos japoneses.
- Procesamiento de lenguaje natural en administracion y legal japoneses: aunque la contaminacion de vocabulario chino persiste en un 15-20% de las respuestas fuera del dominio medico, la eliminacion total de caracteres no japoneses (version nozh) permite usar el modelo en pipelines de documentos oficiales donde la presencia de caracteres extranjeros es inaceptable.
- Evaluacion y reproduccion de investigacion: el repositorio incluye scripts (`scripts/`) para reproducir el entrenamiento y la fusion, lo que permite adaptar la tecnica a otros dominios o idiomas.
- Despliegue en produccion con SGLang: la version NVFP4 fusionada se sirve con SGLang mediante una API compatible con OpenAI, con parsers de razonamiento y tool calling para Qwen4, lo que facilita la integracion en infraestructuras existentes.

## Benchmarks y rendimiento

Resultados del examen nacional de medicina japones (297 preguntas, tasa de acierto, temperatura 0):

| Modelo | Sin razonamiento | Con razonamiento | Sin respuesta por limite de 32K |
|---|---|---|---|
| Modelo base (NVFP4) | 84,6% | 94,8% | 1 |
| DPO (solo adaptador) | 86,4% | 91,6% | 8 |
| DPO + restriccion de salida (nozh) | 86,2% | 93,2% | 5 |

Capacidades generales (sin razonamiento, temperatura 0):

| Modelo | JMMLU | MMLU | GSM8K | JHumanEval | Tool calling (herramienta / coincidencia exacta) |
|---|---|---|---|---|---|
| Modelo base (NVFP4) | 83,0% | 90,0% | 95,2% | 85,4% | 90,6% / 84,4% |
| DPO + restriccion de salida (nozh) | 84,3% | 90,6% | 96,0% | 84,1% | 90,6% / 84,4% |

Reduccion de contaminacion en texto medico libre (30 preguntas no usadas en entrenamiento):

| Modelo | Caracteres chinos/hangul (sin raz.) | Caracteres chinos/hangul (con raz.) | Vocabulario chino con grafia japonesa (sin raz.) | Vocabulario chino con grafia japonesa (con raz.) |
|---|---|---|---|---|
| Modelo base | 29/90 (32%) | 8/30 (27%) | 22/90 | 18/30 |
| Solo restriccion de salida | 0/90 | 0/30 | 23/90 | 11/30 |
| DPO (solo adaptador) | 0/90 | 0/30 | 6/90 | 3/90 |
| DPO + restriccion de salida | 0/90 | 0/30 | 8/90 | 0/30 |

Reduccion de contaminacion en texto no medico (40 preguntas, evaluacion ciega):

| Modelo | Caracteres (sin raz.) | Caracteres (con raz.) | Vocabulario chino (sin raz.) | Vocabulario chino (con raz.) | Cualquier contaminacion (sin raz.) | Cualquier contaminacion (con raz.) |
|---|---|---|---|---|---|---|
| Modelo base | 19/40 | 23/40 | 6/40 | 19/40 | 23/40 (58%) | 32/40 (80%) |
| DPO + restriccion de salida | 0/40 | 0/40 | 6/40 | 8/40 | 6/40 (15%) | 8/40 (20%) |

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 76 MB y se aplica sobre el modelo base Qwen4-35B-A3B en BF16; los requisitos de VRAM dependen del modelo base y de su cuantizacion, no del adaptador.
- La version fusionada NVFP4 requiere una GPU NVIDIA de generacion Blackwell (DGX Spark / GB10, B200, RTX PRO 6000 Blackwell o equivalentes) y ocupa aproximadamente 44 GB de pesos.
- El entrenamiento se realizo en TSUBAME 4.0; no se especifican los requisitos minimos para reentrenar el adaptador.
- Despliegue recomendado: SGLang con soporte para Qwen4, con `--trust-remote-code`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4` y `--speculative-algorithm NEXTN`.
- No se proporcionan datos de latencia ni throughput en la informacion disponible.
- No se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de otros adaptadores DPO para correccion de mezcla de idiomas en la informacion proporcionada. La comparacion mas directa es entre el modelo base y las variantes derivadas:

| Modelo | Parametros | Contexto | Examen medico (sin raz.) | Examen medico (con raz.) | Contaminacion en texto no medico | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (MoE) | No disponible | 84,6% | 94,8% | 58-80% | Apache 2.0 |
| Qwen4-35B-A3B-ja-DPO-LoRA (adaptador) | 35B + 19,17 M | No disponible | 86,4% | 91,6% | No evaluado de forma independiente | Apache 2.0 |
| Qwen4-35B-A3B-ja-DPO-NVFP4-nozh (fusionado) | 35B (MoE) | No disponible | 86,2% | 93,2% | 15-20% | Apache 2.0 |

## Limitaciones y advertencias

- No es un dispositivo medico: los errores factuales del modelo base persisten (el autor cita confusiones de nombres de farmacos, como escribir "degalisib" en lugar de durvalumab). Todo contenido medico debe ser revisado por especialistas.
- En modo de razonamiento activado, el modelo puede alargar excesivamente la cadena de pensamiento: en el examen nacional, los casos sin respuesta por alcanzar el limite de 32K pasaron de 1 a 5.
- La version nozh no puede generar chino ni coreano en absoluto.
- En textos largos no medicos, el vocabulario chino con grafia japonesa persiste en un 15-20% de las respuestas, porque el entrenamiento se limito al dominio medico.
- Los conjuntos de evaluacion son pequenos (30 preguntas medicas, 40 no medicas, 297 del examen nacional) y la validacion del vocabulario la realizaron modelos de IA, no un panel humano.
- La tabla de vocabulario contaminado se construyo a partir de respuestas del modelo base a las mismas preguntas de entrenamiento, lo que puede favorecer al DPO en las metricas medicas.
- El adaptador se entrena sobre una revision concreta del modelo base (849378c8db0d4537b7c6731738147378729d8920); aplicar el adaptador sobre otras revisiones puede degradar los resultados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos del japones medico.

## Enlaces

- Adaptador LoRA: https://huggingface.co/GenomeOnc/Qwen4-35B-A3B-ja-DPO-LoRA
- Version fusionada NVFP4 con restriccion de salida: https://huggingface.co/GenomeOnc/Qwen4-35B-A3B-ja-DPO-NVFP4-nozh
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version NVFP4 del modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
