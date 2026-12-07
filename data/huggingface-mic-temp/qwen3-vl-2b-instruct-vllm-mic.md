# huggingface-mic-temp/Qwen3-VL-2B-Instruct-vllm-mic

## Resumen

`Qwen3-VL-2B-Instruct-vllm-mic` no es un modelo utilizable, sino un artefacto de prueba (fixture) publicado por la cuenta `huggingface-mic-temp` para validar la integracion de Qwen3-VL con vLLM dentro del marco de trabajo MIC (Model Integration Contract). Se trata de una version reducida del checkpoint real `Qwen/Qwen3-VL-2B-Instruct`, con la misma arquitectura `Qwen3VLForConditionalGeneration` pero con solo 2 capas ocultas en el modulo de texto, lo que deja un total de 11.177.856 parametros.

El proposito del repositorio es triple: proporcionar pesos ligeros, ejemplos de uso ejecutables y un directorio de expectativas de framework que permitan verificar que vLLM carga y ejecuta correctamente modelos de la familia Qwen3-VL. Los pesos son aleatorios (semilla 17) y no han sido entrenados; superaron una puerta de sensibilidad de entradas (cada perturbacion de las entradas del contrato mueve los logits al menos 0,001), lo que basta para validar el cableado de la integracion.

Es relevante para desarrolladores que trabajen en tooling de integracion de modelos (vLLM, Transformers) y necesiten fixtures pequenos y deterministas que reproduzcan la firma tensorial del checkpoint real sin descargar los 2B parametros. No debe emplearse para inferencia real ni para evaluacion de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 11.177.856 (fixture reducido; el modelo base tiene 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-2B-Instruct, no declarada en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture replica la arquitectura `Qwen3VLForConditionalGeneration` del modelo base Qwen3-VL-2B-Instruct, un transformer multimodal que combina un codificador de vision con un decodificador de lenguaje. La unica diferencia estructural es que el modulo de texto se ha reducido a 2 capas ocultas (`text num_hidden_layers 2`) mediante la regla generica de `sweep.py` del repositorio `transformers-mic`. Los nombres de tensores coinciden exactamente con los del checkpoint real, y los ficheros de procesador (`chat_template.json`, `generation_config.json`, `merges.txt`, `preprocessor_config.json`, `tokenizer.json`, `tokenizer_config.json`, `video_preprocessor_config.json`, `vocab.json`) se copiaron byte a byte desde `Qwen/Qwen3-VL-2B-Instruct`.

No hubo entrenamiento: los pesos son aleatorios (semilla 17). Se guardaron en bfloat16, el dtype por defecto del modelo base, y se verifico que son finitos en float32, bfloat16 y float16 tanto en forward como en loss y gradientes. La clave del fixture (`6916a6998823`) agrupa todos los checkpoints cuyos ficheros de procesador son identicos byte a byte y cuya config coincide tras el proceso de reduccion. El artefacto esta etiquetado como `test-artifact` para excluirlo de busquedas de modelos candidatos.

## Capacidades

- No es un modelo funcional: no genera texto, no razona, no responde a prompts y no produce salidas semanticamente validas.
- Sirve como fixture de integracion para verificar que vLLM y el backend de Transformers cargan correctamente la arquitectura Qwen3-VL.
- Permite validar la firma tensorial (nombres y formas) del checkpoint real sin descargar los pesos completos.
- Incluye un manifiesto de contrato (`integration.json`) con las expectativas de entrada y salida del framework.
- Soporta ejecucion en float32, bfloat16 y float16 con gradientes finitos, lo que permite probar rutas de entrenamiento e inferencia.
- Los ficheros de procesador (tokenizer, preprocesador de imagen y video, plantilla de chat) son los reales del modelo base, por lo que se pueden probar pipelines de preprocesamiento multimodal.
- No dispone de tool calling, agentes, modo thinking ni capacidades multilingues reales, al carecer de pesos entrenados.

## Casos de uso

- Pruebas de integracion de vLLM: cargar el fixture con el backend de Transformers y con el codigo propio de vLLM para comprobar que ambos resuelven la arquitectura Qwen3-VL sin errores.
- CI/CD de tooling de modelos: incluir el fixture en pipelines de integracion continua para detectar regresiones en la carga de checkpoints multimodales sin incurrir en descargas de 2B parametros.
- Validacion de contratos de framework: usar `integration.json` y el directorio `expectations` para verificar que las entradas y salidas esperadas por vLLM coinciden con las del modelo real.
- Desarrollo de utilidades de reduccion de modelos: servir como caso de referencia del proceso `sweep.py` para generar fixtures de otros checkpoints con la misma tecnica.
- Pruebas de preprocesamiento multimodal: al conservar los ficheros de procesador reales, permite validar pipelines de imagen y video (tokenizacion, plantillas de chat) de forma aislada.
- Docencia y experimentacion: estudiar la estructura interna de un transformer vision-lenguaje con un checkpoint minimo que cabe en cualquier equipo y se carga en segundos.
- Verificacion de dtypes: probar rutas de ejecucion en float32, bfloat16 y float16 con forward, loss y gradientes finitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto es un fixture de prueba con pesos aleatorios y no tiene sentido evaluarlo con metricas de calidad (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (11,2M parametros); cabe en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: ninguna en particular; cualquier GPU con soporte de bfloat16 (RTX 30xx en adelante, A100, H100) sirve para las pruebas.
- Cabe en GPU consumer: si, en todas las RTX y en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: vLLM (backend Transformers y codigo propio de vLLM, segun los documentos del repo), Transformers con `Qwen3VLForConditionalGeneration`.
- Latencia y throughput: no disponibles; al ser un fixture de 2 capas, la latencia es practicamente despreciable y no representativa del modelo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Instruct-vllm-mic | 11,2M (fixture) | no disponible | Fixture de integracion | no disponible | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible en esta ficha | Modelo multimodal real | no disponible en esta ficha | Hugging Face |
| Otros fixtures `*-mic` del mismo autor | variable (reducidos) | no disponible | Fixtures de integracion | no disponible | Hugging Face (`huggingface-mic-temp`) |

La comparativa con modelos de la misma categoria (2B multimodales) no procede: este artefacto no es un modelo de produccion, sino una herramienta de prueba. Frente al checkpoint real, la unica diferencia es el numero de capas del modulo de texto y la ausencia de pesos entrenados.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y las salidas carecen de significado. No debe desplegarse en produccion ni usarse para evaluar calidad.
- Etiquetado como `test-artifact` para excluirlo de busquedas de modelos candidatos; usarlo fuera de contextos de prueba induce a error.
- La licencia no esta declarada en la informacion disponible; hay que remitirse a la licencia del modelo base `Qwen/Qwen3-VL-2B-Instruct` para cualquier uso derivado.
- Los idiomas soportados no estan declarados; los ficheros de procesador son los del modelo base, pero sin pesos entrenados no hay capacidad linguistica real.
- El fixture solo cubre checkpoints con ficheros de procesador identicos byte a byte y config coincidente tras la reduccion; no representa a toda la familia Qwen3-VL.
- La longitud de contexto no se declara en esta ficha; no debe asumirse la del modelo base sin consultar su model card.
- Al ser un artefacto de prueba, no se garantiza su mantenimiento ni su actualizacion futura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huggingface-mic-temp/Qwen3-VL-2B-Instruct-vllm-mic
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Como se redujo el fixture: https://huggingface-mic-mic-coverage.static.hf.space/shrink/Qwen3-VL-2B-Instruct-vllm-mic.html
- Repositorio `transformers-mic` (script `sweep.py`): https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
