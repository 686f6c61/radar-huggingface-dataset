# freakyskittle/Humanizer-Qwen3-4B

## Resumen

Humanizer-Qwen3-4B es un ajuste fino supervisado del modelo Qwen3-4B de Alibaba, desarrollado por el usuario freakyskittle bajo la etiqueta "Wave 1". Su proposito declarado es la revision de borradores en ingles: reescribir textos (ensayos, articulos) para un lector general preservando la posicion del autor, la evidencia, los nombres, las cifras y las citas, sin anadir hechos nuevos. Se distribuye como checkpoint FP16 autonomo que se carga directamente con `AutoModelForCausalLM`, sin necesidad de adaptador, aunque el autor tambien publica una LoRA y una version fusionada con nombres de revision (`main`, `wave-2`, `wave-3`) compartidos.

El modelo parte de la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parametros, y se ha entrenado mediante LoRA de atencion (rango 16, alpha 32) sobre 8.004 pares de datos de reescritura. La validacion sobre un subconjunto de 32 ejemplos redujo la perdida de 2,841 a 1,157, si bien el propio autor advierte que esto no demuestra exactitud factual ni calidad de escritura.

Es relevante ahora como ejemplo de ajuste fino de bajo coste orientado a una tarea concreta de edicion de texto, pero su estado es de investigacion privada: el autor indica explicitamente que debe mantenerse privado pendiente de una revision de derechos, ya que la mezcla de entrenamiento incluye material no comercial. No hay descargas ni likes registrados y la licencia no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino con LoRA de atencion (rango 16, alpha 32) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP16; el autor menciona una prueba de humo en Q8) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible (el fichero LICENSE incluido es Apache 2.0 del modelo base Qwen; la mezcla de entrenamiento incluye material no comercial) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen/Qwen3-4B en el commit `1cfa9a7208912126459214e8b04321603b3df60c`. El ajuste se realizo con LoRA aplicada a las capas de atencion, con rango 16 y alpha 32, y el resultado se publica como checkpoint FP16 independiente, ademas de una LoRA y una version fusionada. Se distinguen tres oleadas de entrenamiento: la Wave 1 uso 8.004 pares procedentes de los conjuntos `jialinyyzz/humanizer-data` y `gohumanize/gohumanize-open-humanizer-dataset`; las Waves 2 y 3 emplearon subconjuntos distintos de PERSUADE 2.0. El checkpoint seleccionado corresponde al paso 1.001.

No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. La validacion reportada se limita a un subconjunto de 32 ejemplos de la Wave 1, donde la perdida bajo de 2,841 a 1,157. El autor senala que esta metrica no establece exactitud factual ni calidad de escritura, y que no se formulan afirmaciones sobre el rendimiento frente a detectores de texto generado. La innovacion tecnica destacable es el uso de instrucciones de sistema acotadas y la recomendacion de decodificacion con muestreo a temperatura 0,55 y longitud de salida limitada, ya que la decodificacion voraz produjo parrafos repetidos en una prueba de humo en Q8.

## Capacidades

- Generacion y reescritura de texto en ingles: revision de borradores y ensayos para un lector general.
- Preservacion de la posicion del autor, evidencia, nombres, cifras y citas, con instruccion explicita de no anadir hechos.
- Conversacion multi-turno mediante la plantilla de chat de Qwen, con `enable_thinking=False`.
- Ajuste mediante instruccion de sistema personalizable (por ejemplo, "Revise the essay for a general reader...").
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del modelo.
- No se documenta un modo de razonamiento extendido; el autor recomienda desactivar las etiquetas think de Qwen3.

## Casos de uso

