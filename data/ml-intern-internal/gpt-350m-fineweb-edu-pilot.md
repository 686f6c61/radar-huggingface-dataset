# ml-intern-internal/gpt-350m-fineweb-edu-pilot

## Resumen

`ml-intern-internal/gpt-350m-fineweb-edu-pilot` es un repositorio de investigación publicado por el usuario `ml-intern-internal` que contiene un script de preentrenamiento en PyTorch (`train.py`) para un modelo GPT-style decoder de aproximadamente 353 millones de parámetros, entrenado desde cero sobre el dataset FineWeb-Edu (configuración `sample-10BT`). El repositorio no contiene un modelo entrenado: según la propia model card, el entrenamiento todavía no se ha ejecutado y el checkpoint se subirá cuando finalice la ejecución.

El interés del proyecto es metodológico más que de rendimiento: documenta una receta de preentrenamiento completa y reproducible (optimizador, schedule de learning rate, tamaño de batch, precisión mixta) pensada para ejecutarse en una sola GPU consumer/prosumer (A10G de 24 GB) en aproximadamente una hora y con un coste estimado de 1,5 dólares. La arquitectura sigue la forma de `EleutherAI/pythia-410m`, la receta se ancla en Cerebras-GPT y los datos provienen de FineWeb-Edu.

