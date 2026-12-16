# 1bit-MONSTER/ZAYA1-reasoning-base-GGUF

## Resumen

ZAYA1-reasoning-base-GGUF es una conversion a formato GGUF del modelo base ZAYA1-reasoning-base de Zyphra, realizada por el proyecto 1bit-MONSTER. Se trata de un modelo de arquitectura MoE (mixture of experts) de aproximadamente 8.840 millones de parametros totales, con 40 capas y 16 expertos, disenado para tareas de razonamiento y generacion de texto. La conversion preserva el checkpoint original de estilo Megatron de Zyphra, que transformers no puede cargar, y lo remapea al layout estandar de ZAYA mediante un conversor propio incluido en un fork de llama.cpp.

La relevancia de esta ficha radica en que permite ejecutar el modelo fuera del ecosistema de entrenamiento original, con cuantizaciones verificadas mediante metricas de divergencia KL frente a la referencia BF16. El repositorio incluye cuatro variantes (BF16, Q8_0, Q6_K y Q4_K_M) con calidad medida, siendo Q8_0 la recomendada por el autor al ser la mas pequena que cumple su umbral de calidad (KLD medio <= 0.03 y coincidencia top-1 >= 95 %). El modelo hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), 40 capas, 16 expertos, rope theta 1e6 |
| Parametros totales | 8.840.233.464 (~8,84 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base ZAYA1-reasoning-base de Zyphra emplea una arquitectura MoE con 40 capas y 16 expertos por capa, con un total de aproximadamente 8,84 mil millones de parametros. El checkpoint original sigue el layout de estilo Megatron, que no es compatible con transformers; el conversor de 1bit-MONSTER remapea los tensores al layout estandar de ZAYA, incluyendo la escritura de los pesos de la convolucion agrupada en orden tap-major que espera el grafo de llama.cpp. Segun la model card, convertir Zyphra/ZAYA1-8B-legacy por esta via produce tensores byte-identicos a los de Zyphra/ZAYA1-8B.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El sufijo "reasoning" y la plantilla de chat del modelo, que responde pensando primero, sugieren un entrenamiento orientado a razonamiento, pero no se aportan datos concretos al respecto. El modelo se ejecuta mediante un fork de llama.cpp de 1bit-MONSTER (rama 1bit/hrx-vulkan-patched), ya que el llama.cpp upstream no incluye soporte para ZAYA.

## Capacidades

- Generacion de texto y razonamiento: el modelo responde a prompts de chat con su propia plantilla, generando primero un bloque de razonamiento (etiquetas think) antes de la respuesta final.
- Modelo base: al ser un base model, esta orientado a continuacion de texto y razonamiento, no a instrucciones post-entrenadas; el autor senala que la perplejidad en texto crudo favorece a los modelos base frente a los post-entrenados.
- Conversacion multi-turno: etiquetado como "conversational" en los metadatos del Hub.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque la naturaleza de razonamiento del modelo lo hace apto para cadenas de pensamiento.
- Capacidades especiales: modo de razonamiento previo a la respuesta (thinking first); sin vision ni audio documentados.

## Casos de uso

- Razonamiento en local con GPU consumer: el modelo en Q4_K_M (5,57 GB) o Q8_0 (9,49 GB) cabe en GPUs de gama alta consumer y permite ejecutar tareas de razonamiento sin depender de la nube, con decodificacion de 89-91 tok/s en Radeon 8060S (Vulkan).
- Generacion de texto de alta fidelidad: la variante Q8_0 mantiene una coincidencia top-1 del 95,64 % frente a BF16 con 9,49 GB, adecuada para aplicaciones donde la fidelidad al modelo original es critica y el espacio es limitado.
- Investigacion sobre cuantizacion: el repositorio publica metricas de divergencia KL y coincidencia top-1 para cada cuantizacion con un instrumento reproducible (llama-perplexity --kl-divergence), lo que lo convierte en una referencia para estudiar el impacto de la cuantizacion en modelos MoE.
- Evaluacion de modelos base: al ser un base model con perplejidad medida en Wikitext-2 (10,15 ± 0,22 en Q4_K_M), es util como punto de partida para fine-tuning o para benchmarks de perplejidad.
- Despliegue en entornos con memoria unificada: el modelo corre en hardware Strix Halo (AMD Ryzen AI Max+ 395 con Radeon 8060S) con prefill de 2.425 tok/s y decode de 113 tok/s en Q4_K_M, lo que lo hace viable en equipos con memoria unificada de gran capacidad.
- Integracion en pipelines de chat: la plantilla de chat propia y el etiquetado "conversational" permiten usarlo en asistentes conversacionales que requieran razonamiento previo a la respuesta.

## Benchmarks y rendimiento

El autor publica metricas de calidad de cuantizacion (divergencia KL y coincidencia top-1 frente a BF16) y de rendimiento en hardware concreto, pero no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K).

