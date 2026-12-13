# beileng/rewrite4-medium-iq4xs

## Resumen

`rewrite4-medium-iq4xs` es una cuantización GGUF de tipo IQ4_XS del modelo `rewrite4-medium`, un modelo de lenguaje especializado en la reescritura de texto narrativo en chino (novela web) para eliminar el estilo "de IA" y el tono acartonado. Lo desarrolla el usuario beileng y se construye sobre el modelo base `Qwen/Qwen3.8-27B`, del que hereda la arquitectura y los 27.320.697.856 parámetros totales. La versión que nos ocupa pesa 14,4 GB en el repositorio y está pensada para despliegue local con llama.cpp en GPU de consumo con 16 GB de VRAM.

El modelo no está diseñado para crear texto desde cero, sino para recibir un fragmento de novela generado por otro modelo (con una puntuación de probabilidad de "estilo IA" al final de cada frase, opcionalmente `【NA】`) y devolver una reescritura que conserva la trama y los personajes pero con una prosa más natural. El flujo incluye una cadena de pensamiento de edición que diagnostica tópicos, calcos de traducción y problemas de ritmo, seguida del texto reescrito tras las etiquetas think.

La relevancia actual del modelo radica en su especialización: frente a los modelos generalistas, incorpora entrenamiento específico en tres ejes (expresión NSFW, preservación de formato HTML/estado en el frontend y consistencia multilingüe) y una cabeza de decodificación especulativa MTP reentrenada. La licencia es Apache 2.0 y el único idioma declarado es el chino (zh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen/Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion; el autor recomienda configurar el servidor entre 14336 y 16384 tokens y `max_tokens` de 10240 |
| Tipos de cuantizacion | IQ4_XS (esta version); el autor menciona tambien FP8 (W8A8) y NVFP4 v3 como variantes de la familia |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B`, un transformer denso de 27.320.697.856 parametros, y se afina mediante una combinacion de LoRA estratificado con rangos efectivos ajustados por modulo y destilacion KL on-policy. El autor indica que el entrenamiento se realizo sobre el dataset `v15` (publicado como `beileng/rewrite-v15`), orientado a la reescritura de novela web china con cuatro dominios de calibracion.

La innovacion tecnica destacable es la incorporacion de una cabeza de decodificacion especulativa MTP (multi-token prediction) reentrenada, que acelera la inferencia. El autor advierte que el modelo requiere obligatoriamente el archivo `INSTRUCTION.txt` de esta version y que mezclar el prompt de `rewrite3` o prescindir de el degrada notablemente el resultado. Tambien documenta que la generacion debe usar `min_p` (0,06-0,08) con `top_p=1.0`, `top_k` desactivado y `repetition_penalty=1.0`; activar penalizaciones por repeticion o el muestreo nuclear clasico provoca errores gramaticales en chino segun sus pruebas.

## Capacidades

- Reescritura de texto narrativo en chino con eliminacion de estilo "de IA" (tics, calcos, tono acartonado).
- Generacion de una cadena de pensamiento de edicion antes del texto final, con diagnostico por parrafos.
- Preservacion de la trama y de la personalidad de los personajes entre original y reescritura.
- Expresion NSFW especializada (declarada explicitamente por el autor).
- Preservacion sin perdida de barras de estado y etiquetas HTML del frontend (por ejemplo, `<MagicStatus>`).
- Mantenimiento de idioma y dialecto del texto de entrada (consistencia multilingue dentro de una obra en chino).
- Lectura opcional de puntuaciones de probabilidad de estilo IA por frase (`【0.xxx】` o `【NA】`).
- Decodificacion especulativa MTP para acelerar la generacion.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.

## Casos de uso

- Limpieza editorial de novelas web: el modelo recibe capitulos generados por otros LLM y devuelve una version con prosa mas natural, conservando la trama; encaja en un pipeline de publicacion por capitulos.
- Correccion de estilo en produccion literaria asistida: escritores que usan un modelo generalista para el primer borrador y pasan el texto por `rewrite4-medium` para eliminar tics repetitivos antes de la revision humana.
- Traduccion y adaptacion de novelas ligeras: al preservar el idioma y el dialecto de entrada, sirve para pulir traducciones al chino sin perder registros regionales.
- Integracion en herramientas de escritura con frontend HTML: la conservacion de etiquetas y barras de estado permite reescribir el texto sin romper la interfaz de un lector o editor web.
- Despliegue local en estaciones de trabajo con GPU de 16 GB: la cuantizacion IQ4_XS (14,4 GB) permite ejecutar el modelo con llama.cpp en una RTX 4080/4090 o similar, sin depender de la nube.
- Generacion de contenido NSFW controlado para investigacion: el autor lo declara como modelo de investigacion, util para estudiar la calidad de la prosa en generos adultos manteniendo coherencia narrativa.
- Servicio de reescritura por API: con la variante FP8 el autor lo emplea en linea; la version GGUF puede servirse con `llama-server` para integraciones internas.

## Benchmarks y rendimiento

El autor publica una evaluacion propia con la metrica JEV (probabilidad media de estilo IA por frase, menor es mejor) sobre 13 muestras de alta dificultad de distintos generos:

| Configuracion | Tasa de truncamiento | JEV medio | Observaciones |
|---|---|---|---|
| Original (referencia) | No aplica | 0,1692 | 173 frases con JEV >= 0,20; 92 con >= 0,35 |
| `t=0.90, min_p=0.08, top_p=1.0, top_k=-1, rp=1.0` (recomendada) | 0/13 | 0,1045 (-38,2 %) | 54 frases con JEV >= 0,20 (-68,8 %); solapamiento 4-gramas 0,274 |
| `t=0.85, top_p=0.90, top_k=20, rp=1.00` (obsoleta) | 0/12 | 0,1010 | Muestreo nuclear clasico; errores gramaticales en frases de alta entropia |
| `t=0.90, top_p=0.95, rp=1.05` o `rp=1.02` | 0-1/12 | 0,0659-0,1033 | Prohibida: la penalizacion por repeticion rompe la sintaxis |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,4 GB para los pesos IQ4_XS; con contexto de 14336-16384 tokens y cache KV hay que prever margen adicional, por lo que 16 GB de VRAM es el minimo practico segun el autor.
- GPU recomendadas: RTX 4080/4090 (16-24 GB) para la version IQ4_XS; A100/H100 o GPUs de 32-48 GB para la variante FP8 que el autor usa en produccion.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con la cuantizacion IQ4_XS.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), vLLM (con soporte de `min_p` en versiones recientes) y cualquier runtime compatible con GGUF.
- Parametros de inferencia recomendados: `temperature=0.90`, `min_p=0.08`, `top_p=1.0`, `top_k=-1`, `repetition_penalty=1.0`, `max_tokens=10240`.
- Latencia y throughput: no disponibles; el autor solo indica que la cabeza MTP acelera la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| `rewrite4-medium-iq4xs` (este) | 27,3 B denso | No disponible (recomendado 14k-16k) | Reescritura de novela web china, NSFW | Apache 2.0 | GGUF IQ4_XS |
| `rewrite4-medium` FP8 (misma familia) | 27,3 B denso | No disponible | Igual, pesos de produccion | Apache 2.0 | FP8 (W8A8) |
| `rewrite4-flash` (misma familia) | No disponible (3 B activos) | No disponible | Version rapida MoE | No disponible | No disponible |
| `rewrite4-small` (planificado) | 9 B denso (Loop Transformer de SenseTime) | No disponible | Version ligera para 8-12 GB | No disponible | No disponible |

El autor no proporciona comparaciones con modelos de reescritura de terceros; la comparativa disponible se limita a las variantes de su propia familia.

## Limitaciones y advertencias

- Modelo de un solo idioma declarado (chino); su uso en castellano u otros idiomas no esta validado.
- Requiere obligatoriamente el `INSTRUCTION.txt` de esta version; mezclar prompts antiguos o prescindir de el degrada mucho la calidad.
- Sensible a los parametros de muestreo: activar `repetition_penalty`, `presence_penalty` o `frequency_penalty` provoca errores gramaticales y perdida de palabras segun el autor.
- El autor reconoce confusiones ocasionales de referentes en escenas con muchos personajes que cambian de interlocutor rapidamente, por limitaciones del dataset `v15`.
- Riesgo de alucinacion y de alterar detalles de la trama al reescribir; no esta pensado para generar contenido nuevo desde cero.
- Contenido NSFW: requiere moderacion y encaja mal en entornos con politicas de contenido estricto.
- Declarado como modelo de investigacion; el autor prohibe usos ilegales o contrarios a las normas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y las condiciones del autor deben revisarse antes de un despliegue productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v15
- Coleccion de la familia rewrite4-flash: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
