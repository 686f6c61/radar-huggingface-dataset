# 0xref/Qwen4-35B-A3B-FiskQ-GGUF

## Resumen

Qwen4-35B-A3B-FiskQ-GGUF es un conjunto de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.037.607.040 parámetros totales desarrollado por Qwen. Lo publica el usuario 0xref bajo el método de cuantización FiskQ V13, con el objetivo de ofrecer versiones comprimidas de baja pérdida que funcionen en GPUs de consumo y en llama.cpp sin necesidad de forks personalizados.

El repositorio incluye cuatro cuantizaciones de pesos (IQ4_XS, IQ3_S, IQ3_XXS e IQ2_S) que van de 18,80 GB a 13,40 GB, además de un proyector de visión BF16 sin pérdida (`mmproj`) para entrada de imágenes. La propuesta diferencial es una curva de compromiso tamaño-calidad mejor que las alternativas de Unsloth Dynamic 3.1 e ISTA en todos los tamaños publicados, medida con divergencia KL en seis dominios.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B con capacidades de imagen-texto en GPUs de 16 y 24 GB, con velocidades declaradas de aproximadamente 109-113 tok/s en GPU de 16 GB, y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer; etiquetas `qwen4_moe`, `moe` |
| Parametros totales | 35.037.607.040 |
| Parametros activos | 3B (inferido del sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de arranque usa `-c 32768`) |
| Tipos de cuantizacion | IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS (FiskQ V13); proyector de vision BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamanos de fichero por cuantizacion:

| Fichero | Tamano | Calidad declarada |
|---|---:|---|
| Qwen4-35B-A3B-IQ4_XS.gguf | 18,80 GB | Casi sin perdida (KL 0,0394; Top-1 92,8 %) |
| Qwen4-35B-A3B-IQ3_S.gguf | 16,60 GB | Alta calidad (KL 0,0533) |
| Qwen4-35B-A3B-IQ3_XXS.gguf | 15,15 GB | Punto dulce para 16 GB (KL 0,0681) |
| Qwen4-35B-A3B-IQ2_S.gguf | 13,40 GB | Ultracompacta (KL 0,1016) |
| mmproj-Qwen4-35B-A3B-BF16.gguf | 0,90 GB | Codificador de vision opcional |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos con 35.037.607.040 parámetros totales, según los metadatos del Hub. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada. Tampoco se especifica el mecanismo de atención ni innovaciones internas del modelo base.

La contribución del repositorio es la cuantización: FiskQ V13 produce GGUF estándar de llama.cpp, sin forks personalizados, y se acompaña de un fichero PLE BF16 obligatorio (`--ple Qwen4-35B-A3B-ngram-BF16.gguf`) que debe emparejarse con estas cuantizaciones, tal como ocurre con todos los GGUF del tronco Qwen4. El proyector de visión `mmproj` se ofrece en BF16 sin pérdida y se activa con `--mmproj`. El autor declara que el método está inspirado en ISTA-DASLab y que el código es abierto en GitHub.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Entrada de imagen y texto (`image-text-to-text`), mediante el proyector `mmproj` BF16.
- Razonamiento y matemáticas: el benchmark de cuantización evalúa dominios de matemáticas, código, chat y contexto largo, lo que indica que el modelo base está orientado a estas tareas.
- Generación de código: dominio evaluado explícitamente en la tabla de KL.
- Contexto largo: dominio `LongCtx` evaluado en el benchmark de cuantización.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes o modo de razonamiento explícito.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en llama-server con plantilla `--jinja` y una ventana configurable (el ejemplo usa 32.768 tokens), lo que permite mantener historial de cliente y documentación de soporte en el mismo contexto.
- Asistente de código en local: la cuantización IQ3_XXS (15,15 GB) cabe en una GPU de 16 GB y mantiene un KL de 0,0681 en el dominio de código, adecuada para autocompletado y revisión de parches en estaciones de trabajo sin acceso a la nube.
- Análisis de documentos con imágenes: con `--mmproj mmproj-Qwen4-35B-A3B-BF16.gguf` el modelo procesa capturas, diagramas o facturas escaneadas y devuelve texto estructurado, útil en pipelines de extracción de datos.
- Procesamiento de contexto largo en 24 GB: la variante IQ4_XS (18,80 GB) deja margen para KV cache amplia en una RTX 3090, 4090 o 5090, permitiendo resumir contratos o informes extensos con pérdida casi nula (KL 0,0394).
- Despliegue en Mac de 24 GB: las variantes IQ3_S e IQ4_XS están indicadas por el autor para Mac de 32 GB y 24 GB respectivamente, lo que facilita prototipado local en portátiles Apple.
- Evaluación de cuantizaciones en investigación: el repositorio publica `benchmarks.json` y `kl_summary.json` con KL por dominio, lo que permite reproducir la comparativa frente a Unsloth e ISTA en un pipeline de evaluación propio.
- Servidor de inferencia ligero: llama-server con `-ngl 99 -fa on` ofrece aproximadamente 109 tok/s en GPU de 16 GB con IQ3_XXS, suficiente para aplicaciones interactivas de un solo usuario o pocos concurrentes.

