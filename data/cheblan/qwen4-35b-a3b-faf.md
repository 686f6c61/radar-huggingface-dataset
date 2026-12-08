# Cheblan/Qwen4-35B-A3B-faf

## Resumen

Qwen4-35B-A3B-faf es una cuantización precompilada del modelo Qwen4-35B-A3B de Qwen Team, publicada por el usuario Cheblan bajo el identificador `Cheblan/Qwen4-35B-A3B-faf`. Se distribuye en el formato binario propietario `.faf` v5, disenado especificamente para el motor de inferencia fastasfuck sobre memoria unificada de AMD Strix Halo (arquitectura gfx1151, RDNA3.5). No es un modelo nuevo, sino una version optimizada en precision mixta del modelo base, orientada a maximizar el rendimiento en hardware AMD de consumo con memoria unificada.

El modelo base es un Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, con 40 capas hibridas (30 GDN y 10 QSA), 256 expertos enrutados con top-8 mas un experto compartido, y una ventana de contexto nativa de 1M de tokens. La release `P02_SweetSpot` aqui publicada combina GPTQ con ActOrder de 258.048 tokens en FP64, LDLQ por bloques de 16 y trellis Hadamard QTIP (`ht4`) para las proyecciones de atencion completa, seleccionada como optimo de Pareto entre 326.592 combinaciones de capa/precision evaluadas sobre gfx1151.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion extrema orientada a hardware concreto: el autor reporta un KLD medio de 0.035250, un prefill de 3.038-3.253 tok/s en contextos de 16k a 128k y una decodificacion greedy de 109,24 tok/s, con un peso total de 24,03 GiB. Es, por tanto, un artefacto de despliegue mas que un modelo de proposito general, y su uso esta fuertemente condicionado por el motor y la plataforma para los que fue construido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 GDN + 10 QSA), 256 expertos enrutados top-8 + 1 experto compartido, `mtp.layers.0` |
| Parametros totales | 35B (aproximado, segun denominacion del modelo base) |
| Parametros activos | ~3B (segun denominacion del modelo base) |
| Longitud de contexto | 1M tokens nativos (modelo base) |
| Tipos de cuantizacion | Mixta: GPTQ Q5_G64 y Q6_G64 (ActOrder, FP64, `static_groups=True`), HT4 (Block-16 LDLQ + QTIP Hadamard trellis, 4.0 bpw), Q8_G64, bf16 en embeddings |
| Idiomas soportados | no disponible (la model card no los detalla; el corpus de calibracion incluye dominios en ingles, ruso y multilingue CJK) |
| Licencia | apache-2.0 |
| Formato de pesos | `.faf` v5 (formato binario propietario del motor fastasfuck); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida con 40 capas: 30 capas GDN (probablemente variantes de atencion lineal o state-space) y 10 capas de atencion completa QSA. El enrutamiento usa 256 expertos con top-8 mas un experto compartido, y dispone de una capa de multi-token prediction (`mtp.layers.0`) que habilita decodificacion especulativa. La ventana de contexto nativa es de 1M de tokens.

Esta release concreta no reentrena el modelo: aplica un pipeline de cuantizacion post-entrenamiento sobre los pesos de Qwen Team. El proceso incluye calibracion con un corpus de 258.048 tokens en 8 dominios (codigo SWE-bench, agentico con herramientas, matematicas STEM, prosa inglesa, ruso, dialogo de ficcion, multilingue CJK y datos estructurados), acumulacion estricta de hessianos en FP64 con resolucion de Cholesky, y shrinkage empirico bayesiano normalizado para `exp_down` sobre los 256 expertos. Las proyecciones de atencion completa se cuantizan con LDLQ por bloques de 16 y trellis Hadamard QTIP a 4.0 bpw, mientras que los expertos enrutados y las capas GDN usan GPTQ Q5/Q6 con grupos estaticos. La release del 7 de diciembre de 2026 incorpora los pesos MTP actualizados de Qwen Team, mejorando la decodificacion en solitario un 15,4 % (greedy) y un 14,6 % (muestreo a T=0.6).

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M de tokens.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), segun la metadata del repositorio.
- Capacidades agenticas: la model card etiqueta el modelo como `agentic` y el corpus de calibracion incluye un dominio `agentic_think_tools`.
- Soporte de tool calling / function calling inferido de la etiqueta `agentic` y del dominio de calibracion, aunque la model card no detalla el esquema.
- Decodificacion especulativa mediante pesos MTP (`mtp.layers.0`), con ganancias reportadas de throughput en decodificacion.
- Capacidades multilingues parciales: el corpus de calibracion incluye ruso y CJK, pero no se especifica la cobertura oficial de idiomas.
- Modo de razonamiento: la model card menciona etiquetas think en el dominio de calibracion `agentic_think_tools`, sin detallar su comportamiento.

## Casos de uso

