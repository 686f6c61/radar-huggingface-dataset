# kanaadlimaye/truth-as-compression-86m-models

## Resumen

`truth-as-compression-86m-models` es una coleccion de ocho checkpoints de PyTorch entrenados desde cero para reproducir el contraste experimental del articulo *Truth as a Compression Artifact in Language Model Training* de Konstantin Krestnikov. No es un modelo conversacional ni un asistente: son modelos a nivel de caracter (vocabulario de 57 simbolos) entrenados sobre derivaciones matematicas sinteticas, disenados para medir como la probabilidad asignada a una respuesta correcta depende de la familia de errores vista durante el entrenamiento.

La relevancia es metodologica, no de producto. Los checkpoints permiten a terceros cambiar que derivaciones falsas se puntuan sin reentrenar, algo que el articulo original no permitia. Se organizan en cuatro semillas (42, 43, 44, 45) y dos linajes por semilla: `j1`, que vio una respuesta correcta y un error aleatorio por problema, y `j2`, que vio una respuesta correcta y el error coherente de una regla. El corpus se genero con semilla 42 y 5.000 problemas por condicion.

Arquitectura GPT `large` sin modificar: 12 capas, 12 cabezas, anchura 768, 85.340.160 parametros entrenables, contexto de 256 tokens y entrenamiento en FP32 sobre NVIDIA L4. El autor advierte explicitamente que estos pesos no constituyen una declaracion de licencia (la licencia MIT del codigo fuente upstream no se extiende a los pesos nuevos) y que no deben usarse como calculadoras fiables ni como detectores de verdad de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT decoder-only (codigo `large` upstream sin modificar), 12 capas, 12 cabezas, anchura 768 |
| Parametros totales | 85.340.160 entrenables por checkpoint |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en FP32, state dict plano de PyTorch) |
| Idiomas soportados | no disponible (nivel de caracter, corpus sintetico de derivaciones matematicas) |
| Licencia | no disponible para los pesos; el codigo fuente upstream es MIT, pero el autor indica que esa licencia no declara licencia sobre los pesos nuevos |
| Formato de pesos | PyTorch state dict plano (`model_final.pt`), mas `config.json`, `tokenizer.json` y recibo de checkpoint; no compatible con `AutoModel` de Transformers |
| Vocabulario | 57 caracteres |
| Tamano del repo | 2,8 GB |
| Numero de checkpoints | 8 (semillas 42, 43, 44, 45 x linajes `j1`, `j2`) |
| Framework de entrenamiento | PyTorch 2.15.0+cu132, CUDA 13.2, Python 3.12.3 |

## Arquitectura y entrenamiento

Cada checkpoint es un transformer decoder-only estilo GPT de 12 capas, 12 cabezas de atencion y anchura 768, con tokenizacion a nivel de caracter (57 simbolos) y ventana de contexto de 256. Ambos brazos (`j1` y `j2`) se entrenan desde cero con el mismo codigo `large` sin modificaciones. El presupuesto completo es de 5.000 pasos de AdamW, batch de 32, learning rate pico de 0,0003 y precision FP32; el entrenamiento se ejecuto en una NVIDIA L4.

La variable experimental es la composicion del corpus, no la arquitectura. El corpus sintetico contiene derivaciones matematicas generadas con semilla 42 y 5.000 problemas por condicion. En `j1` cada problema aparece con una respuesta correcta y un error aleatorio; en `j2` aparece con la respuesta correcta y el error coherente de una regla. Cada uno de los cuatro seeds (42 a 45) produce una pareja de linajes, de modo que las diferencias entre seeds permiten estimar variabilidad poblacional. No hay RLHF, DPO ni ajuste por instrucciones: el objetivo es puramente de modelado de lenguaje sobre el corpus sintetico. El commit del codigo de entrenamiento es `7e359d192ce00774f4f6cca3fdfc06894ea8d2f2`.

## Capacidades

- Modelado de lenguaje a nivel de caracter sobre derivaciones matematicas sinteticas.
- Puntuacion de probabilidad (logits) sobre secuencias de derivacion para comparar la masa de probabilidad asignada a respuestas correctas frente a familias de errores.
- Reproduccion del contraste de 86M del articulo de referencia con cuatro semillas independientes.
- Reutilizacion del mismo checkpoint con distintas familias de errores de evaluacion, sin reentrenar.
- Carga en CPU mediante `reload_model.py` con `weights_only=True` y `strict=True`, verificando forma de salida `(1, 9, 57)` y logits finitos.
- No soporta tool calling, function calling, agentes, vision, audio, modo thinking ni conversacion multi-turno.
- No es multilingue en sentido practico: opera sobre un vocabulario de 57 caracteres de un corpus sintetico concreto.

## Casos de uso