## Benchmarks y rendimiento

El autor publica una comparativa de divergencia KL (menor es mejor) y precisión Top-1 en seis dominios (FineWeb, WT2 OOD, Math, Code, Chat, LongCtx). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantizacion | Tamano | KL medio 6 dominios | Top-1 medio |
|---|---:|---:|---:|
| FiskQ V13 IQ4_XS | 18,80 GB | 0,03942 | 92,77 % |
| FiskQ V13 IQ3_S | 16,60 GB | 0,05332 | 91,75 % |
| Unsloth UD-IQ3_XXS | 16,72 GB | 0,05496 | 91,42 % |
| FiskQ V13 IQ3_XXS | 15,15 GB | 0,06807 | 90,66 % |
| ISTA GSQ+RCO IQ3_XXS | 15,05 GB | 0,09190 | 88,78 % |
| Unsloth UD-IQ2_M | 14,59 GB | 0,07754 | 89,84 % |
| FiskQ V13 IQ2_S | 13,40 GB | 0,10160 | 88,80 % |

Desglose por dominio de las cuantizaciones FiskQ V13:

| Cuantizacion | FineWeb KL | WT2 OOD KL | Math KL | Code KL | Chat KL | LongCtx KL |
|---|---:|---:|---:|---:|---:|---:|
| IQ4_XS | 0,03396 | 0,08370 | 0,02744 | 0,02543 | 0,02398 | 0,04200 |
| IQ3_S | 0,04451 | 0,11385 | 0,03692 | 0,03425 | 0,03179 | 0,05860 |
| IQ3_XXS | 0,04868 | 0,14055 | 0,04914 | 0,04677 | 0,04747 | 0,07583 |
| IQ2_S | 0,07349 | 0,21666 | 0,07493 | 0,06725 | 0,06669 | 0,11056 |

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): 13,40 GB (IQ2_S), 15,15 GB (IQ3_XXS), 16,60 GB (IQ3_S), 18,80 GB (IQ4_XS); añadir 0,90 GB si se usa el proyector de visión.
- GPU de 16 GB: RTX 4080, RTX 5070 Ti, RTX 5080; el autor indica IQ3_XXS como punto dulce y IQ2_S para contexto muy amplio.
- GPU de 24 GB: RTX 3090, RTX 4090, RTX 5090; IQ4_XS como opción casi sin pérdida e IQ3_S para más contexto.
- Mac: 24 GB para IQ3_S e IQ2_S; 32 GB para IQ4_XS.
- No se indica compatibilidad con A100 u H100 en la información disponible.
- Despliegue: llama.cpp (llama-server), con `-ngl 99 -fa on --jinja`; requiere el fichero PLE BF16 `Qwen4-35B-A3B-ngram-BF16.gguf` mediante `--ple`.
- Throughput declarado: aproximadamente 109 tok/s con IQ3_XXS en GPU de 16 GB y aproximadamente 113 tok/s con IQ2_S en GPU de 16 GB.
- Latencia no disponible.

## Comparativa con modelos similares

| Modelo / cuantizacion | Parametros | Contexto | KL medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B FiskQ IQ3_XXS | 35B totales (MoE) | No disponible | 0,06807 | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B Unsloth UD-IQ3_XXS | 35B totales (MoE) | No disponible | 0,05496 | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B ISTA GSQ+RCO IQ3_XXS | 35B totales (MoE) | No disponible | 0,09190 | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B Unsloth UD-IQ2_M | 35B totales (MoE) | No disponible | 0,07754 | Apache 2.0 | Hugging Face, GGUF |

La comparativa se limita a cuantizaciones del mismo modelo base, ya que la información proporcionada no incluye modelos de otros fabricantes con los que contrastar.

## Limitaciones y advertencias

- Las cuantizaciones de 2 y 3 bits introducen pérdida medible: IQ2_S presenta un KL medio de 0,1016 y un Top-1 de 88,80 %, con degradación especialmente marcada en WT2 OOD (0,21666) y LongCtx (0,11056).
- Requiere un build reciente de llama.cpp y el fichero PLE BF16 `Qwen4-35B-A3B-ngram-BF16.gguf`; sin él la inferencia no es correcta según el autor.
- La model card no documenta sesgos, riesgos de alucinación, idiomas soportados ni límites de contexto; deben evaluarse antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen/Qwen4-35B-A3B deben verificarse por separado.
- Los benchmarks publicados miden fidelidad de la cuantización frente al modelo original (KL y Top-1), no capacidad absoluta del modelo en tareas estándar.
- El repositorio ocupa 128,8 GB en total, por lo que descargar todas las variantes exige espacio considerable.
- El proyector de visión es opcional; sin `--mmproj` no hay entrada de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xref/Qwen4-35B-A3B-FiskQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Código FiskQ: https://github.com/daboisadasd/fiskq
- ISTA-DASLab (inspiración): https://huggingface.co/ISTA-DASLab
- Datos de benchmarks: `benchmarks.json` y `kl_summary.json` en el repositorio
