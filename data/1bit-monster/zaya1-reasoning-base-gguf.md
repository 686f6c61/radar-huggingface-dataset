# 1bit-MONSTER/ZAYA1-reasoning-base-GGUF

## Resumen

ZAYA1-reasoning-base-GGUF es la conversión a formato GGUF del modelo base Zyphra/ZAYA1-reasoning-base, realizada por el usuario 1bit-MONSTER. El modelo original, desarrollado por Zyphra, es un modelo de arquitectura MoE (mixture of experts) de aproximadamente 8.840 millones de parámetros totales con 40 capas y 16 expertos, orientado a tareas de razonamiento y publicado bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que el checkpoint original de Zyphra emplea un layout estilo Megatron que transformers no puede cargar directamente, por lo que esta conversión (mediante un fork de llama.cpp) permite ejecutar el modelo en herramientas compatibles con GGUF como llama.cpp o el motor 1bit. El repositorio distribuye cuatro variantes de cuantización: BF16 (referencia de precisión completa), Q8_0 (recomendada), Q6_K y Q4_K_M.

El autor advierte explícitamente que Q6_K y Q4_K_M quedan por debajo de su umbral de calidad (95 % de coincidencia top-1 frente al BF16), por lo que la única cuantización recomendada es Q8_0, con 9,49 GB de tamaño y 95,64 % de coincidencia top-1. El contexto configurado en la variante de 8B es de 32.768 tokens, con rope theta 1e6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), 40 capas, 16 expertos, rope theta 1e6 |
| Parametros totales | 8.840.233.464 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 40 capas y 16 expertos, con un total de 8.840.233.464 parámetros. El checkpoint original de Zyphra usa un layout estilo Megatron que transformers no puede cargar; el conversor del fork de llama.cpp de 1bit-MONSTER lo remapea al layout estándar de ZAYA, incluyendo la escritura de los pesos de la convolución agrupada en orden tap-major que espera el grafo de ejecución.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El nombre del modelo ("reasoning-base") y la mención de que responde a prompts de chat "pensando primero" sugieren un entrenamiento orientado a razonamiento con etiquetas think, pero no hay datos verificables en la ficha sobre el proceso de entrenamiento.

## Capacidades

- Generación de texto y razonamiento: el modelo responde a prompts de chat con su propia plantilla, razonando primero (etiquetas think).
- Modelo base: al tratarse de un modelo base, su comportamiento óptimo es la continuación de texto; el autor indica que la perplejidad en texto crudo favorece a los modelos base frente a los post-entrenados.
- Conversacional: la etiqueta "conversational" está presente y el modelo responde correctamente a preguntas conocidas con su plantilla de chat.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (visión, audio): no disponible.

## Casos de uso

- Investigación en razonamiento local: el modelo puede ejecutarse en hardware de consumo o en un Strix Halo (Ryzen AI Max+ 395) mediante el motor 1bit o llama.cpp, permitiendo experimentar con un MoE de 8,8B de parámetros sin depender de la nube.
- Re-cuantización y validación: el archivo BF16 (17,74 GB) sirve como referencia de precisión completa para generar nuevas cuantizaciones y medir su degradación mediante KLD y coincidencia top-1.
- Evaluación comparativa de cuantizaciones: el repositorio incluye mediciones reproducibles (wikitext-2, KLD, top-1) que permiten estudios sobre el impacto de Q8_0, Q6_K y Q4_K_M en un MoE de 8B.
- Experimentos de continuación de texto: al ser un modelo base, es adecuado para tareas de generación libre y scoring de perplejidad en pipelines de evaluación de modelos.
- Despliegue en entornos sin GPU dedicada: las variantes Q4_K_M (5,57 GB) y Q6_K (7,35 GB) caben en VRAM de consumo y permiten inferencia CPU/GPU mixta con llama.cpp, aceptando la pérdida de fidelidad.
- Integración en pipelines de razonamiento con plantilla de chat: el modelo responde a prompts conversacionales con su plantilla propia, por lo que puede usarse en prototipos de asistentes locales que requieran fases de razonamiento previas a la respuesta.

## Benchmarks y rendimiento

Calidad de cuantización frente al BF16 de referencia (wikitext-2, 8 ventanas de 512 tokens, CPU, llama-perplexity con KL-divergence):

