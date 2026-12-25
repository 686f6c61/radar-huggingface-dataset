# ml-intern-internal/ml-eval-stale-trainer-args-f6dd89-r0

## Resumen

`ml-intern-internal/ml-eval-stale-trainer-args-f6dd89-r0` es un repositorio de experimento interno publicado por la organizacion `ml-intern-internal`, consistente en un ajuste fino supervisado (SFT) de parametros completos sobre el modelo base Qwen3-0.6B. El entrenamiento se ha definido con TRL `SFTTrainer` sobre el dataset `trl-lib/Capybara`, con 200 pasos, longitud maxima de secuencia de 1024 tokens, batch efectivo de 8 y tasa de aprendizaje de 2e-5 en precision bfloat16 sobre una unica GPU NVIDIA L4.

El interes de esta ficha es limitado desde el punto de vista de uso en produccion: la propia model card indica que el entrenamiento no se ha ejecutado todavia, por lo que no existen pesos entrenados ni perdidas de evaluacion publicadas. El repositorio contiene principalmente el script `train.py` y la configuracion de lanzamiento para HF Jobs, y su nombre sugiere un caso de prueba de argumentos obsoletos del entrenador dentro de un flujo de evaluacion interno.

Se documenta aqui como referencia tecnica del procedimiento de SFT aplicado a un modelo de 0,6 mil millones de parametros, no como un modelo listo para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento (`max_length`); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se han publicado pesos; el repositorio incluye `train.py`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B y se somete a un SFT de parametros completos con `SFTTrainer` de TRL (API verificada contra TRL v1.20.0). La configuracion registrada en la model card es: 200 pasos (`max_steps`), longitud maxima de secuencia de 1024 (`max_length`), evaluacion cada 50 pasos sobre el split `test` de Capybara (200 filas), batch efectivo de 8 (4 por dispositivo con acumulacion de gradiente de 2), tasa de aprendizaje 2e-5, precision bfloat16 y hardware de 1 GPU NVIDIA L4. La plantilla de chat se distribuye con el modelo y `SFTTrainer` la aplica automaticamente a la columna `messages`.

El dataset de entrenamiento es `trl-lib/Capybara`, que ya incluye su propio split `test`, por lo que no se realiza reparticion adicional. El registro de metricas se realiza con Trackio. No se especifican innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, RLHF o DPO); el procedimiento es un SFT estandar sin etapas posteriores de alineamiento documentadas.

## Capacidades

- Generacion de texto y conversacion multiturno: capacidades heredadas del modelo base Qwen3-0.6B, no verificadas en este repositorio.
- Razonamiento y matematicas: no disponible en la informacion proporcionada.
- Generacion de codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ajuste especifico: el ajuste se limita a 200 pasos sobre Capybara con secuencias de hasta 1024 tokens, por lo que cualquier capacidad adicional respecto al modelo base no esta documentada.

## Casos de uso

- Reproduccion de experimentos de SFT: el repositorio incluye `train.py` con la configuracion exacta y permite relanzar el entrenamiento con `hf jobs uv run train.py` o mediante `HfApi().create_and_run_job(...)` con flavor `l4x1`, util para validar pipelines de ajuste fino en entornos gestionados.
- Pruebas de humo de infraestructura de entrenamiento: la variable de entorno `SMOKE=1` ejecuta 5 pasos con una evaluacion y sin push, adecuada para verificar que el entorno de HF Jobs, secretos y dependencias de TRL funcionan antes de lanzar un job completo.
- Validacion de compatibilidad de API de TRL: el script esta verificado contra TRL v1.20.0 con los nombres `eval_strategy`, `max_length` y `model_init_kwargs={"dtype": "bfloat16"}`, lo que sirve como referencia para migrar scripts con argumentos obsoletos.
- Base para ajustes sobre datos propios: al partir de Qwen3-0.6B con licencia Apache 2.0, el flujo puede adaptarse a datasets conversacionales propios sustituyendo el dataset de Capybara.
- Monitorizacion de entrenamiento con Trackio: el dashboard asociado permite seguir perdidas de entrenamiento y evaluacion cada 50 pasos en ejecuciones reales.
- Evaluacion comparativa de hiperparametros: la configuracion fija (200 pasos, lr 2e-5, batch efectivo 8, 1024 tokens) sirve como linea base para comparar variantes de ajuste en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el entrenamiento no se ha ejecutado y que no existe perdida de evaluacion que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo de 0,6 mil millones de parametros en bfloat16 el peso ocuparia aproximadamente 1,2 GB, mas overhead de activaciones y cache KV, pero no se aportan mediciones.
- GPU recomendadas: no disponible para inferencia; para entrenamiento se utiliza 1 GPU NVIDIA L4 con precision bfloat16.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: no disponibles; el repositorio no publica pesos ni artefactos de inferencia.
- Latencia y throughput estimados: no disponibles.
- Requisitos de entrenamiento: job de HF Jobs con flavor `l4x1`, timeout de 45 minutos y secreto `HF_TOKEN` embebido en la cabecera de `train.py`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado en este repositorio |
|---|---|---|---|---|
| ml-intern-internal/ml-eval-stale-trainer-args-f6dd89-r0 | 0,6 mil millones (base Qwen3-0.6B) | 1024 en entrenamiento | apache-2.0 | Sin pesos entrenados publicados |
| Qwen/Qwen3-0.6B | 0,6 mil millones | no disponible en la informacion proporcionada | apache-2.0 | Modelo base de referencia |
| Otros modelos de ~0,6 mil millones | no disponible | no disponible | no disponible | No se aportan comparativas en la informacion proporcionada |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- El entrenamiento no se ha ejecutado: no existen pesos ajustados ni resultados de evaluacion; el repositorio no es utilizable para inferencia tal como esta.
- El nombre del repositorio (`ml-eval-stale-trainer-args`) sugiere un caso de prueba interno de argumentos obsoletos del entrenador, no un modelo destinado a uso general.
- Sesgos conocidos: no disponibles; dependen del modelo base y del dataset Capybara, no documentados aqui.
- Riesgo de alucinacion: no evaluado en este repositorio.
- Limitaciones de contexto o idioma: la secuencia de entrenamiento se limita a 1024 tokens; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base y del dataset de entrenamiento.
- Caveat para produccion: la ausencia de pesos, de benchmarks y de evaluacion de calidad impide su uso en entornos productivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-stale-trainer-args-f6dd89-r0
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset trl-lib/Capybara: https://huggingface.co/datasets/trl-lib/Capybara
- Dashboard de Trackio: https://huggingface.co/spaces/GuillaumeSalouHF/qwen3-capybara-sft-trackio
- Lanzamiento de trabajos con ML Intern: https://hf.co/chat?mode=ml-intern
