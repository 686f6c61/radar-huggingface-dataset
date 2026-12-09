# huggingface-mic/granite-swash-3b-a600m-mic

## Resumen

`huggingface-mic/granite-swash-3b-a600m-mic` es un artefacto de prueba (fixture) publicado por el equipo `huggingface-mic` como parte de su infraestructura de validación de integraciones. No es un modelo usable: se trata de una versión reducida artificialmente (slim) del modelo real `ibm-granite/granite-swash-3b-a600m` de IBM, con solo 6,7 millones de parámetros y pesos aleatorios (semilla 17), diseñada para verificar que frameworks como Transformers cargan y ejecutan correctamente la arquitectura `GraniteMoeSWAForCausalLM`.

El fixture conserva la misma arquitectura que el modelo original (MoE con atención de ventana deslizante, reducida a 2 capas), los mismos nombres de tensores y los ficheros de procesador copiados byte a byte del checkpoint real (tokenizer, generation_config, special_tokens_map, model.sig). Su propósito es servir como caso de prueba reproducible en pipelines de integración continua, no como modelo para inferencia real.

Por su naturaleza de artefacto de test, no dispone de licencia declarada, idiomas soportados, pipeline ni datos de entrenamiento. Cualquier uso productivo debe dirigirse al modelo base `ibm-granite/granite-swash-3b-a600m`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeSWAForCausalLM (transformer MoE con atención de ventana deslizante, reducido a 2 capas) |
| Parametros totales | 6.693.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del config del modelo base, no declarada en la ficha) |
| Tipos de cuantizacion | no disponible; pesos guardados en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `GraniteMoeSWAForCausalLM`, una variante de tipo mezcla de expertos (MoE) con atención de ventana deslizante propia de la familia Granite de IBM. En este fixture la arquitectura se ha reducido mediante la regla genérica de `sweep.py` (num_hidden_layers = 2), manteniendo los mismos nombres de tensores que el checkpoint real `ibm-granite/granite-swash-3b-a600m`.

No hubo entrenamiento: los pesos son aleatorios (semilla 17) y solo se validaron mediante una puerta de sensibilidad a la entrada, en la que cada perturbación de las entradas del contrato movía los logits al menos 0,001 (el caso más débil, `attention_mask:all_ones`, con 0,0612). Los ficheros de procesador (`generation_config.json`, `model.sig`, `special_tokens_map.json`, `tokenizer.json`, `tokenizer_config.json`) se copiaron byte a byte del modelo base. El fixture es finito en float32, bfloat16 y float16 (forward, loss y gradientes).

## Capacidades

- No es un modelo funcional: no genera texto coherente ni razona, ya que sus pesos son aleatorios.
- Sirve como fixture de integración para validar la carga y ejecución de `GraniteMoeSWAForCausalLM` en Transformers y otros frameworks.
- Verifica contratos de entrada/salida (inputs, attention_mask, logits) mediante pruebas de sensibilidad.
- Comprueba la compatibilidad de los ficheros de tokenizer y generation_config con el modelo base.
- Permite reproducir el pipeline de construcción con `build_fixtures.py`.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües reales.

## Casos de uso

- Integración continua de Transformers: ejecutar el fixture en tests automáticos para detectar regresiones en la implementación de `GraniteMoeSWAForCausalLM` sin descargar el checkpoint completo de 3B.
- Validación de frameworks alternativos: comprobar que vLLM, TGI u otros backends cargan correctamente los nombres de tensores y el config del modelo base.
- Pruebas de contrato de tokenizer: verificar que `tokenizer.json` y `special_tokens_map.json` del modelo real se procesan sin errores en el pipeline.
- Desarrollo de utilidades de cuantización: usar pesos pequeños y finitos en float16/bfloat16/float32 para probar rutas de conversión sin coste de GPU.
- Reproducibilidad de artefactos: `build.json` registra fuentes fijadas y hashes de ficheros, útil para auditorías de procedencia en pipelines de datos.
- Formación y demos: ilustrar cómo se construye un fixture slim a partir de un modelo grande siguiendo la regla de `sweep.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (6,7 M de parámetros), ejecutable en CPU.
- GPU recomendadas: ninguna en particular; cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Cabe en consumer GPU: sí, en todas (RTX 3060, 4090, etc.) y en CPU.
- Opciones de despliegue: Transformers (principal), llama.cpp y Ollama no aplican por la arquitectura MoE SWA; vLLM y TGI requerirían soporte específico de `GraniteMoeSWAForCausalLM`.
- Latencia y throughput: no disponibles; al ser un fixture de test no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| granite-swash-3b-a600m-mic (este) | 6,7 M | no disponible | no disponible | Fixture de test |
| ibm-granite/granite-swash-3b-a600m | 3B (600M activos, segun nombre) | no disponible | no disponible en esta ficha | Modelo real de produccion |
| Otros fixtures de huggingface-mic | variable (reducidos) | no disponible | no disponible | Validacion de integraciones |

La comparativa con modelos de la misma categoría (3B MoE) no está disponible en la información proporcionada; el único comparable directo es el modelo base del que deriva.

## Limitaciones y advertencias

- No es un modelo usable: los pesos son aleatorios y no producen salidas coherentes.
- Etiquetado explícitamente como `test-artifact` para excluirlo de búsquedas de modelos candidatos.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribución.
- Sin idiomas ni pipeline declarados; no hay garantía de comportamiento multilingüe.
- El contexto real depende del config del modelo base, no verificado en esta ficha.
- No apto para producción, evaluación de calidad ni benchmarks de rendimiento.
- Para cualquier uso real, dirigirse a `ibm-granite/granite-swash-3b-a600m`.

## Enlaces

- Hugging Face: https://huggingface.co/huggingface-mic/granite-swash-3b-a600m-mic
- Modelo base: https://huggingface.co/ibm-granite/granite-swash-3b-a600m
- MIC (modelo de cobertura): https://huggingface.co/huggingface-mic/granite-swash-3b-a600m-mic
- Explicación del proceso de reducción: https://huggingface-mic-mic-coverage.static.hf.space/shrink/granite-swash-3b-a600m-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de barrido: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construcción de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Manifiesto de contrato: integration.json (en el repositorio)
- Procedencia del fixture: build.json (en el repositorio)
