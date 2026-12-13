# k3dani/Qwen4-35B-A3B-hu-LoRA

## Resumen

Qwen4-35B-A3B-hu-LoRA es un adaptador LoRA en húngaro para el modelo base Qwen/Qwen4-35B-A3B-FP8, desarrollado por el equipo independiente k3dani. No es un lanzamiento oficial de Qwen ni cuenta con su respaldo. El adaptador está pensado para servir húngaro junto al modelo base sin modificar en una misma instancia de vLLM, para aplicarlo a otra cuantización o para entrenar sobre él.

El adaptador tiene rango 64, alfa 128 y afecta a 310 módulos. Se entrenó sobre el checkpoint FP8 directamente, con 22.976 filas de entrenamiento (texto corrido en húngaro, ejemplos de chat filtrados y llamadas a herramientas), 17,9 millones de tokens y una sola época, en una única GB10. El objetivo principal es mejorar la calidad del húngaro y reducir la aparición de tokens en chino que el modelo base produce en tareas de escritura y respuesta cerrada.

La relevancia actual del adaptador es doble: por un lado, demuestra un flujo de trabajo de ajuste fino eficiente sobre un modelo MoE cuantizado en FP8 sin necesidad de desplegar el modelo completo en BF16; por otro, documenta con detalle las limitaciones de servir LoRA en vLLM cuando el módulo `lm_head` no es un objetivo válido, lo que obliga a usar el modelo fusionado para producción. El adaptador se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con atención Gated DeltaNet y mezcla de expertos |
| Parametros totales | no disponible (el adaptador ocupa 0,7 GB; el modelo base es Qwen4-35B-A3B-FP8) |
| Parametros activos | no disponible (el modelo base es MoE con 35B totales y 3B activos según su denominación) |
| Longitud de contexto | 262.144 tokens en la configuración de servicio documentada (modelo base) |
| Tipos de cuantizacion | el adaptador se entrena y sirve sobre el checkpoint FP8 del modelo base; no se documentan otras cuantizaciones |
| Idiomas soportados | húngaro (hu); el modelo base soporta multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en FP8 |
| Rango LoRA | 64 (alfa 128) en la raíz; 37 (alfa 37) en el submódulo `with-lm-head-fix/` |
| Módulos objetivo | atención `q/k/v/o`, Gated DeltaNet `in_proj_qkv/z/a/b` y `out_proj`, y `gate/up/down` del experto compartido; los expertos enrutados no se tocan |
| Precisión de entrenamiento | BF16 sobre el checkpoint FP8 |
| Dataset de entrenamiento | k3dani/hu-qwen4-lora-open-subset |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B-FP8, un transformer con mezcla de expertos (MoE) que incorpora capas de atención Gated DeltaNet y un experto compartido. El LoRA se entrena directamente sobre el checkpoint cuantizado en FP8, lo que evita tener que materializar el modelo en BF16 y permite ajustar en una única GB10. Los módulos objetivo son las proyecciones de atención (`q/k/v/o`), las proyecciones de Gated DeltaNet (`in_proj_qkv/z/a/b` y `out_proj`) y las capas `gate/up/down` del experto compartido; los expertos enrutados quedan fuera del ajuste.

El entrenamiento usó 22.976 filas (texto corrido en húngaro, ejemplos de chat filtrados y llamadas a herramientas), 17,9 millones de tokens y una sola época, sin datos de clientes ni de usuarios. El adaptador de la raíz contiene solo el LoRA húngaro v2. El submódulo `with-lm-head-fix/` combina ese mismo LoRA con la corrección multilingüe de `lm_head` de LPFchan (v3.0, rango 37, alfa 37) mediante `rank_pattern` y `alpha_pattern`; esta corrección es la que elimina por completo los caracteres chinos residuales. La verificación realizada confirma que W + (α/r)·BA calculado en BF16 a partir de este adaptador es idéntico bit a bit al checkpoint fusionado v2 en las 311 tensores modificados (310 módulos LoRA y `lm_head`).

