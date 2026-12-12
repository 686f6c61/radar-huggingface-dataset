# augen6/Qwen4-35B-A3B-LookAtMyQuant-vision

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-vision es un repositorio de cuantizacion del codificador visual del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario augen6 bajo el paraguas del proyecto LookAtMyQuant. No se trata de un modelo de lenguaje completo, sino de un paquete que contiene cuatro niveles de precision (2.5, 4.0, 5.5 bits por peso y bf16 sin tocar) del vision tower de 27 capas y 446,6 millones de parametros del modelo base, empaquetados en un unico repositorio de 1,6 GB. El objetivo es permitir que los checkpoints cuantizados de Qwen4 descarguen solo la variante del encoder visual ajustada a su presupuesto de memoria.

La propuesta tecnica es relevante porque separa la cuantizacion del decoder de lenguaje de la del encoder visual, que solo se ejecuta durante el prefill de imagen y nunca durante la generacion autorregresiva de texto. Con el runtime LookAtMyQuant >= 0.7.0, el vision tower puede descargarse de memoria tras el encode (modos offload y stream), dejando 0 MB residentes en GPU o memoria unificada durante la decodificacion de texto. Esto reduce el coste de VRAM del componente multimodal a un pico transitorio de entre 65,7 y 920,6 MB en H100, segun el modo.