| Metrica | BF16 | Q8_0 | Q6_K | Q4_K_M |
|---|---|---|---|---|
| Tamano | 17,74 GB | 9,49 GB | 7,35 GB | 5,57 GB |
| KLD medio vs BF16 | 0,0000 | 0,0073 | 0,0348 | 0,1450 |
| Coincidencia top-1 | 100,00 % | 95,64 % | 90,10 % | 80,69 % |
| Cumple umbral del autor | referencia | si | no | no |

Perplejidad en Wikitext-2 (60 chunks de 512 tokens): Q4_K_M en Vulkan (Radeon 8060S) = 10,15 ± 0,22; BF16 = 9,8658 ± 0,6083 en las ventanas de la medicion de KLD. El modelo post-entrenado ZAYA1-8B obtiene 32,13 en la misma prueba de perplejidad en texto crudo.

Rendimiento medido en Strix Halo (AMD Ryzen AI Max+ 395, Radeon 8060S) con Q4_K_M:

| Medicion | tok/s |
|---|---|
| Prefill pp512 | 2.425 ± 273 |
| Decode tg128 | 113 ± 11,3 |
| Decode en chat (Vulkan) | 89-91 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas overhead. Q4_K_M ~5,57 GB, Q6_K ~7,35 GB, Q8_0 ~9,49 GB, BF16 ~17,74 GB.
- GPU recomendadas: el autor ha medido en Radeon 8060S (Strix Halo, memoria unificada); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: Q4_K_M y Q6_K caben en GPUs consumer de 8-12 GB; Q8_0 requiere al menos ~10-12 GB; BF16 requiere ~18-20 GB.
- Opciones de despliegue: 1bit engine (`1bit serve -m ... --device hrx`) y fork de llama.cpp de 1bit-MONSTER (rama 1bit/hrx-vulkan-patched). El llama.cpp upstream no soporta ZAYA. No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: prefill 2.425 tok/s y decode 113 tok/s en Q4_K_M sobre Strix Halo; decode en chat 89-91 tok/s en Vulkan. No se aportan datos para otras GPUs.

## Comparativa con modelos similares

No se dispone de datos de comparacion con modelos de la misma categoria en la informacion proporcionada. La unica referencia interna es el modelo post-entrenado ZAYA1-8B, que obtiene peor perplejidad en texto crudo (32,13 frente a 10,15 del base en Q4_K_M), lo cual es esperable al comparar un base model con uno post-entrenado. No se han publicado comparativas con otros MoE de ~8B en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de instrucciones: no esta post-entrenado para seguir instrucciones generales; su uso optimo es continuacion de texto, razonamiento o fine-tuning.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad; como modelo base, la tendencia a alucinar no esta mitigada por RLHF.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base; se debe mantener la atribucion a Zyphra y al proyecto 1bit engine.
- Dependencia de un fork: el modelo solo funciona con el fork de llama.cpp de 1bit-MONSTER y su conversor especifico; los GGUFs deben provenir de ese conversor porque escribe los pesos de la convolucion agrupada en orden tap-major que espera el grafo. El llama.cpp upstream no soporta ZAYA.
- Cuantizaciones Q6_K y Q4_K_M no cumplen el umbral de calidad del autor (KLD <= 0,03 y top-1 >= 95 %): usar solo cuando el tamano importa mas que la fidelidad.
- Sin soporte de Loom card en el pin actual (port en seguimiento, engine#3741).
- Los datos de rendimiento provienen de una unica ventana en una maquina compartida (Strix Halo), por lo que la variabilidad puede ser alta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/ZAYA1-reasoning-base-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-reasoning-base
- Proyecto 1bit engine: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Pull request del conversor (llama.cpp #14): https://github.com/1bit-MONSTER/llama.cpp/pull/14
- Familia de modelos 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
