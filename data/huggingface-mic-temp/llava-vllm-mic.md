# huggingface-mic-temp/llava-vllm-mic

## Resumen

`llava-vllm-mic` es un artefacto de prueba (fixture) publicado por la organizacion `huggingface-mic-temp` para validar la integracion de modelos LLaVA con vLLM dentro del proyecto MIC (Model Integration Contract). No es un modelo utilizable: se trata de una version reducida del checkpoint `llava-hf/llava-1.5-7b-hf` con solo 4,3 millones de parametros, creada para verificar contratos de integracion entre frameworks sin necesidad de cargar los 7 mil millones de parametros reales.

El fixture conserva la misma arquitectura que el modelo original (`LlavaForConditionalGeneration`) pero con una configuracion reducida: 2 capas en el codificador visual y 2 capas en el modelo de texto. Los pesos son aleatorios (semilla 17) y no han sido entrenados, pero pasaron una comprobacion de sensibilidad a la entrada que garantiza que las perturbaciones en las entradas mueven los logits al menos 0,001.

Su relevancia es puramente de ingenieria: permite a los desarrolladores de vLLM y Transformers validar rutas de codigo, expectativas de framework y contratos de integracion con un coste computacional minimo. El repositorio incluye manifiesto de contrato, instrucciones de uso para vLLM (con backend Transformers y con codigo propio de vLLM) y ficheros de expectativas del framework.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlavaForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 4.336.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base LLaVA-1.5-7B, no documentada en el fixture) |
| Tipos de cuantizacion | no disponible (pesos guardados en float16) |
| Idiomas soportados | no disponible (el modelo base LLaVA-1.5-7B esta orientado a ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El fixture replica la arquitectura `LlavaForConditionalGeneration` del checkpoint `llava-hf/llava-1.5-7b-hf`, que combina un codificador visual con un modelo de lenguaje para tareas de vision-lenguaje. Para reducir el tamano, se aplico la regla generica de `sweep.py` del proyecto transformers-mic: el codificador visual queda con 2 capas (`vision num_hidden_layers: 2`) y el modelo de texto con 2 capas (`text num_hidden_layers: 2`). Los nombres de tensores coinciden exactamente con los del checkpoint real, de modo que el fixture es intercambiable a nivel de carga.

No hubo entrenamiento. Los pesos son aleatorios con semilla 17 y se validaron con una comprobacion de sensibilidad a la entrada: cada perturbacion de las entradas del contrato mueve los logits al menos 0,001 (la mas debil, `pixel_values:halve`, produce 0,0356). Los ficheros de procesador (`tokenizer.json`, `tokenizer.model`, `preprocessor_config.json`, `chat_template.jinja`, entre otros) se copiaron byte a byte desde el checkpoint original, por lo que el preprocesado y la tokenizacion son identicos a los de LLaVA-1.5-7B. Los pesos se guardaron en float16, el dtype por defecto del modelo base, y se verifico que el forward, la loss y los gradientes son finitos en float32, bfloat16 y float16.

## Capacidades

- No es un modelo funcional: los pesos son aleatorios y no producen salidas con sentido.
- Conserva la interfaz de inferencia de LLaVA (entrada de imagen y texto, salida de texto) para pruebas de integracion.
- Permite validar rutas de codigo de vLLM con backend Transformers y con el codigo de modelo propio de vLLM.
- Sirve para comprobar contratos de integracion (manifiesto `integration.json`) y expectativas de framework.
- Tokenizador y procesador identicos a los de `llava-hf/llava-1.5-7b-hf`, utiles para probar pipelines de preprocesado reales.
- No soporta tool calling, agentes, modo thinking ni capacidades multilingues reales, al no estar entrenado.

## Casos de uso

- Pruebas de integracion de vLLM: cargar el fixture con vLLM usando el backend Transformers para verificar que la ruta de codigo de LLaVA funciona sin consumir los recursos de un modelo de 7B.
- Validacion de contratos de framework: ejecutar las expectativas recogidas en `integrations/vllm/transformers/expectations` para comprobar que una version de vLLM cumple el contrato de integracion.
- CI/CD de transformers-mic: usar el fixture en pipelines de integracion continua para detectar regresiones en la carga y el forward de modelos multimodales con un coste minimo.
- Pruebas de preprocesado multimodal: al copiar los ficheros de procesador byte a byte del modelo real, permite validar pipelines de tokenizacion y procesamiento de imagenes con el mismo comportamiento que LLaVA-1.5-7B.
- Desarrollo de herramientas de serializacion: verificar la carga de safetensors en float16 y la compatibilidad de nombres de tensores con el checkpoint original.
- Validacion de rutas de codigo alternativas: comparar el comportamiento de vLLM con su propio codigo de modelo frente al backend Transformers usando el mismo fixture como entrada controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo es un artefacto de prueba con pesos aleatorios, por lo que cualquier metrica de calidad seria carente de significado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16, dado el tamano de 4,3 millones de parametros.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio), Transformers. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un fixture, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-vllm-mic | 4,3 M | no disponible | Fixture de integracion | no disponible | Hugging Face |
| llava-hf/llava-1.5-7b-hf | 7 B | no disponible en la informacion | Modelo multimodal real | no disponible en la informacion | Hugging Face |
| Otros fixtures de transformers-mic | variable (reducidos) | no disponible | Pruebas de contrato | no disponible | Hugging Face |

La comparativa relevante es con el checkpoint original `llava-hf/llava-1.5-7b-hf`, del que este fixture es una version reducida con la misma arquitectura, procesador y nombres de tensores. No se dispone de datos de benchmarks ni de licencia para ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no genera salidas coherentes y no debe usarse en produccion ni en evaluaciones de calidad.
- Esta etiquetado como `test-artifact` para excluirlo de busquedas de modelos candidatos.
- La licencia no esta disponible; cualquier uso comercial queda sin base legal clara.
- El modelo base LLaVA-1.5-7B esta orientado principalmente al ingles; el fixture no aporta capacidades multilingues.
- No se documenta la longitud de contexto efectiva del fixture; la configuracion reducida puede alterar el comportamiento respecto al modelo original.
- No debe confundirse con un modelo multimodal funcional: su utilidad se limita a validar integraciones y contratos de framework.
- La fecha de creacion indicada (2026-11-26) es posterior a la redaccion habitual de fichas; se reproduce tal cual aparece en los metadatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huggingface-mic-temp/llava-vllm-mic
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Manifiesto de contrato: https://huggingface.co/huggingface-mic-temp/llava-vllm-mic/blob/main/integration.json
- Uso de vLLM con backend Transformers: https://huggingface.co/huggingface-mic-temp/llava-vllm-mic/blob/main/integrations/vllm/transformers/usage.md
- Expectativas de vLLM con backend Transformers: https://huggingface.co/huggingface-mic-temp/llava-vllm-mic/tree/main/integrations/vllm/transformers/expectations
- Uso de vLLM con codigo propio: https://huggingface.co/huggingface-mic-temp/llava-vllm-mic/blob/main/integrations/vllm/vllm/usage.md
- Expectativas de vLLM con codigo propio: https://huggingface.co/huggingface-mic-temp/llava-vllm-mic/tree/main/integrations/vllm/vllm/expectations
- Procedencia del fixture: https://huggingface.co/huggingface-mic-temp/llava-vllm-mic/blob/main/build.json
- Explicacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/llava-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de reduccion: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
