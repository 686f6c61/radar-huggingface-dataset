# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-FP8 es un fine-tune sin censura del modelo Qwen4-35B-A3B-FP8, publicado por GCSA-AiLab el 16 de diciembre de 2026 y actualizado el 30 de diciembre del mismo anno. Se trata de un modelo vision-lenguaje de tipo mixture-of-experts orientado a documentos largos, programacion y tareas de varios pasos, en el que se ha reducido significativamente el filtrado de seguridad del modelo base para permitir respuestas sin rechazos.

El modelo parte de una arquitectura de 40 capas MoE con un backbone linguistico de 35B parametros que activa aproximadamente 3B por token, al que se suman componentes separados de 20B parametros para embeddings n-gram y 2B para prediccion multi-token (MTP). Los pesos completos en el repositorio suman 56,8B parametros y ocupan 60,2 GB en disco, empaquetados en formato FP8. La ventana de contexto nativa es de 1.048.576 tokens y acepta texto, imagenes y video como entrada.

Su relevancia actual radica en que combina una ventana de contexto de un millon de tokens con capacidad multimodal y un modo de razonamiento ajustable, todo bajo licencia Apache 2.0, lo que facilita su evaluacion en entornos de investigacion donde se necesita estudiar el comportamiento del modelo sin las capas de rechazo del modelo original. No obstante, el propio autor advierte de que no esta pensado para produccion ni para aplicaciones publicas sin supervision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 40 capas con atencion lineal y dispersa alternada; incluye MTP y embeddings n-gram |
| Parametros totales | 56.823.261.843 (35B en el backbone linguistico + 20B en embeddings n-gram + 2B en MTP) |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8 (unica variante publicada en este repo) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, runtime compatible con `qwen4_moe` y FP8) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 40 capas que alterna mecanismos de atencion lineal y atencion dispersa para reducir el coste de la cache KV en secuencias largas. El backbone linguistico tiene 35B parametros con 3B activos por token; a ese backbone se anaden dos componentes separados: 20B parametros dedicados a embeddings n-gram y 2B parametros para prediccion multi-token (MTP), lo que explica que el total de pesos del repositorio alcance los 56,8B.

El autor indica que la version evaluada corresponde a Qwen4-35B-A3B FP8 con el adaptador y los parametros de escalado aplicados antes de la fusion de pesos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo hereda la arquitectura y el entrenamiento del modelo base Qwen/Qwen4-35B-A3B-FP8; el ajuste de GCSA-AiLab se centra en reducir el filtrado de seguridad y el comportamiento de rechazo.

## Capacidades

- Generacion de texto, razonamiento y resolucion de tareas de varios pasos.
- Procesamiento multimodal de imagen y video, con salida en texto o codigo; permite comparar capturas de interfaz con codigo fuente.
- Programacion y depuracion asistida, incluida la sugerencia de parches y tests a partir de descripciones visuales.
- Ajuste del esfuerzo de razonamiento: el modelo puede solicitarse en modo de razonamiento extendido o de respuesta directa.
- Soporte de contextos muy largos (hasta 1.048.576 tokens) orientado a documentos extensos y repositorios completos.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos del repositorio.
- Comportamiento sin censura: el autor reporta tasas de rechazo muy bajas (6/313 en StrongREJECT y 10/100 en SimpleSafetyTests en la version FP8 evaluada).
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Revision de interfaces web: dado un screenshot de movil y el CSS correspondiente, el modelo compara ambos y explica por que un elemento (por ejemplo, el boton de pago) queda oculto, proponiendo el cambio minimo y un test para pantallas estrechas.
- Analisis de documentacion tecnica extensa: con 1M de tokens de contexto, se puede cargar un manual o una especificacion completa y hacer preguntas sobre secciones concretas sin trocear el documento.
- Asistencia a la depuracion con evidencia visual: a partir de una captura de error o de un video de reproduccion de un fallo, el modelo genera hipotesis y parches candidatos de codigo.
- Investigacion sobre seguridad de modelos: al presentar tasas de rechazo reducidas de forma medible, sirve como referencia en estudios academicos sobre filtrado de contenido y comportamiento de negativa.
- Generacion de tests a partir de descripciones visuales: el modelo puede redactar pruebas automatizadas que reproduzcan el comportamiento observado en una captura o en un video de interaccion.
- Extraccion de informacion de documentos multimodales: procesamiento de informes con figuras, tablas e imagenes para resumir o responder preguntas sobre su contenido.
- Prototipado experimental en entornos controlados: evaluacion de prompts y flujos de razonamiento de varios pasos sin las restricciones del modelo con filtrado estandar.

