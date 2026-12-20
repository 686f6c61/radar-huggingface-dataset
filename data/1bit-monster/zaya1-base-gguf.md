# 1bit-MONSTER/ZAYA1-base-GGUF

## Resumen

ZAYA1-base-GGUF es la conversión a formato GGUF del modelo base ZAYA1-base, desarrollado originalmente por Zyphra y adaptada por el usuario 1bit-MONSTER para su uso en motores de inferencia basados en llama.cpp. Se trata de un modelo de arquitectura MoE (mixture of experts) con aproximadamente 8.840 millones de parámetros totales, diseñado como modelo base (sin ajuste conversacional) y publicado bajo licencia Apache 2.0. La conversión conserva el layout original tipo Megatron del checkpoint de Zyphra, que transformers no puede cargar directamente, y lo remapea al layout estándar de ZAYA mediante un conversor propio.

La relevancia de esta ficha radica en que ofrece variantes cuantizadas (BF16, Q8_0, Q6_K y Q4_K_M) con métricas de calidad medidas rigurosamente (KLD y coincidencia top-1 frente a la referencia BF16), lo que permite a desarrolladores elegir el equilibrio entre tamaño y fidelidad. El modelo está pensado para ejecutarse en GPUs HRX (Radeon 8060S en Strix Halo) mediante el fork de llama.cpp de 1bit-MONSTER, ya que el llama.cpp upstream no soporta aún el bloque ZAYA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), 40 capas, 16 expertos, rope theta 1e6 |
| Parametros totales | 8.840.233.464 (aproximadamente 8,84 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 40 capas y 16 expertos, con un valor de rope theta de 1e6 y una ventana de contexto de 32.768 tokens. El checkpoint original de Zyphra sigue un layout tipo Megatron que transformers no puede cargar; el conversor de 1bit-MONSTER remapea los tensores al layout estándar de ZAYA, incluyendo la escritura de los pesos de la convolución agrupada en orden tap-major que espera el grafo de inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en esta variante base. La model card indica que la conversión de `Zyphra/ZAYA1-8B-legacy` mediante este método produce tensores byte-idénticos a los de `Zyphra/ZAYA1-8B`, lo que valida la fidelidad del conversor. El modelo se distribuye como modelo base, sin post-entrenamiento conversacional; la versión post-entrenada ZAYA1-8B obtiene una perplejidad de 32,13 en el mismo test de Wikitext-2, frente a 8,53 del base cuantizado Q4_K_M.

## Capacidades

- Generación de texto autoregresiva como modelo base (sin ajuste conversacional).
- Razonamiento y modelado de lenguaje general, evaluado mediante perplejidad en Wikitext-2.
- Soporte de contexto largo de hasta 32.768 tokens.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Fine-tuning específico de dominio: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajuste supervisado en tareas concretas (clasificación, extracción, resumen) sin restricciones comerciales.
- Evaluación de cuantizaciones en pipelines de investigación: las métricas de KLD y coincidencia top-1 publicadas permiten comparar el impacto de cada cuantización en un entorno controlado antes de desplegar.
- Inferencia en hardware de consumo con Q4_K_M: el archivo de 5,57 GB cabe en GPUs integradas como la Radeon 8060S (Strix Halo), con 146 tok/s de decodificación medidos, adecuado para prototipos locales.
- Generación de texto en entornos con memoria limitada: Q8_0 (9,49 GB) ofrece el mejor equilibrio calidad/tamaño según el criterio del autor (KLD 0,0069, top-1 95,78 %), útil para servidores con VRAM moderada.
- Investigación sobre arquitecturas MoE: el modelo permite estudiar el comportamiento de 16 expertos en 40 capas con rope theta 1e6 sin necesidad de infraestructura de gran escala.
- Base para destilación o experimentos de decodificación especulativa: al disponer de referencia BF16 y cuantizaciones con métricas de divergencia, es útil como modelo profesor o alumno en estudios de compresión.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad Wikitext-2 (Q4_K_M, Vulkan, Radeon 8060S, 60 chunks de 512 tokens) | 8,53 ± 0,17 |
| Perplejidad Wikitext-2 (BF16, referencia, 8 chunks) | 7,5074 ± 0,4293 |
| Perplejidad Wikitext-2 (ZAYA1-8B post-entrenado, mismo test) | 32,13 |
| Prefill pp512 (Q4_K_M, Strix Halo HRX) | 2.775 ± 347 tok/s |
| Decode tg128 (Q4_K_M, Strix Halo HRX) | 146 ± 8,3 tok/s |

Calidad de cuantización medida frente a logits BF16 de referencia (llama-perplexity --kl-divergence, CPU, 8 chunks de 512 tokens):

| Archivo | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| ZAYA1-base-BF16.gguf (referencia) | 17,74 GB | 0,0000 | 100,00 % |
| ZAYA1-base-Q8_0.gguf | 9,49 GB | 0,0069 | 95,78 % |
| ZAYA1-base-Q6_K.gguf | 7,35 GB | 0,0438 | 89,02 % |
| ZAYA1-base-Q4_K_M.gguf | 5,57 GB | 0,1798 | 80,00 % |

El criterio del autor para recomendar un archivo es KLD medio ≤ 0,03 y coincidencia top-1 ≥ 95 %; solo Q8_0 cumple ese umbral.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,74 GB para BF16, 9,49 GB para Q8_0, 7,35 GB para Q6_K y 5,57 GB para Q4_K_M (tamaños de archivo; la VRAM real depende de la ventana de contexto y del backend).
- GPU recomendadas: el autor ha validado en AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo, ruta HRX Vulkan). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: Q4_K_M (5,57 GB) y Q6_K (7,35 GB) caben en GPUs integradas y en tarjetas de consumo con 8 GB o más; Q8_0 requiere al menos 10 GB; BF16 requiere alrededor de 18 GB.
- Opciones de despliegue: motor 1bit (comando `1bit serve -m ZAYA1-base-Q4_K_M.gguf --device hrx`) sobre el fork de llama.cpp de 1bit-MONSTER (rama `1bit/hrx-vulkan-patched`). El llama.cpp upstream no soporta el bloque ZAYA. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput estimados: prefill pp512 de 2.775 ± 347 tok/s y decode tg128 de 146 ± 8,3 tok/s medidos en Strix Halo con Q4_K_M, `llama-bench -p 512 -n 128 -r 3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZAYA1-base-GGUF (este) | 8,84 mil millones (MoE) | 32.768 | Apache 2.0 | GGUF, motor 1bit / fork llama.cpp |
| Zyphra/ZAYA1-base (original) | 8,84 mil millones (MoE) | no disponible | Apache 2.0 | Checkpoint Megatron, transformers no lo carga |
| Zyphra/ZAYA1-8B (post-entrenado) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría (por ejemplo, otros MoE de ~8B como Mixtral o Qwen-MoE) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado para conversación: las respuestas no estarán alineadas ni seguirán instrucciones de forma fiable.
- Riesgo de alucinación propio de un modelo base sin post-entrenamiento; no se han publicado evaluaciones de sesgos.
- El llama.cpp upstream no soporta ZAYA; el despliegue requiere el fork de 1bit-MONSTER y archivos GGUF generados por su conversor (los pesos de la convolución agrupada deben estar en orden tap-major).
- Las cuantizaciones Q6_K y Q4_K_M no alcanzan el umbral de calidad del autor (KLD ≤ 0,03 y top-1 ≥ 95 %); deben usarse solo cuando el tamaño prime sobre la fidelidad.
- No se documentan idiomas soportados; no se recomienda asumir cobertura multilingüe sin evaluación previa.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original y las condiciones del fork de llama.cpp utilizado.
- No hay soporte documentado en vLLM, TGI, Ollama ni en GPUs NVIDIA; la validación se limita a Strix Halo con Vulkan.
- El rendimiento medido corresponde a una única ventana en una máquina compartida, por lo que las cifras de throughput pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/ZAYA1-base-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-base
- Repositorio del motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Pull request del conversor: https://github.com/1bit-MONSTER/llama.cpp/pull/14
- Familia de modelos 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
