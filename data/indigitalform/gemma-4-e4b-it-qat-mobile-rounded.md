# indigitalform/gemma-4-e4b-it-qat-mobile-rounded

## Resumen

Gemma 4 E4B it qat-mobile rounded es un reempaquetado del modelo de lenguaje de `mlx-community/gemma-4-E4B-it-qat-mobile`, publicado por el usuario indigitalform, para que pueda ejecutarse con la libreria MLX de Apple. El modelo original de Google emplea un esquema de cuantizacion propietario ("gemma": pesos enteros de 2, 4 y 8 bits con una escala por fila) que MLX no interpreta de forma nativa; este reempaquetado almacena los mismos enteros como cuantizacion afina de MLX con tamano de grupo 128, de modo que los pesos numericos no cambian.

La particularidad tecnica mas relevante es que el formato de origen tambien redondea y recorta a 8 bits la entrada y la salida de cada capa lineal cuantizada, con una escala fija por capa, y el modelo fue entrenado con ese redondeo. Para reproducirlo fielmente, el autor define un tipo de modelo propio (`gemma4_rounded`) y conserva las escalas de activacion (`input_activation_scale` y `output_activation_scale`) junto a cada capa. Cargarlo como un `gemma4` estandar funciona, pero degrada la calidad de las respuestas.

El repositorio ocupa 3,4 GB e incluye unicamente la torre de lenguaje: las torres de vision y audio del modelo original se han eliminado. Por tanto, es un modelo solo de texto, orientado a inferencia local en hardware Apple mediante MLX. No hay informacion publicada sobre idiomas soportados ni sobre resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), tipo de modelo MLX `gemma4_rounded`; solo torre de lenguaje |
| Parametros totales | 8.134.102.058 (8,13 mil millones, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos enteros de 2, 4 y 8 bits (esquema original Gemma) reempaquetados como cuantizacion afina MLX con grupo de 128; activaciones redondeadas a 8 bits por capa |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (MLX), repositorio de 3,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Gemma 4 en su variante E4B instruction-tuned, sometido a cuantizacion consciente del entrenamiento (QAT) en la version "qat-mobile" de Google. La innovacion central del reempaquetado no afecta a la arquitectura neuronal, sino al formato de almacenamiento: los pesos cuantizados originales se reescriben como cuantizacion afina de MLX sin alterar los valores enteros, y se anade una capa de redondeo de activaciones que replica el comportamiento del formato nativo de Gemma. La formula exacta es `round(x, s) = clip(round(x / s), -128, 127) * s`, aplicada tanto a la entrada como a la salida de cada capa lineal cuantizada, con paso directo cuando la escala es cero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada. El autor indica explicitamente que el modelo fue entrenado con el redondeo de activaciones a 8 bits, lo que justifica la necesidad de la capa personalizada para obtener la calidad esperada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Instrucciones y dialogo: variante instruction-tuned (`it`) del modelo base.
- Razonamiento y conocimiento general heredados de Gemma 4 E4B, aunque sin datos de benchmarks publicados en este repositorio.
- Inferencia local en Apple Silicon mediante MLX y `mlx-swift-lm`.
- Solo texto: las torres de vision y audio han sido eliminadas del reempaquetado.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamano de 3,4 GB permiten ejecutar el modelo en un portatil o equipo de sobremesa Apple sin GPU dedicada, aprovechando la memoria unificada.
- Aplicaciones macOS y iOS nativas: al estar pensado para `mlx-swift-lm`, encaja en apps Swift que necesiten generacion de texto en el dispositivo sin conexion a servicios externos.
- Asistentes conversacionales offline: la naturaleza instruction-tuned y el pipeline conversacional lo hacen adecuado para chatbots locales donde la privacidad impide enviar datos a la nube.
- Prototipado rapido de pipelines de texto: util para validar flujos de generacion antes de migrar a despliegues en servidor, gracias a la facilidad de carga con MLX.
- Reproduccion de investigacion sobre cuantizacion: sirve como referencia practica para estudiar el efecto del redondeo de activaciones a 8 bits y la conversion entre esquemas de cuantizacion (Gemma a afina MLX).
- Educacion y experimentacion: permite a desarrolladores comparar el comportamiento del modelo con y sin la capa `gemma4_rounded`, ilustrando el impacto del redondeo en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 3,4 GB en disco; se recomienda al menos 4-6 GB de memoria unificada libre para cargar los pesos y el contexto de inferencia.
- Hardware objetivo: equipos Apple Silicon (serie M1, M2, M3, M4 y posteriores) con MLX; no esta pensado para GPU NVIDIA ni CUDA.
- GPU consumer: si, cabe en cualquier Mac con memoria unificada de 8 GB o superior, aunque el margen sera ajustado con contextos largos.
- Despliegue: MLX y `mlx-swift-lm`; requiere implementar la capa de redondeo `gemma4_rounded`, ya que `mlx-lm` y `mlx-swift-lm` estandar no la incluyen.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-e4b-it-qat-mobile-rounded (este) | 8,13 mil millones | no disponible | safetensors MLX | Gemma Terms of Use | Solo texto, requiere capa personalizada |
| mlx-community/gemma-4-E4B-it-qat-mobile | no disponible | no disponible | formato Gemma original | Gemma Terms of Use | Modelo base; incluye vision y audio; no legible por MLX estandar |
| Gemma 4 E4B it (sin cuantizar) | no disponible | no disponible | safetensors | Gemma Terms of Use | Referencia de maxima calidad; mayor huella de memoria |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una capa personalizada (`gemma4_rounded`) con redondeo de activaciones; cargarlo como `gemma4` estandar produce respuestas claramente peores.
- Solo texto: no incluye vision ni audio, a diferencia del modelo base.
- La cuantizacion QAT a 2/4/8 bits y el redondeo de activaciones pueden introducir perdida de precision frente al modelo sin cuantizar.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas en este repositorio.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a las condiciones de Google en https://ai.google.dev/gemma/terms; revisarlas antes de desplegar.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- Dependencia del ecosistema Apple: no es portable a CUDA ni a GPUs NVIDIA sin reconversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/indigitalform/gemma-4-e4b-it-qat-mobile-rounded
- Modelo base: https://huggingface.co/mlx-community/gemma-4-E4B-it-qat-mobile
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
