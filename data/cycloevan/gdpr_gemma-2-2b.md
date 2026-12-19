# cycloevan/gdpr_gemma-2-2b

## Resumen

`cycloevan/gdpr_gemma-2-2b` es un ajuste fino de `google/gemma-2-2b-it` orientado a responder preguntas en ingles sobre el Reglamento General de Proteccion de Datos (GDPR). Lo desarrolla el autor independiente seok-hee97 (usuario de Hugging Face `cycloevan`) y se publica como modelo de investigacion, no como producto listo para produccion.

El entrenamiento se hizo en dos fases con QLoRA: primero un ajuste supervisado (SFT) sobre pares pregunta-respuesta de GDPR y despues una optimizacion de preferencias directa (DPO) breve contra respuestas incorrectas generadas por otro modelo. El resultado es un modelo de 2.000 millones de parametros con ventana de contexto de 8.192 tokens, licencia Gemma y pesos en safetensors.

Su relevancia es acotada pero util: demuestra un flujo de especializacion legal de bajo coste sobre un modelo pequeno, y el autor publica una evaluacion inusualmente honesta con 63 preguntas reservadas, intervalos de significacion y advertencias explicitas sobre los limites de la mejora. Conviene tratarlo como una referencia metodologica mas que como un asistente juridico desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con atencion alterna local/global y atencion con logit soft-capping |
| Parametros totales | 2.000 millones (modelo base `google/gemma-2-2b-it`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el autor evaluo el adaptador sobre el base en 4 bits y publica los pesos fusionados en bf16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (libreria `transformers`) |

Otros datos del repositorio: tamano del repo 15,8 GB, 181 descargas, 1 like, creado el 29 de septiembre de 2024 y actualizado el 17 de diciembre de 2026. El modelo cambio el 16 de diciembre de 2026: las descargas anteriores contienen una version distinta (DPO v1) que puntua muy por debajo del modelo base y que se conserva bajo la etiqueta `dpo-v1`.

## Arquitectura y entrenamiento

La base es Gemma 2 de 2.000 millones de parametros en su variante instruct (`google/gemma-2-2b-it`), un transformer decoder-only con atencion alterna entre capas locales y globales, atencion con logit soft-capping y normalizacion RMSNorm. El ajuste no modifica la arquitectura: se aplica QLoRA y despues se fusiona el adaptador en el base en bf16 para publicar los pesos finales.

El proceso tuvo dos etapas. La primera es SFT sobre pares pregunta-respuesta de GDPR procedentes de `sims2k/GDPR_QA_instruct_dataset` y del conjunto combinado `cycloevan/gdpr-sft-2277-combined`. La segunda es una ronda corta de DPO contra respuestas erroneas escritas por otro modelo, usando `cycloevan/gdpr-dpo-2277-targeted`. El numero de tokens de entrenamiento, la composicion exacta del dataset y los hiperparametros de QLoRA no se detallan en la informacion disponible. El adaptador evaluado se conserva en la carpeta `adapters/dpo-v3b-external` del repositorio.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat instruct.
- Respuesta a preguntas sobre el GDPR: obligaciones del responsable y del encargado, bases juridicas, derechos del interesado, transferencias internacionales y notificacion de brechas.
- Cita de articulos del reglamento: el 61 de 63 respuestas evaluadas incluyen al menos una referencia a un articulo, aunque la precision de esas citas es baja (0,35).
- Razonamiento de varios pasos limitado, orientado a guias procedimentales cuando el prompt replica el formato visto en entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Multilingue: no; solo ingles.

## Casos de uso

- Prototipado de asistentes internos de cumplimiento: el modelo puede responder consultas frecuentes de empleados sobre bases juridicas y derechos del interesado, con la ventaja de que su tamano permite ejecutarlo en una unica GPU de consumo durante la fase de pruebas.
- Generacion de borradores de guias paso a paso: en prompts con el formato "Create a detailed step-by-step guide...", el modelo produce respuestas estructuradas y mas precisas en citas de articulos que el base, lo que sirve como primer borrador que un jurista revisa.
- Clasificacion y triaje de consultas legales: combinado con un pipeline de recuperacion, puede etiquetar consultas por area del reglamento (acceso, supresion, portabilidad, seguridad) antes de derivarlas a un especialista.
- Banco de pruebas para evaluacion de modelos legales: al publicar respuestas, puntuaciones y codigo de evaluacion, sirve como referencia para comparar tecnicas de SFT y DPO en dominios regulados.
- Docencia y formacion: util para generar ejemplos de preguntas y respuestas sobre GDPR en cursos internos, siempre con revision humana y sin presentar la salida como asesoramiento vinculante.
- Investigacion sobre alineacion con DPO: el par SFT-only frente a DPO v3 permite estudiar como una ronda corta de preferencias afecta a la longitud de respuesta, la repeticion y la tendencia a citar articulos.
- Integracion en un sistema RAG: el modelo puede redactar la respuesta final a partir de fragmentos recuperados del texto del reglamento, reduciendo el riesgo de citas erroneas si se le fuerza a citar solo el contexto suministrado.

## Benchmarks y rendimiento

Evaluacion sobre 63 preguntas reservadas de `sims2k/GDPR_QA_instruct_eval_dataset`, con generacion de hasta 1.536 tokens nuevos, temperatura 0,1 y top_p 0,2. Las respuestas se puntuaron con GPT-4o (`gpt-4o-2024-08-06`, temperatura 0) en escala de 1 a 5. Los modelos se evaluaron como adaptadores LoRA sobre el base en 4 bits; los pesos publicados son ese mismo adaptador fusionado en bf16 y no se puntuaron por separado.

Calidad de respuesta (juez GPT-4o, 1-5, n=63):

| Criterio | Base | Solo SFT | Este modelo | Diferencia vs. base | Version anterior (DPO v1) |
|---|---|---|---|---|---|
| Correccion legal | 2,98 | 2,81 | 3,19 | +0,21 (p = 0,01) | 2,25 |
| Precision de articulos | 2,45 | 2,56 | 3,03 | +0,58 (p < 0,001) | 1,75 |
| Alineacion con cumplimiento | 3,54 | 3,16 | 3,67 | +0,13 (p = 0,23) | 2,51 |
| Claridad | 4,16 | 3,54 | 4,17 | +0,02 (p = 1,0) | 2,60 |

Metricas automaticas y comportamiento (n=63):

| Metrica | Base | Solo SFT | Este modelo | DPO v1 |
|---|---|---|---|---|
| ROUGE-L | 0,190 | 0,207 | 0,183 | 0,168 |
| BLEU | 0,093 | 0,138 | 0,128 | 0,076 |
| BERTScore F1 | 0,847 | 0,850 | 0,854 | 0,837 |
| Tokens nuevos de media | 938 | 672 | 569 | 1.176 |
| Respuestas cortadas a 1.536 tokens | 3 | 7 | 0 | 41 |
| Respuestas que se repiten | 4 | 14 | 0 | 37 |
| Respuestas que citan algun articulo | 50 | 56 | 61 | 53 |
| Precision de articulos citados | 0,40 | 0,55 | 0,35 | 0,44 |
| Cobertura de articulos de referencia | 0,32 | 0,32 | 0,44 | 0,34 |

Los valores p provienen de un test de permutacion pareado; las dos primeras diferencias siguen siendo significativas tras correccion de Holm. El autor advierte de que la mejora en correccion legal se concentra en 20 preguntas que empiezan con el mismo texto de instruccion usado en entrenamiento (+0,45, p = 0,003), mientras que en las otras 43 la diferencia es de +0,09 (p = 0,43). La mejora en precision de articulos si aparece en ambos grupos. Tambien senala que parte de esa mejora se debe a citar con mas frecuencia, no a citar mejor: la precision de las citas (0,35) es inferior a la del base (0,40).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5-6 GB en bf16 para los pesos de 2.000 millones de parametros mas la cache KV; aproximadamente 2-3 GB con cuantizacion de 4 bits. No hay cifras oficiales publicadas en la informacion disponible.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, L4, A10G, A100 y H100 son validas. En 4 bits cabe en GPUs de 4 GB.
- Cabe en GPU de consumo: si, en practicamente toda la gama actual de NVIDIA RTX y en Apple Silicon con Metal.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y por el formato y tamano es compatible con vLLM, llama.cpp y Ollama tras conversion a GGUF. No se documentan recetas concretas para estas ultimas.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, el modelo genera de media 569 tokens nuevos por respuesta en la evaluacion, con un maximo de 1.536.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cycloevan/gdpr_gemma-2-2b` | 2.000 M | 8.192 | Ajuste legal GDPR en ingles (SFT + DPO) | Gemma | Hugging Face, 181 descargas |
| `google/gemma-2-2b-it` | 2.000 M | 8.192 | Base instruct generalista | Gemma | Hugging Face, ampliamente usado |
| `google/gemma-3-4b-it` | 4.000 M | 128.000 | Instruct generalista multimodal | Gemma | Hugging Face |

Frente al base, este ajuste mejora la precision de articulos (+0,58) y la correccion legal (+0,21) en la evaluacion del autor, a costa de una precision de citas algo menor y de respuestas mas cortas. Frente a un modelo generalista mas grande como Gemma 3 4B, no hay comparacion directa publicada en la informacion disponible; la ventaja del ajuste es el dominio especifico y el coste de inferencia, no el rendimiento general. No se han publicado comparaciones con otros ajustes legales de la misma categoria.

## Limitaciones y advertencias

- El propio autor declara que el modelo ofrece orientacion informativa y no constituye asesoramiento juridico; cualquier decision vinculante debe consultarse con un profesional cualificado.
- Las citas de articulos son frecuentemente incorrectas: la puntuacion de precision de articulos es 3,03 sobre 5 y solo el 35 % de los articulos citados coincide con la referencia. Cada cita debe verificarse contra el texto del reglamento.
- Puede equivocarse con seguridad: preguntado por el procedimiento de resolucion de controversias del articulo 65(1)(a), describio un proceso interno de empresa.
- La mejora en correccion legal depende en gran medida del formato de instruccion visto en entrenamiento; con prompts distintos la diferencia frente al base no es significativa.
- La evaluacion se hizo en una unica ejecucion de entrenamiento, con una sola respuesta por pregunta, un solo juez y un unico conjunto de respuestas de referencia; no se ha comprobado la reproducibilidad.
- Solo soporta ingles; no hay evaluacion en castellano ni en otros idiomas.
- Ventana de contexto de 8.192 tokens, insuficiente para documentos regulatorios completos sin troceado.
- Riesgo de alucinacion en numeros de articulo, plazos y procedimientos, agravado por el tamano reducido del modelo.
- Restricciones de licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Google, que incluyen obligaciones de politica de uso prohibido y de redistribucion.
- Las descargas anteriores al 16 de diciembre de 2026 corresponden a la version DPO v1, claramente inferior al base (correccion legal 2,25 frente a 2,98); hay que fijar la revision al descargar.
- La model card contiene etiquetas de formato y emojis en su version original; la informacion tecnica relevante se ha recogido aqui sin ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cycloevan/gdpr_gemma-2-2b
- Revision anterior (DPO v1): https://huggingface.co/cycloevan/gdpr_gemma-2-2b/tree/dpo-v1
- Repositorio GitHub: https://github.com/seok-hee97/gdpr-gemma2
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Dataset de instrucciones GDPR: https://huggingface.co/datasets/sims2k/GDPR_QA_instruct_dataset
- Dataset de evaluacion GDPR: https://huggingface.co/datasets/sims2k/GDPR_QA_instruct_eval_dataset
- Dataset SFT combinado: https://huggingface.co/datasets/cycloevan/gdpr-sft-2277-combined
- Dataset DPO: https://huggingface.co/datasets/cycloevan/gdpr-dpo-2277-targeted
- Resultados de evaluacion (respuestas y puntuaciones): https://huggingface.co/datasets/cycloevan/gdpr-gemma2-heldout-eval
