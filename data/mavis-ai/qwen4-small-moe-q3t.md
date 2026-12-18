# mavis-ai/Qwen4-Small-MoE-Q3T

## Resumen

mavis-ai/Qwen4-Small-MoE-Q3T es una cuantizacion sin datos (data-free) del modelo multimodal Qwen4-35B-A3B de Alibaba (Qwen Team), empaquetada por mavis-ai para su ejecucion en Apple silicon dentro de R.E.V.I.S., un sistema operativo cognitivo local para IA multiagente en macOS. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, 40 capas (30 Gated DeltaNet y 10 Qwen Sparse Attention), 256 expertos enrutados con 8 activos por token mas un experto compartido, y una longitud de contexto nativa de 1.048.576 tokens.

La particularidad de este empaquetado es su formato Q3T: los expertos enrutados se almacenan como tensores con codificacion trellis de 3 bits por peso, mientras que el resto de lineales del modelo de texto (416 matrices, incluidas embeddings y LM head) usan cuantizacion afina de 8 bits con grupo de tamano 64. Ademas, el modelo depende de una tabla de embeddings de n-gramas de 20.000 millones de parametros que no se incluye en el repositorio y debe descargarse aparte. Es relevante ahora porque demuestra un camino para ejecutar modelos MoE multimodales de gran tamano en hardware de consumo Apple con memoria unificada, a costa de requerir un motor de inferencia especifico (Q.E.L.V.A.R.I.) y no ser compatible con mlx-lm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (Qwen4): 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), cada una seguida de mezcla de expertos; hidden size 2048; 256 expertos enrutados, 8 activos por token + 1 experto compartido; expert intermediate size 512 |
| Parametros totales | 35B (modelo base); ~20B adicionales en la tabla de n-gramas (fuera del repositorio) y ~2B en el modulo MTP |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | Q3T: expertos enrutados en trellis K3 (3 bits/peso); resto de lineales en 8-bit affine con group size 64; router, gates, normas, state tensors y torre de vision en BF16; KV cache en 8 bits en tiempo de ejecucion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 archivo core de 3,94 GB + 8 archivos de expertos de 1,53 GB cada uno); tamano de pesos 16,17 GB decimales (15,1 GiB); repo total 18,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas Gated DeltaNet (una arquitectura de atencion lineal con estado recurrente) con capas de Qwen Sparse Attention, cada una seguida por un bloque MoE con 256 expertos enrutados, 8 activos por token y un experto compartido. El vocabulario es de 248.320 tokens y el hidden size de 2048. Ademas del backbone, el modelo lee una tabla de embeddings de n-gramas (bigramas y trigramas) de 160.003.584 filas por 128 valores, unos 20.000 millones de parametros, en la capa 2, y dispone de un modulo MTP (multi-token prediction) de ~2B usado como drafter para decodificacion especulativa.

Este repositorio concreto no ha sido entrenado ni afinado: es una cuantizacion data-free del checkpoint BF16 oficial (revision `c06f0c19d9411aba77f8d5948f69ae825c7161cb`), sin datos de calibracion. Los expertos enrutados se codifican con trellis K3 y el resto de lineales con cuantizacion afina de 8 bits cuyos parametros de escala y sesgo se reajustan por minimos cuadrados. La torre de vision permanece en BF16. El paquete incluye un drafter MTP (`Qwen4-35B-A3B-Draft-Q8` mas `ProposalHead`, 1,14 GB en total) para decodificacion especulativa. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta texto, imagenes y video como entrada (pipeline `image-text-to-text`).
- Razonamiento multi-paso y modo de pensamiento: el modelo base Qwen4 incorpora etiquetas think para razonamiento explicito.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, no verificadas en esta cuantizacion.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: el empaquetado esta disenado para R.E.V.I.S., un sistema operativo cognitivo multiagente local, por lo que el soporte de agentes es el caso de uso principal.
- Decodificacion especulativa: incluye drafter MTP para acelerar la generacion.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado).
- Contexto largo: ventana nativa de 1.048.576 tokens, adecuada para documentos extensos y conversaciones largas.

## Casos de uso

