# EthicalSecurity-Agency-ceo/Supra2.7-M3-Base

## Resumen

Supra2.7-M3-Base es un modelo de lenguaje base de 102.114.624 parámetros desarrollado por EthicalSecurity-Agency-ceo, construido sobre una arquitectura puramente de espacio de estados (Mamba-3 SISO), sin capas de atención. El modelo consta de 12 bloques con anchura 768 y estado recurrente de dimensión 128, y fue entrenado con 24,1 mil millones de tokens manteniendo un contexto declarado de 262.144 tokens con un estado recurrente fijo de 9 MiB independiente de la longitud de la secuencia.

Su relevancia técnica reside en demostrar que un modelo SSM puro de ~100M de parámetros puede sostener ventanas de contexto muy largas sin caché KV, lo que abarata drásticamente la memoria en inferencia. No obstante, sus resultados en benchmarks de conocimiento (media de 39,01 en HellaSwag, ARC-Easy, ARC-Challenge y PIQA) quedan por debajo de su predecesor híbrido Supra2.6-Pro-Base (42,45), y la recuperación long-context se degrada de forma notable por encima de 16k tokens.

Es un artefacto de investigación: modelo base sin ajuste por instrucciones, sin plantilla de chat y con cuatro identificadores especiales añadidos que no son utilizables en la práctica. Su licencia Apache 2.0 permite uso comercial sin restricciones, pero la calidad limitada y la ausencia de alineación lo hacen poco adecuado para producción directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-3 SISO (state-space model, sin capas de atencion), 12 bloques con mixer SSM y MLP SwiGLU |
| Parametros totales | 102.114.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (contexto de entrenamiento); calidad real de recuperacion hasta ~16k-32k |
| Tipos de cuantizacion | no disponible (el autor solo documenta bf16 y fp32) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB; pesos de 204 MB en bf16, 408 MB en fp32) |

## Arquitectura y entrenamiento

La arquitectura combina 12 bloques residuales con pre-norm, cada uno con un mixer Mamba-3 SISO y un MLP SwiGLU de dimensión oculta 1920. El mixer usa `d_inner` 1536, 24 cabezas de 64, `d_state` 128, chunk 64 y rotación aplicada sobre 64 de las 128 dimensiones del estado (`rope_fraction` 0,5), con discretización trapezoidal y matriz `A` dependiente de los datos (activación de cola pesada, suelo 1e-4). Los embeddings de entrada y salida están atados, se emplea RMSNorm y el vocabulario es de 4100 entradas: 4096 ids BPE más 4 ids añadidos (4096-4099) que codifican las etiquetas think y dos marcadores de turno; esos cuatro ids nunca aparecen como objetivos de entrenamiento y sus filas tienen norma 2,0 frente a 5,5 de media en las filas entrenadas, con logits de aproximadamente -7,8, por lo que no son especiales utilizables. EOS y pad son el id 0. La implementación de referencia (`modeling_mamba3.py`) es una transcripción en PyTorch puro del kernel de entrenamiento, con scan por chunks y un paso recurrente de token único que permite generación en O(1); no requiere kernels Triton para cargar o ejecutar el modelo.

El entrenamiento consumió 24,13 mil millones de tokens en una sola pasada sobre 11 fuentes: Karpathy climbmix-400b-shuffle (8,00B), Ultra-FineWeb (4,30B), Cosmopedia v2 (4,30B), TxT360-v2 (3,00B), OpenMathInstruct-2 (2,35B), open-web-math (1,36B), NuminaMath-CoT (0,55B), TinyStories (0,15B), openstax-text (0,058B), orca-math-word-problems-200k (0,053B) y gsm8k (0,002B). Cada paso constaba de 8 ventanas de 262.144 tokens (2.097.152 tokens/paso) durante 11.504 pasos; cada ventana se procesa como 8 segmentos de 32.768 tokens con el estado Mamba propagado entre segmentos y checkpointing de activaciones por segmento. La pérdida es entropía cruzada de siguiente token en todas las posiciones, con el estado propagado a través de los límites de documentos empaquetados dentro de la ventana (sin enmascarado por documento). El optimizador combina Muon 0,01 sobre las 60 matrices de bloque (98,87M parámetros, 5 iteraciones de Newton-Schulz, momentum 0,95) y AdamW 3e-3 sobre embeddings, normas y sesgos (3,25M parámetros), con grad clip 1,0 y un schedule de warm-up lineal al 2 %, constante hasta el 50 % y decaimiento lineal hasta cero. Se entrenó con una RTX PRO 6000 Blackwell de 96 GB en bf16, a 19,34 s/paso, 108,4k tok/s, pico de 60,2 GB y 13,3 % de MFU. No hubo ajuste por instrucciones ni etapa de extensión de contexto.