- Despliegue en estaciones AMD Strix Halo: el artefacto esta optimizado para gfx1151 con 128 GB de LPDDR5X-8533 unificada, por lo que encaja en equipos Ryzen AI Max+ 395 para inferencia local de un MoE de 35B con contexto largo.
- Asistentes de codigo en local: con 1M de tokens de contexto y calibracion que incluye SWE-bench, puede mantener repositorios completos en ventana para tareas de refactorizacion y revision, siempre que se use el motor fastasfuck.
- Agentes con herramientas: la etiqueta `agentic` y el dominio `agentic_think_tools` sugieren uso en pipelines de razonamiento multi-paso con llamadas a funciones, aunque el soporte exacto debe validarse en el motor.
- Procesamiento de documentos largos multimodal: al declararse `image-text-to-text`, podria emplearse en extraccion y resumen de documentos con imagenes y texto extenso, sujeto a verificacion del soporte real de vision en el formato `.faf`.
- Analisis de corpus multilingues: la calibracion incluye ruso y CJK, lo que permite abordar tareas de traduccion o resumen en esos idiomas con cautela sobre la calidad fuera de los dominios calibrados.
- Servicio de chat de baja latencia en hardware de consumo: con 109,24 tok/s en greedy y 3.038-3.253 tok/s de prefill, es viable para atencion al cliente o asistentes interactivos en una unica maquina.
- Experimentacion en cuantizacion: el repositorio incluye scripts y telemetria de calibracion, util para investigadores que estudien tecnicas GPTQ, LDLQ y QTIP sobre MoE.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento del propio artefacto, no de calidad en benchmarks academicos estandar.

| Metrica | Valor reportado |
|---|---|
| KLD medio | 0.035250 |
| KLD p95 (cola) | -16,0 % respecto a la release anterior |
| Top-1 agreement | 95,02 % |
| Top-5 agreement | 99,83 % |
| Prefill (16k-128k contexto) | 3.038-3.253 tok/s |
| Decodificacion greedy (T=0.0) | 109,24 tok/s |
| Decodificacion muestreada (T=0.6) | 110,60 tok/s |
| Tamano de pesos | 24,03 GiB (25.800.142.848 B) |
| Identidad SHA-256 | 100,000 % bit-identity |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM/memoria: el artefacto pesa 24,03 GiB en disco; requiere al menos esa cantidad de memoria unificada o VRAM, mas overhead del motor. El hardware objetivo declarado es AMD Ryzen AI Max+ 395 con 128 GB de LPDDR5X-8533 unificada.
- GPU recomendadas: AMD Strix Halo (gfx1151, RDNA3.5) es la plataforma de referencia. No se documenta soporte para NVIDIA (A100, H100, RTX 4090) ni para otras GPU AMD.
- Cabe en GPU de consumo: si, en equipos con memoria unificada de 32 GB o superior dentro de la familia Strix Halo; no se confirma en GPU discretas de consumo.
- Opciones de despliegue: exclusivamente el motor fastasfuck (`FAF_PANEL16=1` para repacking Panel16). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 3.038-3.253 tok/s y decodificacion de 109,24-110,60 tok/s en la plataforma de referencia, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-faf (esta ficha) | 35B totales / ~3B activos | 1M | `.faf` v5 | apache-2.0 | AMD Strix Halo (gfx1151) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M | safetensors | apache-2.0 | Multiples (segun motor) |
| Otras cuantizaciones del mismo base | 35B totales / ~3B activos | 1M | GGUF / GPTQ / AWQ (segun autor) | apache-2.0 | Multiples |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo, ya que no se dispone de datos de benchmarks de calidad que permitan contrastar con alternativas de otros fabricantes. No disponible informacion sobre modelos comparables de otros desarrolladores evaluados en el mismo hardware.

## Limitaciones y advertencias

- Formato propietario: los pesos solo son utilizables con el motor fastasfuck; no hay conversion documentada a safetensors, GGUF ni otros formatos.
- Dependencia de hardware: optimizado para gfx1151 (Strix Halo); no se garantiza funcionamiento en otras GPU AMD ni NVIDIA.
- Calidad degradada respecto al modelo base: el KLD medio de 0.035250 y el 95,02 % de Top-1 implican divergencia respecto a la distribucion original, con riesgo de degradacion en tareas fuera de los dominios de calibracion.
- Idiomas no documentados: la model card no declara cobertura oficial de idiomas; el castellano no aparece en el corpus de calibracion.
- Riesgo de alucinacion: inherente a los modelos generativos y potencialmente amplificado por la cuantizacion mixta.
- Soporte de vision incierto: aunque la metadata declara `image-text-to-text`, la model card no detalla el pipeline multimodal ni su validacion.
- Tool calling no verificado: la etiqueta `agentic` no equivale a un esquema de function calling documentado y probado.
- Licencia apache-2.0 permite uso comercial, pero el formato `.faf` y el motor fastasfuck pueden tener sus propias condiciones que deben revisarse por separado.
- Modelo de fecha futura: creado el 2026-12-04, por lo que la informacion disponible puede cambiar con rapidez.

## Enlaces

- Hugging Face: https://huggingface.co/Cheblan/Qwen4-35B-A3B-faf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Repositorio del motor: https://github.com/Cheblan/fastasfuck
- Coleccion de cuantizaciones: https://huggingface.co/collections/Cheblan/fastasfuck-quantizations
