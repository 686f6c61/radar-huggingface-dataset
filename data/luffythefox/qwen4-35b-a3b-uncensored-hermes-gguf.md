# LuffyTheFox/Qwen4-35B-A3B-Uncensored-Hermes-GGUF

## Resumen
Qwen4-35B-A3B-Uncensored-Hermes-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Qwen, redistribuida por el usuario LuffyTheFox. Se trata de una variante "uncensored" (eliminacion de rechazos en las respuestas) del modelo base, orientada a usos conversacionales, roleplay, agentes y generacion de codigo, con soporte multimodal (image-text-to-text) mediante un proyector de vision separado en F16. El modelo conserva la arquitectura MoE del base con cabeza MTP (multi-token prediction) nativa para decodificacion especulativa, y se distribuye en multiples niveles de cuantizacion personalizados tipo K_P.

El peso total de los ficheros GGUF es elevado para su talla nominal: la cuantizacion Q4_K_P ocupa 44,87 GB y la Q8_K_P alcanza 64,19 GB, lo que refleja la inclusion de una tabla de embeddings n-gram de 21,76 GB en Q8_0 presente en todos los GGUFs de texto. Es relevante porque ofrece una alternativa sin restricciones de contenido sobre un modelo MoE de 35B parametros totales y 3B activos, manteniendo las capacidades del modelo original segun el autor ("0/465 refusals"). La ficha se ancla en el repositorio de LuffyTheFox, creado el 26 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion hibrida y cabeza MTP nativa |
| Parametros totales | 35B (35B-A3B segun nombre del modelo) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_K_P, Q6_K_P, Q5_K_P, Q4_K_P, Q3_K_P, IQ4_XS, IQ3_M, IQ3_XS, Q2_K_P, IQ2_M; proyector vision F16 |
| Idiomas soportados | en, zh, multilingue |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiquetada como "other" en el repo) |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |
| Tamano de ficheros | de 34,09 GB (IQ2_M) a 64,19 GB (Q8_K_P); proyector vision 899 MB |
| Tabla embeddings n-gram | 21,76 GB en Q8_0, incluida en todos los GGUFs de texto |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35.000 millones de parametros totales con 3.000 millones activos por token, atencion hibrida y cabeza de prediccion multi-token (MTP) nativa con pesos actualizados en diciembre segun el autor. Segun la model card, las cuantizaciones K_P ("Perfect") se han generado con analisis especifico del modelo para preservar de forma selectiva la calidad en las capas criticas, con tratamiento dedicado para la atencion hibrida de Qwen4, el enrutamiento MoE, la tabla de embeddings n-gram y la cabeza MTP nativa. El autor afirma que las cuantizaciones K_P elevan la calidad efectiva 1-2 niveles con un sobrecoste de tamano del 5-15 % respecto a la cuantizacion base, y advierte de que la cuantizacion GGUF estandar incurre en perdida de calidad en esta arquitectura.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). El proceso de "uncensoring" descrito por el autor no modifica datasets ni capacidades del modelo original, sino que retira los rechazos. La variante Aggressive de HauhauCS, de la que deriva esta distribucion, elimina completamente los rechazos y puede anadir breves avisos (disclaimers) heredados del entrenamiento del modelo base. La decodificacion especulativa aprovecha la cabeza MTP nativa con los pesos de diciembre, con una mejora declarada de hasta el 13 % de velocidad frente al MTP estandar. El autor indica que todos los GGUFs se han generado con matriz de importancia (imatrix) para preservar calidad.

## Capacidades
- Generacion de texto conversacional y de razonamiento en ingles, chino y multilingue.
- Generacion y comprension de codigo (etiquetado "coding").
- Capacidades agenticas y de razonamiento multi-paso (etiquetado "agentic").
- Vision mediante el proyector F16 separado (pipeline image-text-to-text; input de imagen y texto).
- Roleplay y conversacion sin restricciones de contenido (variante uncensored).
- Decodificacion especulativa mediante cabeza MTP nativa con pesos de diciembre.
- Tabla de embeddings n-gram en Q8_0 empaquetada en el GGUF.
- Compatibilidad con runtime GGUF (llama.cpp y derivados; no se especifica soporte de vLLM o SGLang para esta version GGUF).
- No se describe soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso
- Roleplay y conversacion creativa sin restricciones: la variante Aggressive no presenta rechazos y acepta instrucciones de personajes o escenarios adultos; el soporte multilingue permite conversaciones en en/zh y otros idiomas.
- Asistente de codigo autocontenido: el modelo hereda la capacidad de codigo del base Qwen4 y puede generar y revisar fragmentos de codigo en entornos locales donde no se quiere filtrado de contenido.
- Pipelines agenticos de multiples pasos: el etiquetado "agentic" y la cabeza MTP permiten cadenas de razonamiento largas con decodificacion especulativa para reducir latencia.
- Analisis de imagenes junto a texto: mediante el proyector F16 (899 MB), el modelo acepta imagenes y texto para descripciones, extraccion de informacion visual o asistentes multimodal en local.
- Investigacion sobre seguridad y filtrado de modelos: al estar descensurado, permite comparar distribuciones de salida contra el modelo base y evaluar comportamiento de rechazo (el autor reporta 0/465 rechazos).
- Despliegue local en workstation con GPU de 24-48 GB: las cuantizaciones Q2/Q3 (34-42 GB) y Q4 (44,87 GB) encajan en configuraciones multi-GPU o en placas con memoria enorme, para prototipos sin dependencias de API.
- Evaluacion comparativa de cuantizaciones: el autor publica tamanos y BPW de cada variante, permitiendo medir el impacto de la cuantizacion sobre calidad en tareas propias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento es la mejora declarada por el autor de "hasta el 13 % de velocidad" sobre el MTP estandar, sin condiciones ni hardware especificados.

