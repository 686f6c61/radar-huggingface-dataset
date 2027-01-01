# claaat/indonesian-roberta-base-posp-tagger-onnx-int8

## Resumen
`claaat/indonesian-roberta-base-posp-tagger-onnx-int8` es una version cuantizada en int8 y exportada a ONNX del modelo `w11wo/indonesian-roberta-base-posp-tagger`, orientada al etiquetado de categorias gramaticales (POS tagging) en indonesio. Lo publica el usuario claaat en Hugging Face y esta pensado para ejecutarse en CPU y en el navegador mediante transformers.js, sin depender de PyTorch.

El modelo asigna a cada palabra de una frase indonesia su tipo gramatical entre 26 etiquetas disponibles (por ejemplo NNO, NNP, VBT, VBP, VBI, ADJ, NUM, PPO, PRN, CCN, CSN, ADK, NEG y SYM). Su interes practico reside en la relacion tamano-rendimiento: ocupa 125 MB frente a los 496 MB del original y mantiene una precision del 95,95 % sobre un conjunto de prueba propio de 765 frases de noticias indonesias (18 258 palabras), frente al 96,00 % del modelo base en PyTorch.

Es relevante para desarrolladores que quieran incorporar analisis morfosintactico indonesio en entornos con recursos limitados (navegador, microservicios ligeros, pipelines de anotacion en CPU) con un coste de inferencia reducido y sin codigo remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa base (transformer encoder) para clasificacion de tokens, exportado a ONNX |
| Parametros totales | no disponible (modelo derivado de RoBERTa base; el dato exacto de parametros no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite duro; el propio ejemplo lanza error si se supera) |
| Tipos de cuantizacion | int8 (ONNX quantized); en transformers.js se carga con `dtype: "q8"` |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), `tokenizer.json`, `config.json` |

## Arquitectura y entrenamiento
Se trata de una destilacion de rendimiento, no de un modelo entrenado desde cero: parte del checkpoint `w11wo/indonesian-roberta-base-posp-tagger`, un RoBERTa base adaptado al indonesio y ajustado para token classification, y lo convierte a ONNX cuantizado a int8. El resultado pesa 125 MB frente a 496 MB del original. La tarea es de etiquetado a nivel de token sobre 26 categorias gramaticales, y la inferencia extrae la etiqueta del primer subtoken de cada palabra.

El modelo base declara el dataset `indonlp/indonlu` como fuente de datos. No se proporciona informacion sobre el numero de tokens de preentrenamiento, la composicion detallada del dataset, ni si hubo fases de RLHF o DPO; tampoco se indica el proceso exacto de calibracion de la cuantizacion int8. Un detalle tecnico relevante es que el modelo ha sido validado sin los tokens especiales de inicio y fin de secuencia: anadirlos reduce la precision del 95,95 % al 95,36 % (y del 96,00 % al 95,39 % en el original), por lo que las integraciones deben desactivar `add_special_tokens`.

## Capacidades
- Etiquetado de categorias gramaticales (POS tagging) palabra a palabra en indonesio, con 26 etiquetas distintas.
- Clasificacion de tokens (pipeline `token-classification`) con salida de logits por token.
- Inferencia en CPU sin PyTorch, usando unicamente `onnxruntime`, `tokenizers` y `numpy` (Python) o `@huggingface/transformers` (JavaScript).
- Ejecucion en navegador y entornos edge mediante transformers.js.
- Manejo de palabras, numeros y signos de puntuacion mediante tokenizacion palabra a palabra y reensamblado de subtokens.
- Gestion de textos de hasta 512 tokens por pasada.
- Capacidad rapida de procesamiento: entre 1,6 y 1,7 veces mas rapida que el ONNX completo del mismo modelo en una CPU de 12 hilos.
- No soportado segun la informacion disponible: tool calling, razonamiento multi-paso, agentes, vision, audio, generacion de texto libre ni modo de razonamiento con etiquetas think.

## Casos de uso
- Anotacion linguistica en investigacion: procesar corpus de noticias indonesias en CPU para obtener etiquetas POS a nivel de palabra a un coste minimo, empleando el ejemplo de Python con `onnxruntime` como base de un pipeline por lotes.
- Preprocesamiento para pipelines de PLN: generar etiquetas morfosintacticas como caracteristicas de entrada para tareas posteriores (NER, analisis de sentimiento, extraccion de relaciones) sin requerir GPU.
- Herramientas educativas en navegador: ejecutar el modelo en el cliente mediante transformers.js para mostrar el analisis gramatical de frases indonesias en una aplicacion web interactiva.
- Enriquecimiento de datos en microservicios ligeros: integrar el ONNX de 125 MB en contenedores pequenos (por ejemplo, una API de anotacion) que se ejecutan sin GPU y con dependencias minimas (solo `onnxruntime` y `tokenizers`).
- Indexado y busqueda linguistica: etiquetar automaticamente terminos en un indice para filtrar por tipo (nombres propios, verbos, numeros) en un buscador documental sobre textos indonesios.
- Validacion de calidad de textos: detectar patrones como secuencias verbales o nombres propios anomalos en contenidos generados o editados, usando las etiquetas POS como senal auxiliar.
- Prototipado rapido en JavaScript: servir el modelo desde CDN o almacenamiento estatico en una aplicacion frontend para tareas de analisis en tiempo real por debajo de los 512 tokens.