## Capacidades

- Generación de texto en húngaro con calidad comparable a Qwen3.6-35B-A3B en las pruebas ciegas de escritura del autor, con la mitad de errores de contenido.
- Reducción de la deriva lingüística: sin la corrección de `lm_head`, el LoRA baja los caracteres chinos en respuestas legales de respuesta cerrada del 13,8% (modelo base) al 3,8%; con la corrección, a 0.
- Soporte de llamadas a herramientas (tool calling) heredado del modelo base, con parser `qwen4` en vLLM.
- Capacidades de razonamiento con modo thinking, gestionadas mediante el parser de razonamiento `qwen4`.
- Capacidades multimodal imagen-texto heredadas del modelo base (pipeline `image-text-to-text`), aunque el LoRA no ajusta los módulos de visión.
- Servicio simultáneo del modelo base sin modificar y del adaptador en una sola instancia de vLLM mediante `--enable-lora`.
- Capacidad de servir con decodificación especulativa MTP (multi-token prediction) configurada en el servidor de referencia.

## Casos de uso

- Servicio bilingüe en una sola instancia: desplegar el modelo base y el adaptador `hu` en el mismo servidor vLLM y enrutar las peticiones según el campo `model`, de modo que el tráfico en húngaro use el LoRA y el resto use el modelo sin modificar, sin duplicar la GPU.
- Generación de contenido editorial en húngaro: redacción de artículos, resúmenes y textos de marketing con menos errores de contenido que el modelo base, según las pruebas ciegas del autor; conviene revisar la salida porque el modelo es más débil en reescritura.
- Asistentes conversacionales en húngaro: conversaciones multi-turno con contexto largo (hasta 262.144 tokens en la configuración documentada), adecuadas para atención al cliente o soporte interno donde el idioma principal es el húngaro.
- Ajuste fino adicional sobre el adaptador: al ser un LoRA PEFT estándar, se puede usar como punto de partida para entrenar sobre él con nuevos datos de dominio sin volver a tocar el modelo base.
- Aplicación a otra cuantización: el adaptador se puede aplicar a otras variantes cuantizadas del modelo base para experimentar con despliegues en hardware más limitado, aunque el autor no documenta esta ruta.
- Investigación sobre mitigación de deriva lingüística: el par de adaptadores (raíz sin corrección y `with-lm-head-fix/` con corrección) permite medir el efecto de la corrección de `lm_head` sobre la aparición de tokens en chino en tareas de respuesta cerrada.
- Evaluación de pipelines de tool calling en húngaro: el adaptador conserva el soporte de llamadas a herramientas del modelo base y se puede integrar en flujos de agentes que operen en húngaro.

## Benchmarks y rendimiento

El autor publica mediciones de bits por carácter (menor es mejor) y de calidad de escritura en húngaro. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | Modelo base | Adaptador `hu` (raíz) | Modelo fusionado v2 (referencia) |
|---|---|---|---|
| Bits por carácter, Wikipedia en húngaro | 1,043 | 0,843 | 0,848 |
| Bits por carácter, inglés | no disponible | 0,660 | 0,663 |
| 24 tareas de escritura en húngaro: respuestas con caracteres chinos / truncadas | no disponible | 0 / 0 | 0 / 0 |
| Respuestas legales de respuesta cerrada con caracteres chinos (thinking activado) | 13,8% | 3,8% (sin corrección de `lm_head`) | 0% (con corrección) |

El modelo fusionado es entre 0,003 y 0,005 bits por carácter peor que el adaptador, diferencia que el autor atribuye a la corrección de `lm_head`, presente solo en el fusionado. El autor no midió la velocidad del adaptador de forma limpia: el servicio LoRA puede cambiar el kernel MoE y el borrador MTP usa el `lm_head` base, por lo que recomienda medir la latencia y el throughput en la carga real antes de confiar en ellos.

