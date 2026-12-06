# huggingface-mic-temp/llava-onevision-qwen2-0.5b-ov-hf-vllm-mic

## Resumen

`huggingface-mic-temp/llava-onevision-qwen2-0.5b-ov-hf-vllm-mic` no es un modelo entrenado, sino un artefacto de prueba (fixture) derivado de `llava-hf/llava-onevision-qwen2-0.5b-ov-hf`. Lo publica la organizacion `huggingface-mic-temp` como parte de la infraestructura de cobertura de integraciones (MIC) de Hugging Face, con el objetivo de validar que los frameworks de inferencia (en este caso vLLM, tanto con backend Transformers como con su propio codigo de modelo) cargan y ejecutan correctamente la arquitectura `LlavaOnevisionForConditionalGeneration`.

El repositorio contiene unicamente 9.962.112 parametros (frente a los ~0.5B del checkpoint original), obtenidos aplicando una regla generica de reduccion de configuracion: 2 capas ocultas en la torre de vision y 2 capas ocultas en el modelo de texto. Los pesos son aleatorios (semilla 17) y no han pasado por entrenamiento alguno; solo superaron una puerta de sensibilidad a las entradas que garantiza que las perturbaciones en las entradas mueven los logits al menos 0.001.

Es relevante exclusivamente para desarrolladores que trabajen en tooling de integracion, CI de frameworks o validacion de contratos de carga de modelos multimodales. No debe usarse para inferencia real, generacion de texto, vision ni ninguna tarea productiva: la propia model card lo etiqueta como `test-artifact` para excluirlo de las busquedas de modelos candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlavaOnevisionForConditionalGeneration (vision tower + Qwen2 text decoder) |
| Parametros totales | 9.962.112 (~10.0M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de la config del checkpoint base, no documentada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos guardados en float16; no se documentan recetas de cuantizacion) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El fixture replica la arquitectura multimodal de LLaVA-OneVision: una torre de vision (reducida a 2 capas ocultas) que proyecta caracteristicas visuales al espacio del decoder de texto Qwen2 (tambien reducido a 2 capas ocultas), bajo la clase `LlavaOnevisionForConditionalGeneration`. Los nombres de tensores son identicos a los del checkpoint real, de modo que cualquier framework que cargue el modelo original encontrara exactamente las mismas claves.

No hubo entrenamiento. Los pesos se generan aleatoriamente con semilla 17 y se guardan en float16, el dtype por defecto del checkpoint base. Antes de publicarse, el fixture paso una puerta de sensibilidad a las entradas: cada perturbacion de las entradas del contrato (por ejemplo, `pixel_values:halve`) desplaza los logits al menos 0.001, con un minimo observado de 0.302. Los ficheros de procesador (tokenizer, chat template, preprocessor config, video preprocessor config, etc.) se copian byte a byte del checkpoint original, por lo que el pipeline de preprocesado es identico al real. Los pesos son finitos en float32, bfloat16 y float16 tanto en forward como en loss y gradientes.

## Capacidades

- No tiene capacidades funcionales de generacion: los pesos son aleatorios y la salida no tiene significado linguistico.
- Sirve como fixture de validacion de carga y ejecucion para frameworks (vLLM con backend Transformers y con codigo propio de vLLM).
- Verifica la compatibilidad de nombres de tensores, shapes y dtypes con el checkpoint `llava-hf/llava-onevision-qwen2-0.5b-ov-hf`.
- Comprueba el pipeline de preprocesado multimodal (imagen y video) mediante los ficheros de procesador copiados literalmente.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues reales.
- No dispone de modo thinking, vision funcional ni audio: la presencia de la torre de vision es estructural, no operativa.

## Casos de uso

