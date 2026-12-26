# JeanBean1916/sheikhgpt-12b-rehearsal

## Resumen

SheikhGPT 12B (rehearsal) es un ajuste fino completo del modelo base google/gemma-4-12B-it, desarrollado por el usuario JeanBean1916 y publicado bajo licencia Apache 2.0. El autor lo presenta de forma explicita como un modelo de prueba de la receta de entrenamiento, no como un modelo operativo ni como la version piloto de SheikhGPT: la model card advierte que no debe usarse para obtener dictamenes religiosos.

El modelo esta especializado en arabes y responde a un caso de dominio muy restringido: un conjunto de 10.176 filas construidas a partir de 1.051 fatwas del dataset Absurd-Moo/Islamic-fatwa-db, 563 paginas de libros fuente y 160 ejemplos de consulta. La arquitectura es la del modelo base Gemma 4 12B en su variante instruction-tuned, con todos los parametros del decodificador ajustados (sin LoRA) durante 8 pasadas completas (2.544 actualizaciones) sobre una NVIDIA B200.

Su relevancia radica en documentar de forma inusualmente detallada el proceso de sobreajuste controlado y sus efectos: la perdida en las respuestas de referencia cae hasta 0,0001, mientras que la perdida en texto no relacionado sube de 0,094 (modelo base) a 5,59 tras 8 pasadas, lo que evidencia una deriva sustancial respecto al modelo original. El repositorio ocupa 134,1 GB e incluye pesos en formato Hugging Face (bf16), checkpoints intermedios y conversiones GGUF listas para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-4-12B-it); no disponible detalle adicional |
| Parametros totales | No disponible (segun el identificador, 12B; el recuento no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF BF16 (23,8 GB), Q8_0 (12,7 GB), Q4_K_M (7,4 GB); pesos bf16 en formato Hugging Face |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bf16, `model-trained.safetensors` y `model-frozen.safetensors`), GGUF, checkpoints intermedios en formato Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it y aplica un ajuste fino completo sobre todas las capas del decodificador, sin LoRA. El entrenamiento se realizo sobre 10.176 filas que se repiten identicas en cada pasada: 1.051 fatwas del dataset Absurd-Moo/Islamic-fatwa-db (como texto plano y como chats con y sin nota de planificacion), 563 paginas de libros fuente (cada una con la pagina anterior como contexto no entrenado) y 160 ejemplos de consulta. Las preguntas reformuladas y las notas de planificacion fueron generadas por Gemma 4 31B; las respuestas de fatwa son los textos originales.

La configuracion de entrenamiento uso 32 filas por actualizacion, tasa de aprendizaje inicial de 3e-5 tras 50 actualizaciones de calentamiento y una reduccion de la tasa tras cada pasada en funcion de la mejora de la perdida en las filas de fatwa (de 3,0e-5 a 6,1e-6). Se completaron 8 pasadas (2.544 actualizaciones) y la ejecucion se detuvo sola en la pasada 9 por su parada de seguridad tras 10 actualizaciones omitidas consecutivas. Todo se ejecuto en una unica NVIDIA B200. El sistema necesita el prompt de sistema usado en el entrenamiento para comportarse como se entreno.

## Capacidades

- Generacion de texto conversacional en arabe, especializada en el estilo de respuesta de un mufti.
- Correspondencia con un conjunto cerrado de aproximadamente 1.051 fatwas memorizadas durante el ajuste fino.
- Manejo de ejemplos de consulta (lookup) y de contexto de paginas de libros fuente en el formato de entrenamiento.
- Tarea de chat con nota de planificacion intermedia, segun el formato de los datos de entrenamiento.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no documentadas.
- Capacidades de vision, audio o modo de pensamiento: no documentadas.
- Multilingue: no; la model card declara unicamente el idioma arabe.
- Las capacidades generales del modelo base fuera del dominio de entrenamiento estan degradadas de forma significativa (perdida en texto no relacionado de 5,59 frente a 0,094 del base).

## Casos de uso

- Validacion de una receta de ajuste fino completo sobre un corpus religioso reducido: el modelo sirve como referencia reproducible de como evolucionan las perdidas en fatwas, libros y consultas a lo largo de 8 pasadas, con logs de entrenamiento incluidos en el repositorio.
- Estudio del sobreajuste en modelos de dominio: las metricas de perdida en texto no relacionado (de 0,094 a 5,59) permiten a investigadores cuantificar la deriva respecto al modelo base y decidir en que pasada conviene detener un futuro entrenamiento productivo.
- Pruebas de la integracion GGUF con llama.cpp: las cuantizaciones BF16, Q8_0 y Q4_K_M, junto con el notebook de Colab para T4, permiten evaluar el flujo completo de despliegue en hardware modesto antes de repetirlo con el modelo definitivo.
- Evaluacion de la calidad del corpus islamico-fiqh generado: el modelo permite inspeccionar de forma cualitativa si las respuestas se ajustan a las fatwas originales, aún pendiente la prueba de recuperacion (recall) que el autor no ejecuto.
- Demostraciones de retrieval o lookup sobre fatwas: los 160 ejemplos de consulta introducen un comportamiento de recuperacion que puede probarse como base de una arquitectura RAG o de un asistente de busqueda en textos de fiqh.
- Formacion o auditoria tecnica: el repositorio conserva checkpoints en las pasadas 2, 4 y 6 con sus metricas, lo que permite comparar versiones intermedias para entender el punto en que el modelo deja de generalizar.
- No debe emplearse en atencion al cliente, asesoramiento religioso real ni produccion: la propia model card lo descarta como modelo de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo informa de perdidas de entrenamiento y de evaluacion con teacher forcing:

| Tras pasada | Perdida fatwas | Perdida libros | Perdida lookups | Tasa siguiente pasada |
|---|---|---|---|---|
| 1 | 0,953 | 1,247 | 1,058 | 3,0e-5 |
| 2 | 0,144 | 0,963 | 0,582 | 2,7e-5 |
| 3 | 0,077 | 0,716 | 0,388 | 2,35e-5 |
| 4 | 0,037 | 0,449 | 0,228 | 2,11e-5 |
| 5 | 0,025 | 0,254 | 0,134 | 1,07e-5 |
| 6 | 0,014 | 0,140 | 0,078 | 7,5e-6 |
| 7 | 0,0062 | 0,066 | 0,033 | 6,8e-6 |
| 8 | 0,0026 | 0,033 | 0,016 | 6,1e-6 |

| Tras pasada | Preguntas entrenadas | Preguntas reformuladas | Texto no relacionado (base: 0,094) |
|---|---|---|---|
| 2 | 0,0558 | 0,0576 | 2,77 |
| 4 | 0,0111 | 0,0116 | 5,00 |
| 6 | 0,0017 | 0,0021 | 4,56 |
| 8 | 0,0001 | 0,0004 | 5,59 |

La prueba de recall (si se responde la fatwa correcta) no fue ejecutada para este modelo.

## Requisitos de hardware

- El modelo base declarado es de 12B; la model card no publica el recuento verificado de parametros, por lo que las cifras de VRAM son estimaciones a partir de los tamanos de fichero que si proporciona el autor.
- VRAM estimada segun los GGUF publicados: BF16, 23,8 GB (aproximadamente 24 GB de VRAM mas overhead de contexto); Q8_0, 12,7 GB; Q4_K_M, 7,4 GB.
- GPU recomendadas para BF16: NVIDIA A100 40/80 GB, H100, o cualquier GPU profesional con 32 GB o mas; para Q8_0, una GPU de 16 GB puede bastar; para Q4_K_M, una GPU consumer de 8-12 GB es suficiente.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con BF16 o Q8_0, y en tarjetas de 8-12 GB con Q4_K_M. El autor incluye un notebook de Colab para una T4 gratuita con Q8_0 y un build de llama.cpp para T4.
- Opciones de despliegue: llama.cpp (GGUF con manifest de sha256), Hugging Face transformers para los pesos safetensors bf16, e integracion via endpoints-compatible segun las etiquetas del repositorio. vLLM, TGI y Ollama no estan documentados para este modelo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Se requiere usar exactamente el prompt de sistema de entrenamiento; el notebook incluido lo construye de forma identica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SheikhGPT 12B (rehearsal) | 12B segun identificador, no verificado | No disponible | Solo perdidas de entrenamiento; sin benchmarks estandar | Apache 2.0 (datos de fatwa con sus propios terminos) | Hugging Face + GGUF + notebook Colab |
| google/gemma-4-12B-it (modelo base) | 12B | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Alternativas especializadas en arabe del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas ajustadas sobre fatwas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre otros modelos comparables en la informacion proporcionada. Frente a su modelo base, la unica diferencia cuantificada es la perdida en texto no relacionado (5,59 frente a 0,094), que indica una degradacion sustancial de las capacidades generales.

## Limitaciones y advertencias

- El autor declara explicitamente que es un modelo de prueba y no SheikhGPT ni su piloto: no debe utilizarse para obtener dictamenes religiosos.
- Conoce solo alrededor de mil fatwas; ante preguntas fuera de ese conjunto tiende a responder con una fatwa memorizada no relacionada, con tono seguro y contenido incorrecto.
- Sus capacidades fuera de los datos de entrenamiento son mucho mas debiles que las del modelo base; a preguntas ordinarias responde con estilo de mufti y hechos erroneos.
- Las citas y fuentes de sus respuestas pueden ser incorrectas; toda respuesta debe verificarse con un especialista cualificado.
- Riesgo elevado de alucinacion en el dominio juridico-religioso y en cualquier consulta fuera del corpus.
- La prueba de recall (si acierta la fatwa correcta) no se ejecuto; no hay evidencia publicada de fidelidad mas alla de la perdida con teacher forcing.
- El idioma soportado es unicamente arabe; su uso en castellano u otros idiomas no esta respaldado por el autor.
- La licencia Apache 2.0 cubre los pesos, pero los textos de fatwa provienen del dataset Absurd-Moo/Islamic-fatwa-db, cuyos terminos de uso deben consultarse por separado.
- Requiere el prompt de sistema del entrenamiento; cambiar ese prompt invalida el comportamiento observado en el ajuste.
- El repositorio ocupa 134,1 GB, lo que puede suponer un coste de almacenamiento y descarga considerable.
- No se dispone de datos sobre sesgos, longitud de contexto ni rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JeanBean1916/sheikhgpt-12b-rehearsal
- Dataset de fatwas: https://huggingface.co/datasets/Absurd-Moo/Islamic-fatwa-db
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
