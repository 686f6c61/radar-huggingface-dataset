# EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4

## Resumen

Qwen4-35B-A3B-W3A8-Paiton-RDNA4 es una cuantización de 3 bits de los pesos del modelo Qwen/Qwen4-35B-A3B, publicada por EliovpAI. Su objetivo es ejecutar un modelo MoE de 35.000 millones de parámetros totales en una única GPU AMD Radeon AI PRO R9700 de 32 GB mediante vLLM 0.29 con el plugin Paiton y kernels HIP propios, algo imposible con los pesos en 16 bits. El modelo base es de arquitectura MoE (Qwen4, familia Qwen), con módulos de expertos enrutados y un experto compartido; la cuantización reduce los expertos enrutados a códigos de 3 bits (4 bits en las proyecciones down de las capas 20 a 39) y deja atención, experto compartido y pesos densos en fp8 e4m3.

La relevancia de esta ficha es práctica: documenta el rendimiento medido en una R9700 (369 tok/s de decodificación ponderada con una petición, 843 tok/s con ocho peticiones concurrentes, 14.273 tok/s de lectura de prompt a 23.560 tokens) y las restricciones de despliegue. No es un modelo que se pueda cargar en vLLM estándar: requiere la imagen de runtime de Paiton. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base Qwen4, tag `qwen4_moe`) |
| Parametros totales | 35B (según nombre del modelo base; recuento no verificado en el repo) |
| Parametros activos | A3B (según nombre del modelo base; no disponible el desglose exacto) |
| Longitud de contexto | 499.712 tokens por petición (KV cache de 766.365 tokens en total en fp8 QSA pages; 902.876 con `--exact-prefill`; 683.429 con `--vision`) |
| Tipos de cuantizacion | Expertos enrutados: 3 bits con grupo de escala de 64 pesos, proyecciones down de capas 20-39 en 4 bits (~3,29 bits por peso de experto). Atención, experto compartido y demás pesos densos: fp8 e4m3 con una escala por fila |
| Idiomas soportados | No disponible (la model card no lo indica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (41,2 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con expertos enrutados y un experto compartido, según la nomenclatura del repositorio (`qwen4_moe`). Esta publicación no entrena un modelo nuevo: cuantiza los pesos del base a 3 bits en los expertos enrutados (con 4 bits en las proyecciones down de las capas 20 a 39) y a fp8 e4m3 en atención, experto compartido y pesos densos, con una escala por fila. El resultado ocupa 41,2 GB y está pensado para caber en una GPU R9700 de 32 GB junto con la caché KV.

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La innovación técnica destacable de esta publicación es el stack de ejecución: kernels HIP propios, plugin Paiton para vLLM 0.29, decodificación especulativa con el drafter Paiton-Q4-35B-Draft activado por defecto (7 drafts por paso con `--kv-host`), prefill rápido por defecto y modo `--exact-prefill` para máxima caché KV o salida exacta. La fidelidad respecto al modelo en 16 bits se midió con 118 conversaciones de chat y agente (169.310 tokens puntuados): KL de 0,0593 [0,0537, 0,0652] y 90,65 % de coincidencia en el token top respecto al modelo de 16 bits.

## Capacidades

- Generación de texto conversacional y de prosa, con modo de razonamiento (thinking) desactivado por defecto y activable por petición mediante `"chat_template_kwargs": {"enable_thinking": true}`.
- Generación de código, JSON, edición de ficheros y resumen, categorías incluidas en el benchmark BetterBench del autor.
- Razonamiento matemático (evaluado en BetterBench, aunque no cuenta en la puntuación ponderada).
- Soporte de imágenes opcional con el flag `--vision` (los ficheros del procesador de imágenes están en el repositorio).
- Servidor compatible con la API de OpenAI en el puerto 8000 (nombre de modelo `qwen4`), lo que facilita tool calling y flujos de agente a través de esa interfaz.
- Conversaciones de agente multirresorte evaluadas en el conjunto de 118 conversaciones de chat y agente usado para medir la fidelidad.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de chat de baja latencia en una sola GPU de consumo profesional: con 369 tok/s de decodificación ponderada y 63,2 ms hasta el primer token a 512 tokens de profundidad, es adecuado para atención al cliente o asistentes interactivos en una R9700 sin clúster.
- Procesamiento de documentos largos: la ventana de 499.712 tokens por petición y una lectura de prompt de 14.273 tok/s a 23.560 tokens permiten resumir o analizar contratos, informes o bases de código extensas en una sola pasada.
- Generación y edición de código en pipelines internos: el benchmark incluye código (30 % del peso) y edición de ficheros (10 %), y el servidor OpenAI-compatible permite integrarlo en herramientas de CI/CD o asistentes de IDE.
- Razonamiento por lotes en local: con 843 tok/s totales a ocho peticiones concurrentes, es viable ejecutar tareas de clasificación, extracción JSON o resumen en lote sobre un servidor propio.
- Análisis de imágenes con `--vision`: la caché KV baja a 683.429 tokens (782.988 con `--exact-prefill`), pero sigue siendo suficiente para flujos de inspección visual o extracción de datos de capturas.
- Evaluación e investigación de cuantización: el repositorio publica métricas de KL y coincidencia de token top frente al modelo de 16 bits, útil para estudiar el impacto de W3A8 en modelos MoE.
- Despliegue de agentes con decodificación especulativa: el drafter viene activado por defecto y el modo `--kv-host` ejecuta 7 drafts por paso, lo que reduce la latencia en tareas de múltiples pasos.

## Benchmarks y rendimiento

Rendimiento medido en una AMD Radeon AI PRO R9700 (32 GB) con BetterBench 26.12.1.1, muestreo por defecto (temperatura 0,7, top-p 0,95, top-k 20), thinking desactivado, drafter activado y tarjeta a 300 W:

| Metrica | r2.4 3-bit | Engine A | Engine B |
|---|---|---|---|
| Decodificación ponderada, 1 petición (tok/s) | 369 | 309 | 312 |
| Total, 2 / 4 / 8 peticiones (tok/s) | 428 / 581 / 843 | 278 / 275 / 276 | 393 / 535 / 536 |
| Lectura de prompt, 2K / 32K / 64K (tok/s) | 12.162 / 14.273 / 13.996 | 9.508 / 13.010 / 12.851 | 10.837 / 9.683 / 9.601 |
| Decodificación de prosa (tok/s) | 185 | 188 | 179 |
| Primer token, profundidad 512 (ms) | 63,2 | 92,1 | 60,1 |

Detalle adicional de lectura de prompt con los pesos de 3 bits: 12.162 / 14.007 / 14.084 / 14.273 / 13.996 tok/s a 1.527 / 5.905 / 11.813 / 23.560 / 47.027 tokens de prompt. Con `--exact-prefill`, un prompt de 5.905 tokens se lee a 10.895 tok/s (medido en la release candidate). Fidelidad frente al modelo de 16 bits: KL de 0,0593 [0,0537, 0,0652] (el modelo de 16 bits contra sí mismo da 0,0142) y 90,65 % de coincidencia en el token top; la diferencia de log-verosimilitud es +0,00. No se publican resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU objetivo: una AMD Radeon AI PRO R9700 de 32 GB; los pesos ocupan 41,2 GB en disco, por lo que la ejecución requiere descarga y carga desde disco con la imagen Paiton.
- No cabe en GPU de consumo estándar (RTX 4090 de 24 GB, etc.) con este formato; la model card solo documenta la R9700.
- Despliegue: vLLM 0.29 con el plugin Paiton y kernels HIP propios; no carga en vLLM estándar. El script `bash models/Qwen4-35B-A3B/run-qwen4-35b.sh` del repositorio paiton-vllm-plugin descarga el modelo a una revisión fijada, verifica los ficheros con `SHA256SUMS` y arranca un servidor OpenAI-compatible en el puerto 8000.
- Caché KV: 766.365 tokens totales en fp8 QSA pages, 902.876 con `--exact-prefill`, 683.429 con `--vision` (782.988 con `--exact-prefill`).
- Latencia y throughput: ver tabla de benchmarks; el primer arranque con `--kv-host` a la longitud de contexto por defecto compila 2 grafos (unos 13 s), que quedan cacheados.
- No se documentan opciones de despliegue alternativas (llama.cpp, Ollama, TGI) para estos pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (decodificación ponderada, 1 petición) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W3A8-Paiton-RDNA4 (esta ficha) | 35B MoE (A3B) | 499.712 tokens | 369 tok/s en R9700 | Apache 2.0 | Hugging Face, requiere runtime Paiton |
| Qwen/Qwen4-35B-A3B (base, 16 bits) | 35B MoE (A3B) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Engine A (motor alternativo en la misma R9700) | No disponible | No disponible | 309 tok/s | No disponible | No disponible |
| Engine B (motor alternativo en la misma R9700) | No disponible | No disponible | 312 tok/s | No disponible | No disponible |

La model card no identifica los motores A y B ni publica comparativas con otros modelos de la misma categoría; los datos de la tabla corresponden a los motores comparados por el autor en la misma tarjeta.

## Limitaciones y advertencias

- Los pesos no cargan en vLLM estándar: dependen de la imagen de runtime Paiton y de kernels HIP propios, lo que ata el despliegue a esa infraestructura.
- La cuantización introduce pérdida de fidelidad: KL de 0,0593 frente al modelo de 16 bits y 90,65 % de coincidencia en el token top; el 9,35 % restante de posiciones puede divergir, con impacto en tareas sensibles a la exactitud.
- El modo de prefill rápido reduce la caché KV (766.365 frente a 902.876 tokens); para máxima caché o salida exacta hay que usar `--exact-prefill`.
- El modo `--vision` reduce aún más la caché KV (683.429 tokens).
- El tiempo hasta el primer token es peor que el de Engine B (63,2 ms frente a 60,1 ms a 512 tokens de profundidad), según reconoce el propio autor.
- La decodificación de prosa queda un 1,3 % por detrás de Engine A (185 frente a 188 tok/s).
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos en la información disponible.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 35B/A3B procede del nombre del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del plugin: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guía del modelo (rama r2.4): https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/models/Qwen4-35B-A3B/README.md
- Comparativa head-to-head: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/models/Qwen4-35B-A3B/README.md#head-to-head-on-one-r9700
- Informe BetterBench, ejecución 1: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/docs/benchmarks/r2.4/qwen4-35b-3bit-run1.html
- Informe BetterBench, ejecución 2: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/docs/benchmarks/r2.4/qwen4-35b-3bit-run2.html
