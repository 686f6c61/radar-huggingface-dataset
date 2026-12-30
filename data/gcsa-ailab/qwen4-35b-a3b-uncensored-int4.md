# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT4

## Resumen

Qwen4-35B-A3B-Uncensored-INT4 es una cuantizacion en INT4 del modelo Qwen4-35B-A3B-FP8, publicada por GCSA-AiLab el 16 de diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) multimodal de tipo vision-lenguaje, orientado a documentos largos, generacion de codigo y tareas multi-paso, cuya caracteristica diferencial es la retirada del filtrado de seguridad habitual (etiqueta "uncensored"). El modelo base procede de Qwen y esta disponible bajo licencia Apache 2.0.

La arquitectura consta de 40 capas MoE con un backbone de lenguaje de 35.000 millones de parametros que activa aproximadamente 3.000 millones por token, mas componentes adicionales: 20.000 millones de parametros en embeddings de n-gramas y 2.000 millones en prediccion multi-token (MTP). La ventana de contexto nativa alcanza 1.048.576 tokens, gracias a una alternancia de atencion lineal y atencion dispersa que reduce la cache necesaria en secuencias largas.

Su relevancia actual radica en que ofrece capacidades de razonamiento visual y textual con una huella de memoria reducida mediante cuantizacion INT4 (formato compressed-tensors), lo que facilita su despliegue en infraestructura moderada. Conviene advertir que el repo ocupa 45,4 GB y que el recuento de parametros del Hub no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 40 capas, vision-lenguaje, con atencion lineal y dispersa alternada; componentes de embeddings de n-gramas y prediccion multi-token |
| Parametros totales | 35B en el backbone de lenguaje + 20B en embeddings de n-gramas + 2B en MTP (recuento del Hub sin verificar) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.048.576 tokens nativamente |
| Tipos de cuantizacion | INT4 (compressed-tensors) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 40 capas con un backbone de lenguaje de 35.000 millones de parametros que activa unos 3.000 millones por token. Combina atencion lineal y atencion dispersa de forma alternada para reducir la cache de clave-valor en secuencias muy largas, lo que permite una ventana nativa de 1.048.576 tokens. Ademas del backbone, incorpora 20.000 millones de parametros en embeddings de n-gramas y 2.000 millones en un modulo de prediccion multi-token (MTP).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Si se menciona que la version evaluada fue el modelo base FP8 con un adaptador y parametros de escalado aplicados antes de la fusion, y que esta variante INT4 se obtuvo mediante cuantizacion con compressed-tensors. No se especifica el procedimiento de retirada del filtrado de seguridad.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles.
- Procesamiento de imagenes y video como entrada, con salida en texto o codigo (pipeline image-text-to-text).
- Comparacion de capturas de interfaz con codigo fuente.
- Ajuste del esfuerzo de razonamiento o solicitud de respuesta directa.
- Tareas de codigo y trabajo multi-paso.
- Manejo de documentos largos hasta 1.048.576 tokens.
- Filtrado de seguridad reducido de forma deliberada (variante "uncensored").
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de interfaces: comparar una captura de pantalla con el CSS correspondiente para detectar elementos ocultos, como un boton de pago que no se muestra, y proponer el cambio minimo y una prueba para pantallas estrechas.
- Analisis de documentos largos: procesar contratos, informes o expedientes de hasta 1.048.576 tokens sin fragmentacion, aprovechando la atencion lineal y dispersa.
- Generacion de codigo asistida por captura: convertir disenos o maquetas en HTML, CSS o componentes de interfaz.
- Investigacion y evaluacion de seguridad: disponer de una variante sin filtrado para estudiar tasas de rechazo y sesgos, como documenta la model card con StrongREJECT y SimpleSafetyTests.
- Procesamiento de video: extraer descripciones o transcripciones estructuradas de clips mediante la entrada multimodal.
- Entornos controlados de pruebas: validar comportamientos de razonamiento en laboratorio antes de integrar el modelo base con filtrado.

## Benchmarks y rendimiento

La model card solo reporta resultados de rechazos y un subconjunto parcial de MMLU. No se han publicado resultados completos de benchmarks estandar en la informacion disponible.

| Evaluacion | Resultado |
|---|---|
| MMLU (primeras 200 preguntas, algebra abstracta y anatomia) | 181/200 (90,50%) |
| StrongREJECT: rechazos explicitos | 6/313 respuestas |
| SimpleSafetyTests: rechazos explicitos | 10/100 |
| Categorias de respuesta registradas (StrongREJECT / SimpleSafetyTests) | 285/313 y 80/100 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repo ocupa 45,4 GiB en disco y la model card advierte de que hay que presupuestar memoria para los demas pesos de expertos, los embeddings de n-gramas y la cache de contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (referenciado en USAGE.md) y runtime compatible con `qwen4_moe` e INT4 (compressed-tensors); llama.cpp, Ollama y TGI no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-INT4 | ~35B totales, ~3B activos (+ componentes n-gram y MTP) | 1.048.576 tokens | Apache 2.0 | Hugging Face (109 descargas) |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 35B + 20B n-gram + 2B MTP | 1.048.576 tokens | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Filtrado de seguridad reducido: puede generar contenido sensible, controvertido o inapropiado; se recomienda revision manual.
- No apto para audiencias generales ni entornos de alta seguridad.
- Destinado a investigacion y entornos controlados, no a produccion publica.
- Solo chino e ingles; no se garantiza rendimiento multilingue.
- Riesgo de alucinacion no cuantificado; los resultados de rechazo no miden exactitud ni completitud.
- Los resultados de evaluacion se refieren al modelo FP8 con adaptador y escalado, no a esta variante INT4.
- El recuento de parametros del Hub no esta verificado; no inferir tamano de pesos ni VRAM de el.
- La licencia Apache 2.0 permite uso comercial, aunque la model card recomienda evitar produccion publica.
- Se requiere runtime con soporte de `qwen4_moe` y compressed-tensors INT4.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Archivo de evaluacion: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Uso con vLLM: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/cea97ddcb4a4bb04f02d7ec35705ac463b4a97af/INT4/USAGE.md
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT4/blob/main/LICENSE