## Benchmarks y rendimiento
Datos proporcionados por el autor sobre un conjunto de prueba de 765 frases de noticias indonesias con 18 258 palabras, no empleado en la construccion del archivo:

| Modelo | Precision (palabras correctas) | Tamano |
|---|---|---|
| **Este modelo (int8 ONNX)** | **95,95 %** | **125 MB** |
| Original en PyTorch (`w11wo/indonesian-roberta-base-posp-tagger`) | 96,00 % | 496 MB |

Desglose de degradacion: las etiquetas mas afectadas son ADJ (baja del 88,20 % al 87,15 %) y VBI (del 91,81 % al 90,67 %); el resto de etiquetas con al menos 200 palabras en la prueba pierde menos de 0,5 puntos. El rendimiento es entre 1,6 y 1,7 veces superior al del ONNX completo del mismo modelo en una CPU de 12 hilos. No se han publicado resultados de benchmarks estandar (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible, algo esperable dado que la tarea es de clasificacion de tokens.

## Requisitos de hardware
- VRAM: no aplica en CPU; el modelo ocupa aproximadamente 125 MB en disco y su huella en memoria es del mismo orden, muy por debajo de una GPU consumer.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna. El autor reporta mediciones en una CPU de 12 hilos.
- Compatibilidad con GPU consumer: cabe sobradamente en cualquier GPU (incluso integradas) porque el tamano del modelo es de 125 MB.
- Opciones de despliegue: `onnxruntime` con `CPUExecutionProvider` (Python), transformers.js (JavaScript/navegador, con `dtype: "q8"`), y despliegue estatico de los archivos ONNX junto con `tokenizer.json` y `config.json`. No se ha documentado despliegue con vLLM, llama.cpp, Ollama ni TGI (la tarea es de clasificacion de tokens y estos servidores estan orientados a generacion).
- Latencia y throughput: el autor indica que es entre 1,6 y 1,7 veces mas rapido que el ONNX completo en una CPU de 12 hilos; no se proporcionan cifras absolutas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| **Este modelo** (`claaat/...-onnx-int8`) | no disponible (derivado de RoBERTa base) | 512 tokens | 95,95 % en POS indonesio | MIT | ONNX int8 |
| `w11wo/indonesian-roberta-base-posp-tagger` (original) | no disponible | 512 tokens | 96,00 % en POS indonesio | no disponible en la informacion | PyTorch |
| ONNX completo del mismo modelo | no disponible | 512 tokens | no disponible (el autor lo cita como referencia de velocidad) | no disponible en la informacion | ONNX (mayor tamano que la version int8) |

No se ha proporcionado informacion sobre otros modelos comparables de POS tagging en indonesio (por ejemplo modelos multilingues o alternativas de distinto tamano); por tanto, la comparativa se limita a las dos variantes documentadas por el autor.

## Limitaciones y advertencias
- Solo soporta indonesio; no hay cobertura para otros idiomas.
- Limite estricto de 512 tokens por secuencia: los textos mas largos deben dividirse, y el script de ejemplo lanza un `ValueError` si se excede.
- No anadir tokens especiales de inicio y fin de secuencia: hacerlo reduce la precision del 95,95 % al 95,36 % (del 96,00 % al 95,39 % en el original). En transformers 5 el original los anade por defecto, por lo que puede haber discrepancias.
- La cuantizacion int8 causa un pequeno deterioro concentrado en ADJ (de 88,20 % a 87,15 %) y VBI (de 91,81 % a 90,67 %).
- No se dispone de informacion sobre sesgos del modelo ni sobre riesgo de alucinacion en esta tarea (clasificacion de tokens, no generacion).
- La evaluacion se realizo sobre noticias indonesias; su comportamiento en generos distintos (conversacional, tecnico, redes sociales) no ha sido documentado.
- La licencia MIT permite uso comercial, pero la informacion sobre la licencia del modelo base por parte de w11wo no se indica en los datos disponibles, por lo que conviene verificarla antes de un despliegue en produccion.
- El codigo de ejemplo en Python activa una variable de entorno para desactivar la telemetria de ONNX Runtime (`ORT_DISABLE_TELEMETRY`), lo que resulta relevante en entornos con restricciones de privacidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validacion de la comunidad ni pruebas independientes publicadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/claaat/indonesian-roberta-base-posp-tagger-onnx-int8
- Modelo base: https://huggingface.co/w11wo/indonesian-roberta-base-posp-tagger
- Dataset: indonlp/indonlu (referenciado en la model card)
- Pagina de evaluacion: EVALUATION.md (en el repositorio del modelo)
- Repositorios y demos adicionales: no disponible en la informacion proporcionada
