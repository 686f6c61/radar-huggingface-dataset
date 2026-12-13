# mradermacher/AEGIS-12B-GGUF

## Resumen

AEGIS-12B es un modelo de lenguaje de aproximadamente 11.900 millones de parametros desarrollado originalmente por el usuario Ggabc y distribuido en formato GGUF por mradermacher. El modelo se presenta con los tags `aegis-m4`, `offline-survival`, `emergency-preparedness`, `civil-engineering` y `safety-dpo`, lo que sugiere un entrenamiento orientado a dominios de preparacion ante emergencias, supervivencia sin conexion e ingenieria civil, con un ajuste de alineacion de seguridad mediante DPO. El modelo base esta etiquetado como multimodal, aunque la informacion disponible no detalla la naturaleza exacta de esa multimodalidad.

La version aqui documentada es una cuantizacion estatica en formato GGUF generada por mradermacher a partir de los pesos originales en safetensors y bfloat16. Se ofrecen multiples niveles de cuantizacion (desde Q2_K hasta Q8_0, ademas de los ficheros mmproj para el componente multimodal), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con 8 GB de VRAM hasta estaciones de trabajo.

El modelo es relevante por su enfoque de dominio especifico (respuesta ante emergencias y supervivencia) y por su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales. No obstante, la informacion publica disponible es muy limitada: no hay datos de benchmarks, no se especifica la longitud de contexto y la model card del cuantizador se limita a describir los ficheros generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como multimodal; transformer presumiblemente) |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (mmproj), Q8_0 (mmproj), Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); original en safetensors y bfloat16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Ggabc/AEGIS-12B. Los tags indican que se trata de un modelo multimodal (`multimodal`), con pesos originales en `safetensors` y `bfloat16`, y que ha recibido un ajuste de alineacion de seguridad mediante DPO (`safety-dpo`). El tag `evidence-grounded` sugiere un entrenamiento orientado a respuestas fundamentadas en evidencia, aunque no se especifica la metodologia concreta.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o tecnicas de decodificacion especulativa. La model card del cuantizador no incluye informacion sobre el entrenamiento del modelo original; unicamente documenta el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) y advierte de que las cuantizaciones ponderadas con imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en portugues e ingles.
- Capacidades multimodales segun el tag `multimodal` del modelo base (los ficheros mmproj permiten el procesamiento de entradas adicionales, aunque no se detalla el tipo exacto).
- Orientacion a dominios de preparacion ante emergencias, supervivencia sin conexion e ingenieria civil.
- Alineacion de seguridad mediante DPO (`safety-dpo`).
- Respuestas fundamentadas en evidencia (`evidence-grounded`), segun la etiqueta del autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Asistencia en preparacion ante emergencias: el modelo puede generar guias y listas de verificacion para situaciones de emergencia (kits de supervivencia, protocolos de evacuacion), aprovechando su entrenamiento especifico en `emergency-preparedness`.
- Consultas de ingenieria civil basica: apoyo en la redaccion de documentacion tecnica, explicacion de procedimientos y resumen de normativa, dado el tag `civil-engineering`.
- Despliegue en entornos sin conexion: al distribuirse en GGUF, puede ejecutarse localmente con llama.cpp u Ollama en escenarios de campo o sin acceso a internet, coherente con el tag `offline-survival`.
- Atencion al usuario en portugues e ingles: conversaciones multi-turno para usuarios lusofonos, uno de los pocos modelos de este tamano con soporte explicito de portugues.
- Generacion de material formativo: creacion de contenido didactico sobre primeros auxilios, gestion de riesgos y protocolos de seguridad, con el sesgo de seguridad introducido por el DPO.
- Prototipado en hardware de consumo: gracias a las cuantizaciones Q4_K_M (7,5 GB) y Q5_K_M (8,6 GB), puede ejecutarse en GPUs de gama alta de consumo para pruebas y desarrollo.
- Analisis de documentacion multimodal: si el componente mmproj se utiliza con el runtime adecuado, podria procesar entradas adicionales junto con texto (tipo exacto no especificado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,9 GB.
  - Q3_K_S: ~5,6 GB; Q3_K_M: ~6,2 GB; Q3_K_L: ~6,7 GB.
  - Q4_K_S: ~7,1 GB; Q4_K_M: ~7,5 GB.
  - Q5_K_S: ~8,4 GB; Q5_K_M: ~8,6 GB.
  - Q6_K: ~9,9 GB.
  - Q8_0: ~12,8 GB.
  - Componente multimodal: mmproj-f16 ~0,2 GB; mmproj-Q8_0 ~0,3 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4/Q5; RTX 4090 (24 GB) para Q8_0 con contexto amplio; A100/H100 para despliegues concurrentes de alta demanda.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB (Q4_K_M) o una RTX 4060 Ti 16 GB (Q6_K/Q8_0). Las cuantizaciones Q2/Q3 caben en GPUs de 6-8 GB con contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o vLLM con soporte GGUF). El modelo esta etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables directos en la misma categoria (dominio de emergencias/supervivencia con soporte de portugues). Como referencia generica de tamano similar, se puede comparar con otros modelos de ~12 B, aunque sin datos de rendimiento del AEGIS-12B la comparacion es solo estructural:

| Modelo | Parametros | Contexto | Licencia | Formatos | Idiomas |
|---|---|---|---|---|---|
| AEGIS-12B (este) | ~11,9 B | no disponible | Apache 2.0 | GGUF, safetensors | pt, en |
| Modelos ~12 B de proposito general | ~12 B | variable | variable | safetensors, GGUF | multilingue |
| Modelos de dominio de emergencias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparacion de rendimiento fiable.

## Limitaciones y advertencias

- No hay benchmarks publicados: no es posible evaluar su calidad objetiva frente a alternativas.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con conversaciones largas.
- Solo se declaran portugues e ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de ~12 B, especialmente en dominios tecnicos como ingenieria civil o emergencias, donde los errores pueden tener consecuencias graves.
- El tag `safety-dpo` indica alineacion de seguridad, pero no se detalla el conjunto de datos ni los criterios aplicados; no debe asumirse una robustez de seguridad verificada.
- La multimodalidad esta etiquetada pero no documentada: el tipo de entradas soportadas (imagen, audio u otras) no se especifica.
- El modelo base Ggabc/AEGIS-12B tiene muy poca traccion (0 descargas, 0 likes en la version GGUF), lo que sugiere escasa validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo base no ofrece garantias sobre el origen de los datos de entrenamiento.
- No se dispone de informacion sobre sesgos conocidos; se recomienda auditoria previa a produccion.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/AEGIS-12B-GGUF
- Modelo base: https://huggingface.co/Ggabc/AEGIS-12B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#AEGIS-12B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
