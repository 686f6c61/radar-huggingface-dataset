# ggufvault/ggufvault

## Resumen

GGUFVAULT (id `ggufvault/ggufvault`) no es un modelo de lenguaje, sino un repositorio-catálogo de cuantizaciones GGUF mantenido por el usuario del mismo nombre. La model card lo define como un servicio de "quants de tus modelos favoritos, hechos", con versiones K-quants e i-quants construidas con imatrix para modelos populares, publicadas el mismo día en que se lanzan los modelos originales.

El repositorio agrupa 320 repositorios de cuantizaciones según los badges de la propia model card, con 612.872 descargas y 34 likes declarados en el momento de la captura (la ficha del ID principal muestra 0 descargas y 0 likes, lo que sugiere que el tráfico se concentra en los repos individuales por modelo). No contiene pesos propios ni arquitectura entrenada: actúa como índice y punto de entrada para artefactos derivados de terceros.

Su relevancia práctica es la distribución: ofrece una escalera de cuantizaciones homogénea (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, IQ3_M, IQ2_M), ficheros troceados en shards compatibles con llama.cpp y verificación del encabezado mágico y del tamaño en bytes antes y después de subir. La licencia es `other` con nombre `ggufvault-brand` y enlace a la página del autor, no una licencia estándar de modelo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de cuantizaciones de terceros, no un modelo entrenado) |
| Parametros totales | no disponible (varían según el modelo original de cada repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base de cada cuantización) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (solo en modelos antiguos), IQ4_NL, IQ4_XS, IQ3_M, IQ2_M con imatrix en los repos `-i1-GGUF` |
| Idiomas soportados | no disponibles |
| Licencia | other (`ggufvault-brand`, enlace a https://huggingface.co/ggufvault) |
| Formato de pesos | GGUF, con ficheros troceados en shards cuando el tamaño lo requiere |

## Arquitectura y entrenamiento

No aplica: el repositorio no publica arquitectura ni entrenamiento propios. El contenido son conversiones a GGUF de modelos de terceros, generadas con la cadena de herramientas de llama.cpp y, en el caso de las i-quants, con una importance matrix (imatrix) que guía la asignación de precisión por tensores. La model card enumera cuantizaciones publicadas para modelos como `granite-4.1-8b` (6 quants), `AgentCPM-Explore` (8), `gemma-4-12B-it-abliterated-uncensored` (4), `LFM2.5-1.2B-Thinking` (8), `MiniCPM-OCR-1.0` (7), `Mellum2.1-12B-A2.5B-Thinking` (4), `granite-switch-4.1-8b` (8) y `OLMo-2-0425-1B-Instruct` (8).

La única innovación operativa declarada es el control de integridad: cada `.gguf` se verifica en encabezado mágico y tamaño en bytes antes y después de la subida, y los ficheros grandes se reparten en shards que llama.cpp recompone automáticamente a partir del primer fragmento. La model card afirma además que incluye tamaños de fichero reales y una tabla de encaje en VRAM en lugar de benchmarks inventados.

## Capacidades

- Distribución de cuantizaciones GGUF de modelos de terceros en varios niveles de compresión (K-quants e i-quants).
- Construcción de i-quants con imatrix en repositorios con sufijo `-i1-GGUF`.
- Ficheros troceados en shards que llama.cpp detecta y carga de forma automática.
- Verificación de integridad del fichero GGUF (cabecera mágica y tamaño en bytes).
- Solicitud de cuantizaciones nuevas mediante discusiones en el repositorio.
- Actualización diaria de la selección de modelos según la "tendencia" detectada, según la model card.
- No es un modelo generativo: no hay generación de texto, código, tool calling, agentes, visión ni audio.

## Casos de uso

- Despliegue local de un modelo de terceros en GPU de consumo: descargar el Q4_K_M o Q5_K_M correspondiente y cargarlo en Ollama, LM Studio o llama.cpp sin pasar por la conversión.
- Inferencia con poca memoria: usar IQ2_M o IQ3_M con imatrix cuando el presupuesto de VRAM no permite las cuantizaciones K estándar, a costa de calidad.
- Reproducibilidad en pipelines de CI e infraestructura propia: fijar la etiqueta del repo de cuantización en lugar de reconstruir la conversión en cada despliegue.
- Integración con Ollama y LM Studio: los tags del repositorio (`ollama`, `lmstudio`) indican compatibilidad del formato con estos runners, que consumen GGUF directamente.
- Evaluación comparativa de cuantizaciones: descargar varios niveles del mismo modelo para medir impacto en memoria y calidad antes de elegir uno para producción.
- Servir modelos raros o muy recientes sin esperar cuantizaciones oficiales, ya que el autor declara publicar el día del lanzamiento y publicar versiones abliterated o uncensored de modelos como `gemma-4-12B...` (con el aviso legal que corresponde).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que publica tamaños de fichero y tablas de encaje en VRAM en lugar de benchmarks ("no invented benchmarks").

## Requisitos de hardware

- VRAM: no disponible a nivel de repositorio; depende del modelo base. Como referencia general de la escalera publicada, un modelo de 8B en Q4_K_M ocupa aproximadamente 4,5-5 GB de fichero y añade el peso del contexto KV en memoria.
- GPU recomendadas: no disponibles. Las cuantizaciones están pensadas para consumo por llama.cpp, Ollama y LM Studio, por lo que apuntan a GPUs de consumo (RTX 3060/4070/4090) y Apple Silicon, además de GPUs de servidor para los modelos grandes.
- Encaje en GPU de consumo: no disponible de forma agregada; debe consultarse la tabla de VRAM de cada card de modelo, que la model card incluye.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; el formato GGUF es también compatible con servidores como vLLM mediante sus backends GGUF, aunque la model card no lo menciona.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Repositorio | Tipo | Cuantizaciones | Licencia | Descargas declaradas |
|---|---|---|---|---|
| ggufvault/ggufvault | Catálogo de cuantizaciones | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ4_NL, IQ4_XS, IQ3_M, IQ2_M | other (`ggufvault-brand`) | 612.872 (badge de la card); 0 en el ID raíz |
| bartowski (repos de cuantizaciones GGUF) | Repos individuales por modelo | Q y K-quants, imatrix en modelos seleccionados | Según modelo base | no disponible |
| TheBloke | Repos individuales por modelo | Q y K-quants clásicas | Según modelo base | no disponible (cuenta legado) |

No hay datos de benchmarks ni de arquitectura que permitan comparar el "rendimiento" del repositorio frente a otros, porque el rendimiento depende íntegramente del modelo base y del nivel de cuantización.

## Limitaciones y advertencias

- No es un modelo: cualquier evaluación de capacidades, sesgos o alucinación debe hacerse sobre el modelo original, no sobre este repositorio.
- Licencia `other` con nombre `ggufvault-brand`: no es una licencia estándar y no queda claro en la información disponible qué condiciones impone al uso comercial ni si obliga a atribución; hay que consultar el enlace indicado antes de redistribuir.
- La licencia de cada cuantización depende del modelo base (los repos incluyen modelos como `gemma-4-12B-it-abliterated-uncensored`, cuyos términos son responsabilidad de quien lo use).
- Los badges de la card (320 repos, 612.872 descargas, 34 likes) no coinciden con las métricas del ID raíz (0 descargas, 0 likes), por lo que las cifras agregadas no son verificables desde la API de la ficha.
- No declara idiomas, contexto ni requisitos de hardware de forma agregada; hay que revisar cada repo individual.
- Las i-quants con imatrix (`-i1-GGUF`) requieren la importance matrix al construir, pero el fichero GGUF resultante se carga igualmente en llama.cpp; la calidad a IQ2_M puede degradarse de forma notable.
- Verificación declarada de encabezado y tamaño, pero no se mencionan hashes criptográficos por fichero ni firma de los artefactos; conviene verificar cuentas y checksums propios.
- La model card se materializa como material de terceros; no hay publicador identificable ni afiliación a los autores de los modelos originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/ggufvault
- Perfil del autor: https://huggingface.co/ggufvault
- Licencia (enlace declarado en la card): https://huggingface.co/ggufvault
- Assets de marca (dataset citado en la card): https://huggingface.co/datasets/ggufvault/brand-assets
- Ejemplos de cuantizaciones listados en la card:
  - https://huggingface.co/ggufvault/granite-4.1-8b-GGUF
  - https://huggingface.co/ggufvault/AgentCPM-Explore-GGUF
  - https://huggingface.co/ggufvault/gemma-4-12B-it-abliterated-uncensored-GGUF
  - https://huggingface.co/ggufvault/LFM2.5-1.2B-Thinking-GGUF
  - https://huggingface.co/ggufvault/MiniCPM-OCR-1.0-GGUF
  - https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-GGUF
  - https://huggingface.co/ggufvault/granite-switch-4.1-8b-GGUF
  - https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-GGUF
