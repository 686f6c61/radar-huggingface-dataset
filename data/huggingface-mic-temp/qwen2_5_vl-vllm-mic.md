# huggingface-mic-temp/qwen2_5_vl-vllm-mic

## Resumen

`qwen2_5_vl-vllm-mic` es un artefacto de prueba (fixture) publicado por la organizacion `huggingface-mic-temp`, no un modelo entrenado. Se trata de una version "slim" del checkpoint `Qwen/Qwen2.5-VL-3B-Instruct`, reducida a 11.289.024 parametros mediante la regla generica de reduccion de `sweep.py` del proyecto transformers-mic, con pesos aleatorios (semilla 17) y la misma arquitectura `Qwen2_5_VLForConditionalGeneration` que el modelo original.

Su proposito es servir como contrato de integracion verificable para vLLM y el backend Transformers: el repositorio incluye los ficheros de procesador copiados byte a byte del checkpoint real, manifiestos de contrato (`integration.json`), documentacion de uso y expectativas de framework, y un registro de procedencia (`build.json`). Permite validar pipelines de carga, tokenizacion y forward pass sin necesidad de descargar los pesos completos de 3B.

Es relevante exclusivamente en el contexto de testing de infraestructura de inferencia. El autor lo etiqueta explicitamente como `test-artifact` para excluirlo de busquedas de modelos candidatos. No debe utilizarse para generacion de texto, razonamiento ni ninguna tarea productiva: sus pesos son aleatorios y no han sido entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2_5_VLForConditionalGeneration (transformer multimodal vision-lenguaje, config reducida) |
| Parametros totales | 11.289.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (config reducida; el modelo base soporta contexto largo, pero el fixture no lo declara) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el fichero `LICENSE` se copia del modelo base, pero no se especifica el tipo) |
| Formato de pesos | safetensors |
| Tipo de dato de los pesos | bfloat16 |
| Numero de capas de texto | 2 (text num_hidden_layers reducido) |
| Semilla de pesos | 17 (pesos aleatorios) |
| Clave de fixture | 9a803e6a3a09 |

## Arquitectura y entrenamiento

El fixture replica la arquitectura del checkpoint `Qwen/Qwen2.5-VL-3B-Instruct`, un transformer multimodal para generacion condicional vision-lenguaje, pero con la configuracion reducida: el numero de capas del codificador de texto se fija en 2 mediante la regla generica de `sweep.py`. Los nombres de tensores coinciden exactamente con los del checkpoint real, lo que permite validar la compatibilidad de carga sin disponer de todos los parametros.

No ha habido entrenamiento. Los pesos son aleatorios (semilla 17) y se generaron tras superar una puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato desplaza los logits al menos 0,001 (la mas debil, `pixel_values:halve`, produce 0,0732). Los ficheros de procesador (`tokenizer.json`, `tokenizer_config.json`, `vocab.json`, `merges.txt`, `chat_template.json`, `generation_config.json`, `preprocessor_config.json`, `LICENSE`) se copiaron byte a byte del modelo base. El fixture es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes.

## Capacidades

- No es un modelo funcional: no genera texto, no razona, no responde a instrucciones ni produce salidas coherentes.
- Sirve como contrato de integracion para validar la carga del modelo en vLLM (backend Transformers y codigo propio de vLLM) y en Transformers.
- Permite comprobar la compatibilidad de nombres de tensores, shapes y configuracion frente al checkpoint real.
- Valida el pipeline de procesador multimodal (tokenizador, preprocesador de imagenes, chat template) copiado del modelo base.
- Verifica la sensibilidad de las entradas del contrato mediante la puerta de perturbaciones documentada en `build.json`.
- No soporta tool calling, agentes, multi-step reasoning ni capacidades multilingues en sentido funcional.

## Casos de uso

- Testing de integracion en vLLM: cargar el fixture con el backend Transformers y con el codigo propio de vLLM para verificar que ambos aceptan la configuracion y los nombres de tensores del checkpoint real.
- Validacion de pipelines de CI: ejecutar forwards de humo en float32, bfloat16 y float16 para detectar regresiones de compatibilidad sin descargar los 3B parametros completos.
- Verificacion de contratos de framework: contrastar las expectativas documentadas en `integrations/vllm/transformers/expectations` e `integrations/vllm/vllm/expectations` contra el comportamiento observado.
- Pruebas de tokenizacion y preprocesado: usar los ficheros de procesador copiados del modelo base para validar el tratamiento de entradas multimodales (texto e imagen) en el pipeline.
- Desarrollo de herramientas de inspeccion de checkpoints: comprobar que las utilidades que enumeran tensores y shapes funcionan igual sobre el fixture y sobre el checkpoint real.
- Reproducibilidad de fixtures: reconstruir el artefacto con `python example/build_fixtures.py --fixture qwen2_5_vl-vllm-mic` y comparar hashes registrados en `build.json`.
- Validacion de la puerta de sensibilidad: replicar las perturbaciones de entrada documentadas y comprobar que los logits se desplazan por encima del umbral de 0,001.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de calidad, ya que los pesos son aleatorios y el modelo no esta destinado a evaluacion de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (11,3M parametros), holgada en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte de bfloat16 o float16; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: vLLM (backend Transformers y codigo propio), Transformers. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un fixture de 2 capas de texto, la inferencia es trivial y no representativa del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2_5_vl-vllm-mic | 11,3M | no disponible | Fixture de test | no disponible | Hugging Face |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B (aprox.) | no disponible en la informacion | Modelo multimodal funcional | no disponible | Hugging Face |
| Otros fixtures del proyecto transformers-mic | variable (reducidos) | no disponible | Contratos de integracion | no disponible | Hugging Face (org. huggingface-mic-temp) |

La comparacion con modelos funcionales no es significativa: el fixture no compite en calidad ni rendimiento, solo en compatibilidad estructural con el checkpoint base.

## Limitaciones y advertencias

- Pesos aleatorios: las salidas no tienen significado; no usar en produccion, investigacion ni evaluacion de calidad.
- Etiquetado como `test-artifact` por el autor para excluirlo de busquedas de modelos candidatos; respetar esa clasificacion.
- Licencia no declarada de forma explicita en la informacion disponible; el fichero `LICENSE` se copia del modelo base, pero conviene verificar sus terminos antes de cualquier reutilizacion.
- Configuracion reducida (2 capas de texto): no reproduce el comportamiento del checkpoint real ni sus requisitos de memoria.
- No se declaran idiomas soportados ni longitud de contexto.
- No apto para benchmarks, evaluacion de sesgos ni pruebas de alucinacion, ya que no hay comportamiento aprendido que medir.
- Repositorio de 0,0 GB y solo 64 descargas: artefacto de nicho, sin soporte comunitario documentado.

## Enlaces

- Hugging Face: https://huggingface.co/huggingface-mic-temp/qwen2_5_vl-vllm-mic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Como se redujo el fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/qwen2_5_vl-vllm-mic.html
- Repositorio transformers-mic: https://github.com/huggingface/transformers-mic
- Script de reduccion: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Uso en vLLM (backend Transformers): integrations/vllm/transformers/usage.md (relativo al repo)
- Expectativas en vLLM (backend Transformers): integrations/vllm/transformers/expectations (relativo al repo)
- Uso en vLLM (codigo propio): integrations/vllm/vllm/usage.md (relativo al repo)
- Expectativas en vLLM (codigo propio): integrations/vllm/vllm/expectations (relativo al repo)
