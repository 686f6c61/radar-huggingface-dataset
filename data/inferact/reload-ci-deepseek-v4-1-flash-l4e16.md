# Inferact/reload-ci-DeepSeek-V4.1-Flash-L4E16

## Resumen

reload-ci-DeepSeek-V4.1-Flash-L4E16 es un checkpoint reducido del modelo DeepSeek-V4.1-Flash, publicado por el usuario Inferact en Hugging Face. No se trata de un modelo entrenado ni ajustado, sino de un recorte ("cut") del modelo original creado especificamente para probar el mecanismo de recarga de pesos (weight reload o refit) de vLLM en su suite de integracion continua. El propio autor lo declara explicitamente: no esta pensado para calidad de inferencia.

El checkpoint conserva los nombres reales de tensores, los dtypes, el esquema de cuantizacion y los valores del modelo fuente; unicamente se han eliminado capas y expertos para reducir el tamano. Del modelo original se mantienen las primeras 4 capas de las 40 totales, 16 de los 384 expertos enrutados por capa MoE y 3 capas MTP (multi-token prediction). El resultado es un modelo de aproximadamente 7.250 millones de parametros y 7,3 GB en el repositorio.

Su relevancia es practica y acotada: sirve como fixture de pruebas para desarrolladores que trabajan en el model loader de vLLM y necesitan validar rutas de recarga de pesos con una arquitectura real (MoE con expertos enrutados, cuantizacion FP8 de 8 bits y capas MTP) sin descargar ni cargar el modelo completo. No debe emplearse como sustituto del modelo base en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de DeepSeek-V4.1-Flash), con capas MTP y modulo Engram |
| Parametros totales | 7.252.984.986 (7,25 mil millones) |
| Parametros activos | no disponible (el modelo base es MoE con 384 expertos enrutados por capa; este recorte conserva 16) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, FP8 (esquema heredado del modelo fuente) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de DeepSeek-V4.1-Flash, una arquitectura de tipo transformer con mezcla de expertos (MoE). La configuracion recortada conserva 4 capas ocultas (frente a 40 del original), 16 expertos enrutados por capa (frente a 384) y 3 capas MTP. Ademas, incorpora componentes propios del modelo fuente que aparecen en la configuracion: tablas de hash de tipo Engram (con `engram_vocab_size` reducido de 16.000.000 a 4096 y `engram_num_embeddings` de 100.776), ratios de compresion por capa (`compress_ratios` remapeados a `[0, 0, 2, 2, 0, 0, 0]`), expertos enrutados DSpark MTP (reducidos de 128 a 16) y listas de capas de origen para indice y KV (`index_source_layer_ids` y `kv_source_layer_ids` remapeadas a `[2]`).

No se ha realizado ningun entrenamiento adicional: el checkpoint es un subconjunto literal del modelo fuente en la revision `314113f8a7dadb388215396ba5fbee2c610a04d6`. Los tensores conservan sus valores y dtypes originales; solo se han eliminado capas y expertos, y se han ajustado las listas de configuracion para que sean coherentes con el recorte. No hay informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre fases de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto: hereda la capacidad del modelo base, aunque el recorte de capas y expertos degrada severamente la calidad; no es apto para uso real.
- Razonamiento y codigo: no verificable en este checkpoint por su naturaleza de fixture de pruebas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidad especial de prueba: validacion del mecanismo de recarga de pesos de vLLM (`tests/model_executor/model_loader/test_reload_refit.py`), incluyendo tensores MoE, cuantizacion FP8 y capas MTP.
- Compatibilidad con vLLM: etiquetado explicitamente con el tag `vllm`.

## Casos de uso

- Pruebas de integracion continua en vLLM: el checkpoint se carga en el test de recarga de pesos para verificar que el model loader sustituye correctamente tensores de un modelo MoE cuantizado en FP8 sin necesidad de descargar el modelo completo.
- Validacion de rutas de refit: permite comprobar que las capas MTP y los expertos enrutados se remapean correctamente tras una recarga, usando nombres de tensor reales del modelo fuente.
- Desarrollo de herramientas de conversion de pesos: sirve como caso de prueba para pipelines que transforman safetensors entre esquemas de cuantizacion, ya que conserva el layout FP8 original.
- Pruebas de regresion de configuracion: los cambios en `compress_ratios`, `engram_layer_ids` o `dspark_target_layer_ids` permiten validar que el parser de configuracion de vLLM maneja listas truncadas y remapeadas.
- Benchmarking de carga en hardware limitado: con 7,3 GB, se puede cargar en una GPU consumer para medir tiempos de carga y recarga sin necesitar un nodo multi-GPU.
- Docencia y experimentacion con arquitecturas MoE: util para estudiar la estructura de un transformer MoE con Engram y MTP a escala reducida, siempre que se tenga claro que los pesos no representan un modelo funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint no esta pensado para calidad de inferencia ("Not for inference quality").

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,3 GB en FP8 (coincide con el tamano del repositorio); en otras precisiones no disponible.
- GPU recomendadas: cualquier GPU con al menos 8-10 GB de VRAM para carga en FP8; una RTX 4090 (24 GB) o A100/H100 son suficientes y sobradas para este recorte.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante), asumiendo soporte de FP8 en el runtime.
- Opciones de despliegue: vLLM es el runtime objetivo (tag `vllm`); llama.cpp u Ollama no estan confirmados para esta arquitectura.
- Latencia y throughput: no disponible; al ser un fixture de CI, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| reload-ci-DeepSeek-V4.1-Flash-L4E16 | 7,25 mil millones | no disponible | MIT | Fixture de CI para vLLM |
| deepseek-ai/DeepSeek-V4.1-Flash (modelo base) | no disponible (MoE con 384 expertos) | no disponible | no disponible | Modelo de produccion |
| Otros checkpoints de prueba de vLLM | variable | no disponible | variable | Fixtures de CI |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros y proposito.

## Limitaciones y advertencias

- No es un modelo funcional: el recorte de 40 a 4 capas y de 384 a 16 expertos elimina la mayor parte de la capacidad del modelo original; la calidad de generacion sera muy baja.
- Uso previsto exclusivamente para pruebas: el autor lo declara como checkpoint de CI, no para inferencia en produccion.
- Sesgos conocidos: no disponible; al no haberse evaluado el checkpoint, no hay analisis de sesgos.
- Riesgo de alucinacion: elevado por la degradacion estructural, aunque irrelevante dado su proposito de prueba.
- Limitaciones de contexto e idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: MIT, con el archivo LICENSE copiado literalmente del modelo fuente; el uso comercial del checkpoint no tiene sentido practico, pero la licencia no lo restringe formalmente.
- Caveat de produccion: no debe desplegarse como sustituto de DeepSeek-V4.1-Flash; cualquier metrica obtenida con este checkpoint no es representativa del modelo base.
- Dependencia de vLLM: su utilidad esta ligada a la version concreta del test de recarga de vLLM; cambios en el loader pueden invalidarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Inferact/reload-ci-DeepSeek-V4.1-Flash-L4E16
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Revision del modelo base referenciada: `314113f8a7dadb388215396ba5fbee2c610a04d6`
- Test de vLLM asociado: `tests/model_executor/model_loader/test_reload_refit.py` (repositorio de vLLM, no se proporciona URL directa en la informacion disponible)
