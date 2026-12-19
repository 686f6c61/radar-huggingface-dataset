# DenizDius/Bilge-9B-Talimat-GGUF

## Resumen

Bilge-9B-Talimat-GGUF es la distribucion en formato GGUF del modelo Bilge-9B-Talimat, un ajuste fino con instrucciones en turco construido sobre Bilge-9B-base, un modelo base publicado por TUBITAK BILGEM. El modelo tiene 9.031.693.312 parametros y esta orientado a conversacion multi-turno, razonamiento y tool calling, con el turco como idioma principal y el ingles como secundario. Lo publica el usuario DenizDius en Hugging Face bajo la licencia bilge-community-1.0.

El repositorio ofrece cuantizaciones GGUF generadas con una matriz de importancia (imatrix) especifica para turco, con mediciones de degradacion frente a BF16 para cada nivel de cuantizacion. Incluye variantes "compat" destinadas a Ollama, LM Studio, Jan y KoboldCpp, que emplean una regla de pre-tokenizacion llama-bpe modificada para preservar los sufijos y apostrofos del turco (por ejemplo, Ankara'da). El modelo usa plantilla ChatML y un modo de razonamiento opcional que se activa anadiendo /think al final del mensaje.

Su relevancia actual radica en que cubre un nicho poco atendido: modelos de ~9B con calidad medida especificamente en turco (TurkishMMLU, INCLUDE-tr, Belebele-tr, ARC-TR, PIQA-TR, GSM8K-TR) y con artefactos listos para ejecutarse en GPUs de consumo de 6 a 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun los tags del repositorio); detalles internos no disponibles |
| Parametros totales | 9.031.693.312 (~9,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor de referencia usado en las instrucciones de ejecucion; no se indica contexto maximo nativo) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y variantes "compat" de cada una) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (etiqueta "other") |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors no incluido en este repo |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de los tags del repositorio, que apuntan a una base de la familia Qwen3. El modelo es un ajuste fino con instrucciones (SFT) sobre Bilge-9B-base de BILGEM-AI, con un tokenizador propio (tipo de pre-tokenizador "bilge") que las versiones antiguas de llama.cpp no reconocen; de ahi las variantes "compat" con regla llama-bpe adaptada. Segun la model card, en 357.000 caracteres de Wikipedia en turco solo el 0,022% de los tokens difiere de la segmentacion oficial con la regla compat, frente al 0,88% de llama-bpe estandar y el 4,5% de qwen2/qwen35.

Los datos de entrenamiento citados en los metadatos incluyen ocho conjuntos: AlicanKiraz0/Turkce-Atlas-Instruct, MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, cisimcik/turkish-chat-max-25k, allenai/tulu-3-sft-mixture, HuggingFaceTB/smoltalk2, barandinho/turkish-reasoning-distilled-sft e ituperceptron/turkish-math-186k. No se indica el numero total de tokens, la composicion exacta ni si hubo RLHF o DPO. El modo de razonamiento (etiquetas think) se activa con /think y, segun el autor, con repeat_penalty=1.0 produce etiquetas limpias en 30 de 32 respuestas y 16 de 16 aciertos en un conjunto de 16 preguntas matematicas.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles con plantilla ChatML.
- Razonamiento paso a paso opcional mediante el modo /think (etiquetas think), desactivado por defecto.
- Tool calling / function calling: la plantilla de chat incluida en cada archivo GGUF incorpora soporte de herramientas.
- Aritmetica y matematicas basicas y de nivel escolar (GSM8K-TR 77,3 en BF16; 16/16 en el test interno de 16 preguntas con repeat_penalty=1.0).
- Comprension lectora y conocimiento en turco (Belebele-tr 75,4; TurkishMMLU 40,3; ARC-TR 73,8; PIQA-TR 74,0 en BF16).
- Seguimiento de instrucciones (IFEval 48,8 en BF16).
- Capacidades multilingues limitadas a turco e ingles; no se declaran otros idiomas.
- No se declaran capacidades de vision, audio ni acceso a internet (el propio modelo indica en sus ejemplos que no tiene acceso a la red).

## Casos de uso

- Atencion al cliente en turco: el modelo gestiona conversaciones multi-turno con 8.192 tokens de contexto y responde en turco natural, incluidos sufijos y apostrofos correctos gracias a la tokenizacion adaptada; adecuado para chatbots de soporte en mercados turcoparlantes.
- Asistentes locales en escritorio con Ollama o LM Studio: las cuantizaciones Q4_K_M (5,53 GB) y Q5_K_M (6,44 GB) caben en GPUs de 8 y 12 GB, lo que permite desplegar un asistente privado sin conexion a internet.
- Automatizacion con tool calling: la plantilla ChatML con soporte de herramientas permite integrar el modelo en agentes que invocan APIs o funciones internas, con el modo /think para tareas que requieren descomposicion en pasos.
- Tutoria educativa y resolucion de problemas matematicos en turco: con GSM8K-TR en torno al 77-78% y buen rendimiento en el test interno de aritmetica, es util para asistencia en deberes y explicaciones paso a paso.
- Procesamiento de textos en turco con sensibilidad a la morfologia: analisis, resumenes y reescritura donde la tokenizacion correcta de sufijos evita errores frecuentes en modelos entrenados principalmente en ingles.
- Evaluacion comparativa de cuantizaciones: el repositorio publica puntuaciones por archivo frente a BF16, lo que permite elegir el nivel de cuantizacion segun la VRAM disponible con una perdida media conocida (de 0,0 a -0,9 puntos porcentuales).
- Razonamiento asistido en entornos con recursos limitados: el modo /think con repeat_penalty=1.0 ofrece trazas de razonamiento utiles para depuracion y para tareas de varios pasos en equipos de consumo.

