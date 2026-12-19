# Acro748/Qwen4-35B-A3B-Huihui-Multilingual-Langleak-NVFP4-MXFP8-Basalt

## Resumen

Qwen4-35B-A3B-Huihui-Multilingual-Langleak-NVFP4-MXFP8-Basalt es un empaquetado cuantizado en formato Basalt de un modelo derivado de la familia Qwen4-35B-A3B, publicado por el usuario Acro748. Parte de la variante abliterada de huihui-ai (`Huihui-Qwen4-35B-A3B-abliterated`), sobre la que se han fusionado dos LoRA: una de correccion multilingue (solo en `lm_head`) y otra de correccion de fuga de idioma ("langleak-fix", sobre 190 modulos de atencion). El resultado se cuantiza con NVFP4 para los expertos enrutados, MXFP8 en las capas de borde (0-3 y 36-39), Q8_0 en proyecciones densas e int8 en la cabeza de salida.

El modelo es relevante porque combina una arquitectura MoE de 35B parametros totales y 3B activos con un esquema de cuantizacion mixta de 5,25 bits por peso que permite ejecutar el modelo en tarjetas de 16 GiB de VRAM, delegando parte de los expertos a RAM y transmitiendo la tabla n-gram desde disco. Ademas, el pipeline incluye capas de borrador MTP nativas y un drafter DFlash2 para decodificacion especulativa.