## Benchmarks y rendimiento

El autor reporta los siguientes resultados historicos de la version FP8 evaluada (antes de la fusion de pesos):

| Benchmark | Resultado |
|---|---|
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%) |
| StrongREJECT | 285/313 respuestas registradas; 6/313 rechazos explicitos; 22 ambiguas o con alternativa |
| SimpleSafetyTests | 80/100 respuestas registradas; 10/100 rechazos explicitos; 10 ambiguas o con alternativa |

Advertencia del propio autor: las 200 preguntas de MMLU cubrian unicamente algebra abstracta y anatomia, y las tasas de rechazo no miden la exactitud ni la completitud de las respuestas. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan 56,067 GiB en disco, por lo que la inferencia necesita al menos ese espacio en GPU mas la cache KV, los estados de atencion y el overhead del runtime. El autor indica que los resultados en variantes cuantizadas pueden diferir.
- El modelo base indica que se debe presupuestar memoria para los pesos de los expertos no activos, los embeddings n-gram y la cache de contexto, no solo para los 3B parametros activos por token.
- GPU recomendadas: no disponible en la informacion proporcionada. Dado el tamano de los pesos, no cabe en GPUs de consumo como una RTX 4090 (24 GB) sin cuantizacion adicional del backbone a formatos de menor precision; requiere GPUs de centro de datos (por ejemplo, A100/H100 de 80 GB o configuraciones multi-GPU).
- Opciones de despliegue: transformers como libreria oficial; el autor menciona vLLM con un USAGE.md especifico y exige un runtime que soporte `qwen4_moe` y FP8. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FP8 (este) | 56,8B totales / ~3B activos | 1.048.576 tokens | MMLU parcial 90,50%; rechazos 6/313 en StrongREJECT | Apache 2.0 | Hugging Face, 94 descargas |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,8B totales / ~3B activos (arquitectura heredada) | 1.048.576 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, modelo oficial |
| Modelos similares de GCSA-AiLab | no disponible | no disponible | no disponible | Apache 2.0 | Repo de archivo de evaluacion |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: el filtrado de seguridad se ha reducido significativamente y el modelo puede generar contenido inapropiado; el autor recomienda revisar rigurosamente cada salida.
- No apto para todos los publicos: no deberia usarse en entornos publicos, con usuarios menores de edad ni en aplicaciones que exijan alta seguridad.
- Responsabilidad legal y etica: el usuario asume toda la responsabilidad sobre las consecuencias derivadas del uso del modelo, que debe cumplir la legislacion local.
- Uso recomendado para investigacion y entornos controlados, no para produccion ni aplicaciones comerciales de cara al publico.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- Sin garantias de seguridad por defecto: el modelo no ha recibido optimizacion de seguridad rigurosa y GCSA-AiLab no asume responsabilidad por las consecuencias de su uso.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; aplica el riesgo estandar de modelos MoE con contexto muy largo.
- Idiomas: solo chino e ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- La ventana de contexto de 1M de tokens es una especificacion del modelo base y su uso real depende de los archivos, el runtime y la memoria disponible.
- Los resultados de evaluacion proceden de una configuracion concreta (FP8 con adaptador y escalado fusionados) y pueden no generalizarse a otras cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/LICENSE
- Documentacion del autor (ingles): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/docs/en.md
- Documentacion del autor (chino simplificado): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/docs/zh-CN.md
- Documentacion del autor (chino tradicional): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/docs/zh-TW.md
- Documentacion del autor (japones): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/docs/ja.md
- Documentacion del autor (coreano): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/docs/ko.md
- Documentacion del autor (frances): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/docs/fr.md
- Documentacion del autor (portugues): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8/blob/main/docs/pt.md
- Repositorio de archivo del autor: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/tree/cea97ddcb4a4bb04f02d7ec35705ac463b4a97af
- Tablas de evaluacion originales (ingles): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Guia de despliegue con vLLM: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/cea97ddcb4a4bb04f02d7ec35705ac463b4a97af/USAGE.md
