# GoodGetIt/OnlySpace

## Resumen

OnlySpace (publicado como "Whitespace Intelligence Engine" por el usuario GoodGetIt) es un modelo de lenguaje LSTM de dos capas y 2,7 millones de parametros que predice el siguiente token de espacio en blanco en secuencias compuestas exclusivamente por espacios, tabuladores, saltos de linea y retornos de carro. Su vocabulario contiene 4.627 tokens de espacio en blanco (caracteres individuales, repeticiones de hasta 32 caracteres y patrones estructurados) y ningun otro caracter.

El modelo se entrena sobre un corpus generado de forma determinista (semilla 42) con 1.500.000 tokens de patrones aleatorios, simetricos, repetitivos y anidados, y se distribuye en ocho formatos de exportacion (PyTorch, Safetensors, GGUF, Keras, MLX, JAX, Core ML, Diffusers y DDUF) con verificacion automatica de equivalencia numerica entre ellos. Es relevante como pieza de infraestructura para tareas de normalizacion y generacion de sangrado o formateo de texto, y como ejemplo reproducible de pipeline de conversion multi-formato.

No es un modelo de proposito general: no procesa lenguaje natural, no tiene capacidades de razonamiento ni de codigo, y su ventana de contexto es de 96 tokens. Su licencia es Unlicense (dominio publico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de 2 capas (modelo de lenguaje autorregresivo) |
| Parametros totales | 2.702.995 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens |
| Tipos de cuantizacion | no disponible (checkpoints en F32, aproximadamente 11 MB cada uno) |
| Idiomas soportados | no disponible (el vocabulario solo contiene caracteres de espacio en blanco) |
| Licencia | Unlicense |
| Formato de pesos | PyTorch (.pt), Safetensors, GGUF, Keras (.keras), MLX, JAX (.npz), Core ML (.mlmodel), Diffusers, DDUF |

Otros hiperparametros: embedding de 128 dimensiones, capa oculta de 256, batch de 64, dropout de 0,15 entre capas LSTM, optimizador AdamW con lr 3e-3 y weight decay 1e-4, cosine annealing durante 4 epocas.

## Arquitectura y entrenamiento

La arquitectura es una LSTM de dos capas con embedding de 128 dimensiones, estado oculto de 256 y una cabeza lineal que proyecta a los 4.627 tokens del vocabulario. El tokenizador aplica coincidencia codiciosa por prefijo mas largo sobre un vocabulario fijo de caracteres individuales, repeticiones de un mismo caracter de hasta 32 posiciones y combinaciones estructuradas; la decodificacion concatena las cadenas de los tokens y preserva todo el espacio en blanco de entrada.

El entrenamiento usa un corpus generado al vuelo a partir de patrones aleatorios de espacio en blanco: tokens sueltos, secuencias alternantes, secuencias simetricas (izquierda mas reverso de izquierda), motivos repetidos, patrones anidados del tipo a, b, c, b, a y secuencias largas repetitivas. El corpus consta de 1.500.000 tokens, divididos en 1.350.000 de entrenamiento (90 %) y 150.000 de validacion (10 %), en bloques no solapados de 96 tokens. Se ejecutan 4 epocas (5.399.808 tokens vistos en total), con perdida de entrenamiento que baja de 6,47575 a 2,24058 y perdida de validacion de 5,08245 a 2,93973. No se emplea RLHF ni DPO. La ejecucion completa tarda aproximadamente 9 segundos en GPU CUDA.

## Capacidades

- Generacion autorregresiva de secuencias de espacio en blanco (espacios, tabuladores, saltos de linea, retornos de carro y CRLF) con muestreo por temperatura y top-k (el ejemplo de la model card usa temperatura 0,8 y top-k 40).
- Prediccion del siguiente token de espacio en blanco, con preservacion integra del espacio en blanco de entrada.
- Clasificacion de texto segun la etiqueta `pipeline_tag: text-classification` del Hub, aunque la funcionalidad descrita es de modelado de lenguaje.
- Exportacion y carga verificada en multiples ecosistemas: Transformers (`AutoModelForCausalLM`), TensorFlow/Keras, MLX, JAX, Core ML y Diffusers.
- No soporta tool calling, ni function calling, ni agentes, ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision, audio ni modo de pensamiento.

## Casos de uso

- Normalizacion de sangrado en pipelines de formateo de codigo: el modelo puede generar o completar patrones de espacios y tabuladores coherentes con el estilo dominante de un fichero, siempre que la tarea se limite a secuencias de espacio en blanco de hasta 96 tokens.
- Generacion de fixtures de prueba para parsers y linters: permite producir corpus sinteticos de espacio en blanco con patrones simetricos, anidados y repetitivos para validar el comportamiento de herramientas de analisis lexico.
- Pruebas de regresion de tokenizadores: al ser determinista (semilla 42) y tener un vocabulario fijo de 4.627 tokens, sirve como caso de prueba reproducible para validar implementaciones de tokenizacion por prefijo mas largo.
- Validacion de pipelines de conversion multi-formato: los ocho exports verificados numericamente (error maximo de 6,68e-06 frente a PyTorch en Keras y 0,00e+00 en Transformers) lo convierten en un banco de pruebas para cadenas de exportacion Safetensors, GGUF, Core ML, MLX, JAX y DDUF.
- Deteccion de anomalias de formato en documentos: comparando la distribucion de espacio en blanco generada por el modelo con la observada en un documento se pueden senalar sangrados atipicos o mezclas inconsistentes de tabuladores y espacios.
- Educacion y demostraciones de modelado de lenguaje: con 2,7 millones de parametros, entrenamiento en 9 segundos y codigo de entrenamiento incluido (`train.py`), es un ejemplo minimo y reproducible de un LM completo con tokenizador, entrenamiento y exportacion.
- Prototipado de inferencia en dispositivos Apple: el export a Core ML (4 capas: embedding, dos LSTM con pesos reordenados al orden de puertas de Core ML y cabeza lineal) permite integrar el modelo en aplicaciones macOS o iOS sin dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta las perdidas de entrenamiento y validacion por epoca:

| Epoca | Perdida de entrenamiento | Perdida de validacion | Learning rate |
|---|---|---|---|
| 1 | 6,47575 | 5,08245 | 0,002561 |
| 2 | 3,83114 | 3,72729 | 0,001500 |
| 3 | 2,70687 | 3,11646 | 0,000439 |
| 4 | 2,24058 | 2,93973 | 0,000000 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en F32 (checkpoint de aproximadamente 11 MB mas estados intermedios de la LSTM y logits de forma (1, 96, 4627), es decir, unos 1,8 MB por tensor de salida en float32).
- GPU recomendadas: no se especifican; el modelo cabe en cualquier GPU consumer, integrada o incluso en CPU.
- Cabe en GPU consumer: si, en cualquier modelo (RTX 4090, RTX 3060, iGPU, Apple Silicon via MLX o Core ML).
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers (`AutoModelForCausalLM` con `auto_map` apuntando a clases de `train.py`), TensorFlow/Keras, MLX (CPU), JAX/Flax, Core ML en macOS. GGUF esta exportado pero no se documenta compatibilidad con llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. Como referencia, el entrenamiento completo de 4 epocas sobre 5,4 millones de tokens tarda aproximadamente 9 segundos en GPU CUDA.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de generacion de espacio en blanco ni LSTM de vocabulario exclusivamente blanco. Como referencia de escala, el modelo es dos ordenes de magnitud menor que modelos de lenguaje de proposito general de 100-500 millones de parametros, pero su dominio de aplicacion no es equivalente.

## Limitaciones y advertencias

- El vocabulario contiene exclusivamente espacio, tabulador, salto de linea, retorno de carro y CRLF: cualquier entrada con otros caracteres queda fuera del dominio del modelo y no debe esperarse un comportamiento significativo.
- Ventana de contexto de solo 96 tokens, insuficiente para documentos o ficheros completos.
- Riesgo de alucinacion estructural: al generar espacio en blanco, el modelo puede producir patrones de sangrado plausibles pero inconsistentes con el estilo real de un documento; no hay mecanismo de verificacion.
- La perdida de validacion (2,93973) es notablemente superior a la de entrenamiento (2,24058) en la ultima epoca, lo que sugiere cierto sobreajuste al generador sintetico de corpus.
- El corpus es completamente sintetico y generado por reglas; el rendimiento sobre espacio en blanco real de documentos no esta medido.
- La licencia Unlicense elimina restricciones de uso comercial, pero tambien exime de garantias; el autor no ofrece soporte ni mantenimiento.
- El export a Core ML no se ha ejecutado (solo se ha guardado y releido la especificacion), por lo que su correccion en tiempo de ejecucion no esta verificada.
- El repositorio tiene 0 descargas y 0 likes, y no consta validacion por parte de terceros.
- El pipeline declarado en el Hub es `text-classification`, mientras que la model card describe generacion de texto; conviene no asumir que la integracion automatica de pipelines del Hub funcione sin revision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GoodGetIt/OnlySpace
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
