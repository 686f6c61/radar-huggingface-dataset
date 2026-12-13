# Mark-ZJTang/alam_pretrain

## Resumen

ALAM v3 (latent-action tokenizer) es un componente de representación de acciones para robótica desarrollado por Mark-ZJTang, publicado en Hugging Face bajo el identificador `Mark-ZJTang/alam_pretrain`. No es un modelo de lenguaje generativo, sino un tokenizador de acciones latentes compartido entre dos suites de manipulación robótica: MetaWorld MT50 y LIBERO. Su función es convertir trayectorias de acción continuas en secuencias discretas de tokens latentes, lo que permite reutilizar arquitecturas de tipo transformer sobre acciones de robot de forma análoga a como se tokeniza texto.

El artefacto se ha preentrenado sobre Mix-11, un conjunto compuesto por diez fuentes de vídeo de Open X-Embodiment (OXE) más CALVIN. La configuración utiliza 7 slots de acción latente, un codebook de 256 entradas y vectores latentes de 128 dimensiones. El repositorio ocupa 1,7 GB e incluye un `config.yaml` junto con `pytorch_model.bin` en formato PyTorch.

Su relevancia actual radica en la tendencia a construir modelos fundacionales de robótica que comparten una interfaz discreta de acciones entre dominios y datasets heterogéneos. El autor confirma que la configuración del tokenizador compartido ha superado la validación en LIBERO, lo que lo convierte en una pieza reutilizable para pipelines de evaluación en MetaWorld y LIBERO sin reentrenar el tokenizador por tarea. El repositorio no incluye métricas de rendimiento ni detalles de composición del dataset más allá de la mención a Mix-11.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador de acciones latentes (ALAM v3); no disponible el detalle de la red encoder/decoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (7 slots de acción latente por secuencia) |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.bin`, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch_model.bin`) + `config.yaml` |
| Codebook | 256 entradas |
| Dimension latente | 128 |
| Slots de accion | 7 |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

La información disponible describe un tokenizador de acciones latentes con cuantización vectorial: las acciones continuas se proyectan a vectores de 128 dimensiones que se asignan a un codebook discreto de 256 entradas, generando 7 slots de acción por muestra. El diseño sigue el paradigma de los modelos de acción latente, en el que la política downstream opera sobre índices discretos en lugar de sobre acciones continuas de alta frecuencia, lo que facilita el modelado autoregresivo o de difusión sobre tokens.

El preentrenamiento se realizó sobre Mix-11, compuesto por diez fuentes de vídeo de Open X-Embodiment más CALVIN, lo que aporta diversidad de morfologías, tareas y dominios visuales. El entrenamiento completo se ejecutó en 128 GPU NVIDIA H20 con batch por GPU de 32 y acumulación de gradiente de 2, lo que da un batch efectivo global de 8192 muestras por paso. No se especifican en la información proporcionada el número total de tokens de entrenamiento, la composición exacta de las diez fuentes OXE, ni si se aplicaron etapas de RLHF, DPO o ajuste fino supervisado. Tampoco se detalla si el encoder emplea atención, convoluciones o una combinación híbrida.

## Capacidades

- Tokenización de acciones continuas de robot en 7 slots latentes discretos sobre un codebook de 256 entradas.
- Representación latente de 128 dimensiones por slot, reutilizable como interfaz de entrada para políticas downstream.
- Transferencia entre dominios: un único tokenizador compartido para MetaWorld MT50 y LIBERO, validado en LIBERO según el autor.
- Preentrenamiento multi-fuente sobre Mix-11 (10 fuentes de vídeo OXE + CALVIN), lo que cubre diversidad de escenas y tareas de manipulación.
- Integración con el repositorio de código ALAM mediante scripts de descarga y evaluación (`download_huggingface.py`, `evaluate_checkpoint.sh`).
- Ejecución en CPU y en CUDA para verificación del encoder (`evaluate_checkpoint.sh cpu` y `evaluate_checkpoint.sh cuda`).
- No soporta tool calling, function calling, agentes basados en lenguaje, visión general, audio ni razonamiento multi-paso en lenguaje natural: es un componente de robótica, no un LLM.

