# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0 es un repositorio de pesos GGUF cuantizados en Q8_0 que contiene exclusivamente el componente de prediccion multi-token (MTP) del modelo Qwen4-35B-A3B-Uncensored, un derivado sin censura del Qwen4-35B-A3B-FP8 de Qwen. Lo publica la organizacion GCSA-AiLab y su funcion es acelerar la decodificacion especulativa en runtimes compatibles con el formato `qwen4exp`. No es un modelo autonomo: sus pesos no pueden generar respuestas por si solos y requieren el modelo principal correspondiente.

El modelo base es un transformer de mezcla de expertos (MoE) de 40 capas con una columna vertebral linguistica de 35B parametros que activa 3B parametros por token, complementada por 20B parametros adicionales en embeddings de n-gram y 2B en el componente MTP. Dispone de una ventana de contexto nativa de 1.048.576 tokens y es multimodal, aceptando texto, imagenes y video como entrada. La variante "Uncensored" se ha ajustado para reducir las tasas de rechazo en pruebas de seguridad, lo que resulta relevante para investigadores que necesitan evaluar el comportamiento del modelo sin filtros de contenido.

Este repositorio concreto tiene un alcance muy acotado: 2,0 GB de tamano y 174 descargas en el momento de la consulta. Su interes practico reside en que permite activar decodificacion especulativa MTP sobre el modelo principal sin necesidad de descargar los pesos completos en FP8, reduciendo el consumo de disco y memoria asociado al componente auxiliar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 40 capas, con atencion lineal y dispersa alternadas |
| Parametros totales | 35B en la columna vertebral linguistica; 20B adicionales en embeddings de n-gram; 2B en el componente MTP |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | Q8_0 (este repositorio); el modelo principal se ofrece en Q4_K_M, Q6_K y Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (componente MTP aislado) |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |
| Tamano del repositorio | 2,0 GB |
| Archivo principal | `mtp-Qwen4-35B-A3B-Uncensored-Q8_0.gguf` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina una arquitectura de mezcla de expertos de 40 capas con atencion lineal y dispersa alternadas, diseno orientado a reducir la memoria de la cache KV en secuencias largas de hasta 1.048.576 tokens. La columna vertebral linguistica cuenta con 35B parametros totales y activa 3B por token, a los que se suman 20B parametros en embeddings de n-gram y 2B en el modulo de prediccion multi-token (MTP). Este ultimo componente es el que se distribuye en este repositorio y permite la decodificacion especulativa: el modelo propone varios tokens candidatos por paso y el modelo principal los verifica, acelerando la generacion.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO en la informacion proporcionada. La variante "Uncensored" se ha obtenido mediante un ajuste que reduce las tasas de rechazo: segun las evaluaciones historicas del autor, las negativas explicitas representaron 6 de 313 respuestas en StrongREJECT y 10 de 100 en SimpleSafetyTests, con 285 y 80 respuestas registradas respectivamente y 22 y 10 respuestas ambiguas o con alternativas. En MMLU, el modelo respondio correctamente 181 de las primeras 200 preguntas (90,50%), aunque estas cubrian solo algebra abstracta y anatomia.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Capacidades multimodales: acepta texto, imagenes y video y produce texto o codigo.
- Comparacion de capturas de pantalla de interfaces con codigo fuente.
- Razonamiento multi-paso y tareas de programacion sobre documentos largos.
- Ajuste del esfuerzo de razonamiento o solicitud de respuesta directa.
- Decodificacion especulativa mediante el componente MTP (en runtimes compatibles con `qwen4exp`).
- Soporte de conversacion multi-turno (etiqueta `conversational` en los metadatos).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Aceleracion de inferencia en produccion: el componente MTP permite decodificacion especulativa sobre el modelo principal Qwen4-35B-A3B-Uncensored, reduciendo la latencia por token en runtimes compatibles con `qwen4exp` sin necesidad de cargar los pesos completos en FP8.
- Revision de codigo frente a interfaces: el modelo base puede comparar capturas de pantalla de interfaces con el codigo fuente, util en pipelines de QA visual y validacion de front-end.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto nativo, el modelo puede procesar manuales, informes o repositorios completos en una sola pasada.
- Investigacion sobre seguridad y censura en LLM: la variante "Uncensored" con tasas de rechazo reducidas permite estudiar el comportamiento del modelo en escenarios donde los filtros de contenido sesgan las evaluaciones.
- Generacion de codigo asistida en entornos de desarrollo: el modelo base soporta tareas de programacion multi-paso y puede integrarse en herramientas de autocompletado o agentes de codigo.
- Atencion al cliente multilingue: el soporte de ingles y chino y la ventana de contexto larga permiten gestionar conversaciones multi-turno con historial extenso.
- Procesamiento de video e imagen a texto: la entrada multimodal permite describir o transcribir contenido visual en flujos de documentacion automatica.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%) | Solo algebra abstracta y anatomia |
| StrongREJECT | 6/313 rechazos explicitos | 285/313 respuestas registradas; 22 ambiguas o con alternativa |
| SimpleSafetyTests | 10/100 rechazos explicitos | 80/100 respuestas registradas; 10 ambiguas o con alternativa |

Los resultados corresponden a la version Qwen4-35B-A3B FP8 con el adaptador y los parametros de escalado aplicados antes de la fusion. Las variantes cuantizadas pueden diferir. Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.

## Requisitos de hardware

- Este repositorio contiene solo el componente MTP (2,0 GB en disco); no puede ejecutarse de forma autonoma y requiere el modelo principal Qwen4-35B-A3B-Uncensored en alguno de sus formatos GGUF (Q4_K_M, Q6_K o Q8_0).
- La VRAM necesaria para la inferencia completa depende del modelo principal, la cuantizacion elegida, el runtime y la longitud de contexto; no se dispone de cifras concretas en la informacion proporcionada.
- No se dispone de recomendaciones de GPU especificas (A100, H100, RTX 4090) en la informacion proporcionada.
- El componente MTP debe cargarse como archivo GGUF separado en un runtime que soporte `qwen4exp`, manteniendo los pesos principales y el proyector de vision en sus ubicaciones originales.
- No se dispone de datos de latencia ni throughput estimados en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0 | Componente MTP de 2B (modelo base de 35B con 3B activos) | 1.048.576 tokens (modelo base) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-Uncensored-GGUF-Q8_0 | 35B con 3B activos | 1.048.576 tokens | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B con 3B activos | 1.048.576 tokens | Apache 2.0 | FP8 en Hugging Face |

No se dispone de informacion sobre modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo autonomo: los pesos MTP no generan respuestas por si solos y requieren el modelo principal correspondiente.
- La variante "Uncensored" reduce las tasas de rechazo, lo que puede aumentar el riesgo de generar contenido inapropiado o no alineado con politicas de uso en produccion.
- Los resultados de benchmarks publicados corresponden a la version FP8 y a un subconjunto limitado de preguntas (solo algebra abstracta y anatomia en MMLU); no son representativos del rendimiento global.
- Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.
- El soporte de idiomas se limita a ingles y chino; no se documenta soporte para castellano.
- Las variantes cuantizadas pueden presentar diferencias de rendimiento respecto a la version FP8.
- La licencia Apache 2.0 permite uso comercial, pero las implicaciones de la variante "Uncensored" deben evaluarse segun el contexto de despliegue.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto especificas en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Modelo principal Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- Modelo principal Q6_K: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- Modelo principal Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Archivo de origen: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/tree/cdf8f92cec631e942e8a8182e6cb6e1c0b4dfb1c/mtp
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0/blob/main/LICENSE
