# huggingface-mic-temp/Qwen3-ASR-0.6B-hf-vllm-mic

## Resumen

Qwen3-ASR-0.6B-hf-vllm-mic es un artefacto de prueba (fixture) publicado por el usuario huggingface-mic-temp bajo el identificador `huggingface-mic-temp/Qwen3-ASR-0.6B-hf-vllm-mic`. No es un modelo entrenado para uso real: es una version reducida artificialmente del modelo `Qwen/Qwen3-ASR-0.6B-hf` de Qwen (Alibaba), creada para validar la integracion de esa arquitectura con el motor de inferencia vLLM dentro de un framework de pruebas de contratos (MIC).

El repositorio empaqueta pesos "slim" (9.877.904 parametros, frente a los aproximadamente 0,6 mil millones del modelo base), archivos de procesador copiados byte a byte del checkpoint original y documentacion de expectativas de integracion para vLLM. La arquitectura subyacente es `Qwen3ASRForConditionalGeneration`, un modelo de reconocimiento automatico del habla (ASR) con encoder de audio y decoder de texto, pero en el fixture ambas partes se han reducido a 2 capas de encoder y 2 capas de decoder.

Su relevancia es puramente de ingenieria: sirve para verificar que el codigo de integracion de vLLM (tanto el backend de Transformers como el codigo de modelo propio de vLLM) maneja correctamente la arquitectura Qwen3-ASR sin necesidad de descargar ni ejecutar el checkpoint completo. Esta etiquetado explicitamente como `test-artifact` para excluirlo de las busquedas de modelos candidatos. No debe emplearse para inferencia real, produccion ni evaluacion de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ASRForConditionalGeneration (encoder de audio + decoder de texto, transformer) |
| Parametros totales | 9.877.904 (fixture reducido; el modelo base Qwen3-ASR-0.6B tiene ~0,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3-ASR-0.6B-hf` emplea la clase `Qwen3ASRForConditionalGeneration`, una arquitectura multimodal compuesta por un encoder de audio y un decoder de texto para transcripcion automatica del habla. El fixture conserva esa misma arquitectura y los mismos nombres de tensores que el checkpoint real, pero reduce la configuracion: `audio encoder_layers = 2` y `text num_hidden_layers = 2`, aplicando la regla generica de reduccion del script `sweep.py` del repositorio transformers-mic.

No hay entrenamiento en el sentido habitual. Segun la model card, el fixture se sobreajusto al paso de entrenamiento del contrato (70 pasos) para superar la puerta de sensibilidad a la entrada: con pesos aleatorios, la perturbacion `input_features:reverse` solo movia los logits 0 unidades (umbral 0,001). Los archivos de procesador (`chat_template.jinja`, `generation_config.json`, `processor_config.json`, `tokenizer.json`, `tokenizer_config.json`) se copiaron byte a byte del modelo base. Los pesos se guardaron en bfloat16, el dtype por defecto del checkpoint original, y se verifico que son finitos en float32, bfloat16 y float16 (forward, loss y gradientes). No se dispone de informacion sobre datos de entrenamiento, tokens, RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto condicionada a audio (transcripcion ASR) heredada de la arquitectura del modelo base, aunque no funcional en el fixture por la reduccion de capas y el sobreajuste al contrato.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): el modelo base es de audio (ASR); el fixture no es apto para uso funcional.
- Verificacion de integracion: valida que vLLM (backend Transformers y codigo propio) carga y ejecuta la arquitectura Qwen3-ASR con los nombres de tensores y archivos de procesador correctos.

## Casos de uso

- Pruebas de integracion de vLLM: ejecutar el fixture en CI para comprobar que el backend de Transformers y el codigo de modelo de vLLM aceptan la arquitectura Qwen3-ASR sin descargar el checkpoint completo de 0,6B.
- Validacion de contratos de framework: usar `integration.json` y los directorios `integrations/vllm/...` para verificar expectativas de carga, dtypes y formas de tensor antes de desplegar el modelo real.
- Desarrollo de pipelines ASR sin GPU: al tener solo 9,9M de parametros, permite probar el flujo de preprocesado de audio y tokenizacion en entornos con recursos minimos.
- Regresion de tokenizer y processor: los archivos de procesador copiados byte a byte permiten detectar cambios incompatibles en plantillas de chat o configuracion de generacion.
- Reproducibilidad de fixtures: el `build.json` con hashes y fuentes fijadas permite reconstruir el artefacto mediante `build_fixtures.py` y auditar su procedencia.
- Formacion y documentacion interna: sirve como ejemplo de como reducir un modelo multimodal preservando nombres de tensores para pruebas de humo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (9,9M de parametros); en la practica cabe en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de memoria.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio de vLLM, segun la documentacion del repo), Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-hf-vllm-mic (este) | 9,9M (fixture) | no disponible | Prueba de integracion | no disponible | Hugging Face |
| Qwen/Qwen3-ASR-0.6B-hf | ~0,6B | no disponible | ASR real | no disponible | Hugging Face |
| Whisper (variantes) | 39M–1,55B | 30 s de audio | ASR | MIT / Apache-2.0 | OpenAI, Hugging Face |

La comparativa con Whisper es orientativa por categoria (ASR); no se dispone de datos de rendimiento del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo usable: la model card lo declara explicitamente un artefacto de prueba (`test-artifact`) con capas reducidas y sobreajuste al contrato de 70 pasos.
- Calidad de transcripcion nula o no representativa: los pesos no reflejan el comportamiento del modelo base.
- Sesgos conocidos: no disponible (no aplica al fixture).
- Riesgo de alucinacion: no evaluable en el fixture; en el modelo base no se dispone de datos.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia para uso comercial: la licencia figura como no disponible; verificar la del modelo base `Qwen/Qwen3-ASR-0.6B-hf` antes de cualquier uso.
- Caveat de produccion: no desplegar este repositorio; usar el checkpoint original de Qwen y validar la integracion con vLLM mediante este fixture en CI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/Qwen3-ASR-0.6B-hf-vllm-mic
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Contrato de integracion: https://huggingface.co/huggingface-mic-temp/Qwen3-ASR-0.6B-hf-vllm-mic/blob/main/integration.json
- Uso de vLLM (backend Transformers): https://huggingface.co/huggingface-mic-temp/Qwen3-ASR-0.6B-hf-vllm-mic/blob/main/integrations/vllm/transformers/usage.md
- Expectativas de vLLM (backend Transformers): https://huggingface.co/huggingface-mic-temp/Qwen3-ASR-0.6B-hf-vllm-mic/blob/main/integrations/vllm/transformers/expectations
- Uso de vLLM (codigo propio): https://huggingface.co/huggingface-mic-temp/Qwen3-ASR-0.6B-hf-vllm-mic/blob/main/integrations/vllm/vllm/usage.md
- Expectativas de vLLM (codigo propio): https://huggingface.co/huggingface-mic-temp/Qwen3-ASR-0.6B-hf-vllm-mic/blob/main/integrations/vllm/vllm/expectations
- Procedencia del fixture: https://huggingface.co/huggingface-mic-temp/Qwen3-ASR-0.6B-hf-vllm-mic/blob/main/build.json
- Como se redujo el fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/Qwen3-ASR-0.6B-hf-vllm-mic.html
- Script de reduccion: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
