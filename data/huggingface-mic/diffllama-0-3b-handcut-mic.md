# huggingface-mic/DiffLlama-0.3B-handcut-mic

## Resumen

DiffLlama-0.3B-handcut-mic es un artefacto de prueba (fixture) publicado por la organizacion huggingface-mic. No es un modelo usable: se trata de una version reducida y con pesos aleatorios del checkpoint kajuma/DiffLlama-0.3B-handcut, generada para validar la integracion de la arquitectura DiffLlama con la libreria Transformers dentro del proyecto MIC (Model Integration Coverage). El repositorio incluye pesos "slim", instrucciones de uso ejecutables y un directorio de expectativas de framework.

El fixture conserva la arquitectura `DiffLlamaForCausalLM` pero reduce el numero de capas ocultas a 2, resultando en 8.282.560 parametros totales (frente a los aproximadamente 300 millones del modelo original). Los ficheros de procesador (tokenizer y configuracion de generacion) se copian byte a byte del checkpoint original, y los pesos se inicializan aleatoriamente con semilla 17, tras superar una puerta de sensibilidad a la entrada que verifica que las perturbaciones mueven los logits al menos 0,001.

Su relevancia es exclusivamente para desarrolladores que trabajan en el pipeline de integracion de Transformers: permite ejecutar pruebas de contrato, verificar nombres de tensores y validar el comportamiento del framework sin descargar el modelo completo. Esta etiquetado como `test-artifact` precisamente para excluirlo de busquedas de modelos candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiffLlamaForCausalLM (transformer causal, variante DiffLlama) |
| Parametros totales | 8.282.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DiffLlama, una variante de transformer causal con atención de tipo DiffLlama (mecanismo de atención con diferencias entre estados, segun la implementacion de referencia del modelo base). El fixture mantiene los mismos nombres de tensores que el checkpoint real, pero reduce `num_hidden_layers` a 2 mediante la regla generica de reduccion de `sweep.py` del repositorio transformers-mic.

No hubo entrenamiento. Los pesos son aleatorios (semilla 17) y se validaron con una puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato desplaza los logits al menos 0,001 (el caso mas debil, `input_ids:roll_batch`, alcanza 0,43). Los ficheros de procesador (`generation_config.json`, `special_tokens_map.json`, `tokenizer.json`, `tokenizer_config.json`) se copiaron byte a byte del checkpoint original. El modelo es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes.

## Capacidades

- No es un modelo funcional: no genera texto coherente ni resuelve tareas reales.
- Sirve como fixture de integracion para validar la carga de `DiffLlamaForCausalLM` en Transformers.
- Permite verificar la correspondencia de nombres de tensores con el checkpoint real.
- Valida el contrato de entradas/salidas del pipeline de generacion de texto.
- Comprueba la estabilidad numerica en float32, bfloat16 y float16.
- No soporta tool calling, agentes, vision ni capacidades multilingues reales.

## Casos de uso

- Pruebas de integracion en CI: ejecutar el fixture en pipelines de integracion continua para verificar que Transformers carga correctamente la arquitectura DiffLlama sin descargar el checkpoint completo de 0,3B.
- Validacion de contrato de modelo: comprobar que las entradas declaradas en `integration.json` producen variaciones de logits por encima del umbral, asegurando que la implementacion responde a los estimulos.
- Desarrollo de la libreria Transformers: usar el fixture como caso de prueba reproducible para cambios en el codigo de carga de modelos y tokenizers.
- Verificacion de compatibilidad de dtype: probar el forward, loss y gradientes en float32, bfloat16 y float16 para detectar problemas de estabilidad numerica antes de aplicar cambios al modelo real.
- Pruebas de tokenizer: al copiar los ficheros de procesador byte a byte, permite validar el comportamiento del tokenizer del modelo original sin cargar los pesos completos.
- Reproducibilidad de fixtures: reconstruir el artefacto con `build_fixtures.py` para auditar hashes y fuentes fijadas registradas en `build.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo es un artefacto de prueba con pesos aleatorios, por lo que cualquier metrica de calidad carece de sentido.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 (8,3M parametros, ~33 MB de pesos mas overhead de activaciones y tokenizer).
- GPU recomendadas: cualquier GPU consumer moderna; el modelo cabe holgadamente en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: Transformers (uso previsto segun la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI para este fixture.
- Latencia y throughput: no disponibles; al ser un fixture de 2 capas, la inferencia es practicamente instantanea pero sin valor funcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffLlama-0.3B-handcut-mic | 8,3M | no disponible | Fixture de integracion | no disponible | Hugging Face |
| kajuma/DiffLlama-0.3B-handcut | ~0,3B (segun nombre) | no disponible | Modelo base real | no disponible | Hugging Face |
| Otros fixtures de huggingface-mic | variable | no disponible | Pruebas de contrato | no disponible | Hugging Face |

La comparativa con modelos de produccion no procede: el fixture solo es comparable con otros artefactos de prueba del mismo proyecto o con su modelo base.

## Limitaciones y advertencias

- No es un modelo usable: los pesos son aleatorios y la salida no tiene sentido semantico.
- Solo tiene 2 capas ocultas frente a las del modelo original, por lo que no reproduce su comportamiento.
- Etiquetado como `test-artifact` para excluirlo de busquedas de modelos candidatos; no debe desplegarse en produccion.
- Licencia no disponible: no se puede asumir uso comercial.
- Idiomas no disponibles: el tokenizer se copia del modelo base, pero el modelo no genera texto valido.
- No se documentan sesgos ni riesgos de alucinacion porque no hay comportamiento generativo real que evaluar.
- Cualquier metrica de rendimiento o calidad obtenida con este fixture no es extrapolable al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic/DiffLlama-0.3B-handcut-mic
- Modelo base: https://huggingface.co/kajuma/DiffLlama-0.3B-handcut
- Contrato de integracion: https://huggingface.co/huggingface-mic/DiffLlama-0.3B-handcut-mic/blob/main/integration.json
- Uso con Transformers: https://huggingface.co/huggingface-mic/DiffLlama-0.3B-handcut-mic/blob/main/integrations/transformers/usage.md
- Expectativas de Transformers: https://huggingface.co/huggingface-mic/DiffLlama-0.3B-handcut-mic/tree/main/integrations/transformers/expectations
- Procedencia del fixture: https://huggingface.co/huggingface-mic/DiffLlama-0.3B-handcut-mic/blob/main/build.json
- Explicacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/DiffLlama-0.3B-handcut-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de barrido: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
