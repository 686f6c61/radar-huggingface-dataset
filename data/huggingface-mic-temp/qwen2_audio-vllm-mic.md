# huggingface-mic-temp/qwen2_audio-vllm-mic

## Resumen

`qwen2_audio-vllm-mic` es un artefacto de prueba (fixture) publicado por la cuenta `huggingface-mic-temp` dentro del proyecto transformers-mic de Hugging Face. No es un modelo entrenado ni utilizable para inferencia real: se trata de una version reducida artificialmente del checkpoint `Qwen/Qwen2-Audio-7B` cuyo proposito es validar contratos de integracion con vLLM y con el backend de Transformers. El repositorio incluye pesos "slim", manifiestos de contrato (`integration.json`), documentacion de uso y expectativas de framework, y un registro de procedencia (`build.json`).

El fixture conserva la arquitectura `Qwen2AudioForConditionalGeneration` pero con una configuracion encogida: 2 capas en el codificador de audio y 2 capas en el decodificador de texto, lo que resulta en 20.258.816 parametros totales. Los ficheros de procesador (`tokenizer.json`, `preprocessor_config.json`, `merges.txt`, `vocab.json`, `tokenizer_config.json`, `generation_config.json`) se copian byte a byte del modelo original, y los pesos son aleatorios (semilla 17) en bfloat16, con nombres de tensor identicos a los del checkpoint real.

Su relevancia es puramente de ingenieria: sirve para comprobar que una implementacion de vLLM o de Transformers carga, ejecuta y produce salidas sensibles a la entrada con la misma firma de tensores que el modelo grande, sin necesidad de descargar los aproximadamente 15 GB del Qwen2-Audio-7B completo. Esta etiquetado como `test-artifact` precisamente para excluirlo de busquedas de modelos candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2AudioForConditionalGeneration (encoder de audio + decoder de texto tipo transformer) |
| Parametros totales | 20.258.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el fixture no documenta contexto; el modelo base Qwen2-Audio-7B usa contexto de texto de 32k, dato no verificado en esta ficha) |
| Tipos de cuantizacion | no disponible; pesos guardados en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2-Audio: un encoder de audio que transforma caracteristicas mel en embeddings, proyectados al espacio del decodificador de texto Qwen2. En este fixture, la configuracion se ha reducido mediante la regla generica de `sweep.py` del repositorio transformers-mic, dejando `audio encoder_layers = 2` y `text num_hidden_layers = 2`. Los ficheros de procesador son identicos byte a byte a los de `Qwen/Qwen2-Audio-7B`, de modo que el preprocesado de audio y la tokenizacion se comportan igual que en el modelo real.

No hubo entrenamiento. Los pesos son aleatorios con semilla 17 y se validaron con una "input-sensitivity gate": cada perturbacion de las entradas del contrato desplaza los logits al menos 0.001 (la mas debil, `input_features:halve`, produce 0.461). El fixture es finito en float32, bfloat16 y float16 tanto en forward como en loss y gradientes, y mantiene exactamente los mismos nombres de tensor que el checkpoint original. La clave de fixture `27353d2d3110` agrupa todos los checkpoints cuyos ficheros de procesador son identicos y cuya config coincide tras el encogido.

## Capacidades

- Carga y ejecucion en vLLM con dos backends documentados: el backend de Transformers y el codigo de modelo propio de vLLM.
- Verificacion de contratos de integracion: manifiesto `integration.json` con la firma esperada de entradas y salidas.
- Ejecucion de forward, calculo de loss y retropropagacion de gradientes en float32, bfloat16 y float16.
- Preprocesado de audio y tokenizacion identicos al modelo base gracias a la copia byte a byte de los ficheros de procesador.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues reales: los pesos son aleatorios y las salidas no tienen significado semantico.

## Casos de uso

- Pruebas de integracion continua en vLLM: el fixture permite ejecutar la suite de tests de carga y forward de un modelo audio-texto en pocos segundos y con un repo de 0.0 GB, sin descargar el checkpoint de 7B.
- Validacion de contratos de framework: comprobar que una nueva version de Transformers o de vLLM respeta los nombres de tensor y la firma de entradas documentadas en `integration.json`.
- Desarrollo de pipelines de preprocesado de audio: al conservar `preprocessor_config.json` y el tokenizer originales, se puede depurar la extraccion de caracteristicas mel y la tokenizacion sin cargar pesos grandes.
- Tests de regresion de dtype: verificar que el codigo de inferencia funciona en float32, bfloat16 y float16 sin NaNs ni infinitos.
- Reproducibilidad de fixtures: el repositorio incluye `build.json` con hashes y fuentes fijadas, lo que permite reconstruir el artefacto con `python example/build_fixtures.py --fixture qwen2_audio-vllm-mic`.
- Formacion de ingenieros: servir como ejemplo didactico de como se encoge un checkpoint multimodal preservando arquitectura, procesador y nombres de tensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo es un artefacto de prueba con pesos aleatorios, por lo que cualquier metrica de calidad (MMLU, HumanEval, GSM8K, WER en ASR) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (20,3 M de parametros, aproximadamente 40 MB de pesos mas overhead de activaciones y cache del encoder de audio).
- GPU recomendadas: cualquier GPU con soporte de bfloat16; cabe en GTX 1660, RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo y en CPU: el cuello de botella es el lanzamiento de kernels, no la memoria.
- Opciones de despliegue: vLLM (backend Transformers y backend nativo, segun la documentacion del repo), Transformers con `AutoModelForConditionalGeneration`. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; al ser un fixture de 2+2 capas, la latencia estara dominada por el overhead de framework.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2_audio-vllm-mic | 20,3 M | no disponible | Fixture de test para vLLM/Transformers | no disponible | Hugging Face (repo publico) |
| Qwen/Qwen2-Audio-7B | 7 B (aprox.) | no disponible en esta ficha | Modelo audio-texto real para ASR y comprension de audio | no disponible en esta ficha | Hugging Face |
| Qwen2-Audio-7B-Instruct | 7 B (aprox.) | no disponible en esta ficha | Variante instruida para dialogo por voz | no disponible en esta ficha | Hugging Face |

La comparacion relevante no es de rendimiento sino de funcion: el fixture replica la interfaz del modelo base a una fraccion del coste computacional, mientras que las variantes de 7B son las que aportan capacidades reales de comprension de audio.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y las salidas no tienen significado. No debe desplegarse en produccion ni usarse para evaluar calidad.
- Etiquetado como `test-artifact` para excluirlo de busquedas de modelos candidatos; usarlo fuera de tests de integracion es un error de uso.
- La licencia no esta declarada en la informacion disponible; al derivar de Qwen2-Audio-7B conviene consultar la licencia del modelo base antes de cualquier redistribucion.
- El contexto maximo, los idiomas y las capacidades multimodales reales no estan documentados en el fixture; hay que remitirse a la model card de `Qwen/Qwen2-Audio-7B`.
- Riesgo de confusion: el nombre incluye "qwen2_audio" y puede llevar a descargarlo pensando que es el modelo completo; el tamano del repo (0.0 GB) y los 20,3 M de parametros lo delatan.
- No se documentan sesgos ni riesgos de alucinacion porque no hay comportamiento linguistico real que evaluar.

## Enlaces

- Repositorio del fixture: https://huggingface.co/huggingface-mic-temp/qwen2_audio-vllm-mic
- Modelo base: https://huggingface.co/Qwen/Qwen2-Audio-7B
- Explicacion del proceso de encogido: https://huggingface-mic-mic-coverage.static.hf.space/shrink/qwen2_audio-vllm-mic.html
- Regla generica de sweep: https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