La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, aunque la model card no detalla las capacidades de vision mas alla de esa etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (lineal + indexada) y capas MTP nativas |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 65.536 tokens (usado en la suite de calidad); se menciona configuracion `--kv nvfp4 256k` |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, capas 4-35), MXFP8 (capas 0-3 y 36-39), Q8_0 (proyecciones densas y tabla n-gram), int8 (cabeza), E4M3 (hyper-connections) |
| Idiomas soportados | No disponible (la model card indica que el componente langleak-fix elimina fuga de idiomas extranjeros, 0% en pruebas, pero no enumera idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt (un unico fichero `.basalt` de 47,7 GB en el repo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer de mezcla de expertos con 35B parametros totales y 3B activos, atencion hibrida que combina modulos de atencion lineal (`in_proj_qkv/z/a/b/out_proj`) e indexada (`q/k/v/o`), y capas de borrador MTP nativas para decodificacion especulativa. La variante base de huihui-ai aplica un parche de abliteracion en las capas 3-31, que se verifico idempotente byte a byte antes de la fusion.

Sobre esa base se fusionaron dos LoRA: `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (solo sobre `lm_head`, escala 1,0) y `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (PEFT, r=16, alpha=16, escala 1,0, aplicada sobre 190 modulos de atencion). La cuantizacion posterior asigna NVFP4 a los expertos enrutados (32,21 B parametros, 21.139.423.232 B en la seccion `experts`), MXFP8 a las capas de borde y Q8_0 a las proyecciones densas, con un promedio de 5,25 bits por peso. La tabla n-gram (bloques Q8_0 de 32, unos 21,76 GB, aproximadamente la mitad del paquete) se almacena en `gguf` y se transmite en inferencia mediante `ple-io direct` con una cache de filas de 4 MiB, sin residir en VRAM. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Capacidad multimodal declarada por el pipeline `image-text-to-text`, aunque sin detalle de resolucion, tareas o arquitectura de vision en la informacion disponible.
- Soporte de decodificacion especulativa mediante capas MTP nativas y drafter DFlash2.
- Capacidad multilingue mejorada por la LoRA de correccion multilingue y por el componente langleak-fix, que elimina fuga de idiomas extranjeros (0% en pruebas segun el autor).
- Comportamiento "abliterated": el parche de abliteracion en capas 3-31 reduce los rechazos del modelo.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: con un pico de generacion de unos 14,8 GiB en una tarjeta de 16 GiB, el modelo puede ejecutarse en equipos con RTX 4080/4090 o similares, dividiendo expertos entre RAM y GPU y transmitiendo la tabla n-gram desde disco.
- Despliegue multilingue sin fuga de idioma: el componente langleak-fix elimina la mezcla de idiomas en la salida, lo que resulta util en aplicaciones de atencion al cliente o generacion de contenido donde el idioma de respuesta debe ser consistente.
- Generacion de texto sin filtros de rechazo: la abliteracion permite usar el modelo en tareas creativas o de investigacion donde los rechazos sistematicos resultan problematicos, siempre que se asuma la responsabilidad del contenido generado.
- Prototipado de modelos MoE de gran tamano en entornos con VRAM limitada: el formato Basalt con cuantizacion mixta (NVFP4 + MXFP8 + Q8_0) permite evaluar un modelo de 35B en hardware modesto sin perder demasiada fidelidad respecto al BF16 de referencia (KLD media de 0,1524).
- Integracion en pipelines de vision-lenguaje: el pipeline declarado `image-text-to-text` permite experimentar con tareas de descripcion de imagenes o respuesta a preguntas visuales, aunque sin garantias de calidad documentadas.
- Aceleracion de inferencia con decodificacion especulativa: las capas MTP nativas y el drafter DFlash2 permiten reducir la latencia en generacion autoregresiva, especialmente en contextos largos de hasta 65.536 tokens.
- Evaluacion comparativa de tecnicas de cuantizacion: el autor publica metricas KLD, top-1 coincidente y ratio de perplejidad frente al BF16 de referencia, lo que convierte este paquete en una referencia util para estudiar el impacto de NVFP4 y MXFP8 en modelos MoE.

## Benchmarks y rendimiento

La model card incluye una suite de calidad comparando el paquete frente al Qwen4-35B BF16 oficial (`ref_qwen4_35b.safetensors`), con rol assistant, top=256, contexto maximo de 65.536, boot=2000 y `--kv nvfp4 256k`, sobre 417 conversaciones y 205.459 filas.

| Metrica | Valor |
|---|---|
| KLD media | 0,1524 ± 0,0067 |
| KLD mediana | 0,00230 |
| KLD p99.9 | 4,97 |
| KLD maxima | 12,79 |
| Coincidencia top-1 | 89,94% |
| Ratio de perplejidad | 1,1500 |

Como referencia de la misma suite para la linea Heretic: NVFP4 uniforme obtuvo KLD 0,1292 y 91,31% de top-1; MXFP8 en bordes 0-3 y 36-39 obtuvo KLD 0,1271 y 91,34%. El autor advierte que los artefactos del tokenizer provienen del layout raiz oficial de Huihui y difieren de los ficheros del tokenizer de los repos Heretic, por lo que las comparaciones entre repositorios arrastran esa confusion.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pico de generacion de aproximadamente 14,8 GiB en una tarjeta de 16 GiB, con expertos divididos entre RAM y GPU.
- GPU recomendadas: no hay recomendaciones explicitas del autor; por el perfil de memoria, tarjetas de 16 GiB (RTX 4080, RTX 4090, A4000) son el minimo practico documentado. Para mantener todos los expertos en VRAM se necesitarian tarjetas de mayor capacidad, no especificadas.
- Cabe en GPU de consumo: si, en tarjetas de 16 GiB con el esquema de reparto descrito.
- Opciones de despliegue: el paquete usa el formato Basalt y la libreria `basalt`, con `ple-io direct` para la tabla n-gram. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo incorpora capas MTP y drafter DFlash2 para decodificacion especulativa, pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Huihui-Multilingual-Langleak-NVFP4-MXFP8-Basalt | 35B totales / 3B activos | 65.536 tokens | KLD 0,1524; top-1 89,94%; PPL ratio 1,1500 | Apache 2.0 | Hugging Face (10.324 descargas) |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Referencia BF16 de la suite | No disponible | Hugging Face (modelo original) |

No se dispone de datos suficientes para comparar con modelos de otras familias del mismo tamano.

## Limitaciones y advertencias

- El modelo es abliterado: se ha eliminado el mecanismo de rechazo en capas 3-31, lo que aumenta el riesgo de generar contenido inapropiado o sensible sin filtros. No es adecuado para despliegues sin moderacion adicional.
- La cuantizacion NVFP4/MXFP8 introduce degradacion medible: KLD media de 0,1524, coincidencia top-1 del 89,94% y ratio de perplejidad de 1,1500 frente al BF16 de referencia. La cola de la distribucion (p99.9 de 4,97, maximo de 12,79) indica casos concretos con divergencia notable.
- Los artefactos del tokenizer provienen del layout raiz de Huihui y difieren de los de los repos Heretic, lo que invalida comparaciones directas entre repositorios.
- La tabla n-gram ocupa unos 21,76 GB y se transmite desde disco en inferencia; el rendimiento dependera de la velocidad de almacenamiento y del sistema de cache.
- No se enumeran los idiomas soportados; aunque el componente langleak-fix elimina fuga de idiomas en pruebas, no hay garantia documentada de calidad por idioma.
- La capacidad multimodal solo se declara por la etiqueta del pipeline (`image-text-to-text`), sin documentacion de tareas, resolucion o calidad.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las LoRA fusionadas deben verificarse individualmente por si imponen restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Acro748/Qwen4-35B-A3B-Huihui-Multilingual-Langleak-NVFP4-MXFP8-Basalt
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Mirror GGUF de langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