## Capacidades

- Generación de texto autoregresiva en inglés con decodificación recurrente de coste constante por token (sin caché KV).
- Capacidad declarada de manejar contextos de hasta 262.144 tokens, con estado recurrente fijo de 9,25 MiB en fp32 para cualquier longitud.
- Recuperación de información en contexto largo (needle in a haystack sintético) hasta 16k-32k tokens con fiabilidad; parcial entre 32k y 64k.
- Razonamiento matemático básico y aritmético, favorecido por la proporción de corpus matemático y CoT (OpenMathInstruct-2, NuminaMath-CoT, open-web-math, gsm8k).
- No soporta tool calling ni function calling (no hay ajuste por instrucciones ni datos de ese tipo documentados).
- No soporta agentes ni razonamiento multi-paso estructurado: es un modelo base sin alineación.
- No dispone de capacidades multimodales (solo texto en inglés).
- No hay modo de razonamiento activable ni etiquetas think utilizables: los cuatro ids especiales añadidos están presentes en el vocabulario pero tienen filas no entrenadas y logits muy negativos.

## Casos de uso

- Investigación en arquitecturas SSM: el modelo sirve como punto de referencia reproducible para estudiar Mamba-3 SISO a escala 100M, incluyendo el kernel de scan por chunks y el paso recurrente de token único frente a una pasada completa (coincidencia de 9,5e-6 en logits de escala 18,9).
- Experimentos de escalado en contexto: permite medir cómo crece el horizonte de recuperación con los tokens vistos (de 10/36 a 0,9B a perfecto en 32k a 17,4B), útil para estudios de escalado de ventana sin memoria KV.
- Inferencia en hardware muy limitado: con 423 MB de VRAM en pico y 64 tok/s de decodificación en fp32 sobre una GTX 750 de 4 GB, encaja en entornos sin GPU moderna para prototipado y pruebas de bucle de generación.
- Extracción y completado de texto en inglés para tareas de investigación, aprovechando el vocabulario BPE de 4096 ids y empaquetado sin enmascarado por documento.
- Evaluación comparativa de hibridaciones: sirve como contrapunto experimental frente a modelos híbridos como Supra2.6-Pro-Base (GDN-2/atención) con el mismo corpus, para aislar el efecto del diseño puramente SSM.
- Fine-tuning posterior como modelo base: la licencia Apache 2.0 y los 102M de parámetros permiten reentrenar en una única GPU consumer para ajuste de instrucciones o tareas específicas, partiendo de pesos bf16 de 204 MB.

## Benchmarks y rendimiento

Evaluación final a 24,1B tokens, zero-shot `acc_norm`:

| Tarea | Resultado |
|---|---|
| HellaSwag | 33,26 |
| ARC-Easy | 35,52 |
| ARC-Challenge | 23,04 |
| PIQA | 64,20 |
| Media | 39,01 |

Evolución de la media durante el entrenamiento: 31,6 a 0,1B; 36,5 a 2B; 38,3 a 7B; 39,3 a 14,5B; 39,0 a 24,1B (se estabiliza tras 14,5B).

Recuperación en contexto largo (needle in a haystack, valor de 5 dígitos, pajar sintético repetitivo, elección múltiple de 4 opciones, 3 profundidades x 2 semillas):

| Contexto | 1k-16k | 32k | 64k | 128k | 256k |
|---|---|---|---|---|---|
| Aciertos | 6/6 | 6/6 | 5/6 | 3/6 | 2/6 |

Comparación disponible en la model card: Supra2.6-Pro-Base (85,1M, híbrido GDN-2/atención de 32 capas, contexto 2k, memoria n-gram, mismo corpus) obtiene una media de 42,45 a 24,0B en las mismas cuatro tareas (43,4 tras la extensión a 8k).

## Requisitos de hardware