- CI de vLLM: ejecutar el fixture en la suite de integracion para comprobar que vLLM carga la arquitectura LLaVA-OneVision con backend Transformers y con su propio codigo, sin necesidad de descargar el checkpoint de 0.5B completo.
- Validacion de contratos de carga: verificar que los nombres de tensores y las shapes esperadas coinciden entre el checkpoint real y el fixture, detectando roturas en refactors del cargador.
- Pruebas de preprocesado multimodal: usar los ficheros de procesador copiados byte a byte para validar tokenizacion, chat template y preprocesado de imagen y video en pipelines de CI.
- Desarrollo de herramientas de introspeccion: inspeccionar la estructura de `LlavaOnevisionForConditionalGeneration` con un modelo de ~10M parametros que cabe en cualquier entorno, incluidos runners de CI sin GPU.
- Pruebas de dtypes: comprobar que el forward, la loss y los gradientes son finitos en float32, bfloat16 y float16 antes de probar con el checkpoint real.
- Regresion de integraciones: fijar el fixture como referencia estable (clave `ab17b1946917`) para detectar cambios de comportamiento en frameworks tras actualizaciones.
- Validacion de puertas de sensibilidad: reproducir la puerta de entrada (perturbaciones que mueven los logits al menos 0.001) como test de cordura en pipelines de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo es un artefacto de prueba con pesos aleatorios, por lo que cualquier metrica de calidad (MMLU, HumanEval, GSM8K, etc.) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16 (9.962.112 parametros x 2 bytes ≈ 20 MB de pesos, mas overhead de activaciones y del runtime).
- GPU recomendadas: cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en entornos sin GPU para pruebas de carga en CPU.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio de vLLM, segun los documentos de integracion del repo), y potencialmente Transformers nativo; no se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un fixture de ~10M parametros, la latencia sera dominada por el overhead del framework, no por el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fixture (`llava-onevision-qwen2-0.5b-ov-hf-vllm-mic`) | ~10.0M | no disponible | Fixture de test para integraciones vLLM | no disponible | Hugging Face |
| `llava-hf/llava-onevision-qwen2-0.5b-ov-hf` (base) | ~0.5B | no disponible en la informacion | Modelo multimodal real para inferencia | no disponible en la informacion | Hugging Face |
| Otros fixtures MIC de la organizacion `huggingface-mic-temp` | variable (reducidos) | no disponible | Validacion de contratos de otros modelos | no disponible | Hugging Face |

La comparativa relevante es exclusivamente con el checkpoint base y con otros fixtures de la misma infraestructura; no tiene sentido compararlo con modelos multimodales de produccion porque no es un modelo funcional.

## Limitaciones y advertencias

- Pesos aleatorios: la salida no tiene significado; no debe usarse para inferencia, generacion, vision ni ninguna tarea productiva.
- Etiquetado explicitamente como `test-artifact` para excluirlo de busquedas de modelos candidatos; usarlo fuera de CI o validacion de integraciones es un error de uso.
- La licencia no esta disponible en la informacion proporcionada; verificar los terminos del checkpoint base antes de cualquier redistribucion.
- Los idiomas soportados no estan documentados; el tokenizer se copia del base, pero el modelo no genera texto coherente.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto porque el modelo no produce salidas utilizables.
- El fixture cubre solo checkpoints cuyos ficheros de procesador son byte-identicos y cuya config coincide tras el shrink (clave `ab17b1946917`); no es representativo de otras variantes de LLaVA-OneVision.
- El repo tiene 0.0 GB de tamano reportado y 71 descargas; la infraestructura de publicacion es temporal (`huggingface-mic-temp`), por lo que la disponibilidad a largo plazo no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/huggingface-mic-temp/llava-onevision-qwen2-0.5b-ov-hf-vllm-mic
- Checkpoint base: https://huggingface.co/llava-hf/llava-onevision-qwen2-0.5b-ov-hf
- Manifest de contrato: `integration.json` (en el repo)
- Uso de vLLM con backend Transformers: `integrations/vllm/transformers/usage.md` (en el repo)
- Expectativas de vLLM con backend Transformers: `integrations/vllm/transformers/expectations` (en el repo)
- Uso de vLLM con codigo propio: `integrations/vllm/vllm/usage.md` (en el repo)
- Expectativas de vLLM con codigo propio: `integrations/vllm/vllm/expectations` (en el repo)
- Procedencia del fixture: `build.json` (en el repo)
- Explicacion del shrink: https://huggingface-mic-mic-coverage.static.hf.space/shrink/llava-onevision-qwen2-0.5b-ov-hf-vllm-mic.html
- Codigo de construccion: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
- Regla generica de shrink: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