- Revision editorial de ensayos: el modelo recibe el borrador en el turno de usuario y devuelve una version revisada para publico general, preservando argumentos y citas. Es adecuado por su entrenamiento especifico en pares de reescritura.
- Correccion de estilo en articulos de divulgacion: se usa con la instruccion de sistema sugerida para mantener la voz del autor y evitar la introduccion de datos no presentes en el original.
- Preprocesado de textos antes de publicacion: integrado en un flujo donde un editor humano revisa la salida, dado que el autor advierte de que no se garantiza la exactitud factual.
- Generacion de variantes de un mismo texto: con muestreo a temperatura 0,55 y longitud acotada se pueden producir varias reescrituras para seleccion posterior por un editor.
- Prototipado de asistentes de escritura en investigacion: al ser un modelo de 4B en FP16, puede ejecutarse en entornos de laboratorio para experimentar con tecnicas de humanizacion de texto.
- Evaluacion comparativa de metodos de ajuste fino: sirve como referencia para estudiar el efecto de LoRA de atencion sobre una tarea de reescritura concreta.
- Filtrado y normalizacion de borradores en ingles dentro de pipelines internos: util para homogeneizar el tono antes de una revision humana, siempre con verificacion de citas y cifras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de validacion sobre 32 ejemplos de la Wave 1, que paso de 2,841 a 1,157; el autor no la presenta como medida de calidad ni de exactitud.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB solo para los pesos (4.022 millones de parametros), mas overhead de activaciones y cache KV; en la practica, entre 9 y 12 GB segun longitud de contexto y lote.
- En cuantizacion de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB.
- GPU recomendadas: A100 o H100 para despliegue con lotes grandes; RTX 4090 (24 GB) para FP16 con margen; RTX 3090 o 4080 (16-24 GB) tambien suficientes en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en FP16 y en tarjetas de 8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `AutoTokenizer` (metodo indicado por el autor); text-generation-inference figura entre las etiquetas del repositorio; vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humanizer-Qwen3-4B | 4.022 millones | no disponible | Reescritura de texto en ingles | no disponible (base Apache 2.0; mezcla con material no comercial) | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B | 4.022 millones (aprox.) | no disponible en esta ficha | Modelo base generalista multilingue | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Modelos de reescritura tipo "humanizer" de 7B-8B | 7.000-8.000 millones | variable | Reescritura de texto | variable | variable |

La comparacion cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para este modelo ni datos de contexto confirmados. Frente a Qwen3-4B, la diferencia principal es el ajuste especifico para reescritura y la restriccion al ingles; frente a modelos mayores de la misma categoria, la ventaja es el menor coste de inferencia, a cambio de una capacidad general menor.

## Limitaciones y advertencias

- El autor califica el modelo como de investigacion privada y recomienda mantenerlo privado pendiente de una revision de derechos, porque la mezcla de entrenamiento incluye material no comercial.
- La licencia no esta disponible; el fichero Apache 2.0 incluido cubre solo el modelo base Qwen, no necesariamente el ajuste ni los datos de entrenamiento. El uso comercial no esta autorizado de forma clara.
- Riesgo de alucinacion y de alteracion de hechos: el autor advierte de que no se garantiza la exactitud factual y pide verificar citas, fuentes y afirmaciones antes de usar las salidas.
- La decodificacion voraz produjo parrafos repetidos en una prueba de humo en Q8; se recomienda muestreo a temperatura 0,55, longitud acotada y comprobacion de repeticiones.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No hay datos publicados sobre sesgos; al entrenarse sobre corpus de ensayos (PERSUADE 2.0 y otros), puede heredar sesgos de esos materiales.
- No se han publicado benchmarks ni evaluaciones independientes; la unica metrica es una perdida de validacion sobre 32 ejemplos.
- El modelo tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso en produccion.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para flujos agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freakyskittle/Humanizer-Qwen3-4B
- Adaptador LoRA: https://huggingface.co/freakyskittle/Humanizer-Qwen3-4B-LoRA/tree/main
- Modelo fusionado: https://huggingface.co/freakyskittle/Humanizer-Qwen3-4B/tree/main
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset humanizer-data: https://huggingface.co/datasets/jialinyyzz/humanizer-data
- Dataset gohumanize-open-humanizer-dataset: https://huggingface.co/datasets/gohumanize/gohumanize-open-humanizer-dataset