El modelo base Qwen4-35B-A3B es una arquitectura MoE (35B totales, 3B activos) de Qwen, pero este repositorio no incluye los pesos del lenguaje ni del tokenizer, solo el subarbol `model.visual.*`. La licencia no esta declarada en la informacion disponible, el idioma documentado es ingles y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer de 27 capas (encoder visual del modelo base Qwen4-35B-A3B) |
| Parametros totales | 446,6 M (solo el vision tower) |
| Parametros activos | no disponible (no es MoE en este componente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2.5 bpw, 4.0 bpw, 5.5 bpw y bf16 (16 bits) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (empaquetado dentro del runtime trellis/lookatmyquant) |

## Arquitectura y entrenamiento

El componente es el vision tower del modelo Qwen4-35B-A3B, con 27 capas y 446,6 M de parametros. La cuantizacion se realiza por busqueda de precision por capa: cada tier comprime los pesos hasta un presupuesto estricto de bytes (incluyendo cabeceras safetensors y tablas de lookup) y se calibra sobre 64 imagenes disjuntas de ChartQA y DocumentVQA. Los tres tiers comprimidos (2.5, 4.0 y 5.5 bpw) se evaluan sobre 60 preguntas estrictamente held-out (ChartQA test, DocumentVQA validation y MathVista testmini), deduplicadas por hash de pixeles, huella perceptiva de 512 bits, pregunta normalizada e identificador de documento UCSF, mas tres imagenes oraculo de relacion de aspecto.

La innovacion principal es el desacople entre el encoder visual y el decoder de lenguaje en el runtime LookAtMyQuant 0.7.0, que ofrece cuatro modos de memoria: `offload` (carga el tower en GPU/Metal para el encode y lo libera), `stream` (decodifica y ejecuta un bloque ViT a la vez, liberando cada bloque), `resident` (mantiene los pesos empaquetados en dispositivo) y `cpu` (ejecuta el tower en CPU host). No se documentan datos de entrenamiento del modelo base ni procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Codificacion de imagenes para tareas multimodales: respuesta a preguntas sobre documentos, graficos y problemas matematicos visuales.
- DocumentVQA: transcripcion y extraccion de texto en documentos e imagenes de recibos.
- ChartQA: interpretacion de graficos y lectura de valores (picos, tendencias, ejes).
- MathVista: resolucion de problemas matematicos con entrada visual.
- Transcripcion literal de ecuaciones e imagenes de texto (verificado con la ecuacion `"42 + 19 = 61"` en todos los tiers comprimidos).
- Ejecucion con presupuesto de memoria controlado mediante modos offload, stream, resident y cpu.
- Compatibilidad con Apple Silicon (MLX) y NVIDIA CUDA a traves del runtime LookAtMyQuant.
- Soporte de decodificacion especulativa MTP en la configuracion `4.0bpw offload + MTP` (15,54 GB de pico en el checkpoint de 14,0 GB).
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode en este componente.

## Casos de uso

- Extraccion de datos de recibos y facturas: el tier 5.5bpw mantiene una divergencia KL de 0,0063 nats/token en DocumentVQA respecto a bf16, lo que permite transcribir totales e importes con precision casi identica al modelo sin cuantizar y con 307 MB de pesos en lugar de 893 MB.
- Analisis de graficos en informes financieros: el tier 4.0bpw (223 MB) responde preguntas sobre picos y tendencias en ChartQA con 75,0% de precision en primera linea, adecuado para pipelines de generacion automatica de resumenes de dashboards.
- Tutoria matematica con entrada visual: MathVista se cubre con los tres tiers comprimidos, de modo que un asistente educativo puede leer el enunciado de un problema desde una foto y resolverlo con el decoder de lenguaje del modelo base.
- Despliegue en GPUs de 16 GB: el modo `stream` limita el pico transitorio de VRAM a 65,7-71,6 MB en H100, lo que permite ejecutar el componente visual junto al decoder en tarjetas consumer con memoria ajustada.
- Sesiones multi-imagen repetidas: el modo `resident` mantiene los pesos comprimidos en dispositivo (139,5-306,9 MB) y reduce el tiempo de encode en H100 a 455,4 ms con 4.0bpw, frente a 722,6 ms en offload.
- Procesamiento en movil o entornos con memoria unificada limitada: los splits de 3,5 y 5,3 GB usan por defecto el tier 2.5bpw (139,6 MB, 6,4x mas pequeno que bf16) con modo stream, manteniendo 0 MB residentes tras el encode.
- Fallback sin VRAM: el modo `cpu` ejecuta el vision tower en el host con un pico de 0,3-0,5 MB en GPU, util para entornos sin acelerador disponible.

## Benchmarks y rendimiento

Resultados held-out sobre 60 preguntas multimodales (20 DocumentVQA, 20 ChartQA, 20 MathVista) evaluadas de extremo a extremo a traves de Qwen4-35B-A3B-LookAtMyQuant-14.0GB:

| Variante | Bits por parametro | Tamano (MB) | Compresion vs. bf16 | Similitud coseno media (63 img) | KL vs. bf16 (nats/tok) | KL DocVQA (nats/tok) | Precision primera linea (60 p) | Match estricto (60 p) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| bf16 | 16,000 | 893,14 | 1,00x | 1,0000 | 0,0000 | 0,0000 | 46/60 (76,7%) | 31/60 (51,7%) |
| 5.5bpw | 5,500 | 307,01 | 2,91x | 0,9970 | 0,0592 | 0,0063 | 47/60 (78,3%) | 32/60 (53,3%) |
| 4.0bpw | 4,000 | 223,28 | 4,00x | 0,9920 | 0,0766 | 0,0190 | 45/60 (75,0%) | 31/60 (51,7%) |
| 2.5bpw | 2,500 | 139,55 | 6,40x | 0,9515 | 0,1250 | 0,0237 | 45/60 (75,0%) | 32/60 (53,3%) |

Rendimiento de encode por modo de memoria:

| Modo | VRAM transitoria pico en H100 (MB) | Encode H100 4.0bpw (ms) | Encode H100 bf16 (ms) | Encode Apple M5 Max 4.0bpw (ms) |
|---|---:|---:|---:|---:|
| offload | 920,0-920,6 | 722,6 | 364,2 | 546,6 |
| stream | 65,7-71,6 | 883,8 | 548,4 | 632,9 |
| resident | 14,7-66,8 | 455,4 | 19,4 | 517,0 |
| cpu | 0,3-0,5 | no disponible | 2.505-4.396 | no disponible |

## Requisitos de hardware

- VRAM para inferencia: el vision tower en si ocupa 139,6 MB (2.5bpw), 223,3 MB (4.0bpw), 307,0 MB (5.5bpw) o 893,1 MB (bf16); en modo offload o stream la memoria residente tras el encode es de 0 MB.
- Pico transitorio en H100: 920,0-920,6 MB con offload y 65,7-71,6 MB con stream.
- GPUs recomendadas: H100 para los benchmarks publicados; el modo stream esta pensado para GPUs de 16 GB con VRAM ajustada.
- Cabe en GPU consumer: si, el tier 2.5bpw (139,6 MB) y el 4.0bpw (223,3 MB) caben en cualquier GPU consumer moderna; el modo resident con bf16 requiere 893,1 MB.
- Apple Silicon: soportado via MLX; el checkpoint de 14,0 GB usa 4.0bpw por defecto en M5 Max con 546,6 ms de encode en offload.
- Despliegue: runtime LookAtMyQuant >= 0.7.0 (pip install desde el repositorio GitHub), con soporte CUDA (`lookatmyquant[cuda]`) y MLX. No se documentan vLLM, llama.cpp, Ollama ni TGI para este componente.
- Latencia: encode en H100 de 19,4 ms (bf16 resident) a 883,8 ms (4.0bpw stream); en M5 Max de 517,0 a 632,9 ms segun modo.

## Comparativa con modelos similares

| Modelo | Parametros del vision tower | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-LookAtMyQuant-vision (este) | 446,6 M, cuantizado a 2.5/4.0/5.5 bpw y bf16 | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 446,6 M en bf16 | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-LookAtMyQuant-14.0GB | vision tower empaquetado, checkpoint completo de 14,0 GB | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de terceros en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- El repositorio contiene unicamente el vision tower (`model.visual.*`); no incluye los pesos del decoder de lenguaje ni el tokenizer, por lo que no es utilizable de forma autonoma.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; debe verificarse con el modelo base Qwen/Qwen4-35B-A3B.
- Solo se documenta soporte de ingles (`language: en`); el rendimiento en otros idiomas no esta verificado.
- Los benchmarks se limitan a 60 preguntas held-out y tres benchmarks visuales (DocumentVQA, ChartQA, MathVista); no hay datos sobre MMLU, HumanEval, GSM8K ni tareas de texto.
- El tier 2.5bpw baja la similitud coseno media a 0,9515 y la KL a 0,1250 nats/token, con mayor riesgo de degradacion en imagenes fuera de la distribucion de calibracion (ChartQA y DocumentVQA).
- El modo `cpu` tiene latencias de 2.505-4.396 ms en H100, no apto para cargas interactivas.
- El repositorio registra 0 descargas y 0 likes, sin validacion independiente de la comunidad.
- Requiere el runtime LookAtMyQuant >= 0.7.0; no hay soporte documentado para otros motores de inferencia.
- Riesgo de alucinacion en la transcripcion de documentos y graficos no cuantificado mas alla de las metricas de match estricto (51,7-53,3%).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-vision
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint completo de referencia: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
