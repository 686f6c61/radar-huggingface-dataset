# 1bit-MONSTER/ZAYA1-base-GGUF

## Resumen

ZAYA1-base-GGUF es la conversion a formato GGUF del modelo base Zyphra/ZAYA1-base, realizada por el usuario 1bit-MONSTER. Se trata de un modelo de arquitectura MoE (mixture of experts) de aproximadamente 8.840 millones de parametros en pesos completos, publicado bajo licencia Apache 2.0. El repositorio ofrece cuatro cuantizaciones (BF16, Q8_0, Q6_K y Q4_K_M) junto con validaciones de perplejidad y divergencia KL frente a la referencia en precision completa.

La relevancia de esta publicacion radica en que el checkpoint original de Zyphra emplea un layout estilo Megatron que transformers no puede cargar directamente; el conversor de 1bit-MONSTER lo remapea al layout estandar de ZAYA y genera GGUF compatibles con su fork de llama.cpp. Ademas, el repositorio documenta de forma inusual y rigurosa las metricas de calidad de cada cuantizacion, lo que facilita elegir el compromiso entre tamano y fidelidad.

El modelo se distribuye con un contexto de 32.768 tokens (segun la ficha del archivo Q4_K_M), rope theta de 1e6 y 40 capas con 16 expertos en la variante de 8B. Es un modelo base, no ajustado por instrucciones, orientado a generacion de texto y tareas de continuacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), 40 capas, 16 expertos (variante 8B); layout Megatron remapeado a layout ZAYA |
| Parametros totales | 8.840.233.464 (~8,84 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base ZAYA1-base de Zyphra emplea una arquitectura MoE con 40 capas y 16 expertos en su variante de 8B, con rope theta de 1e6 y una ventana de contexto de 32.768 tokens. El checkpoint original de Zyphra sigue un layout estilo Megatron que transformers no puede cargar; el conversor de 1bit-MONSTER remapea los tensores al layout estandar de ZAYA. Segun la model card, convertir Zyphra/ZAYA1-8B-legacy de esta forma produce tensores identicos byte a byte a los de Zyphra/ZAYA1-8B, lo que sirve como validacion del proceso de conversion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo original mas alla de la propia arquitectura MoE. La model card menciona que el modelo base puntua mejor en perplejidad sobre texto crudo que la version post-entrenada ZAYA1-8B (8,53 frente a 32,13 en wikitext-2), lo cual es coherente con el comportamiento habitual de los modelos base.

## Capacidades

- Generacion de texto y continuacion de secuencias (modelo base, sin ajuste por instrucciones).
- Razonamiento y conocimiento general derivados del entrenamiento base, aunque no se documentan evaluaciones especificas.
- Capacidad conversacional limitada: el tag "conversational" aparece en el Hub, pero al ser un modelo base no esta alineado para seguir instrucciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion y experimentacion con arquitecturas MoE: el modelo permite estudiar el comportamiento de un MoE de ~8,8 B en tareas de continuacion de texto y comparar cuantizaciones con las metricas de KLD publicadas.
- Generacion de texto en local con recursos moderados: la cuantizacion Q4_K_M (5,57 GB) cabe en GPUs de consumo y permite ejecutar el modelo en equipos con 8-12 GB de VRAM.
- Base para fine-tuning posterior: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajustes especificos de dominio antes de cuantizar.
- Evaluacion de pipelines de cuantizacion: las tablas de KLD y same top-1 publicadas permiten validar herramientas de cuantizacion propias contra una referencia conocida.
- Despliegue en entornos con restricciones de memoria: la variante Q8_0 (9,49 GB) ofrece un equilibrio documentado entre fidelidad y tamano para servidores con GPU de 12-16 GB.
- Integracion en el ecosistema 1bit engine: el modelo esta disenado para ejecutarse con `1bit serve` sobre GPUs HRX y el fork de llama.cpp de 1bit-MONSTER, por lo que encaja en flujos de trabajo que ya usen esa infraestructura.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son metricas de perplejidad y calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Perplejidad wikitext-2 (Q4_K_M, Vulkan, Radeon 8060S, 60 chunks de 512 tokens) | 8,53 ± 0,17 |
| Perplejidad wikitext-2 (ZAYA1-8B post-entrenado, misma prueba) | 32,13 |
| Perplejidad de referencia BF16 (ventanas de la prueba de KLD) | 7,5074 ± 0,4293 |

Calidad de cuantizacion frente a BF16 (instrumento `llama-perplexity --kl-divergence`, CPU, 8 chunks de 512 tokens, wikitext-2):

| Archivo | Tamano | KLD medio vs BF16 | Same top-1 |
|---|---|---|---|
| ZAYA1-base-BF16.gguf (referencia) | 17,74 GB | 0,0000 | 100,00 % |
| ZAYA1-base-Q8_0.gguf | 9,49 GB | 0,0069 | 95,78 % |
| ZAYA1-base-Q6_K.gguf | 7,35 GB | 0,0438 | 89,02 % |
| ZAYA1-base-Q4_K_M.gguf | 5,57 GB | 0,1798 | 80,00 % |

Rendimiento medido en AMD Ryzen AI Max+ 395 (Radeon 8060S, Strix Halo) con Q4_K_M:

| Medicion | Tok/s |
|---|---|
| Prefill pp512 | 2.775 ± 347 |
| Decode tg128 | 146 ± 8,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 ~17,74 GB; Q8_0 ~9,49 GB; Q6_K ~7,35 GB; Q4_K_M ~5,57 GB (tamanos de archivo, la VRAM real depende del contexto y del backend).
- GPU recomendadas: el modelo se ha probado en Radeon 8060S (GPU integrada de Strix Halo) mediante Vulkan. Para BF16 se necesitan GPUs con 24 GB o mas (A100, H100, RTX 4090); para Q8_0, GPUs de 12-16 GB; para Q4_K_M, GPUs de consumo de 8 GB en adelante.
- Cabe en GPU de consumo: si, con Q4_K_M (5,57 GB) y Q6_K (7,35 GB) en tarjetas de 8-12 GB; Q8_0 requiere al menos 12 GB.
- Opciones de despliegue: el modelo esta pensado para el fork de llama.cpp de 1bit-MONSTER (rama `1bit/hrx-vulkan-patched`) y el 1bit engine (`1bit serve -m ZAYA1-base-Q4_K_M.gguf --device hrx`). Segun la model card, el llama.cpp upstream no soporta el modelo ZAYA, por lo que no es desplegable directamente con vLLM, Ollama o TGI sin soporte adicional.
- Latencia y throughput: en Radeon 8060S con Q4_K_M, prefill de 2.775 tok/s y decode de 146 tok/s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el unico modelo comparable mencionado es Zyphra/ZAYA1-8B (version post-entrenada del mismo modelo base), con perplejidad de 32,13 en wikitext-2 frente a 8,53 de este modelo base en la misma prueba, y Zyphra/ZAYA1-8B-legacy, cuyo checkpoint produce tensores identicos tras la conversion.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ZAYA1-base-GGUF (este) | ~8,84 B | 32.768 | Apache 2.0 | GGUF |
| Zyphra/ZAYA1-8B | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |
| Zyphra/ZAYA1-8B-legacy | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: no sigue ordenes ni mantiene conversaciones alineadas de forma fiable.
- Riesgo de alucinacion inherente a los modelos base; no hay evaluaciones de factualidad publicadas.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- Las cuantizaciones Q6_K y Q4_K_M no alcanzan el umbral de calidad del autor (KLD <= 0,03 y same top-1 >= 95 %); Q4_K_M presenta un KLD de 0,1798 y solo un 80 % de same top-1, con perdida notable de fidelidad.
- El modelo requiere el fork de llama.cpp de 1bit-MONSTER; el llama.cpp upstream no soporta ZAYA, lo que limita la portabilidad a otros backends.
- Los GGUF deben provenir del conversor de 1bit-MONSTER, que escribe los pesos de la convolucion agrupada en orden tap-major; conversiones propias pueden producir resultados incorrectos.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin alineacion, cualquier despliegue en produccion requerira ajuste posterior y evaluacion de seguridad.
- La model card indica que la tarjeta "Loom" fue eximida (`no-loom-yet: zaya`) porque no existe ruta Loom para el bloque ZAYA en la version fijada; el port esta pendiente en engine#3741.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/ZAYA1-base-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-base
- Fork de llama.cpp de 1bit-MONSTER: https://github.com/1bit-MONSTER/llama.cpp
- Pull request de conversion: https://github.com/1bit-MONSTER/llama.cpp/pull/14
- 1bit engine: https://github.com/1bit-MONSTER/engine
- Familias de modelos de 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
