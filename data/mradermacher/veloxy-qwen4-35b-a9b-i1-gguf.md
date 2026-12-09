# mradermacher/Veloxy-Qwen4-35B-A9B-i1-GGUF

## Resumen

Veloxy-Qwen4-35B-A9B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base Veloxy-Qwen4-35B-A9B, publicado por el usuario zveloxy. Por la nomenclatura del identificador (35B de parametros totales y A9B de parametros activos), el modelo base presenta una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 000 millones de parametros totales y unos 9000 millones activos por token, lo que lo situa en la gama de modelos de razonamiento eficientes en inferencia.

Este repositorio no contiene el modelo original, sino sus versiones cuantizadas con tecnicas de imatrix y quantize_version 2, orientadas a reducir el peso en disco y la VRAM necesaria para ejecutarlo en hardware de consumo mediante llama.cpp y derivados. La disponibilidad de hasta 24 variantes de cuantizacion (desde IQ1_S hasta Q6_K) permite ajustar el equilibrio entre calidad y requisitos de memoria.

La informacion publica disponible es muy limitada: no se detallan la licencia, los idiomas soportados, la longitud de contexto ni los datos de entrenamiento del modelo base. Esta ficha se limita a documentar lo observable en el repositorio y marca explicitamente como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida de la nomenclatura 35B-A9B; detalles no disponibles |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | 9B (segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones de un modelo base en safetensors, presumiblemente) |

## Arquitectura y entrenamiento

El identificador 35B-A9B indica una arquitectura de mezcla de expertos con 35 000 millones de parametros totales y aproximadamente 9000 millones activos por token, un patron habitual en modelos MoE disenados para reducir el coste computacional de inferencia manteniendo una capacidad de parametros elevada. No se dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento, la dimension de las capas ni el tipo de atencion empleado.

Respecto al entrenamiento, no hay datos publicos sobre el volumen de tokens, la composicion del dataset, el uso de RLHF o DPO ni las innovaciones tecnicas del modelo base. Las cuantizaciones de este repositorio se han generado con imatrix (matriz de importancia) y la version 2 del pipeline de cuantizacion de llama.cpp, lo que suele mejorar la calidad de las cuantizaciones de baja precision, especialmente en los rangos IQ. No se ha publicado informacion sobre decodificacion especulativa ni sobre optimizaciones de atencion.

## Capacidades

- Generacion de texto y razonamiento: capacidades esperables en un modelo de la familia Qwen4, aunque no verificadas en la informacion disponible.
- Generacion de codigo y matematicas: no confirmado por el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local: al estar en formato GGUF, es compatible con llama.cpp, Ollama y otros runners que soportan este formato.

## Casos de uso

- Inferencia local en estaciones de trabajo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar un modelo MoE de 35B totales en GPUs de consumo con 24 GB de VRAM, aprovechando que solo se activan unos 9B parametros por token.
- Despliegue en servidores con llama.cpp: el formato GGUF y la variedad de cuantizaciones facilitan servir el modelo con llama-server en entornos sin GPUs de datacenter.
- Prototipado de agentes: si el modelo base soporta tool calling (no confirmado), las versiones Q4 o Q5 serian adecuadas para pruebas de pipelines de agentes en local antes de escalar a infraestructura mayor.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes, lo que permite medir la degradacion de calidad entre IQ1_S y Q6_K para un mismo modelo base.
- Uso en equipos con VRAM limitada: las variantes IQ2 e IQ3 reducen el peso lo suficiente para GPUs de 8-12 GB, a costa de una perdida de calidad no cuantificada.
- Fine-tuning ligero o experimentacion: las versiones Q6_K o Q5_K_M conservan mas fidelidad respecto al modelo original y sirven como referencia para estudiar el comportamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y suponiendo 35B totales):
  - IQ1_S / IQ1_M: en torno a 7-9 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: en torno a 9-12 GB.
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M / Q3_K_S / Q3_K_M / Q3_K_L: en torno a 13-16 GB.
  - IQ4_XS / IQ4_NL / Q4_0 / Q4_1 / Q4_K_S / Q4_K_M: en torno a 18-22 GB.
  - Q5_K_S / Q5_K_M: en torno a 23-26 GB.
  - Q6_K: en torno a 28-30 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4 y Q5; RTX 3090 (24 GB) para Q4; A100 40 GB o H100 para Q6_K y despliegues con contexto largo; GPUs de 8-12 GB (RTX 3060, RTX 4060 Ti) solo para cuantizaciones IQ2 e IQ3.
- Cabe en GPU de consumo: si, en las cuantizaciones Q4 y Q5 con 24 GB, y en IQ2/IQ3 con 8-12 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; al ser MoE con 9B activos, el throughput por token deberia ser superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Veloxy-Qwen4-35B-A9B (este) | 35B | 9B | no disponible | no disponible | GGUF |
| Qwen2.5-32B-Instruct | 32B | 32B (denso) | 32k | Apache 2.0 (Qwen2.5) | safetensors, GGUF |
| Qwen3-30B-A3B | 30B | 3B | 32k-128k (segun variante) | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46B | 12B | 32k | Apache 2.0 | safetensors, GGUF |

La comparativa es orientativa: no hay datos publicados del modelo base de Veloxy que permitan contrastar rendimiento, contexto o licencia con estas alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar el repositorio del modelo base antes de usarlo en produccion.
- Idiomas no confirmados: no hay informacion sobre el soporte multilingue real.
- Contexto desconocido: se desconoce la ventana de contexto del modelo base, lo que impide planificar casos de uso con documentos largos.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Cuantizaciones de muy baja precision (IQ1, IQ2): pueden degradar de forma notable la calidad y la coherencia; no se han publicado mediciones de perplejidad para estas variantes.
- Modelo base de origen no verificado: el autor del modelo base (zveloxy) no es un laboratorio conocido; la procedencia de los pesos y los datos de entrenamiento no estan documentados.
- Sesgos: no disponibles; sin informacion sobre el dataset de entrenamiento no se pueden evaluar.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Veloxy-Qwen4-35B-A9B-i1-GGUF
- Modelo base: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A9B
