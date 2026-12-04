# AnWoj/h3image-identity-v1

## Resumen

h3image-identity-v1 es un adaptador LoRA de rango 16 desarrollado por el usuario AnWoj sobre el modelo base MiniMaxAI/MiniMax-H3-Image. Su funcion es preservar la identidad facial de una persona a partir de dos fotografias de referencia y colocarla en una escena nueva descrita mediante un prompt textual, manteniendo intactos los rasgos faciales, la estructura de la cara, la forma de los ojos, el tono de piel y el cabello, y variando unicamente la escena, la pose, la ropa y la iluminacion.

El adaptador se distribuye como un unico fichero safetensors de aproximadamente 0,2 GB (coherente con un rango 16 sobre un modelo de difusion de imagen), con escala LoRA 1.0 y sin adaptador de entrenamiento en inferencia. El modelo base es un generador de imagenes de MiniMax, por lo que este LoRA hereda la licencia comunitaria del modelo original y no puede considerarse software independiente.

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho, sin descargas ni likes en el momento de la consulta, publicado en noviembre de 2026, y del que no se han publicado benchmarks ni documentacion tecnica adicional mas alla de la model card. Toda evaluacion cuantitativa de calidad queda por tanto pendiente de validacion empirica por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax-H3-Image (modelo de difusion de imagen) |
| Parametros totales | no disponible (rango 16; el repo ocupa 0,2 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (fichero safetensors en precision original) |
| Idiomas soportados | no disponible (los prompts se escriben en texto; la model card esta en ingles) |
| Licencia | minimax-h3-image-community-license-agreement |
| Formato de pesos | safetensors (`h3image_identity_v1.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y escala 1.0 concebido para inyectarse en MiniMax-H3-Image, un modelo de generacion de imagenes de MiniMax. La model card no detalla la arquitectura interna del modelo base (tipo de backbone, numero de parametros, mecanismo de atencion ni variante de difusion), por lo que esos datos deben consultarse en la ficha del modelo base. El LoRA modifica los pesos del modelo para especializarlo en la tarea de transferencia de identidad a partir de dos referencias.

No se dispone de informacion sobre el dataset de entrenamiento: numero de imagenes, composicion, resolucion, procedencia de las identidades ni si se aplicaron tecnicas de regularizacion o aumento de datos. Tampoco se documenta si hubo fases de ajuste adicionales ni que hiperparametros se emplearon durante el entrenamiento (learning rate, numero de pasos, batch size). La unica indicacion tecnica es el uso de dos imagenes de referencia etiquetadas como `<Picture 1>` y `<Picture 2>` en el prompt y un muestreo de 6 pasos con guidance 1 en inferencia.

## Capacidades

- Transferencia de identidad facial: conserva los rasgos de una persona concreta a partir de dos fotografias de referencia.
- Generacion de imagenes en escenas nuevas: recompone la escena, la pose, la vestimenta y la iluminacion segun el prompt.
- Control mediante plantilla de prompt: la model card define una plantilla concreta con marcadores `<Picture 1>`, `<Picture 2>` y `<Subject 1>` que debe respetarse para obtener resultados coherentes.
- Generacion de imagenes de alta resolucion: el ejemplo de muestreo indicado es 1728x2432.
- Inferencia rapida: 6 pasos de muestreo con guidance 1.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada mas alla de las dos referencias, audio ni modo de pensamiento.

## Casos de uso

- Retrato personalizado para marketing: generar variaciones de una misma persona en distintos entornos (oficina, exterior, estudio) manteniendo la identidad facial, util para campanas con un modelo recurrente sin repetir sesion fotografica.
- Pruebas de vestuario y estilismo: colocar a una persona en escenas con ropa e iluminacion distintas para previsualizar looks antes de una produccion real.
- Ilustracion editorial y de prensa: crear imagenes de un personaje recurrente en contextos nuevos manteniendo coherencia visual entre piezas de una misma serie.
- Prototipado de personajes para narrativa visual: mantener consistencia de un protagonista a lo largo de varias ilustraciones o capitulos con prompts que solo cambian la escena.
- Contenido para redes sociales: generar variaciones de una misma figura en escenarios distintos a partir de dos fotos de referencia, reduciendo el coste de produccion.
- Pruebas de concepto en preproduccion audiovisual: generar storyboards o frames de referencia con un actor concreto en localizaciones descritas por texto antes de rodar.
- Personalizacion en aplicaciones creativas: integrar el LoRA en un pipeline de generacion de imagenes para que el usuario final aporte dos fotos y obtenga escenas nuevas, siempre que la licencia comunitaria lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas de similitud de identidad (por ejemplo, distancia coseno en embeddings faciales), FID, CLIP score ni comparaciones cuantitativas con otros adaptadores de identidad.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; depende enteramente del modelo base MiniMax-H3-Image, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible; debe consultarse la ficha del modelo base.
- Compatibilidad con GPU de consumo: no confirmada; el ejemplo de resolucion 1728x2432 sugiere requisitos de memoria moderados o altos, pero no se aportan cifras.
- Opciones de despliegue: el adaptador se carga como LoRA sobre el pipeline del modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles; solo se indica un muestreo de 6 pasos con guidance 1, lo que sugiere un coste de inferencia bajo en numero de pasos, sin cifras absolutas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores de identidad comparables ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, podria compararse con otros LoRA de identidad sobre modelos de difusion (por ejemplo, adaptadores tipo IP-Adapter o LoRA de personaje sobre Stable Diffusion), pero no se dispone de datos verificables de este modelo para establecer la comparacion.

## Limitaciones y advertencias

- Ausencia total de validacion publica: cero descargas y cero likes en el momento de la consulta, sin benchmarks ni evaluaciones independientes.
- Documentacion minima: la model card no detalla dataset, hiperparametros, arquitectura del modelo base ni limitaciones conocidas.
- Dependencia estricta de la plantilla de prompt: el uso de una plantilla concreta con marcadores `<Picture 1>`, `<Picture 2>` y `<Subject 1>` condiciona la calidad del resultado; desviarse de ella puede degradar la transferencia de identidad.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir artefactos, deformaciones faciales o inconsistencias entre las dos referencias.
- Restricciones de licencia: el adaptador es derivado de MiniMax-H3-Image y queda sujeto a la MiniMax-H3-Image Community License Agreement; cualquier uso comercial debe verificarse contra esa licencia, que puede imponer condiciones adicionales.
- Consideraciones eticas y legales: la transferencia de identidad facial sin consentimiento puede vulnerar derechos de imagen y normativa de proteccion de datos; es responsabilidad del usuario obtener consentimiento explicito de la persona retratada.
- Idiomas: no se documenta soporte multilingue de prompts; la model card esta redactada en ingles y la plantilla de prompt tambien.
- Fecha de publicacion reciente (noviembre de 2026) y autor unico sin historial documentado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnWoj/h3image-identity-v1
- Modelo base MiniMax-H3-Image: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