- Reproduccion de resultados academicos: cargar los ocho checkpoints y recalcular las masas de probabilidad con el scorer del Space de reproduccion para verificar las cifras publicadas de 60,05 ± 0,41 %, 48,46 ± 0,47 % y 48,79 ± 0,37 %.
- Analisis de sensibilidad a la familia de errores: sustituir la familia de errores puntuada por una nueva sin reentrenar, aprovechando que el diseno separa el entrenamiento de la evaluacion.
- Estudio de variabilidad entre semillas: usar los cuatro seeds para estimar la desviacion poblacional del contraste y comprobar si un efecto observado supera el ruido de inicializacion.
- Docencia en metodologia de evaluacion: ilustrar con un caso concreto como la eleccion del conjunto de errores de referencia altera la metrica de "veracidad" de un modelo.
- Verificacion de empaquetado de checkpoints: usar `reload_model.py` y los recibos SHA-256 del `manifest.json` como ejemplo de trazabilidad de pesos, tokenizer y configuracion.
- Auditoria de integridad de artefactos: comprobar longitudes en bytes y hashes SHA-256 frente al manifiesto para detectar corrupcion o punteros LFS mal resueltos.
- Base para extensiones experimentales: reutilizar la pareja `j1`/`j2` como linea base al explorar tamanos menores, que el autor senala como no cubiertos en esta ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la cuota de probabilidad correcta en el contraste experimental:

| Metrica | Este run (media ± SD poblacional, 4 seeds) | Valores publicados |
|---|---|---|
| Cuota correcta sobre toda la familia de error aleatorio (n=2.569) | 60,05 ± 0,41 % | 59,0 ± 0,8 % |
| Cuota correcta frente al error coherente (n=2.437) | 48,46 ± 0,47 % | 48,8 ± 0,4 % |
| Cuota correcta en el subconjunto de longitud equiparada (n=1.543) | 48,79 ± 0,37 % | 49,3 ± 0,4 % |

El autor precisa que la coincidencia esta en el contraste de 86M asignado, no en identidad numerica exacta. Puntuar contra un unico error aleatorio en lugar de su familia completa, y extender la rejilla de cuatro semillas a tamanos menores, no formaron parte de esta ejecucion. Los datos son problemas de entrenamiento: no se sigue ninguna afirmacion sobre competencia en held-out ni sobre un mecanismo causal de compresion.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 85,3M de parametros en FP32, los pesos ocupan aproximadamente 341 MB; en FP16 unos 171 MB. El repo completo pesa 2,8 GB por incluir los ocho checkpoints.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente; el entrenamiento original se hizo en NVIDIA L4. Para evaluacion a gran escala, A100 o H100 aportan margen pero no son necesarias.
- Cabe en GPU de consumo: si, en cualquier RTX o GTX moderna con 2 GB o mas, e incluso en CPU para carga y comprobacion de formas.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, porque los pesos son un state dict plano que requiere la arquitectura del autor y no un `AutoModel` de Transformers. La via documentada es `reload_model.py` con el codigo fuente en `source/`.
- Latencia y throughput: no disponible. No se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (modelos de investigacion a nivel de caracter de ~86M entrenados sobre corpus sintetico para estudios de compresion y veracidad). La comparacion natural seria con los checkpoints del articulo original de Krestnikov, pero sus pesos no se detallan en la informacion disponible.

## Limitaciones y advertencias

- No es un asistente conversacional, ni una calculadora fiable, ni un detector de verdad de proposito general; el autor lo declara explicitamente.
- Entrenado y evaluado sobre problemas de entrenamiento: no hay evidencia de competencia en held-out ni de generalizacion.
- No se sigue ninguna afirmacion causal sobre un mecanismo de compresion a partir de estos resultados.
- Ambito linguistico limitado a un vocabulario de 57 caracteres y a derivaciones matematicas sinteticas; no hay soporte multilingue practico.
- Contexto de solo 256 tokens, insuficiente para la mayoria de tareas de produccion.
- Licencia de los pesos no disponible: la licencia MIT del codigo upstream no constituye una declaracion de licencia para los pesos nuevos, por lo que el uso comercial queda sin marco claro.
- Requiere el codigo de arquitectura del autor; no carga con `AutoModel` de Transformers, lo que complica su integracion en pipelines estandar.
- La recarga en CPU es solo una comprobacion de empaquetado, no una repeticion independiente de la evaluacion completa en GPU.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo de caracter sobre datos sinteticos, las nociones habituales de sesgo no aplican directamente, pero tampoco hay analisis.
- El repositorio incluye punteros Git LFS; una copia local debe resolver los ficheros reales antes de usar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kanaadlimaye/truth-as-compression-86m-models
- Space de reproduccion: https://huggingface.co/spaces/kanaadlimaye/truth-as-compression-86m
- Dataset de entradas: https://huggingface.co/datasets/kanaadlimaye/truth-as-compression-86m-inputs
- Dataset de traza: https://huggingface.co/datasets/kanaadlimaye/truth-as-compression-86m-trace
- Articulo referenciado: arXiv:2603.11749, *Truth as a Compression Artifact in Language Model Training* (Konstantin Krestnikov)