## Requisitos de hardware

- El adaptador ocupa 0,7 GB en disco; el modelo base Qwen4-35B-A3B-FP8 requiere una GPU con memoria suficiente para el checkpoint FP8 y la caché KV.
- El autor probó el servicio en una única GB10 con `--gpu-memory-utilization` entre 0,62 y 0,68; con 0,75 la máquina se congeló en lugar de fallar limpiamente.
- GPU recomendadas: no disponible de forma explícita; la única configuración documentada es una GB10. Para el modelo base de 35B en FP8 se necesitan GPUs de centro de datos con al menos 40-80 GB de VRAM, aunque el autor no lo especifica.
- Cabe en GPU de consumo: no disponible; el modelo base de 35B en FP8 no cabe en GPUs de consumo típicas de 24 GB sin cuantización adicional, que el autor no documenta.
- Opciones de despliegue: vLLM con `--enable-lora` (probado con la imagen `vllm/vllm-openai:qwen4`, versión `0.1.dev26393+gf247de72b`) y PEFT/transformers con el submódulo `with-lm-head-fix/` (no probado de extremo a extremo por el autor).
- Latencia y throughput: no disponibles; el autor no los midió de forma limpia y recomienda medirlos en la carga propia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hu-LoRA | LoRA sobre MoE 35B/3B activos | 262.144 (base) | húngaro | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (base) | MoE 35B/3B activos | 262.144 | multilingüe | Apache-2.0 | Hugging Face |
| k3dani/Qwen4-35B-A3B-hu-FP8 (fusionado) | MoE 35B/3B activos | 262.144 | húngaro | Apache-2.0 | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre el mismo base | no disponible | multilingüe | Apache-2.0 | Hugging Face |

El autor compara la calidad de escritura del modelo fusionado con Qwen3.6-35B-A3B: en sus pruebas ciegas en húngaro el fusionado está a la par, con la mitad de errores de contenido. No se dispone de comparaciones con otros modelos ajustados al húngaro en la información proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Qwen ni está respaldado por el equipo de Qwen; es un artefacto de investigación de un equipo independiente.
- El adaptador de la raíz no incluye la corrección de `lm_head`, por lo que no elimina por completo los caracteres chinos residuales (3,8% en respuestas legales de respuesta cerrada en las pruebas del autor). Para producción se recomienda el modelo fusionado o aplicar la corrección de LPFchan.
- La imagen `vllm/vllm-openai:qwen4` no acepta `lm_head` como objetivo LoRA para Qwen4, lo que impide servir el adaptador completo con la corrección en vLLM.
- El autor no probó la ruta PEFT de extremo a extremo; solo verificó que la reconstrucción BF16 es idéntica al checkpoint fusionado en los tensores modificados.
- El modelo es más débil en tareas de reescritura que en otras tareas de escritura, según el autor.
- No debe usarse para hechos legales sin una fuente: el propio autor lo advierte.
- El adaptador no ajusta los módulos de visión; las capacidades imagen-texto son las del modelo base y no se han evaluado con el LoRA.
- No se documentan sesgos específicos del adaptador; los sesgos del modelo base no se detallan en la información disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; el autor solo advierte sobre el uso en hechos legales.
- La licencia Apache-2.0 permite uso comercial, pero la parte de `lm_head` del submódulo `with-lm-head-fix/` es obra de LPFchan (Apache-2.0) y debe respetarse el aviso `NOTICE`.
- El entrenamiento usó 17,9 millones de tokens en una sola época, un volumen reducido que puede limitar la generalización a dominios no cubiertos por el dataset.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-LoRA
- Modelo fusionado: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Corrección multilingüe de `lm_head` de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/k3dani/hu-qwen4-lora-open-subset
- Blog del autor (inglés): https://docai.hu/en/blog/qwen4-hungarian-second-release
- Blog del autor (húngaro): https://docai.hu/blog/qwen4-magyar-masod