- VRAM de inferencia: pesos de 204 MB en bf16 (408 MB en fp32) más un estado recurrente de 9,25 MiB en fp32 (0,75 MiB por capa), constante para cualquier contexto hasta 262.144 tokens; el autor reportó 423 MB de pico en fp32.
- GPU probada: GTX 750 de 4 GB, con 1540 tok/s de prefill y 64 tok/s de decodificación en fp32.
- Cabe en cualquier GPU consumer: el consumo de memoria no depende de la longitud del contexto, al no existir caché KV; no se han documentado pruebas en A100, H100 o RTX 4090, pero los requisitos de memoria están muy por debajo de cualquiera de ellas.
- Entrenamiento: RTX PRO 6000 Blackwell de 96 GB en bf16, pico de 60,2 GB a 19,34 s/paso (108,4k tok/s, 13,3 % de MFU).
- Opciones de despliegue: la model card solo documenta carga mediante `transformers` con `trust_remote_code=True` y la implementación en PyTorch puro `modeling_mamba3.py`. No se mencionan soporte de vLLM, llama.cpp, Ollama, TGI ni archivos GGUF.
- Latencia y throughput: 64 tok/s de decodificación y 1540 tok/s de prefill en la GTX 750; el coste de decodificación no crece con el contexto.
- Nota de implementación: el kernel Mamba-3 SISO está limitado por latencia a 24 cabezas y batch 8, lo que explica el 13,3 % de MFU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 4 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supra2.7-M3-Base | 102,1M | 262.144 (util ~16k-32k) | 39,01 | Apache 2.0 | Hugging Face |
| Supra2.6-Pro-Base | 85,1M | 2k (8k tras extension), hibrido GDN-2/atencion | 42,45 a 24,0B (43,4 tras extension a 8k) | no disponible en la informacion | no disponible en la informacion |
| Otros modelos SSM de ~100M | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado por el autor es Supra2.6-Pro-Base: pese a tener menos parámetros (85,1M frente a 102,1M) y una ventana mucho menor, obtiene 3,44 puntos más de media en las cuatro tareas comunes. El modelo actual gana en longitud de contexto nominal y en coste de memoria para contextos largos, al no requerir caché KV.

## Limitaciones y advertencias

- Es un modelo base: no tiene ajuste por instrucciones, no tiene plantilla de chat y no responde de forma fiable a instrucciones directas.
- Los cuatro ids especiales 4096-4099 (etiquetas think y marcadores de turno) no son utilizables: nunca fueron objetivos de entrenamiento, tienen norma 2,0 frente a 5,5 de media en filas entrenadas y logits de aproximadamente -7,8; cualquier uso de una plantilla de chat basada en ellos producirá salidas degeneradas.
- La decodificación greedy tiende a entrar en bucles; la model card recomienda muestreo con `temperature` 0,8, `top_p` 0,9 y `repetition_penalty` 1,1, con `eos_token_id=None`.
- Calidad inferior a su predecesor híbrido Supra2.6-Pro-Base en las cuatro tareas evaluadas (39,01 frente a 42,45), con la curva de entrenamiento estancada tras 14,5B tokens; probablemente el modelo está sobreentrenado o suboptimizado para su arquitectura.
- Recuperación en contexto largo débil fuera de condiciones sintéticas: con pajar de texto natural y puntuación exacta de dígitos, el margen de log-probabilidad sobre distractores cae de 1,8 nats/token a 1k hasta 0,26 a 32k, los aciertos exactos de 5 de 5 dígitos son raros por encima de 2k y una pregunta de dos saltos se rompe por encima de 8k. La banda 32k-64k debe tratarse como límite blando, y 128k-256k no es fiable.
- Solo inglés: no hay datos de entrenamiento multilingües documentados.
- Riesgo de alucinación elevado por tratarse de un modelo base pequeño (~102M parámetros) sin RLHF ni DPO.
- Sesgos desconocidos: proceden de las fuentes de preentrenamiento (web, matemáticas, TinyStories), sin evaluación de sesgos publicada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y sin garantía; no se documentan restricciones adicionales.
- Dependencia de código personalizado: requiere `trust_remote_code=True` y la implementación `modeling_mamba3.py`; no hay soporte documentado en runtimes estándar alternativos como vLLM, llama.cpp, Ollama o TGI, lo que limita su despliegue en producción.
- El repositorio no tiene descargas ni likes y el aviso de la model card se interrumpe al final del texto disponible, por lo que pueden faltar advertencias adicionales no documentadas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Supra2.7-M3-Base
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
