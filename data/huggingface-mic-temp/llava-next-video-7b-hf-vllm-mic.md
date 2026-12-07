# huggingface-mic-temp/LLaVA-NeXT-Video-7B-hf-vllm-mic

## Resumen

Este repositorio no contiene un modelo utilizable, sino un artefacto de prueba (fixture) derivado de `llava-hf/LLaVA-NeXT-Video-7B-hf`. Lo publica la organizacion `huggingface-mic-temp` como parte de la infraestructura de validacion del proyecto transformers-mic, cuyo objetivo es comprobar que los frameworks de inferencia (en este caso vLLM, con backend Transformers y con su propio codigo de modelo) respetan el contrato de entrada y salida de un checkpoint real.

El fixture conserva la arquitectura `LlavaNextVideoForConditionalGeneration` y los nombres de tensores del checkpoint original, pero reduce la configuracion a 2 capas en el codificador visual y 2 capas en el modelo de texto, con pesos aleatorios (semilla 17) guardados en bfloat16. El resultado son 4.336.640 parametros reales frente a los aproximadamente 7.000 millones del modelo de referencia.

Su relevancia es exclusivamente de ingenieria: permite ejecutar pruebas de integracion rapidas y ligeras sin descargar ni cargar el checkpoint completo, y esta etiquetado como `test-artifact` para excluirlo de busquedas de modelos candidatos. No debe emplearse para inferencia real, evaluacion de calidad ni despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlavaNextVideoForConditionalGeneration (transformer multimodal vision-lenguaje, variante LLaVA-NeXT-Video) |
| Parametros totales | 4.336.640 (fixture reducido); el modelo base tiene aproximadamente 7.000 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal que combina un codificador visual con un modelo de lenguaje para procesar video e imagen junto con texto. El fixture reproduce esa arquitectura con la misma clase de configuracion, pero reduciendo `vision num_hidden_layers` a 2 y `text num_hidden_layers` a 2, segun la regla generica de reduccion de `sweep.py` del repositorio transformers-mic. Los ficheros de procesador (tokenizer, preprocessor, video preprocessor, chat template, generation config) se copian byte a byte del checkpoint original, de modo que el contrato de preprocesado es identico al real.

No hubo entrenamiento. Los pesos son aleatorios con semilla 17 y se aceptaron porque superaron la puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato movio los logits al menos 0.001 (el caso mas debil, `pixel_values_videos:halve`, produjo 0.0161). El fixture es finito en float32, bfloat16 y float16 tanto en forward como en perdida y gradientes, y mantiene exactamente los mismos nombres de tensores que el checkpoint de referencia. La clave de fixture es `b72516abbe74` y cubre todos los checkpoints con ficheros de procesador identicos y config coincidente tras la reduccion.

## Capacidades

- No es un modelo funcional: no genera texto, razonamiento, codigo ni respuestas utiles.
- Conserva la interfaz de entrada multimodal (imagen y video) y texto del modelo base, lo que permite validar el pipeline de preprocesado.
- Sirve para verificar contratos de integracion en vLLM, tanto con backend Transformers como con el codigo de modelo propio de vLLM.
- Permite probar rutas de forward, calculo de perdida y gradientes en tres precisiones (float32, bfloat16, float16).
- No dispone de tool calling, capacidades de agente ni modo de razonamiento, al no ser un modelo entrenado.
- Los idiomas soportados dependen del tokenizer copiado del modelo base, pero no hay capacidad linguistica real que evaluar.

## Casos de uso