## Casos de uso

- Evaluación de políticas en LIBERO: se carga el tokenizador desde `evaluation/checkpoints/alam/alam_pretrain_latent_action_tokenizer` y se decodifican las acciones predichas por la política para medir éxito en las tareas de la suite, aprovechando que el autor confirma validación en LIBERO.
- Evaluación en MetaWorld MT50: se reutiliza el mismo tokenizador configurando `ALAM_METAWORLD_TOKENIZER` en el fichero `.env`, lo que evita entrenar un tokenizador específico para las 50 tareas de MetaWorld.
- Preentrenamiento de nuevas políticas de manipulación: el tokenizador actúa como cabecera de acción congelada sobre la que se entrena una política con objetivos de predicción de tokens latentes, reduciendo el espacio de salida de continuo a 256 símbolos.
- Investigación en representaciones de acción compartidas: sirve como línea base para estudiar cuánto conocimiento de acción se transfiere entre OXE, CALVIN, MetaWorld y LIBERO bajo una misma cuantización.
- Reproducción de experimentos del repositorio ALAM: los scripts de descarga y evaluación permiten replicar el pipeline de publicación y verificar que el encoder se ejecuta correctamente en CPU o CUDA antes de lanzar entrenamientos largos.
- Integración en pipelines de simulación a gran escala: al ser un artefacto de 1,7 GB y ejecutable en CPU para verificación, puede desplegarse en nodos sin GPU para tareas de preprocesado y conversión de trayectorias a tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que la configuración del tokenizador compartido ha pasado la validación en LIBERO, sin cifras de tasa de éxito, error de reconstrucción de acción ni comparación con tokenizadores por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio de 1,7 GB sugiere que los pesos caben holgadamente en GPUs de consumo, pero no se especifica el reparto entre encoder, decoder y codebook.
- GPU recomendadas: el preentrenamiento se realizó en 128 NVIDIA H20, lo que indica un requisito de entrenamiento de centro de datos; para inferencia y verificación no se especifica un mínimo.
- GPU de consumo: probablemente viable en RTX 3090, RTX 4090 o superiores por el tamaño del artefacto, aunque no está confirmado en la información disponible.
- Opciones de despliegue: scripts propios del repositorio ALAM (`evaluate_checkpoint.sh cpu` y `evaluate_checkpoint.sh cuda`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros tokenizadores de acción latente comparables ni datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de integrarlo en productos.
- Ausencia total de benchmarks públicos: la única validación declarada es cualitativa ("ha pasado la validación en LIBERO") y no se acompaña de métricas.
- Especialización restringida a manipulación en simulación y vídeo de OXE/CALVIN; no está pensado para navegación, control continuo de alta frecuencia ni dominios fuera de los datasets citados.
- Riesgo de sesgo de dominio: al estar preentrenado sobre diez fuentes OXE más CALVIN, puede representar peor morfologías o tareas poco presentes en esos conjuntos.
- Sin información sobre el error de reconstrucción de acciones: un codebook de 256 entradas y 7 slots impone una compresión agresiva que puede perder precisión en tareas de contacto fino.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa inexistente.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni razonamiento multi-paso basado en texto.
- Dependencia del código del repositorio ALAM y de variables de entorno (`ALAM_METAWORLD_TOKENIZER`, `ALAM_LIBERO_TOKENIZER`) para su uso correcto; una configuración incorrecta puede invalidar los resultados de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Mark-ZJTang/alam_pretrain
- Repositorio de código ALAM: https://github.com/Mark-zjtang/ALAM
- Open X-Embodiment (fuente de datos citada): no disponible enlace directo en la información proporcionada
- CALVIN (fuente de datos citada): no disponible enlace directo en la información proporcionada
- MetaWorld (suite de evaluación citada): no disponible enlace directo en la información proporcionada
- LIBERO (suite de evaluación citada): no disponible enlace directo en la información proporcionada
