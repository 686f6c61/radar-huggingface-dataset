# mradermacher/Liph.42-GGUF

## Resumen

Liph.42-GGUF es la version cuantizada en formato GGUF del modelo Liph.42, desarrollado originalmente por el usuario liminerity y empaquetado para inferencia local por mradermacher. Se trata de un modelo de generacion de texto de aproximadamente 2.780 millones de parametros, construido sobre la arquitectura Phi-2 de Microsoft, lo que lo situa en la categoria de modelos pequenos orientados a generacion de texto en ingles. Su relevancia practica radica en que permite ejecutar un modelo de este tamano en hardware de consumo gracias a las cuantizaciones de 1,2 GB a 5,7 GB que ofrece el repositorio.

El modelo base Liph.42 es un ajuste (fine-tune) de Phi-2, una arquitectura transformer densa con 2.700 millones de parametros y ventana de contexto de 2.048 tokens. Al estar publicado bajo licencia Apache 2.0, tanto el modelo base como esta version cuantizada pueden utilizarse comercialmente sin restricciones adicionales, lo que resulta poco habitual en modelos derivados de Phi-2 (cuyo original tiene licencia MIT, pero cuyos derivados a menudo imponen condiciones).

La ficha se centra en la version GGUF, que es la unica disponible en este repositorio y la que resulta relevante para despliegue local mediante llama.cpp, Ollama o herramientas compatibles. No se dispone de informacion publicada sobre el proceso de entrenamiento especifico del fine-tune ni sobre sus resultados en benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Phi-2 |
| Parametros totales | 2.779.683.840 (aproximadamente 2,78 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (heredada de Phi-2; no confirmado en la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Phi-2: un transformer denso con 2.700 millones de parametros, 32 capas y una dimension oculta de 2.560, entrenado originalmente por Microsoft sobre un corpus de texto y codigo de calidad filtrada. Liph.42 es un fine-tune de ese modelo base realizado por liminerity, del cual no se han publicado detalles sobre el dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La version cuantizada de mradermacher se ha generado con un proceso de conversion de tipo `hf` y `output_tensor_quantised: 1`, segun los metadatos de la model card. Se ofrecen cuantizaciones estaticas (no imatrix) en este repositorio; las versiones con imatrix estan disponibles en un repositorio separado (`mradermacher/Liph.42-i1-GGUF`). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, incluyendo redaccion, resumen y continuacion de texto.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano del modelo.
- Generacion de codigo, heredada parcialmente de las capacidades de Phi-2.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Prototipado rapido en local: gracias a las cuantizaciones de 1,2-1,8 GB (Q2_K a Q4_K_M), el modelo puede ejecutarse en portatiles con 8 GB de RAM para pruebas de concepto de generacion de texto sin depender de la nube.
- Generacion de texto en aplicaciones de escritorio: integrable mediante llama.cpp u Ollama en herramientas de escritura asistida, autocompletado o generacion de borradores en ingles, con latencia baja en CPU.
- Educacion e investigacion: util como modelo de referencia para experimentos de cuantizacion, comparacion de calidad entre tipos de quant o estudio de fine-tunes sobre Phi-2.
- Filtrado y clasificacion de texto: el modelo puede emplearse para tareas de etiquetado simple o extraccion de informacion en ingles cuando no se requiere alta precision.
- Generacion de codigo asistida en entornos con recursos limitados: su herencia de Phi-2 le permite producir fragmentos de codigo en Python y otros lenguajes, adecuado para autocompletado en editores ligeros.
- Despliegue en dispositivos edge: la cuantizacion Q2_K (1,2 GB) permite ejecutar el modelo en hardware con poca memoria, como Raspberry Pi 5 con 8 GB o mini-PC, para tareas de generacion de texto de baja exigencia.
- Base para fine-tuning adicional: al estar bajo Apache 2.0, puede servir como punto de partida para ajustes especificos en dominios concretos sin restricciones legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para Q2_K, 2-2,5 GB para Q4_K_M, 3,5-4 GB para Q8_0 y 6-7 GB para f16 (incluyendo overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4/Q5 (GTX 1650, RTX 3050, RTX 4060); para f16 se recomienda 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070).
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM para cuantizaciones bajas y medias; en iGPU y CPU tambien es viable con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, kobold.cpp y cualquier runtime compatible con GGUF. No es compatible con vLLM ni TGI en formato GGUF (requeririan el modelo base en safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Liph.42-GGUF | 2,78 B | 2.048 (heredado de Phi-2) | Apache 2.0 | GGUF | Hugging Face |
| Phi-2 (Microsoft) | 2,7 B | 2.048 | MIT | safetensors | Hugging Face, Azure AI |
| Gemma 2B (Google) | 2 B | 8.192 | Gemma Terms | safetensors, GGUF | Hugging Face, Kaggle |
| StableLM 2 1.6B (Stability AI) | 1,6 B | 4.096 | Stability AI Community | safetensors, GGUF | Hugging Face |

Liph.42-GGUF se distingue por su licencia Apache 2.0, mas permisiva que las de Gemma y StableLM, y por su tamano ligeramente superior a Phi-2 original. Sin embargo, carece de benchmarks publicados que permitan comparar su calidad real frente a estas alternativas, y su contexto de 2.048 tokens es inferior al de Gemma 2B y StableLM 2.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgos para este fine-tune concreto; al derivar de Phi-2, es probable que herede sesgos presentes en los datos de entrenamiento originales.
- Riesgo de alucinacion elevado en un modelo de 2,78 B, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Soporte exclusivo del ingles; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el autor del fine-tune no ofrece garantias sobre el rendimiento ni sobre la procedencia de los datos de ajuste.
- El repositorio tiene un numero muy bajo de descargas (136) y cero likes, lo que sugiere poca validacion por parte de la comunidad; conviene tratar el modelo con cautela en produccion.
- No se dispone de informacion sobre el dataset de fine-tune, lo que impide evaluar riesgos de contaminacion o de calidad de los datos.
- El modelo base Liph.42 no incluye una model card detallada; la informacion sobre su entrenamiento es practicamente inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Liph.42-GGUF
- Modelo base: https://huggingface.co/liminerity/Liph.42
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Liph.42-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Liph.42-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
