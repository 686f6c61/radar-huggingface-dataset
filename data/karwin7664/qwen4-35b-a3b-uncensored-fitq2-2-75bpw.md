# karwin7664/Qwen4-35B-A3B-Uncensored-FITQ2-2.75bpw

## Resumen

Qwen4-35B-A3B-Uncensored-FITQ2-2.75bpw es un checkpoint cuantizado del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin censura de la familia Qwen4 de arquitectura MoE (35B parametros totales, 3B activos segun la nomenclatura del modelo base). Lo publica el usuario karwin7664 en Hugging Face con licencia Apache-2.0, y su proposito principal es reducir el peso en disco y en VRAM para poder ejecutar un MoE de 35B en GPUs de 16 GB combinadas con 48-64 GB de RAM de host.

La cuantizacion emplea el formato FITQ 2.0 (trellis quantization) desarrollado por Morrowmake/fitq, con un bitrate efectivo de 2,75 bpw y verificacion de identidad frente al modelo BF16 original. El autor reporta una reduccion del 5,78% en KL de validacion tras aplicar el proceso de "healing" de escalas de fila, con un KL medio de 0,05324 y una concordancia top-1 del 93,25% sobre 94.347 tokens evaluados.

Es relevante por dos motivos: la propia tecnica de cuantizacion FITQ 2.0 es poco comun (trellis en lugar de cuantizacion escalar o QAT clasico) y porque permite despliegue local de un modelo MoE multimodal (pipeline image-text-to-text) en hardware de consumo. La arquitectura base es un transformer MoE del ecosistema Qwen4, aunque los detalles de entrenamiento del modelo original no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`, familia Qwen4) |
| Parametros totales | 24.603.952.776 (metadatos Hub); 35B nominales en el nombre del modelo |
| Parametros activos | No disponible con precision; aproximadamente 3B segun la nomenclatura A3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 (trellis), bitrate efectivo 2,75 bpw; componentes en fq6 para vision y MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (17 shards, FITQ 2.0 / `fitq` v2.0.1) |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 derivado de OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez parte de la arquitectura Qwen4-35B-A3B con capas de mezcla de expertos. La nomenclatura A3B indica unos 3B parametros activos por token sobre un total nominal de 35B, aunque los metadatos del Hub reportan 24.603.952.776 parametros de pesos completos. El repo ocupa 54,7 GB en disco, coherente con el esquema descrito por el autor: 11,84 GiB de pesos de texto en GPU, 0,32 GiB de vision en fq6, 0,61 GiB de MTP en fq6 (12,77 GiB totales en GPU) y una tabla Engram en BF16 sin perdida de 38,15 GiB en RAM (50,94 GiB totales en disco).

La cuantizacion se realizo con `fitq` v2.0.1 mediante redondeo trellis de doble cara (`H_out`) y una comprobacion de sanacion de escalas de fila (`--heal`). El autor documenta que este proceso redujo la KL de validacion un 5,78% (de 0,07598 a 0,07158 en el paso 60, alpha=1.0), con un KL medio final de 0,05324, KL macro de dominio de 0,05084, concordancia top-1 del 93,25% y top-5 del 99,62% sobre 94.347 tokens puntuados. No consta informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO o decodificacion especulativa), salvo que es un fine-tune sin censura del Qwen4-35B-A3B original.

## Capacidades

- Generacion de texto y razonamiento en un transformer MoE multimodal (pipeline image-text-to-text).
- Procesamiento de imagenes y texto combinados: el pipeline declarado es image-text-to-text y existe un modulo de vision cuantizado en fq6.
- Modo de prediccion multi-token (MTP) segun la mencion del autor a un componente MTP en fq6, posiblemente orientado a decodificacion especulativa.
- Variante "uncensored": la model card base indica un fine-tune sin las restricciones de seguridad habituales del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Capacidad de "thinking mode": no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de 16 GB: el checkpoint esta disenado explicitamente para GPUs con 16 GB de VRAM y 48-64 GB de RAM de host, lo que permite ejecutar un MoE de 35B en equipos de consumo o estaciones de trabajo sin GPU de datacenter.
- Investigacion en cuantizacion trellis: util para estudiar el impacto de FITQ 2.0 frente a cuantizaciones escalares o QAT, comparando KL, concordancia top-1/top-5 y calidad percibida sobre el modelo BF16.
- Evaluacion de modelos sin censura: escenarios de investigacion sobre seguridad, jailbreaks y comportamiento de modelos sin filtros, donde interesa comparar respuestas del modelo uncensored frente a la version alineada.
- Prototipado multimodal: tareas de image-text-to-text (descripcion de imagenes, preguntas sobre imagenes) en entornos de desarrollo con presupuesto de VRAM reducido.
- Inferencia con decodificacion MTP: aplicaciones donde la latencia importa y el componente MTP puede acelerar la generacion mediante decodificacion especulativa.
- Evaluacion comparativa de motores de inferencia: el checkpoint declara compatibilidad futura con CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed), lo que permite medir rendimiento en distintas generaciones de GPU NVIDIA.
- Experimentacion con el ecosistema FITQ: verificacion de checkpoints, evaluacion de referencia y uso de las herramientas de Morrowmake/fitq `v2.0.1`, ya disponibles hoy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si reporta metricas de cuantizacion frente al BF16 original:

| Metrica | Valor |
|---|---|
| KL medio | 0,05324 |
| KL macro de dominio | 0,05084 |
| Concordancia top-1 | 93,25% |
| Concordancia top-5 | 99,62% |
| Tokens evaluados | 94.347 |
| Reduccion de KL tras `+0 B` healing | 5,78% (0,07598 a 0,07158, paso 60, alpha=1.0) |

Estos datos miden la fidelidad de la cuantizacion frente al modelo original, no la calidad absoluta del modelo en tareas downstream.

## Requisitos de hardware

- VRAM estimada en GPU: 12,77 GiB segun el autor (11,84 GiB de pesos de texto + 0,32 GiB de vision fq6 + 0,61 GiB de MTP fq6). El objetivo declarado es una GPU de 16 GB.
- RAM de host adicional: 38,15 GiB para la tabla Engram en BF16 con `--table exact` (50,94 GiB totales en disco). Se recomienda un equipo con 48-64 GB o mas de RAM.
- GPUs recomendadas: cualquier GPU NVIDIA soportada por CUDAXceed (`sm_61..sm_121a`), incluyendo Volta (V100, Titan V), Turing (T4, 2080 Ti), Ampere (A100, RTX 30), Ada Lovelace (RTX 40, L40S) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark).
- En GPU de consumo: si cabe, dado el requisito de 16 GB, en tarjetas como RTX 4080/4090 (16-24 GB) siempre que el resto de pesos quepa en RAM del sistema.
- Opciones de despliegue: el motor nativo de FITQ 2.0 es CUDAXceed y sus forks por arquitectura, con soporte nativo previsto en `v1.1`. Las herramientas de verificacion y evaluacion estan disponibles en Morrowmake/fitq `v2.0.1`. No consta soporte directo para llama.cpp, vLLM, Ollama o TGI, dado el formato trellis propietario.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FITQ2-2.75bpw | 24.6B en Hub / 35B nominales, MoE | No disponible | Sin benchmarks publicados; KL 0,05324 frente a BF16 | Apache-2.0 | Hugging Face, con motor FITQ 2.0 en desarrollo (`v1.1`) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (MoE) | No disponible | Modelo de referencia BF16 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (familia base Qwen4) | 35B (MoE) | No disponible | No disponible en esta ficha | No disponible | Hugging Face |

La comparativa se limita al modelo base del que deriva, ya que no hay otros checkpoints FITQ 2.0 de un MoE de 35B identificados en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una variante "uncensored": previsiblemente carece de los filtros de seguridad del Qwen4 original, lo que implica riesgos de generar contenido inapropiado o danoso en produccion. Requiere mitigaciones propias.
- Riesgo de alucinacion inherente a cualquier LLM y adicional por la cuantizacion a 2,75 bpw, aunque el autor reporta alta concordancia (93,25% top-1, 99,62% top-5) frente al BF16.
- El formato FITQ 2.0 no tiene todavia motor de inferencia estable en produccion: el soporte nativo en CUDAXceed `v1.1` esta en desarrollo, por lo que la ejecucion hoy depende de herramientas de evaluacion mas que de despliegue productivo.
- Requiere RAM de host elevada (38,15 GiB solo para la tabla Engram) ademas de los 16 GB de VRAM, lo que restringe el hardware a estaciones con 48-64 GB de RAM.
- Idiomas soportados no documentados en el Hub; no se puede asumir buen rendimiento fuera de los idiomas del modelo base sin verificacion.
- Contexto maximo no documentado en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el fichero LICENSE del modelo base (ya preservado en el repo), y el uso comercial de una variante sin censura conlleva responsabilidad legal y reputacional del desplegador.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: es un checkpoint muy reciente (creado el 2026-12-27) sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-Uncensored-FITQ2-2.75bpw
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio CUDAXceed (motor FITQ 2.0): https://github.com/wjsghk7664/CUDAXceed
- Simulador GPU y configuracion interactiva: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed , https://github.com/wjsghk7664/TuringXceed , https://github.com/wjsghk7664/AmpereXceed , https://github.com/wjsghk7664/AdaXceed , https://github.com/wjsghk7664/BlackwellXceed
- Herramientas FITQ (Morrowmake/fitq): https://github.com/Morrowmake/fitq
- X del proyecto: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