| Archivo | Tamano | KLD media vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| BF16 (referencia) | 17,74 GB | 0,0000 | 100,00 % |
| Q8_0 (recomendada) | 9,49 GB | 0,0073 | 95,64 % |
| Q6_K | 7,35 GB | 0,0348 | 90,10 % (bajo el umbral) |
| Q4_K_M | 5,57 GB | 0,1450 | 80,69 % (bajo el umbral) |

Perplejidad en wikitext-2:

| Medicion | Valor |
|---|---|
| BF16, 8 ventanas de 512 tokens | 9,8658 ± 0,6083 |
| Q4_K_M, 60 chunks de 512 tokens (Vulkan, Radeon 8060S) | 10,15 ± 0,22 |
| ZAYA1-8B post-entrenado (misma prueba, referencia) | 32,13 |

Rendimiento medido en AMD Ryzen AI Max+ 395 (Radeon 8060S), Q4_K_M, llama-bench -p 512 -n 128 -r 3:

| Medicion | Valor |
|---|---|
| Prefill pp512 | 2.425 ± 273 tok/s |
| Decode tg128 | 113 ± 11,3 tok/s |
| Decode chat (Vulkan) | 89-91 tok/s |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según archivo: BF16 17,74 GB; Q8_0 9,49 GB; Q6_K 7,35 GB; Q4_K_M 5,57 GB (más overhead de contexto y buffers según implementación).
- GPU recomendadas: no disponible de forma explícita; el autor reporta mediciones en iGPU Radeon 8060S (Ryzen AI Max+ 395, Strix Halo). No hay datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: Q4_K_M (5,57 GB) y Q6_K (7,35 GB) caben en GPUs con 8 GB o más; Q8_0 (9,49 GB) requiere aproximadamente 10-12 GB de VRAM; BF16 requiere más de 18 GB.
- Opciones de despliegue: motor 1bit (`1bit serve -m ... --device hrx`) o el fork de llama.cpp de 1bit-MONSTER (rama `1bit/hrx-vulkan-patched`). El llama.cpp upstream no soporta el modelo ZAYA; los GGUF deben provenir del conversor del autor.
- Latencia y throughput: en Strix Halo con Q4_K_M, prefill de 2.425 tok/s y decode de 113 tok/s (llama-bench); 89-91 tok/s en modo chat con Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZAYA1-reasoning-base-GGUF (esta ficha) | 8,84B (MoE) | 32.768 | Apache 2.0 | GGUF, solo fork de llama.cpp de 1bit-MONSTER | Cuantizaciones validadas con KLD y top-1 |
| Zyphra/ZAYA1-reasoning-base | 8,84B (MoE) | no disponible | Apache 2.0 | Checkpoint original (layout Megatron) | Transformers no puede cargarlo directamente |
| Zyphra/ZAYA1-8B | no disponible | no disponible | no disponible | Hugging Face | Post-entrenado; PPL 32,13 en wikitext-2 frente a 9,87 del base BF16 |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros proveedores de tamaño similar.

## Limitaciones y advertencias

- Cuantizaciones Q6_K y Q4_K_M por debajo del umbral de calidad del autor (95 % de coincidencia top-1): Q6_K mide 90,10 % y Q4_K_M 80,69 %. Solo Q8_0 está recomendada.
- El modelo es un modelo base: su uso en chat depende de su plantilla propia y puede no seguir instrucciones de forma fiable como un modelo post-entrenado.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo base, la generación libre puede producir contenido incorrecto.
- Idiomas soportados no declarados: no hay garantía de calidad multilingüe.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el modelo base es de Zyphra y conviene revisar los términos del repositorio original.
- Dependencia de un fork: el llama.cpp upstream no soporta ZAYA; los GGUF solo funcionan con el conversor y el fork de 1bit-MONSTER, lo que limita la portabilidad a vLLM, TGI u otros motores.
- El repositorio ocupa 45,7 GB en total (incluye todas las cuantizaciones); descargar solo el archivo necesario.
- No hay tarjeta Loom para el bloque ZAYA en el pin del autor (port seguido en engine#3741), lo que indica que la ruta de ejecución no está validada en ese ecosistema.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/ZAYA1-reasoning-base-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-reasoning-base
- Pull request del conversor en llama.cpp: https://github.com/1bit-MONSTER/llama.cpp/pull/14
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Familia 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