- Pruebas de integracion en CI: ejecutar el fixture en la suite de tests de vLLM para comprobar que el contrato de entradas y salidas del modelo LLaVA-NeXT-Video se respeta sin cargar los 7.000 millones de parametros.
- Validacion de preprocesado multimodal: verificar que los ficheros de procesador copiados byte a byte producen las mismas entradas (pixel values, tokens) que el checkpoint original.
- Desarrollo de adaptadores de framework: usar el fixture como objetivo ligero al implementar soporte para `LlavaNextVideoForConditionalGeneration` en un nuevo backend de inferencia.
- Pruebas de precision numerica: comprobar estabilidad de forward, perdida y gradientes en float32, bfloat16 y float16 antes de escalar al modelo completo.
- Regresion de contratos: detectar cambios incompatibles en la API de transformers o vLLM comparando el comportamiento del fixture entre versiones.
- Documentacion reproducible: generar ejemplos de uso y expectativas de framework (carpetas `integrations/vllm/...`) que cualquiera puede reconstruir con `build_fixtures.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que es un artefacto de prueba y no un modelo usable, por lo que no existen metricas de calidad (MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los 4,3 millones de parametros en bfloat16; cabe en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte bfloat16 o float16 es suficiente.
- Cabe en GPU consumer: si, en todas las gamas actuales (por ejemplo RTX 3060, RTX 4090), asi como en entornos sin GPU.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio de vLLM, segun los documentos de integracion del repo); no se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al ser un fixture de 2+2 capas, la latencia seria muy baja pero sin valor representativo del modelo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fixture (`LLaVA-NeXT-Video-7B-hf-vllm-mic`) | 4,3 M | no disponible | Pruebas de contrato en vLLM | no disponible | Hugging Face, 66 descargas |
| `llava-hf/LLaVA-NeXT-Video-7B-hf` (modelo base) | ~7.000 M | no disponible en la informacion | Inferencia multimodal real de video | no disponible | Hugging Face |
| Otros fixtures de transformers-mic | variable (reducidos) | no disponible | Pruebas de integracion | no disponible | Hugging Face (org `huggingface-mic-temp`) |

La comparacion relevante es con el checkpoint original: el fixture replica su contrato y nombres de tensores con una fraccion minima de parametros, pero carece de cualquier capacidad aprendida. Frente a otros fixtures del mismo proyecto, comparte el mismo proposito de validacion y se distingue por cubrir la familia LLaVA-NeXT-Video.

## Limitaciones y advertencias

- No es un modelo usable: los pesos son aleatorios y cualquier salida carece de sentido.
- No debe desplegarse en produccion ni usarse para evaluar calidad, sesgos o capacidades.
- La licencia no esta declarada en la informacion disponible; hay que remitirse al modelo base para condiciones de uso.
- El repositorio pesa 0,0 GB y solo contiene pesos reducidos, uso y expectativas; otros ficheros deben regenerarse con `build_fixtures.py`.
- La configuracion reducida (2 capas visuales y 2 de texto) no refleja el comportamiento numerico del modelo completo.
- El modelo base pertenece a la familia LLaVA-NeXT-Video, cuyas limitaciones (alucinacion en descripcion de video, dependencia de la calidad del preprocesado) no aplican aqui porque no hay inferencia real.
- Esta etiquetado como `test-artifact` para excluirlo de busquedas de modelos candidatos; usarlo fuera de pruebas de integracion es un error de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huggingface-mic-temp/LLaVA-NeXT-Video-7B-hf-vllm-mic
- Modelo base: https://huggingface.co/llava-hf/LLaVA-NeXT-Video-7B-hf
- Manifest de contrato: `integration.json` (en el repositorio)
- Uso en vLLM con backend Transformers: `integrations/vllm/transformers/usage.md`
- Expectativas en vLLM con backend Transformers: `integrations/vllm/transformers/expectations`
- Uso en vLLM con codigo propio: `integrations/vllm/vllm/usage.md`
- Expectativas en vLLM con codigo propio: `integrations/vllm/vllm/expectations`
- Procedencia del fixture: `build.json`
- Documentacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/LLaVA-NeXT-Video-7B-hf-vllm-mic.html
- Script de reduccion `sweep.py`: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion `build_fixtures.py`: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
