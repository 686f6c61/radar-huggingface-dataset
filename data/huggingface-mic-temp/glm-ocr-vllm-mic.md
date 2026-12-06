# huggingface-mic-temp/GLM-OCR-vllm-mic

## Resumen

GLM-OCR-vllm-mic es un artefacto de prueba (fixture) publicado por la cuenta `huggingface-mic-temp` dentro del proyecto transformers-mic, cuyo objetivo es validar la integracion de GLM-OCR con vLLM. No se trata de un modelo usable: la propia model card lo etiqueta explicitamente como `test-artifact` para excluirlo de las busquedas de modelos candidatos. Deriva del checkpoint real `zai-org/GLM-OCR`, del que hereda la arquitectura y los ficheros de procesador, pero con pesos aleatorios y una configuracion reducida.

El fixture conserva la clase de modelo `GlmOcrForConditionalGeneration` y los mismos nombres de tensores que el checkpoint original, lo que permite ejecutar pruebas de contrato (formas de entrada, sensibilidad a perturbaciones, dtypes) sin descargar ni cargar el modelo completo. Con 8.810.112 parametros y un tamano de repositorio practicamente nulo, su utilidad es exclusivamente de ingenieria: verificar que el codigo de vLLM y el backend de Transformers aceptan las entradas esperadas.

Por tanto, esta ficha documenta un artefacto de test, no un modelo de OCR listo para produccion. Cualquier evaluacion de calidad, capacidades o rendimiento debe remitirse al modelo base `zai-org/GLM-OCR`, del que aqui solo se replican la interfaz y la estructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GlmOcrForConditionalGeneration (transformer multimodal de OCR, configuracion reducida: 2 capas en el tronco de texto) |
| Parametros totales | 8.810.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture replica la arquitectura del checkpoint `zai-org/GLM-OCR`, un modelo condicional de generacion orientado a OCR, pero con el tronco de texto reducido a 2 capas mediante la regla generica de reduccion de `sweep.py` del repositorio transformers-mic. Los ficheros de procesador (`chat_template.jinja`, `generation_config.json`, `preprocessor_config.json`, `processor_config.json`, `tokenizer.json`, `tokenizer_config.json`) se copian byte a byte del modelo original, de modo que la interfaz de preprocesado y tokenizacion es identica.

No hubo entrenamiento. Los pesos son aleatorios con semilla 17 y se aceptaron porque superaron la puerta de sensibilidad a entradas: cada perturbacion de las entradas del contrato desplaza los logits al menos 0,001 (el caso mas debil, `pixel_values:roll_batch`, con 0,0391). El modelo es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes, y conserva los mismos nombres de tensores que el checkpoint real. La clave de fixture `da0212ce2fd8` agrupa todos los checkpoints con ficheros de procesador identicos y config coincidente tras la reduccion.

## Capacidades

- No es un modelo funcional: al tener pesos aleatorios, no genera texto ni transcribe imagenes con calidad util.
- Sirve como fixture de contrato para validar la integracion de GLM-OCR con vLLM y con el backend de Transformers.
- Permite probar el pipeline completo de preprocesado (processor, tokenizer, chat template) con los ficheros reales del modelo base.
- Valida formas de entrada y salida, dtypes (float32, bfloat16, float16) y propagacion de gradientes.
- Comprueba la sensibilidad de los logits ante perturbaciones de las entradas definidas en el contrato.
- No dispone de tool calling, agentes, modo thinking ni capacidades multilingues verificables, al no haber sido entrenado.

## Casos de uso

- Pruebas de integracion en CI: ejecutar el fixture en pipelines de integracion continua para verificar que los cambios en vLLM o en Transformers no rompen la carga ni el forward de `GlmOcrForConditionalGeneration`, sin coste de descarga del checkpoint real.
- Validacion de contrato de vLLM: comprobar que el backend de Transformers y el codigo propio de vLLM aceptan las entradas declaradas en `integration.json` y producen salidas con las formas esperadas.
- Desarrollo de codigo de preprocesado: usar los ficheros de procesador copiados byte a byte para depurar plantillas de chat, tokenizacion y configuracion de generacion sin depender del modelo completo.
- Pruebas de dtypes y precision: verificar que el forward, la loss y los gradientes son finitos en float32, bfloat16 y float16 antes de desplegar el modelo real.
- Regression testing de tensores: al conservar los mismos nombres de tensores que el checkpoint original, permite detectar renombrados o cambios de forma en el codigo de carga.
- Reproduccion de fixtures: reconstruir el artefacto con `build_fixtures.py` y comparar hashes registrados en `build.json` para auditar la procedencia de los ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en bfloat16 (8,8 M de parametros), sin contar overhead de framework.
- GPU recomendadas: cualquier GPU con soporte de bfloat16 o float16; tambien es viable en CPU para pruebas de humo.
- Cabe en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4090, y en entornos sin GPU.
- Opciones de despliegue: vLLM (backend de Transformers y codigo propio de vLLM, segun los documentos de integracion del repo) y Transformers con `GlmOcrForConditionalGeneration`.
- Latencia y throughput: no disponibles; al ser un fixture de 2 capas, las mediciones no serian representativas del modelo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-OCR-vllm-mic | 8.810.112 | no disponible | Fixture de test para vLLM | no disponible | Hugging Face (repo de test) |
| zai-org/GLM-OCR | no disponible en esta informacion | no disponible | OCR condicional real | no disponible | Hugging Face |
| Otros fixtures transformers-mic | variable | no disponible | Validacion de contratos de frameworks | no disponible | Hugging Face (cuenta huggingface-mic-temp) |

La comparacion con modelos de OCR reales no es significativa: el fixture no compite en calidad de transcripcion, solo en estructura e interfaz con el modelo base.

## Limitaciones y advertencias

- Los pesos son aleatorios (semilla 17): el modelo no produce OCR util ni texto coherente.
- Etiquetado como `test-artifact`; no debe usarse en produccion ni presentarse como modelo de OCR.
- La licencia no esta declarada en la informacion disponible; verificar la del modelo base `zai-org/GLM-OCR` antes de cualquier reutilizacion.
- La configuracion reducida (2 capas de texto) no refleja el comportamiento del checkpoint real en contexto largo ni en tareas complejas.
- No hay datos de sesgos, alucinacion ni cobertura idiomatica porque no hubo entrenamiento.
- El repositorio tiene un tamano de 0,0 GB y 70 descargas; su mantenimiento depende del proyecto transformers-mic y podria quedar obsoleto si cambia el contrato.
- Para reconstruir ficheros auxiliares es necesario ejecutar `python example/build_fixtures.py --fixture GLM-OCR-vllm-mic`.

## Enlaces

- Repositorio del fixture: https://huggingface.co/huggingface-mic-temp/GLM-OCR-vllm-mic
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Manifiesto de contrato: integration.json (en el repositorio)
- Uso de vLLM con backend de Transformers: integrations/vllm/transformers/usage.md
- Expectativas de vLLM con backend de Transformers: integrations/vllm/transformers/expectations
- Uso de vLLM con codigo propio: integrations/vllm/vllm/usage.md
- Expectativas de vLLM con codigo propio: integrations/vllm/vllm/expectations
- Procedencia del fixture: build.json
- Documentacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/GLM-OCR-vllm-mic.html
- Script de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla de reduccion: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