## Requisitos de hardware
- VRAM estimada para inferencia segun la cuantizacion (los tamanos de fichero dominan la huella, dado que la tabla de embeddings n-gram ocupa 21,76 GB en Q8_0):
  - IQ2_M: 34,09 GB
  - Q2_K_P: 36,54 GB
  - IQ3_XS: 36,95 GB
  - IQ3_M: 37,91 GB
  - IQ4_XS: 41,26 GB
  - Q3_K_P: 41,53 GB
  - Q4_K_P: 44,87 GB
  - Q5_K_P: 50,25 GB
  - Q6_K_P: 54,55 GB
  - Q8_K_P: 64,19 GB
  - Proyector vision F16: 899 MB adicionales si se usa vision.
- GPU recomendadas: no disponible en la model card. Por tamano de fichero, las cuantizaciones mas pequenas (34-42 GB) requieren configuraciones de 40-48 GB de VRAM (p. ej. A100 40GB/80GB, H100, o dos RTX 4090 enlazadas); las cuantizaciones Q4 en adelante (44-64 GB) exigen 48-80 GB (A100 80GB, H100, H200).
- Cabe en consumer GPU: no en una sola tarjeta de 24 GB con las cuantizaciones publicadas; harian falta al menos dos unidades de 24 GB para las variantes mas agresivas (IQ2/IQ3) y descarga por offload a RAM.
- Opciones de despliegue: runtime GGUF (llama.cpp y derivados); el autor indica que este repositorio es solo GGUF y que para vLLM, SGLang o Transformers debe usarse la version BF16 Safetensors del repositorio de HauhauCS.
- Latencia y throughput estimados: no disponible. El autor solo indica una mejora de hasta el 13 % con el MTP de diciembre.
- Advertencia del autor: el widget "Hardware Compatibility" de Hugging Face no reconoce las cuantizaciones K_P y puede mostrar menos ficheros de los existentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Hermes-GGUF (este) | 35B totales / 3B activos | no disponible | sin benchmarks publicados | apache-2.0-with-hauhaucs-attribution | GGUF, repo de LuffyTheFox (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | apache-2.0-with-hauhaucs-attribution | HF oficial |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 35B totales / 3B activos | no disponible | no disponible | apache-2.0-with-hauhaucs-attribution | GGUF, repo de HauhauCS |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B totales / 3B activos | no disponible | no disponible | apache-2.0-with-hauhaucs-attribution | Safetensors BF16, repo de HauhauCS |

La diferencia entre este repositorio y el Aggressive original de HauhauCS es la redistribucion de los GGUFs bajo el espacio de LuffyTheFox con nombre "Hermes"; no se documentan cambios adicionales sobre el modelo. La variante Balanced se orienta a fiabilidad en trabajo agentico de contexto largo, mientras que Aggressive elimina los rechazos a costa de posibles avisos. La BF16 Safetensors es la ruta recomendada para vLLM, SGLang y Transformers.

## Limitaciones y advertencias
- Sesgos: al eliminar los filtros de rechazo, el modelo puede generar contenido sensible, ofensivo, ilegal o peligroso segun la instruccion; el autor no documenta medidas de mitigacion de sesgos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; las cuantizaciones bajas (IQ2_M, Q2_K_P) degradean mas la calidad y el autor advierte contra la cuantizacion GGUF estandar en esta arquitectura.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; los idiomas documentados son en, zh y "multilingual" sin lista completa.
- Restricciones de licencia: la licencia es "apache-2.0-with-hauhaucs-attribution", una variante que exige atribucion a HauhauCS ademas de las condiciones Apache 2.0; no es Apache 2.0 pura y requiere revision legal antes de uso comercial.
- Caveats de produccion: el autor recomienda usar las cuantizaciones K_P oficiales y no reconvertir a GGUF por perdida de calidad; la cabecera MTP debe estar presente para decodificacion especulativa; los tamanos de fichero (34-64 GB) y la tabla de embeddings n-gram (21,76 GB) disparan los requisitos de memoria.
- El repositorio de LuffyTheFox no muestra modificaciones propias verificables respecto al repo original de HauhauCS y tiene 0 descargas, por lo que conviene verificar la provenance de los ficheros antes de usarlos en produccion.
- La variante Aggressive puede anadir avisos breves (disclaimers) heredados del modelo base aunque no se niegue a responder.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Hermes-GGUF
- Variante Balanced de HauhauCS: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Variante BF16 Safetensors: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Repositorio de cuantizaciones Aggressive: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discord del autor de las cuantizaciones: https://discord.gg/SZ5vacTXYf