- Agentes locales en Mac: el modelo se integra en R.E.V.I.S. v1.3.5 o posterior para ejecutar flujos multiagente completamente offline en Apple silicon, aprovechando el contexto de 1M tokens para mantener estado de conversacion extenso.
- Analisis de documentos e imagenes en local: al aceptar texto e imagenes, puede procesar capturas, PDFs renderizados o fotografias junto con texto en un entorno sin conexion, util para equipos con requisitos de privacidad.
- Procesamiento de video: el pipeline image-text-to-text con preprocesador de video permite resumir o extraer informacion de clips cortos sin enviar datos a la nube.
- Asistencia de programacion con contexto largo: con 1M de tokens de ventana puede cargar repositorios completos o archivos extensos para tareas de revision y generacion de codigo, siempre que se ejecute en el motor compatible Q.E.L.V.A.R.I.
- Razonamiento sobre corpus extensos: la combinacion de contexto de 1M tokens y modo de pensamiento lo hace apto para preguntas y respuestas sobre documentacion tecnica larga en local.
- Prototipado de investigacion en cuantizacion: el empaquetado Q3T con trellis K3 sirve como referencia para estudiar cuantizacion de expertos MoE a 3 bits sin datos de calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona figuras de KLD y velocidad medidas con la tabla NGram-Q8, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 16,17 GB (15,1 GiB). La tabla de n-gramas anade 23,04 GB (21,5 GiB) en la version Q8 estandar o 40,96 GB (38,1 GiB) en la version BF16 completa. El drafter MTP anade 1,14 GB. En total, con la tabla Q8, se necesitan aproximadamente 40 GB de memoria solo para pesos, mas KV cache en 8 bits y overhead del runtime.
- GPU recomendadas: exclusivamente Apple silicon con macOS 27 o posterior, ejecutando R.E.V.I.S. v1.3.5 o superior con el motor Q.E.L.V.A.R.I. No es compatible con mlx-lm, mlx-vlm, transformers ni vLLM.
- Cabe en consumer GPU: no en GPUs NVIDIA/AMD consumer; en Apple silicon, el requisito de ~40 GB de memoria unificada con la tabla Q8 lo restringe a configuraciones de gama alta (por ejemplo, chips con 48 GB o mas de memoria unificada). No disponible el detalle exacto de chips soportados.
- Opciones de despliegue: unicamente R.E.V.I.S. v1.3.5+ con Q.E.L.V.A.R.I.; requiere colocar el repositorio de n-gramas (`mavis-ai/Qwen4-Small-NGram-Q8` o `mavis-ai/Qwen4-Small-NGram`) en una carpeta hermana del paquete.
- Latencia y throughput: no disponible (la model card indica que se midieron figuras de velocidad con la tabla Q8, pero no se proporcionan valores).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mavis-ai/Qwen4-Small-MoE-Q3T | 35B totales / 3B activos (+20B n-gramas, +2B MTP) | 1.048.576 | Apache 2.0 | Solo R.E.V.I.S. en Apple silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (+20B n-gramas, +2B MTP) | 1.048.576 | Apache 2.0 | Pesos BF16 oficiales; ecosistema estandar |
| Qwen4-Small-NGram-Q8 | ~20B (tabla de n-gramas) | no aplica | Apache 2.0 | Repositorio auxiliar requerido por este paquete |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad muy restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; requiere R.E.V.I.S. v1.3.5+ y macOS 27+ con el motor Q.E.L.V.A.R.I.
- Dependencia externa obligatoria: sin una tabla de n-gramas (`Qwen4-Small-NGram-Q8` o `Qwen4-Small-NGram`) colocada en una carpeta hermana, la carga se rechaza con el codigo `unsupportedProfile`. Una tabla dentro del directorio del paquete tampoco se lee.
- Memoria: los requisitos combinados de pesos y tabla de n-gramas (~40 GB con Q8) limitan el despliegue a equipos Apple de gama alta.
- Cuantizacion agresiva: los expertos enrutados estan a 3 bits por peso, lo que puede degradar la calidad respecto al checkpoint BF16; no se publican metricas de KLD en la informacion disponible.
- Cuantizacion sin calibracion: al ser data-free, no hay garantia de que la perdida de calidad sea uniforme en todas las tareas.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay datos especificos sobre este empaquetado.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingue.
- Licencia Apache 2.0: permite uso comercial, pero mavis-ai no reclama propiedad sobre el modelo base; los derechos pertenecen al Qwen Team.
- No es un fine-tune: cualquier limitacion del modelo base Qwen4-35B-A3B aplica igualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q3T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla de n-gramas Q8 (estandar): https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla de n-gramas completa: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
