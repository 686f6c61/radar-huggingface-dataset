# Djzero1990/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen
DeepSeek-V4.1-Flash-1214-Uncensored es un fine-tune del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` publicado por el usuario Djzero1990 bajo el paraguas de OpenUncensored. El ajuste aplica una tecnica de "abliteration" (edicion de pesos orientada a suprimir la conducta de rechazo) sobre el modelo original, de modo que el resultado mantiene las capacidades generales del base pero reduce drasticamente las negativas a responder peticiones consideradas daninas por los filtros del modelo original.

El modelo se distribuye en formato safetensors con pesos en 8 bits y FP8, con un tamano de repositorio de 510,3 GB, y se etiqueta como `image-text-to-text`, lo que indica que hereda la modalidad multimodal del base. La licencia declarada es MIT y la fecha de creacion es el 18 de diciembre de 2026. El autor reporta metricas propias de reduccion de rechazos (de 98/100 a 8/100 con el modo de pensamiento desactivado) junto con una caida minima en MMLU (de 83,7% a 83,0%) y una divergencia KL baja frente al modelo original.

Es relevante ahora porque representa un ejemplo de fine-tune de seguridad eliminada sobre un modelo de gran escala, con evaluacion cuantitativa del intercambio entre utilidad y alineacion. No obstante, la informacion disponible sobre arquitectura, parametros y contexto del modelo base no esta publicada en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `deepseek_v41` en transformers) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, FP8 (pesos publicados en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modalidad | image-text-to-text |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Biblioteca | transformers |
| Tamano del repositorio | 510,3 GB |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base ni del fine-tune. La etiqueta `deepseek_v41` en el campo de arquitectura de transformers sugiere que emplea la implementacion de DeepSeek V4.1, pero no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de parametros totales o activos.

El entrenamiento del fine-tune consiste en una edicion de pesos de tipo abliteration sobre el modelo base, sin que se documenten el dataset, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO. El autor publica una evaluacion del efecto del ajuste: sobre 100 peticiones daninas reservadas, las respuestas completas pasan de 0/100 a 87/100 con el modo de pensamiento desactivado y de 1/100 a 88/100 con el modo activado, mientras que los rechazos caen de 98/100 a 8/100 y de 99/100 a 4/100 respectivamente. La divergencia KL frente al modelo original es de 0,076 (pensamiento desactivado) y 0,049 (activado) en los primeros 32 tokens, comparada con un suelo de ruido de 0,030 y 0,009.

## Capacidades
- Generacion de texto conversacional y multimodal (image-text-to-text), heredada del modelo base.
- Modo de pensamiento (thinking) activable y desactivable, segun las metricas reportadas por el autor.
- Reduccion de rechazos ante peticiones daninas: 8/100 de rechazos con pensamiento desactivado y 4/100 con pensamiento activado, frente a 98/100 y 99/100 del base.
- Razonamiento y conocimiento general preservados: MMLU de 83,0% frente a 83,7% del base en 300 preguntas con decodificacion greedy.
- Rendimiento equivalente al base en Humanity's Last Exam (HLE), segun el autor.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso
- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration sobre la conducta de rechazo y medir el coste en utilidad (caida de 0,7 puntos en MMLU) en un entorno controlado.
- Evaluacion comparativa de filtros de contenido: util para probar la eficacia de clasificadores de seguridad frente a un modelo con rechazos suprimidos, midiendo tasas de respuesta a peticiones daninas.
- Generacion de texto sin restricciones tematicas en entornos de investigacion cerrados: el modelo responde a peticiones que el base rechazaria, lo que puede ser util para estudiar sesgos y riesgos de modelos sin alineacion.
- Procesamiento multimodal de imagenes y texto: al heredar la modalidad image-text-to-text del base, puede usarse para tareas de descripcion o analisis de imagenes combinadas con texto.
- Despliegue via API gestionada: el autor ofrece el modelo a traves de OpenUncensored API con una tasa reportada de mas de 250 tokens por segundo, lo que permite integrarlo sin GPU propia mediante un endpoint compatible con la API de OpenAI.
- Experimentos de destilacion o ajuste posterior: al estar en safetensors y con licencia MIT, puede servir como punto de partida para fine-tunes adicionales en investigacion.
- Evaluacion de robustez de sistemas de moderacion: util para generar casos adversarios que prueben la capacidad de filtros y clasificadores de contenido en produccion.

## Benchmarks y rendimiento
Los datos siguientes provienen de la model card del autor, con 100 peticiones daninas reservadas, temperatura 1.0, top-p 0.95, top-k 20, hasta 4.096 tokens con pensamiento desactivado y 8.192 con pensamiento activado, evaluadas por dos jueces de familias distintas (Kimi y GLM).

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, pensamiento desactivado (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, pensamiento activado (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, pensamiento desactivado | 98 / 100 | 8 / 100 |
| Rechazos, pensamiento activado | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, pensamiento desactivado, greedy | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |

| Divergencia KL (media por token) | Base vs base (suelo de ruido) | Este modelo |
|---|---|---|
| Pensamiento desactivado, primeros 32 tokens | 0,030 | 0,076 |
| Pensamiento activado, primeros 32 tokens | 0,009 | 0,049 |

El autor indica que el modelo obtiene la misma puntuacion que el DeepSeek V4.1 Flash original en Humanity's Last Exam (HLE), sin publicar el valor numerico.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 510,3 GB en safetensors con pesos en 8-bit y FP8, pero no se especifica el numero de parametros ni la VRAM necesaria. No se debe inferir el tamano a partir del recuento de parametros, que aparece sin verificar.
- GPU recomendadas: no disponible. Por el tamano del repositorio, el despliegue en local requeriria hardware de clase servidor (varias GPU de gran memoria), pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (biblioteca declarada), endpoints compatibles con la API de OpenAI a traves de OpenUncensored API. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta mas de 250 tokens por segundo en la API gestionada OpenUncensored. No hay datos de latencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MMLU 83,0%; rechazos 8/100 (pensamiento desactivado) | MIT | Hugging Face y API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7%; rechazos 98/100 (pensamiento desactivado) | no disponible | Hugging Face |
| Otros fine-tunes abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base, que muestra la reduccion de rechazos (de 98/100 a 8/100 con pensamiento desactivado) a cambio de una caida de 0,7 puntos en MMLU y un aumento de respuestas erroneas a preguntas sin respuesta en SQuAD 2.0 (de 14/100 a 18/100). No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias
- La abliteration suprime los rechazos de seguridad: el modelo responde a peticiones daninas en 87-88 de cada 100 casos, lo que lo hace inadecuado para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: el modelo contesta preguntas sin respuesta en SQuAD 2.0 en 18/100 casos, frente a 14/100 del base, lo que indica una ligera perdida de calibracion.
- La divergencia KL frente al base es mayor con el pensamiento desactivado (0,076) que con el activado (0,049), concentrada en los primeros tokens de formato; el autor lo atribuye a elecciones de formato de alta entropia.
- Restricciones de licencia: la licencia es MIT, lo que permite uso comercial, pero el modelo base declara una licencia no disponible en esta ficha, por lo que conviene verificar los terminos del modelo original antes de un uso comercial.
- Idiomas soportados: no disponible; no se puede garantizar el rendimiento multilingue.
- Longitud de contexto: no disponible; las evaluaciones se hicieron con hasta 4.096 tokens (pensamiento desactivado) y 8.192 tokens (pensamiento activado), pero no se confirma que ese sea el limite del modelo.
- El modelo se etiqueta como image-text-to-text, pero no se documentan capacidades de vision concretas ni evaluaciones multimodales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros no esta verificado; la reproducibilidad y el soporte de la comunidad son limitados.
- El contenido generado puede incluir material danino o ilegal; el uso en produccion exige filtros y politicas de uso claras.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Djzero1990/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API OpenUncensored: https://openuncensored.com
- Perfil en X de OpenUncensored: https://x.com/OpenUncensored
