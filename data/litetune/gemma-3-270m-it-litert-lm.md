# litetune/gemma-3-270m-it-litert-lm

## Resumen

`litetune/gemma-3-270m-it-litert-lm` es una conversion del modelo `google/gemma-3-270m-it` de Google a formato LiteRT-LM 0.21.0, preparada por litetune para ejecucion en dispositivo (on-device) en CPU y GPU. El modelo original es la variante instruction-tuned de 270 millones de parametros de la familia Gemma 3, con una ventana de contexto de 32.000 tokens y capacidad solo de texto.

La relevancia de este repositorio es practica: ofrece dos bundles `.litertlm` listos para usar en LiteRT-LM, el runtime de Google para despliegue en Android, iOS, web y Flutter, sin necesidad de convertir el modelo uno mismo. El autor reporta que la conversion y cuantizacion no producen cambios claros de precision frente al original en una prueba de clasificacion de emociones con 1.000 frases, lo que permite usar el bundle como sustituto directo del checkpoint de Hugging Face en entornos LiteRT-LM.

El repositorio no aporta mejoras de capacidad respecto al modelo base: su valor esta en la portabilidad y en la verificacion cuantitativa del proceso de conversion, no en un rendimiento superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura de Gemma 3; no se detalla en la model card) |
| Parametros totales | 270 millones (modelo base `google/gemma-3-270m-it`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens |
| Tipos de cuantizacion | `fp32` (float32, sin receta) y `fp16` (receta `weight_only_wf16_afp32`) |
| Idiomas soportados | No disponible en la model card |
| Licencia | Gemma Terms of Use (con restricciones de la seccion 3.2 y Gemma Prohibited Use Policy) |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM, con chat template incluido) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-3-270m-it` es un transformer decoder-only de 270 millones de parametros, en la variante instruction-tuned de la familia Gemma 3 de Google, con ventana de contexto de 32.000 tokens y procesamiento exclusivamente de texto. La model card de este repositorio no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo etapas de RLHF o DPO; toda esa informacion corresponde al modelo base y no se reproduce aqui.

La innovacion relevante de este repositorio es el pipeline de conversion: litetune 0.13.2 ejecuta `litetune convert litertlm` sobre la revision `ac82b4e8` de `google/gemma-3-270m-it` y produce dos bundles, uno en float32 (1.751.897.568 bytes) y otro con cuantizacion solo de pesos a float16 y activaciones en float32 (880.448.992 bytes). El bundle incluye el chat template y el runtime LiteRT-LM lo aplica automaticamente. La verificacion previa midio que el runtime y el modelo original renderizan los mismos tokens de prompt y que las respuestas no estan vacias, repetidas ni contienen tokens especiales.

## Capacidades

- Generacion de texto en modo instruccion, con chat template embebido en el bundle.
- Razonamiento y generacion basica de codigo y matematicas, limitados por el tamano de 270 millones de parametros.
- Clasificacion de texto con respuestas restringidas a una lista de etiquetas, como demuestra la prueba con las seis emociones de `dair-ai/emotion`.
- Ejecucion en dispositivo en CPU y GPU mediante LiteRT-LM 0.21.0.
- Ventana de contexto de 32.000 tokens para conversaciones multi-turno o entradas largas.
- Capacidades reportadas en la model card: sin tool calling, sin agentes, sin vision y sin audio; no se indica soporte multilingue.

## Casos de uso

- Clasificacion de texto en movil: el bundle `fp16` de 880 MB permite etiquetar frases en el dispositivo con una instruccion que restringe la salida a un conjunto fijo de categorias, evitando el envio de datos a un servidor.
- Asistentes embebidos en aplicaciones Android, iOS o Flutter: LiteRT-LM ofrece integracion especifica para estas plataformas, y el chat template incluido en el bundle simplifica la gestion de conversaciones cortas.
- Procesamiento offline en dispositivos sin conectividad: un modelo de 270 millones de parametros en float16 ocupa menos de 1 GB, por lo que cabe en telefonos y portatiles modestos sin depender de la nube.
- Generacion de texto auxiliar en aplicaciones web: el runtime LiteRT-LM tiene soporte web, lo que permite autocompletado, resumenes cortos o reescritura de frases en el navegador.
- Filtrado y moderacion local: la ventana de 32.000 tokens permite analizar documentos o hilos completos y devolver una etiqueta de categoria sin exponer el contenido.
- Prototipado de pipelines on-device con litetune: el flujo `pip install litetune`, fine-tuning y `litetune verify` permite ajustar el modelo con datos propios y medir el bundle resultante antes de publicarlo.
- Pruebas de regresion de conversion: el otro procedimiento de `litetune verify` sirve para validar que futuras conversiones o cuantizaciones no alteran las respuestas del modelo de forma estadisticamente significativa.

## Benchmarks y rendimiento

La model card solo publica una prueba de verificacion de conversion: clasificacion de 1.000 frases de `dair-ai/emotion` en seis emociones (sadness, joy, love, anger, fear, surprise), contando como acierto solo la palabra exacta esperada.

| Modelo | Precision CPU | Cambio vs. original (CPU) | Precision GPU | Cambio vs. original (GPU) |
|---|---|---|---|---|
| Original (`google/gemma-3-270m-it`, float32) | 27,0 % | — | 27,0 % | — |
| `fp32/` | 27,0 % | sin diferencia clara | 27,0 % | sin diferencia clara |
| `fp16/` | 27,0 % | sin diferencia clara | 27,0 % | sin diferencia clara |

Los intervalos de confianza al 95 % de la diferencia (original menos fichero) son `+0,0000 [-0,0038, +0,0038]` en los cuatro casos, por lo que ninguno excluye el cero. El autor indica explicitamente que esta prueba solo comprueba si la conversion cambio las respuestas del modelo, y que la precision absoluta del 27,0 % sobre seis clases es baja. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el bundle `fp16` ocupa 880.448.992 bytes (aproximadamente 880 MB) y el `fp32` 1.751.897.568 bytes (aproximadamente 1,75 GB); el modelo original en float32 en Transformers necesita espacio adicional equivalente a sus 270 millones de parametros.
- GPU recomendadas: no se indican modelos concretos; el autor solo confirma pruebas en la CPU y la GPU de un Apple M5 Pro con LiteRT-LM 0.21.0.
- Compatibilidad con GPU de consumo: el tamano de aproximadamente 880 MB en `fp16` es compatible con GPU de consumo y con telefono movil, aunque no hay mediciones especificas en tarjetas como RTX 4090 ni en aceleradores de movil.
- Opciones de despliegue: LiteRT-LM 0.21.0 (`pip install litert-lm==0.21.0`) con backend CPU o GPU; el repositorio no incluye formato GGUF, safetensors ni plantillas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card no publica tiempos por token ni peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| `litetune/gemma-3-270m-it-litert-lm` | 270 M | 32.000 tokens | `.litertlm` (fp32, fp16) | Gemma Terms of Use | Conversion verificada para LiteRT-LM 0.21.0 |
| `google/gemma-3-270m-it` | 270 M | 32.000 tokens | Safetensors | Gemma Terms of Use | Checkpoint original en Transformers |
| Otros modelos de ~270 M on-device | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

La model card no compara el modelo con alternativas de la misma categoria; la unica referencia es el propio modelo base, con resultados identicos en la prueba de conversion.

## Limitaciones y advertencias

- La precision de 27,0 % en la tarea de seis emociones indica una calidad baja para clasificacion con etiquetas arbitrarias; conviene validar cualquier tarea antes de desplegar.
- El modelo es un conversion, no un entrenamiento nuevo: hereda todas las limitaciones, sesgos y riesgos de alucinacion de `google/gemma-3-270m-it` en su revision `ac82b4e8`.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni evaluaciones de seguridad en la model card.
- El contexto es amplio (32.000 tokens) pero el tamano de 270 millones de parametros limita la calidad del razonamiento en entradas largas.
- La licencia es Gemma Terms of Use, con restricciones de uso de la seccion 3.2 y la Gemma Prohibited Use Policy; no es una licencia de codigo abierto permisiva y hay que revisar la policy antes de uso comercial.
- El despliegue esta atado a LiteRT-LM 0.21.0; el repositorio no ofrece pesos en formatos alternativos, lo que dificulta el uso fuera de ese runtime.
- El autor solo verifico en Apple M5 Pro; no hay datos de rendimiento ni de precision en dispositivos Android, iOS, web o en GPU de escritorio.
- Las pruebas de calidad miden coincidencia exacta de una palabra, por lo que los intervalos de confianza son amplios (mas o menos 0,0038 en proporciones) y no detectarian cambios pequenos de precision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litetune/gemma-3-270m-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Ficha del modelo en litetune.dev: https://litetune.dev/models/gemma-3-270m
- Sitio de litetune: https://litetune.dev
- Repositorio de litetune en GitHub: https://github.com/DenisovAV/litetune
- Guia para usar los ficheros en una app: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Metodologia de verificacion: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited_use_policy
- Dataset de la prueba de calidad: `dair-ai/emotion`
