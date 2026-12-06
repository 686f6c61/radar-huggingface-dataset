# jayleaton/Qwen4-35B-A3B-EXL3-4.36bpw-v3

## Resumen

Qwen4-35B-A3B-EXL3-4.36bpw-v3 es una cuantizacion EXL3 de 4,36 bits por peso (bpw) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario jayleaton. Se trata de un modelo de arquitectura MoE (mixture of experts) con 256 expertos enrutados por capa y top-8 activos, que el autor distribuye en formato EXL3 para su uso con la libreria exllamav3. La cuantizacion busca reducir el peso en VRAM manteniendo una divergencia KL baja respecto al modelo BF16 original.

La version v3 introduce una asignacion de bits por componente fijada de antemano mediante una receta declarativa, a diferencia de la v2 (4,08 bpw) que usaba una regla fija de 6,0 bpw para el tronco y 4,0 bpw para cada experto enrutado. En v3 el tronco recibe mas bits y los expertos de las primeras y ultimas capas tambien, con un incremento de tamano de 1,2 GB respecto a v2 pero con menor divergencia KL en todos los conjuntos de prueba medidos.

El modelo esta pensado para inferencia local o en servidores con GPU mediante exllamav3, e incluye ademas una torre de vision en BF16 sin cuantizar y una tabla de embeddings N-gram que puede residir en RAM del sistema o mapearse desde NVMe. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con atencion, Gated DeltaNet y expertos enrutados; capa MTP incluida |
| Parametros totales | 11.070.949.872 (dato real de safetensors del repo) |
| Parametros activos | no disponible (el modelo base se denomina 35B-A3B; el dato de activos no se detalla en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3: 8,0 bpw (atencion, Gated DeltaNet, expertos compartidos, lm_head); 4,0 bpw (expertos enrutados capas 4-35 y capa MTP); 5,0 bpw (expertos enrutados capas 0-3 y 36-39); embeddings de tokens en 16 bits; tabla N-gram en BF16 o int8 opcional; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados por capa y top-8 activos, combinada con capas de atencion y Gated DeltaNet, ademas de una capa MTP (multi-token prediction). La cuantizacion EXL3 reparte los bits de forma no uniforme: el tronco (atencion, Gated DeltaNet, expertos compartidos y lm_head) se mantiene a 8,0 bpw, mientras que los expertos enrutados de las capas centrales bajan a 4,0 bpw y los de las capas iniciales y finales suben a 5,0 bpw. Los embeddings de tokens se conservan en 16 bits y la torre de vision se copia en BF16 sin cuantizar.

La calibracion se realizo con 1.062 filas de hasta 8.192 tokens (1.078.236 tokens en total), mezclando codigo, razonamiento sobre codigo, tool calls, razonamiento matematico, chat, texto multilingue, texto web, prosa de Wikipedia y trazas de razonamiento cientifico, formateadas con la plantilla de chat del modelo. Cada experto enrutado se calibro solo con los tokens que le fueron enrutados; dos expertos (capa 10 experto 8 y capa 11 experto 193) no recibieron tokens de calibracion y su `down_proj` se cuantizo sin calibrar. La conversion se hizo con exllamav3 1.6.4 con soporte anadido para Qwen4-MoE.

## Capacidades

- Generacion de texto y razonamiento multilingue, segun la composicion del conjunto de calibracion (chat, codigo, matematicas, ciencia, texto web).
- Generacion y razonamiento sobre codigo, con evaluacion especifica en el conjunto code16k.
- Soporte de tool calls, presente en el conjunto de evaluacion dom6 y en la calibracion.
- Vision: el repo incluye una torre de vision en BF16 (`model-vision.safetensors`) copiada del modelo base, aunque no fue evaluada en las metricas de precision del autor.
- Prediccion multi-token mediante la capa MTP incluida en los shards de GPU.
- Embeddings N-gram adicionales mediante tabla dedicada, con version BF16 por defecto y version int8 opcional.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita en la informacion.

## Casos de uso

- Despliegue local en GPU con exllamav3: el modelo ocupa 21,27 GB en shards de GPU (20,80 GB sin la capa MTP), lo que permite ejecutarlo en tarjetas de 24 GB con la tabla N-gram en RAM del sistema o mapeada desde NVMe.
- Generacion de codigo en pipelines de desarrollo: el conjunto de evaluacion code16k muestra una divergencia KL de 0,0190 y un top-1 del 96,06% frente al BF16, adecuado para autocompletado y generacion de codigo donde se busca fidelidad al modelo original con menor huella de VRAM.
- Asistentes conversacionales multi-turno: el modelo conserva el comportamiento de chat del base (KL de 0,0228 y top-1 del 95,44% en turnos de asistente sobre dom6), apropiado para atencion al cliente y asistentes internos.
- Herramientas y function calling: el conjunto dom6 incluye filas de tool calls, y la calibracion cubre este dominio, por lo que el modelo es utilizable en orquestacion de herramientas y agentes.
- Razonamiento matematico y cientifico: la calibracion incluye razonamiento matematico y trazas cientificas, lo que respalda su uso en tutoria y resolucion de problemas paso a paso.
- Procesamiento de documentos con vision: la torre de vision en BF16 permite tareas de imagen a texto, aunque el autor no publica metricas de precision para esta ruta.
- Inferencia en entornos con poca VRAM: la tabla N-gram opcional en int8 (21,8 GB frente a 41,0 GB en BF16) reduce el requisito de memoria del sistema para el despliegue.

## Benchmarks y rendimiento

El autor publica divergencia KL y acuerdo top-1 frente al modelo base BF16, medidos con `vcruz305/Top-and-KLD` en `transformers` con aritmetica float64 sobre un vocabulario de 248.077 tokens. Los conjuntos son dom6 (36 filas, 49.583 tokens; 6 dominios: codigo, tool calls, razonamiento, chat, multilingue y prosa) y code16k (8 filas de codigo, 16.384 tokens).

| Modelo | dom6 todos los tokens: KL / top-1 | dom6 turnos de asistente: KL / top-1 | code16k: KL / top-1 |
|---|---|---|---|
| v3, tabla N-gram BF16 (por defecto) | 0,1196 / 90,68% | 0,0228 / 95,44% | 0,0190 / 96,06% |
| v3, tabla N-gram 8 bits (opcional) | 0,1184 / 90,73% | 0,0231 / 95,49% | 0,0198 / 96,06% |
| v2 4,08 bpw | 0,1245 / 90,33% | 0,0249 / 95,04% | 0,0192 / 95,80% |
| Pesos BF16 sin cuantizar en exllamav3 | 0,0996 / 92,08% | 0,0144 / 96,30% | 0,0134 / 96,85% |

El autor advierte que la ultima fila es el suelo del runtime (pesos sin cuantizar ejecutados en exllamav3, no en `transformers`), por lo que parte de la KL de cada cuantizacion proviene de diferencias entre runtimes. Los numeros no son comparables con los de otros arneses de evaluacion, y dom6 es un conjunto pequeno (36 filas), por lo que diferencias de pocos puntos porcentuales estan dentro del ruido. La tabla N-gram en 8 bits se midio dequantizando primero a BF16, con diferencia dentro del ruido. La evaluacion cubre solo la ruta de texto; la torre de vision y la capa MTP no se evaluaron.

## Requisitos de hardware

- VRAM estimada para pesos en GPU: 21,27 GB con capa MTP (20,80 GB sin ella), segun los tres shards `model-0000{1,2,3}-of-00003.safetensors`.
- Memoria adicional para la tabla N-gram: 41,0 GB en BF16 o 21,8 GB en la version int8 opcional; no necesita VRAM porque puede residir en RAM del sistema o mapearse desde NVMe.
- GPU recomendadas: tarjetas con al menos 24 GB de VRAM para los pesos en GPU (por ejemplo, RTX 4090, A100, H100); no se especifican modelos concretos en la informacion.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas, siempre que la tabla N-gram se ubique fuera de la VRAM.
- Opciones de despliegue: exllamav3 (libreria nativa del formato EXL3); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan indicadas en la informacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.36bpw-v3 (este) | 11.070.949.872 (safetensors) | no disponible | KL 0,1196 / top-1 90,68% (dom6) | apache-2.0 | Hugging Face, exllamav3 |
| Qwen4-35B-A3B-EXL3 4,08 bpw (v2) | no disponible | no disponible | KL 0,1245 / top-1 90,33% (dom6) | apache-2.0 | Hugging Face, exllamav3 |
| Qwen4-35B-A3B BF16 (base) | no disponible | no disponible | referencia (KL 0,0996 en exllamav3) | apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas por el autor; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de precision es del propio autor con sus conjuntos de prueba; no es comparable con resultados de otros arneses y dom6 es un conjunto pequeno (36 filas), por lo que las diferencias pequenas estan dentro del ruido.
- La KL medida incluye diferencias entre runtimes (`transformers` frente a exllamav3), no solo el efecto de la cuantizacion; el suelo del runtime sin cuantizar es KL 0,0996 en dom6.
- La torre de vision y la capa MTP no se evaluaron; su fidelidad respecto al base no esta medida.
- Dos expertos enrutados (capa 10 experto 8 y capa 11 experto 193) se cuantizaron sin calibracion, lo que puede afectar a su comportamiento.
- La tabla N-gram por defecto ocupa 41,0 GB en BF16; su gestion fuera de la VRAM anade complejidad de despliegue.
- El modelo solo es utilizable con exllamav3; no se indica compatibilidad con otros runtimes.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jayleaton/Qwen4-35B-A3B-EXL3-4.36bpw-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version v2 (4,08 bpw): https://huggingface.co/jayleaton/Qwen4-35B-A3B-EXL3
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Herramienta de evaluacion Top-and-KLD: https://github.com/vcruz305/Top-and-KLD
- Perfil del autor en X: https://x.com/jayleaton
- Apoyo al autor: https://buymeacoffee.com/jayleaton
- Apoyo al autor: https://ko-fi.com/jayleaton
