# cjiao/dclm-400m-4x-epoch1

## Resumen
dclm-400m-4x-epoch1 es un checkpoint intermedio de un modelo de lenguaje causal de 411,7 millones de parámetros entrenado con el corpus DCLM. Lo publica el usuario cjiao en Hugging Face y forma parte de una ejecución DCLM 400M-4x de 32,9B de tokens repartidos en 5 épocas sobre DCLM-RefinedWeb con el clasificador fastText de DCLM. El fichero `epoch_1.pt` corresponde al paso 6.144, es decir, unas 3.145.728 secuencias o alrededor de 6,4B de tokens.

El modelo usa la librería `open_lm` (clase `OpenLMforCausalLM`), con arquitectura transformer de 24 capas, dimensión 1.024, 8 cabezas, SwiGLU, rotary embeddings, qk-norm y LayerNorm de ganancia, con ventana de 2.048 tokens y tokenizador GPT-NeoX de 50.432 entradas. Es relevante ahora como pieza reproducible para estudiar dinámicas de escalado y curvas de entrenamiento en el régimen de 400M con recetas DCLM, porque publica el checkpoint intermedio en lugar de solo el final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (open_lm `d=1024_l=24_h=8`), SwiGLU, rotary embeddings, qk-norm, gain-only LayerNorm |
| Parametros totales | 411,7M |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `epoch_1.pt` (`state_dict` de PyTorch, solo pesos) |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso configurado como `d=1024_l=24_h=8`: 24 capas, dimensión de modelo 1.024 y 8 cabezas de atención. Emplea SwiGLU como MLP, rotary positional embeddings, qk-norm en el cálculo de atención y gain-only LayerNorm, con tokenizador GPT-NeoX de vocabulario 50.432 y longitud de secuencia 2.048. Totaliza 411,7M de parámetros.

El entrenamiento sigue una receta DCLM 400M-4x con 32,9B de tokens planificados en 5 épocas, batch size 512, lr 3e-3 con warm-up de 2.000 pasos y decaimiento coseno hasta 3e-5, weight decay 0,033, z-loss 1e-4 y semilla 124. Los datos son DCLM-RefinedWeb global-shard_01, shards locales 0–1, filtrados con el clasificador fastText de DCLM al umbral de DCLM-Baseline. El checkpoint publicado corresponde a la época 1, paso 6.144 (3.145.728 secuencias, ~6,4B tokens), solo con pesos y sin estado del optimizador.

## Capacidades
- Generación de texto autoregresiva con contexto de 2.048 tokens.
- Modelado de lenguaje causal y evaluación de perplejidad, uso principal de un checkpoint intermedio OpenLM.
- Capacidad emergente limitada por escala (411,7M) y por el estado intermedio (~6,4B tokens consumidos): no consta soporte fiable de razonamiento complejo o código en producción.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible en la información del repositorio.
- Capacidades especiales (modo think, visión, audio): no disponibles.

## Casos de uso
- Investigación de curvas de entrenamiento: analizar la evolución de la pérdida en la época 1 y compararla con los checkpoints posteriores de la misma ejecución.
- Reproducibilidad de recetas DCLM: servir como punto de control intermedio verificable para reproducir filtrado fastText y parámetros de entrenamiento (lr, warm-up, wd, z-loss).
- Estudio de tokenizadores: analizar el comportamiento del tokenizador GPT-NeoX de 50.432 entradas en el régimen de 400M.
- Experimentos de ablación controlada: cargar el checkpoint con `OpenLMforCausalLM` y la configuración `d=1024_l=24_h=8` para evaluar modificaciones en inferencia.
- Inferencia de bajo coste en entornos de laboratorio: 411,7M de parámetros permiten despliegue en GPU de consumo, útil para pruebas rápidas de prompts y perplejidad.
- Generación de texto experimental: pruebas con contexto de 2.048 tokens para estudiar degradación y perplejidad antes de comparar con el modelo final.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en fp32: ~1,65 GB solo de pesos, más overhead de activaciones para contexto de 2.048; en fp16/bf16 ~0,82 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobradas para este tamaño.
- Cabe en consumer GPU: sí, en tarjetas de 4 GB o más con precisión bf16/fp16.
- Opciones de despliegue: la model card indica carga con `open_lm` (`OpenLMforCausalLM`); vLLM, llama.cpp, Ollama y TGI no están confirmados para este formato de checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dclm-400m-4x-epoch1 | 411,7M | 2.048 | no disponible | Hugging Face (cjiao) |
| Otros checkpoints DCLM 400M-4x | ~411,7M | 2.048 | no disponible | Repositorios DCLM/open_lm |
| Modelos OpenLM de escala 400M | ~400M | variable | no disponible | open_lm |

La comparativa detallada con modelos concretos no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Checkpoint intermedio: ha consumido unos 6,4B de tokens de 32,9B planificados; su calidad es inferior a la del modelo final.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus DCLM-RefinedWeb filtrado puede conservar sesgos del texto web.
- Riesgo de alucinación: alto en generación abierta por tamaño reducido y estado intermedio.
- Limitaciones de contexto: 2.048 tokens; sin documentos largos ni conversaciones extensas.
- Idiomas: no especificados en el repositorio; no asumir multilingüismo.
- Restricciones de licencia: no disponible; verificar antes de uso comercial.
- Formato: el fichero `epoch_1.pt` contiene solo `state_dict`, sin estado del optimizador; requiere la configuración `d=1024_l=24_h=8` para cargar con `open_lm`.
- Uso en producción: no recomendado sin evaluación adicional; es un artefacto de investigación.

## Enlaces
- Hugging Face: https://huggingface.co/cjiao/dclm-400m-4x-epoch1
- Paper DCLM: no disponible en la información proporcionada
- Repositorio open_lm: no disponible en la información proporcionada
- Demos: no disponible
