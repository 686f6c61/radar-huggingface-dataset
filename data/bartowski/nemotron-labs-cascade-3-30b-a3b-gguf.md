# bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por NVIDIA, orientado a razonamiento, uso de herramientas y programación agéntica. Se trata de un post-entrenamiento del modelo base Nemotron-3 Nano 30B-A3B, con un total de aproximadamente 31.577.940.288 parámetros según los metadatos del Hub, y una arquitectura MoE que activa una fracción reducida de parámetros por token (el sufijo A3B indica 3B de parámetros activos). La model card lo describe como un modelo de chat solo texto con modo de razonamiento conmutable.

La ficha que nos ocupa corresponde a la versión cuantizada en GGUF publicada por bartowski, generada con llama.cpp (release b13560) y con calibración imatrix, lo que permite ejecutar el modelo en hardware de consumo y en entornos de despliegue ligero como llama.cpp, Ollama o LM Studio. El repositorio ocupa 379,6 GB e incluye múltiples niveles de cuantización desde bf16 hasta Q3/IQ3.

Su relevancia actual radica en que combina un tamaño de 30B con activación dispersa MoE, modo de razonamiento opcional y soporte de tool calling mediante formato XML estructurado, lo que lo hace apto para agentes de código y flujos multi-paso en máquinas con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (detalle de capas no disponible) |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (según nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_1, Q3_K_L, Q3_K_M, IQ3_M, IQ3_XS (y otras en el repo) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (cuantizado con llama.cpp b13560 + imatrix) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con aproximadamente 31,6B de parámetros totales y del orden de 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. La model card indica que es un post-entrenamiento del base Nemotron-3 Nano 30B-A3B, especializado en razonamiento, uso de herramientas y programación agéntica, con un modo de razonamiento conmutable (etiquetas think en el formato de prompt).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se emplearon técnicas concretas de RLHF, DPO u otras. La model card indica explícitamente que no usa decodificación especulativa ("Speculative decoding: no"). La cuantización se realizó con llama.cpp release b13560 usando calibración imatrix, lo que mejora la fidelidad de las cuantizaciones de baja precisión.

## Capacidades

- Generación de texto solo texto (input support: text), sin soporte de visión ni audio.
- Razonamiento con modo conmutable: el formato de prompt admite etiquetas think para activar la cadena de razonamiento.
- Uso de herramientas (tool calling / function calling) mediante un formato XML estructurado con etiquetas tool_call, function y parameter.
- Programación agéntica y flujos multi-paso orientados a tareas de código.
- Conversación multi-turno con formato de chat basado en etiquetas im_start / im_end.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatible con endpoints (tag endpoints_compatible) para despliegue como API.

## Casos de uso

- Agentes de programación en local: el modelo puede integrarse en asistentes de código que ejecutan llamadas a funciones (lectura de ficheros, ejecución de comandos) gracias a su soporte de tool calling en formato XML y su modo de razonamiento conmutable.
- Automatización de pipelines de CI/CD: con tool calling estructurado, el modelo puede decidir qué función invocar (por ejemplo, lanzar tests o consultar estado de un repositorio) y razonar antes de la llamada.
- Asistentes de razonamiento en estaciones de trabajo con VRAM limitada: al ser MoE con ~3B activos, la cuantización Q4_K_M (24,73 GB) permite ejecutarlo en GPUs de consumo de 24 GB o en configuraciones con offload a RAM.
- Chat multi-turno con formato de herramientas: atención al cliente o soporte técnico interno donde el modelo combina respuestas en lenguaje natural con llamadas a funciones internas.
- Evaluación e investigación de modelos MoE cuantizados: útil para estudiar el impacto de distintas cuantizaciones (Q3 a Q8) en tareas de razonamiento y código.
- Despliegue en entornos sin GPU dedicada: mediante llama.cpp u Ollama en CPU con cuantizaciones Q3/IQ3 (en torno a 19 GB), aunque con latencia mayor.
- Generación de código asistida con razonamiento explícito: activando el modo think para tareas de depuración o diseño de algoritmos antes de emitir la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF):
  - bf16: 63,18 GB.
  - Q8_0: 33,59 GB.
  - Q6_K: 33,55 GB.
  - Q5_K_M: 26,21 GB.
  - Q4_K_M: 24,73 GB (opción recomendada por el autor para equilibrio tamaño/calidad).
  - Q4_K_S: 22,45 GB.
  - Q3_K_L / IQ3_M / Q3_K_M / IQ3_XS: en torno a 19-19,5 GB.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, Q4_K_M encaja en GPUs de 24 GB (RTX 3090, RTX 4090) y Q8_0/Q6_K requieren 40-48 GB (A100 40GB, A6000, H100). Las cuantizaciones Q3/IQ3 pueden caber en GPUs de 24 GB con margen o en configuraciones con offload.
- Cabe en consumer GPU: sí, en RTX 3090/4090 con Q4_K_M o inferiores; en GPUs de 16 GB solo con cuantizaciones muy agresivas y offload parcial.
- Opciones de despliegue: llama.cpp (release b13560 o superior), Ollama, LM Studio, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el propio modelo base Nemotron-3 Nano 30B-A3B (NVIDIA) es el punto de partida del post-entrenamiento, y esta versión GGUF de bartowski es una cuantización del mismo.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (GGUF, bartowski) | ~31,6B totales / ~3B activos | No disponible | OpenMDW 1.1 | GGUF | Cuantización imatrix de llama.cpp |
| Nemotron-3 Nano 30B-A3B (base) | ~30B (A3B) | No disponible | No disponible | No disponible | Modelo base del post-entrenamiento |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de lenguaje; no se han publicado evaluaciones específicas en la información disponible.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; el modelo es solo texto.
- Restricciones de licencia: licencia OpenMDW 1.1 (openmdw-1.1); deben revisarse los términos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- Caveats para producción: el modelo no usa decodificación especulativa; las cuantizaciones Q3/IQ3 degradan la calidad; el formato de tool calling exige respetar estrictamente el esquema XML indicado en la model card; el repositorio es muy grande (379,6 GB) y conviene descargar solo el fichero de cuantización deseado.
- La model card incluye una nota "(AI generated)" sobre la descripción del modelo, lo que conviene tener en cuenta respecto a la fiabilidad de esa descripción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- llama.cpp (release b13560): https://github.com/ggml-org/llama.cpp/releases/tag/b13560
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
- Fichero Q4_K_M recomendado: https://huggingface.co/bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF/blob/main/Nemotron-Labs-Cascade-3-30B-A3B-Q4_K_M.gguf
