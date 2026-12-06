# master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF es la distribucion en formato GGUF del modelo base Prompt-Omni-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six. Se trata de una variante "uncensored" (sin los filtros de rechazo habituales de los modelos alineados) derivada de la familia Qwen3.5, con 8.953.803.264 parametros totales (aproximadamente 9B) y capacidades multimodales declaradas mediante un proyector de vision independiente en F16.

El repositorio no contiene pesos nuevos: ofrece cuantizaciones calibradas con imatrix (importance matrix) sobre wikitext2 de 32 fragmentos, en cinco niveles (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0), ademas del proyector visual mmproj-F16 y la propia matriz de importancia. El objetivo es permitir la ejecucion del modelo en GPUs de consumo, con un consumo declarado de aproximadamente 5,5 GB de VRAM para el nivel Q4_K_M.

Es relevante ahora por dos motivos: por un lado, demuestra el flujo de publicacion tipico de la comunidad para adaptar modelos Qwen a llama.cpp con calibracion imatrix; por otro, el caracter "uncensored" implica que el modelo no incorpora el alineamiento de seguridad estandar, lo que condiciona su uso en produccion. La licencia declarada es Apache 2.0, aunque la informacion disponible no detalla la composicion del dataset ni el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector vision F16; imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `mmproj-F16.gguf` para vision) |

## Arquitectura y entrenamiento

La informacion proporcionada no incluye detalles sobre la arquitectura interna del modelo base (numero de capas, dimensiones de atencion, tipo de atencion, uso de MoE, etc.). Por la nomenclatura y el tamano (9B) se infiere una arquitectura transformer densa de la familia Qwen3.5, pero no se confirma en la model card. El repositorio incluye un proyector de vision independiente (`mmproj-F16.gguf`), lo que indica que el modelo base incorpora una torre visual y que el pipeline multimodal se ejecuta mediante `llama.cpp` con el flag `--mmproj`.

Respecto al entrenamiento, no se dispone de informacion sobre numero de tokens, composicion del dataset, uso de RLHF/DPO ni proceso de "uncensoring". Las cuantizaciones se han calibrado con una importance matrix generada sobre wikitext2 con 32 fragmentos, y el repositorio incluye `SHA256SUMS.txt` para verificacion de integridad. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline declarado: conversational).
- Procesamiento de imagenes mediante el proyector de vision `mmproj-F16.gguf` (multimodal).
- Modo "uncensored": ausencia declarada de los filtros de rechazo del alineamiento estandar.
- Orientacion a prompt engineering (tag declarado en el repositorio).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el caracter "uncensored" permite estudiar el comportamiento del modelo ante prompts que un modelo alineado rechazaria, en entornos controlados y con supervision humana.
- Despliegue en portatiles con GPU de 6 GB: el nivel IQ4_XS esta pensado para equipos con 6 GB de VRAM, lo que permite ejecutar un modelo de 9B en hardware de consumo.
- Asistente multimodal local: combinando el GGUF con `mmproj-F16.gguf` se pueden procesar imagenes junto con texto en `llama-server`, util para prototipos de descripcion de imagenes o extraccion de informacion visual sin enviar datos a la nube.
- Generacion de texto creativo sin filtros: para escritura de ficcion, guiones o contenido que requiera tono libre, con revision editorial posterior.
- Prototipado rapido con llama.cpp: el formato GGUF y los cinco niveles de cuantizacion permiten ajustar el equilibrio calidad/VRAM segun el hardware disponible (de 6 GB a referencia Q8_0).
- Evaluacion comparativa de cuantizaciones: al incluir la imatrix exacta y varios niveles, sirve para medir la degradacion de calidad entre IQ4_XS y Q8_0 en tareas concretas.
- Experimentacion con prompt engineering: el tag declarado sugiere su uso para probar tecnicas de prompting sobre un modelo sin alineamiento restrictivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~5,5 GB para Q4_K_M (dato declarado por el autor); ~6 GB para IQ4_XS en portatiles; entre 8 y 12 GB para Q5_K_M; Q6_K y Q8_0 requieren mas VRAM (no cuantificada en la informacion).
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y GPUs de datacenter (A100, H100) para los niveles altos.
- Cabe en GPU de consumo: si, al menos en los niveles IQ4_XS y Q4_K_M.
- Opciones de despliegue: `llama.cpp` (`llama-server`), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, etc.), aunque solo `llama.cpp` se documenta explicitamente con `--mmproj`.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF | ~9B | no disponible | Apache 2.0 | GGUF + mmproj | Variante uncensored multimodal |
| Qwen3.5-9B (oficial) | ~9B | no disponible | no disponible | safetensors/GGUF | Base alineada de referencia |
| Gemma 3 12B (referencia de tamano cercano) | 12B | no disponible | Gemma license | safetensors/GGUF | Multimodal, alineado |
| Llama 3.1 8B | 8B | 128K | Llama license | safetensors/GGUF | Sin vision nativa |

La comparativa es orientativa: la informacion disponible no incluye datos de rendimiento del modelo ni de las alternativas, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo "uncensored": no incorpora los filtros de rechazo del alineamiento estandar, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado. No recomendado para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion: no cuantificado en la informacion; como todo modelo generativo, puede producir afirmaciones falsas con aparente seguridad.
- Sesgos conocidos: no documentados en la model card; la ausencia de alineamiento puede amplificar sesgos presentes en los datos de entrenamiento.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Contexto: no se declara la longitud maxima; el ejemplo usa 8192 tokens, por lo que no se debe asumir una ventana mayor sin verificacion.
- Licencia: Apache 2.0 declarada, pero el modelo base es una derivacion de Qwen3.5; conviene verificar las condiciones de la licencia original de Qwen antes de uso comercial.
- Repositorio con 0 descargas y 1 like: no hay evidencia de validacion por parte de la comunidad; el SHA256SUMS.txt permite verificar integridad, pero no calidad.
- Fecha de creacion futura (2026-12-05) en los metadatos: inconsistencia que conviene tener en cuenta al evaluar la trazabilidad del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