Se trata, por tanto, de un piloto deliberadamente infraentrenado (presupuesto de unos 70 millones de tokens, aproximadamente 0,2 tokens por parámetro) cuyo objetivo es validar el pipeline de entrenamiento y publicación, no ofrecer un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (24 capas, d_model 1024, 16 cabezas, embeddings atados) |
| Parametros totales | ~353 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (no se publican pesos cuantizados) |
| Idiomas soportados | no disponible (el dataset FineWeb-Edu es mayoritariamente inglés, pero la model card no lo declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (según dependencias del script); no hay checkpoint publicado todavía |
| Vocabulario | 50304 tokens (tokenizer GPT-2, 50257 ampliado a múltiplo de 128) |
| Dataset de entrenamiento | HuggingFaceFW/fineweb-edu, config `sample-10BT` |
| Presupuesto de entrenamiento | ~70M tokens (~134 pasos), ~0,2 tokens/parámetro |
| Estado | entrenamiento no ejecutado; sin checkpoint |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar con 24 capas, dimensión de modelo 1024, 16 cabezas de atención, contexto de 1024 tokens y embeddings atados entre entrada y salida. La forma replica la de `EleutherAI/pythia-410m`, y la receta de entrenamiento se ancla en Cerebras-GPT (arXiv:2304.03208). El vocabulario de 50304 tokens corresponde al tokenizer GPT-2 (50257 tokens) rellenado hasta un múltiplo de 128.

La receta codificada en `train.py` especifica AdamW con betas (0.9, 0.95), eps 1e-8, weight decay 0.1 (excluyendo biases y normalizaciones) y grad clipping de 1.0. El learning rate alcanza un pico de 3e-4 tras 15 pasos de warmup y decae con schedule coseno hasta el 10% del pico. El batch global es de aproximadamente 524.000 tokens (16 de micro-batch × 32 de acumulación × 1024 de contexto), con autocast bf16 y atención SDPA. Los datos se transmiten en streaming desde `sample-10BT/train`, se empaquetan con separadores EOS y el 2% final se reserva para validación. El presupuesto total es de unos 70 millones de tokens (unas 134 pasos), con un límite de reloj de 55 minutos para garantizar que el checkpoint se suba siempre. No se menciona RLHF, DPO ni ninguna fase de alineación posterior.

## Capacidades

- No hay capacidades verificadas: el modelo no ha sido entrenado todavía y no existe checkpoint publicado.
- Cuando se ejecute el piloto, se espera generación de texto autoregresiva básica, limitada por el presupuesto de entrenamiento (0,2 tokens por parámetro).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara capacidad multilingüe explícita; el corpus FineWeb-Edu es predominantemente inglés.
- No se declara modo thinking, visión ni audio.

## Casos de uso

- Validación de pipelines de preentrenamiento: el repositorio sirve para probar de extremo a extremo un flujo de entrenamiento desde cero (streaming de datos, empaquetado, bf16, SDPA, subida de checkpoint) antes de escalar a modelos mayores.
- Reproducción de recetas: investigadores pueden ejecutar `train.py` y comparar la curva de pérdida con la de Cerebras-GPT o Pythia en el mismo régimen de tokens.
- Docencia y formación: el script de un solo archivo y el coste de aproximadamente 1,5 dólares en una A10G lo hacen adecuado para talleres prácticos de preentrenamiento.
- Benchmarking de hardware: permite medir throughput de entrenamiento en GPUs concretas con un batch global fijo de ~524k tokens.
- Experimentos de datos: al estar parametrizado sobre FineWeb-Edu `sample-10BT`, facilita comparar variantes del corpus manteniendo constante la receta.
- Base para fine-tuning posterior: una vez completado el piloto, el checkpoint podría servir como inicialización para tareas downstream de dominio específico, aunque su calidad será limitada por el infraentrenamiento.
- Pruebas de infraestructura de publicación: valida el ciclo de subida automática de checkpoints y el registro de métricas en Trackio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay cifras de pérdida medidas y que la tarjeta se reescribirá con la pérdida final de train/val cuando el entrenamiento concluya.

## Requisitos de hardware

- Entrenamiento: 1× A10G de 24 GB es suficiente según la model card; tiempo esperado de aproximadamente 1 hora y coste estimado de ~1,5 USD.
- VRAM para entrenamiento: no se detalla un mínimo exacto, pero el batch global de 524k tokens se reparte en micro-batches de 16×1024 con acumulación de 32, lo que encaja en 24 GB.
- Inferencia: no disponible, ya que no hay checkpoint publicado. Para un modelo de ~353M parámetros, una estimación orientativa en bf16 sería de ~0,7 GB de pesos, y en cuantizaciones de 8 o 4 bits, bastante menos, pero son cálculos derivados del tamaño, no datos publicados.
- GPU consumer: previsiblemente cabe en cualquier GPU con 8 GB o más, pero no está verificado.
- Despliegue: no se documentan opciones (vLLM, llama.cpp, Ollama, TGI); el repositorio solo incluye el script de entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-350m-fineweb-edu-pilot | ~353M | 1024 | ~70M (piloto) | Apache-2.0 | Script, sin checkpoint |
| EleutherAI/pythia-410m | ~410M | 2048 | ~300B (Pile) | Apache-2.0 | Pesos publicados |
| Cerebras-GPT-256M / 590M | 256M / 590M | 2048 | hasta ~200B (Dolma-like) | Apache-2.0 | Pesos publicados |

La comparación directa no es posible en términos de calidad: Pythia-410m y Cerebras-GPT están entrenados con dos o tres órdenes de magnitud más de tokens que el presupuesto del piloto (~70M). El valor del repositorio es la reproducibilidad del pipeline, no el rendimiento del modelo resultante.

## Limitaciones y advertencias

- El modelo no está entrenado: no existe checkpoint y no puede usarse para inferencia.
- Aunque se complete el piloto, estará deliberadamente infraentrenado (~0,2 tokens por parámetro), por lo que la calidad del texto generado será muy baja y no apta para producción.
- No hay datos sobre sesgos; el corpus FineWeb-Edu es mayoritariamente inglés y filtrado por criterios educativos, lo que puede introducir sesgos de dominio.
- Riesgo alto de alucinación y de incoherencia en generaciones largas por el escaso entrenamiento.
- Contexto limitado a 1024 tokens, insuficiente para muchas tareas de contexto largo.
- Idiomas: no se declara soporte multilingüe; se espera un rendimiento muy pobre fuera del inglés.
- La licencia Apache-2.0 permite uso comercial, pero el estado del repositorio (script sin pesos) hace que esa discusión sea prematura.
- La model card advierte que las cifras de pérdida se reescribirán tras la ejecución; cualquier dato actual debe considerarse provisional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/gpt-350m-fineweb-edu-pilot
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de Cerebras-GPT: https://arxiv.org/abs/2304.03208
- Paper de FineWeb-Edu: https://arxiv.org/abs/2406.17557
- Dashboard de entrenamiento (Trackio): https://huggingface.co/spaces/GuillaumeSalouHF/gpt-350m-fineweb-edu-pilot-trackio
- Modelo de referencia arquitectónico: https://huggingface.co/EleutherAI/pythia-410m
