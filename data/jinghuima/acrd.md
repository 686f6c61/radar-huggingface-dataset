# JinghuiMA/ACRD

## Resumen

ACRD (anchored cross-resolution distillation) es un conjunto de pesos entrenados para el reconocimiento de texto en escena de baja resolucion (low-resolution scene text recognition, STR). No se trata de un modelo de lenguaje generativo, sino de un par de reconocedores de texto visual derivados de dos arquitecturas establecidas del campo: PARSeq y ABINet. Los pesos publicados corresponden al resultado de la destilacion cruzada entre resoluciones propuesta en el articulo, con un factor alpha de 0,75 y semilla 0.

El repositorio lo publica el usuario JinghuiMA y contiene dos ficheros de pesos (acrd_parseq_alpha075_seed0.pt y acrd_abinet_alpha075_seed0.pt), con un tamano total de repositorio de 0,2 GB. El codigo de entrenamiento e inferencia esta en un repositorio de GitHub independiente. La relevancia actual es acotada: interesa a quienes trabajan en pipelines de OCR sobre imagenes de baja calidad (camaras de vigilancia, escaneos degradados, capturas moviles) y quieren mejorar la robustez sin reentrenar desde cero.

La licencia es mixta: los pesos derivados de PARSeq quedan bajo Apache-2.0, mientras que los derivados de ABINet heredan la licencia academica de ABINet, restringida a uso no comercial. Es un detalle critico para cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos variantes: PARSeq (transformer encoder-decoder para STR) y ABINet (vision + lenguaje con iteracion bidireccional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; procesa imagenes de texto) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible en la model card (los modelos base PARSeq y ABINet se entrenan tipicamente en ingles) |
| Licencia | Mixta: Apache-2.0 (PARSeq) y ABINet license, solo academica/no comercial (ABINet) |
| Formato de pesos | PyTorch `.pt` (cargables con `torch.load(path, weights_only=True)`) |

## Arquitectura y entrenamiento

ACRD aplica destilacion de conocimiento entre resoluciones (cross-resolution distillation) con un anclaje (anchored) sobre dos reconocedores de texto en escena. La variante PARSeq emplea un transformer encoder-decoder con decodificacion permutada, mientras que ABINet combina un modulo visual con un modulo de lenguaje que refina iterativamente la prediccion. El articulo propone usar una red de alta resolucion como referencia (ancla) para guiar el aprendizaje de un modelo que opera sobre imagenes de baja resolucion, de modo que el estudiante herede representaciones mas ricas sin necesidad de aumentar la resolucion de entrada en inferencia.

Los pesos publicados usan alpha = 0,75 y semilla 0, lo que sugiere un barrido de hiperparametros sobre el peso de la perdida de destilacion. No se detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste fino adicionales; esa informacion debe consultarse en el repositorio de GitHub o en el articulo.

## Capacidades

- Reconocimiento de texto en escena (scene text recognition) sobre imagenes de baja resolucion.
- Transcripcion de cadenas de texto en recortes de imagen, con salida de secuencia de caracteres.
- Dos variantes con compromisos distintos: PARSeq prioriza velocidad y simplicidad; ABINet incorpora refinamiento linguistico.
- Robustez mejorada frente a modelos entrenados solo con alta resolucion, segun el planteamiento del articulo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre.
- No dispone de modo thinking ni capacidades de vision general (solo lectura de texto en imagen).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos escaneados a baja resolucion: el modelo reconoce lineas de texto en escaneos degradados o comprimidos, donde un OCR generico pierde caracteres por falta de detalle.
- Lectura de matricula y rotulos en videovigilancia: las camaras de seguridad suelen capturar texto a resolucion insuficiente; la variante destilada mantiene precision sin exigir reescalado.
- Preprocesado en pipelines de OCR industrial: se puede usar como primera etapa para recortes de texto antes de un modelo de lenguaje que posprocese la salida.
- Extraccion de texto en capturas de pantalla moviles: imagenes pequenas o reescaladas por el sistema se benefician del entrenamiento especifico en baja resolucion.
- Investigacion en destilacion de modelos: los pesos sirven como referencia reproducible (alpha 0,75, semilla 0) para comparar tecnicas de cross-resolution distillation.
- Benchmarking de reconocedores STR: util para evaluar la degradacion de PARSeq y ABINet al reducir resolucion y medir la ganancia que aporta ACRD.
- Reconocimiento de texto en imagenes satelitales o aereas de baja resolucion: rotulos y senalizacion capturados a distancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 0,2 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para las dos variantes; tambien es viable en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: PyTorch nativo (carga con `torch.load(..., weights_only=True)`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACRD (PARSeq) | STR destilado | no disponible | no aplica | Apache-2.0 | Pesos en HF |
| ACRD (ABINet) | STR destilado | no disponible | no aplica | ABINet (solo academica) | Pesos en HF |
| PARSeq original | STR | no disponible | no aplica | Apache-2.0 | Repo oficial |
| ABINet original | STR | no disponible | no aplica | ABINet (solo academica) | Repo oficial |

La comparacion cuantitativa de rendimiento entre ACRD y sus modelos base no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La variante ABINet hereda una licencia academica que prohibe el uso comercial; solo la variante PARSeq es Apache-2.0.
- No es un modelo de lenguaje: no genera texto libre, no razona y no soporta instrucciones en lenguaje natural.
- Solo procesa recortes de texto en imagen; requiere un detector de texto previo en pipelines reales.
- Idiomas soportados no documentados; probablemente limitado al ingles por herencia de los modelos base.
- Riesgo de confusion en caracteres visualmente similares (O/0, l/1, S/5) en condiciones de baja resolucion extrema.
- No hay datos publicados de benchmarks que permitan verificar la mejora frente a PARSeq o ABINet originales.
- Sin cuantizaciones ni formatos alternativos (GGUF, ONNX) publicados; integracion limitada a PyTorch.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/JinghuiMA/ACRD
- Codigo: https://github.com/cjchnws1998/ACRD
- ABINet (modelo base): https://github.com/FangShancheng/ABINet