## Benchmarks y rendimiento

Resultados publicados en la model card por nivel de cuantizacion (porcentaje de acierto):

| Test (preguntas) | BF16 | Q8_0 | Q6_K | Q5_K_M | Q5_K_S | Q4_K_M | Q4_K_S | IQ4_XS |
|---|---|---|---|---|---|---|---|---|
| TurkishMMLU (900) | 40,3 | 40,1 | 39,2 | 38,9 | 38,4 | 39,0 | 38,1 | 42,1 |
| INCLUDE-tr (548) | 55,5 | 55,1 | 55,5 | 54,9 | 55,5 | 56,2 | 56,0 | 56,6 |
| Belebele-tr (900) | 75,4 | 75,6 | 75,2 | 75,0 | 75,1 | 75,6 | 76,0 | 75,3 |
| ARC-TR (1172) | 73,8 | 73,8 | 73,7 | 73,0 | 73,2 | 70,9 | 70,1 | 73,7 |
| PIQA-TR (1838) | 74,0 | 74,3 | 73,8 | 73,4 | 73,6 | 72,3 | 72,5 | 72,6 |
| GSM8K-TR (1319) | 77,3 | 78,7 | 78,2 | 78,1 | 78,2 | 76,8 | 77,4 | 76,2 |
| GSM8K-EN (1319) | 75,1 | 74,5 | 73,8 | 75,4 | 75,3 | 75,0 | 75,0 | 75,2 |
| IFEval (541) | 48,8 | 49,0 | 48,1 | 48,4 | 52,1 | 51,2 | 47,9 | 48,4 |
| Media | 65,0 | 65,1 | 64,7 | 64,6 | 65,2 | 64,6 | 64,1 | 65,0 |

La model card indica tambien la diferencia media frente a BF16 por archivo: IQ4_XS 0,0 ± 0,4; Q4_K_M -0,4 ± 0,3; Q4_K_S -0,9 ± 0,4; Q5_K_M -0,4 ± 0,3; Q5_K_S +0,1 ± 0,3; Q6_K -0,3 ± 0,3; Q8_0 +0,1 ± 0,2.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos) mas ~1,2 GB adicionales para 8.192 tokens de contexto: IQ4_XS 5,00 GB; Q4_K_S 5,27 GB; Q4_K_M 5,53 GB; Q5_K_S 6,29 GB; Q5_K_M 6,44 GB; Q6_K 7,42 GB; Q8_0 9,60 GB.
- GPU recomendadas segun la tabla del autor: 6 GB para IQ4_XS; 8 GB para Q4_K_M o Q4_K_S; 12 GB para Q5_K_M (recomendada) o Q5_K_S; 16 GB para Q6_K; 16 GB o mas para Q8_0.
- Cabe en GPUs de consumo: si, desde tarjetas de 6 GB con IQ4_XS hasta 16 GB con Q8_0; no se indican modelos concretos (RTX 4090, A100, H100) en la informacion disponible.
- Opciones de despliegue: llama.cpp (b13209 o superior), Ollama (0.40.23 o superior), LM Studio (motor 2.87.0 o superior), Jan y KoboldCpp; para estos tres ultimos se recomiendan los archivos "compat".
- Parametros de ejecucion recomendados: temperature=0.6, top_p=0.9, repeat_penalty=1.0. En LM Studio hay que fijar Repeat Penalty a 1.0 manualmente, porque la aplicacion usa 1.1 por defecto y rompe el modo /think.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el propio autor compara la tokenizacion con las reglas llama-bpe estandar y qwen2/qwen35, pero no ofrece resultados de rendimiento de modelos alternativos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bilge-9B-Talimat-GGUF | 9,03B | 8.192 tokens (referencia) | bilge-community-1.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura linguistica restringida a turco e ingles; no se declaran otros idiomas.
- Riesgo de alucinacion: el propio modelo declara no tener acceso a internet y que su conocimiento se limita a los datos de entrenamiento.
- TurkishMMLU en torno al 40% en BF16, lo que indica margen de mejora en conocimiento academico en turco.
- IFEval por debajo del 50% en BF16 (48,8), lo que sugiere seguimiento de instrucciones complejas moderado.
- Restricciones de licencia: bilge-community-1.0 (etiqueta "other"); no se detallan en la informacion disponible las condiciones para uso comercial, por lo que hay que revisar el archivo LICENSE antes de desplegar en produccion.
- Los archivos "compat" no tienen la clave enable_thinking, por lo que LM Studio no activa el razonamiento automaticamente en cada mensaje.
- Repeat Penalty distinto de 1.0 degrada la copia exacta de numeros y rompe las respuestas con /think.
- Actualizacion del 18 de diciembre de 2026: todos los GGUF pasaron a add_bos_token=false; las descargas anteriores a esa fecha deben renovarse para evitar que Ollama duplique el token de inicio.
- El repositorio ocupa 227,8 GB por incluir multiples cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- Modelo base ajustado: https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Banner y repositorio del proyecto: https://github.com/Denizdius/bilge-9b-talimat
- Archivo de sumas de verificacion: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF/blob/main/SHA256SUMS
- Ejemplos de salida: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF/blob/main/examples.md
- Modelfile para Ollama: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF/blob/main/Modelfile
