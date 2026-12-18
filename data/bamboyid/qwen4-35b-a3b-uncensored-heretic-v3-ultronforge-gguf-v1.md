# Bamboyid/Qwen4-35B-A3B-Uncensored-Heretic-v3-UltronForge-GGUF-v1

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-UltronForge-GGUF-v1 es una cuantizacion en formato GGUF del checkpoint `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`, publicado por el usuario Bamboyid y generada con la herramienta UltronForge v5.0.0. El nombre indica una arquitectura de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token, derivada de la familia Qwen4 y con ajuste "uncensored" (sin filtros de rechazo). El repositorio contiene un unico artefacto GGUF de precision mixta de 28,39 GB, disenado para su uso en Ollama, LM Studio y llama.cpp.

La relevancia de esta ficha es limitada pero practica: se trata de una cuantizacion de terceros, no de un modelo original, y el repositorio no incluye informacion sobre licencia, idiomas soportados, datos de entrenamiento ni resultados de benchmarks verificables. Los metadatos del Hub indican 56.376.690.560 parametros de pesos completos, un dato que no concuerda con la denominacion "35B-A3B" del nombre del modelo, por lo que debe tratarse con cautela.

El modelo esta pensado para inferencia local en texto generativo conversacional, con soporte de etiquetas think segun la nomenclatura habitual de la familia Qwen, aunque la model card no lo detalla de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida del nombre "35B-A3B"; no confirmada en la model card |
| Parametros totales | 35.000 millones segun el nombre; 56.376.690.560 segun metadatos del Hub (dato contradictorio) |
| Parametros activos | 3.000 millones (inferido de "A3B"); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precision mixta `ULTRON_GGUF_DYNAMIC` a 4,384 bpw (base IQ4_XS); embeddings y salida en Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (un unico archivo de 28,39 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base mas alla de lo que se deduce del nombre: un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos. La cuantizacion se realizo con UltronForge v5.0.0 en modo `native`, con preservacion de MTP (multi-token prediction), transformacion previa `offline_fusable` y una asignacion KL-Knapsack de 4,384 bits por peso sobre una base IQ4_XS. La telemetria de compresion menciona 41 tripletes 2D SwiGLU y 41 bancos MoE 3D con un ratio de dispersion de columnas de 1,122x.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre el proceso de "uncensoring" aplicado al modelo base `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`. Tampoco se documenta ninguna innovacion tecnica adicional aparte del pipeline de cuantizacion.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno.
- Razonamiento y cadenas de pensamiento, presumiblemente mediante etiquetas think, aunque no se documenta explicitamente.
- Generacion de codigo y matematicas: capacidad esperable en la familia Qwen, no verificada en este repositorio.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: el archivo GGUF de 28,39 GB cabe en GPUs con 32 GB o mas de VRAM (RTX 5090, A6000) o en configuraciones con descarga parcial a CPU mediante llama.cpp u Ollama.
- Prototipado de asistentes conversacionales sin restricciones de contenido: el ajuste "uncensored" permite explorar respuestas sin rechazos en entornos de investigacion controlados, siempre que se asuma la responsabilidad legal y etica del uso.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un comando `ultronforge eval-hf` para reproducir benchmarks, util para medir la perdida de calidad frente al checkpoint original.
- Despliegue con Ollama en un solo comando: `ollama run hf.co/Bamboyid/Qwen4-35B-A3B-Uncensored-Heretic-v3-UltronForge-GGUF-v1` facilita pruebas rapidas en local.
- Integracion en pipelines de generacion de texto por lotes con llama-cli, aprovechando la naturaleza MoE para reducir el coste computacional por token.
- Experimentacion academica sobre alineacion y censura en modelos abiertos, comparando el comportamiento del modelo "uncensored" con su contraparte alineada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de "measured benchmark scores and raw audit logs" en `ultron_manifest.json`, pero no se incluyen valores numericos en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia completa: aproximadamente 28,4 GB para el archivo GGUF, mas overhead de contexto (entre 1 y 4 GB adicionales segun longitud de contexto).
- GPU recomendadas: A6000 (48 GB), RTX 5090 (32 GB), H100 o A100 para despliegues con contexto largo o lotes grandes.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) y en configuraciones dual-GPU; en GPUs de 24 GB (RTX 4090) requiere descarga parcial a CPU.
- Opciones de despliegue: Ollama, LM Studio y llama.cpp, segun la model card. No se menciona soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v3-UltronForge-GGUF-v1 | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | GGUF en HF |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 (base) | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | checkpoint original en HF |
| Qwen3-30B-A3B (referencia de familia) | 30B totales / 3B activos | 32K-128K segun variante | Apache 2.0 en versiones oficiales | safetensors y GGUF |

La comparativa con modelos oficiales de la familia Qwen es aproximada, ya que la model card no confirma la arquitectura ni el contexto. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina o reduce los filtros de seguridad del modelo base, lo que incrementa el riesgo de generar contenido danino, ilegal o sesgado. No es apto para produccion sin moderacion adicional.
- La licencia no esta declarada en el repositorio, por lo que el uso comercial es incierto y debe consultarse con el autor del modelo base.
- Los metadatos del Hub (56.376.690.560 parametros) contradicen el nombre del modelo (35B-A3B); la arquitectura real no esta verificada.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- La cuantizacion a 4,384 bpw introduce perdida de calidad frente al checkpoint original, no cuantificada en el repositorio.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por la comunidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de benchmarks publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bamboyid/Qwen4-35B-A3B-Uncensored-Heretic-v3-UltronForge-GGUF-v1
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
