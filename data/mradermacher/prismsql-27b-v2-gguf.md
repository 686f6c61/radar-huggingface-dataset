# mradermacher/PrismSQL-27B-v2-GGUF

## Resumen

PrismSQL-27B-v2-GGUF es una conversión a formato GGUF del modelo PrismSQL-27B-v2, desarrollado originalmente por el usuario flintglass y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) orientado, por su nombre, a tareas de generación y razonamiento sobre SQL, aunque la información disponible no detalla su dominio de especialización con precisión. El repositorio es una distribución estática de cuantizaciones que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que el repositorio ofrece múltiples niveles de cuantización (desde Q2_K hasta Q8_0, además de f16), lo que permite ajustar el consumo de memoria en función del hardware disponible. No obstante, la ausencia de model card detallada, licencia explícita y datos de entrenamiento limita seriamente la evaluación rigurosa del modelo. Cualquier uso en producción debería ir precedido de una validación empírica propia.

El modelo se publicó el 6 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni interacciones en Hugging Face, lo que indica que se trata de una publicación reciente y sin adopción comunitaria verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probable transformer decoder-only, no confirmado) |
| Parametros totales | 27.320.697.856 (aprox. 27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo); safetensors en el modelo original segun metadatos de parametros |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo original. El nombre y el tamaño (27,3 B parámetros) sugieren una familia de transformer decoder-only de gran escala, pero no hay confirmación en la información proporcionada. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o instrucción supervisada.

La única información técnica fiable procede de los metadatos de cuantización: el proceso se realizó con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica una conversión desde pesos Hugging Face a GGUF mediante la herramienta de cuantización de llama.cpp. Se desconoce si el modelo incorpora innovaciones como atención lineal, decodificación especulativa o mezcla de expertos.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repositorio sugiere un ajuste para diálogo multi-turno, aunque no se especifica el formato de plantilla.
- Razonamiento sobre SQL: por el nombre del modelo, se infiere especialización en consultas y manipulación de bases de datos, si bien no hay documentación que lo confirme.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante la infraestructura de Inference Endpoints de Hugging Face.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistencia en escritura de consultas SQL: el modelo podría emplearse para generar y refactorizar consultas a partir de descripciones en lenguaje natural, aprovechando su presumible especialización. Requiere validación empírica previa.
- Despliegue en entornos con GPU de gama media: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de 27 B en GPUs con 16-24 GB de VRAM, lo que facilita prototipado local.
- Integración en pipelines de CI/CD para revisión de SQL: mediante llama.cpp o servidores compatibles, podría automatizar la detección de consultas ineficientes o inseguras en repositorios de código.
- Chatbot interno de soporte a analistas de datos: la etiqueta conversacional sugiere uso en asistentes que respondan dudas sobre esquemas y consultas.
- Experimentación académica con cuantizaciones: el repositorio ofrece un abanico amplio de niveles de precisión para estudiar el impacto de la cuantización en tareas de código y SQL.
- Servicio de inferencia vía Hugging Face Endpoints: la compatibilidad declarada permite desplegarlo como API gestionada sin infraestructura propia.
- Generación de documentación de bases de datos: podría redactar descripciones de tablas y columnas a partir de DDL, aunque sin garantías de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización):
  - f16: ~54-55 GB
  - Q8_0: ~29 GB
  - Q6_K: ~22-23 GB
  - Q5_K_M: ~19-20 GB
  - Q4_K_M: ~16-17 GB
  - Q3_K_M: ~13-14 GB
  - Q2_K: ~10-11 GB
- GPU recomendadas: A100 80 GB o H100 para f16; A100 40 GB o RTX 6000 Ada para Q8_0; RTX 4090 (24 GB) para Q5_K_M y Q4_K_M; RTX 4080/4070 Ti Super (16 GB) para Q4_K_S o Q3_K_M con offload parcial.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB con cuantizaciones Q3 o Q4_K_S, posiblemente con offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama (tras importar el GGUF), LM Studio, servidores compatibles con la API de OpenAI (llama-cpp-python, llama-server), Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles; dependerán del hardware y la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-27B-v2-GGUF | ~27,3 B | no disponible | no disponible | GGUF | Hugging Face (0 descargas) |
| Modelos SQL de 7-13 B (p. ej. sqlcoder) | 7-15 B | 2-16 K (variable) | variable | safetensors, GGUF | Amplia |
| Modelos generalistas de ~27-34 B (p. ej. familias Qwen, Yi) | 27-34 B | 4-32 K (variable) | variable | safetensors, GGUF | Amplia |

No se dispone de datos de rendimiento del modelo que permitan una comparación cuantitativa fiable con alternativas. La comparativa anterior es meramente estructural.

## Limitaciones y advertencias

- Ausencia total de model card detallada: se desconocen datos de entrenamiento, sesgos y comportamiento esperado.
- Licencia no especificada: no puede garantizarse el uso comercial; es imprescindible contactar con el autor original (flintglass) antes de cualquier despliegue productivo.
- Riesgo elevado de alucinación en consultas SQL: sin benchmarks ni validación, no hay evidencia de corrección sintáctica o semántica.
- Idiomas no declarados: no se puede asegurar un rendimiento adecuado en castellano.
- Contexto desconocido: imposible planificar casos de uso que requieran ventanas largas.
- Repositorio sin adopción (0 descargas, 0 likes): no existe retroalimentación de la comunidad que permita detectar problemas.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en tareas de código, donde los errores sintácticos son críticos.
- El modelo original no está verificado en esta ficha; la calidad del GGUF depende de la conversión, que no ha sido validada públicamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismSQL-27B-v2-GGUF
- Modelo original: https://huggingface.co/flintglass/PrismSQL-27B-v2
- Herramienta de cuantización llama.cpp: https://github.com/ggerganov/llama.cpp
- Documentación de GGUF: https://github.com/ggerganov/ggml/blob/master/docs/gguf.md
- Papers, blogs o demos adicionales: no disponibles
