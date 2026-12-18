# 0xref/Qwen4-35B-A3B-FiskQ-GGUF

## Resumen

Qwen4-35B-A3B-FiskQ-GGUF es una coleccion de cuantizaciones GGUF de cuatro niveles (IQ4_XS, IQ3_S, IQ3_XXS e IQ2_S) del modelo base Qwen/Qwen4-35B-A3B, un modelo MoE (mixture of experts) de 35.037.607.040 parametros totales con 3B parametros activos por token. La publica el usuario 0xref bajo licencia Apache-2.0 y esta orientada a inferencia en GPU de consumo mediante llama.cpp y Strata.

El proyecto FiskQ (Fisher-Knapsack Quantization) es un pipeline de cuantizacion open source disenado para ejecutarse en una unica GPU de consumo con 16+ GB de VRAM en pocas horas, usando datasets publicos y codigo completamente abierto. Se presenta como una extension "domestica" del trabajo de ISTA-DASLab (GSQ+RCO) sobre cuantizacion GGUF de precision mixta con presupuesto restringido.

La relevancia practica es que permite ejecutar un modelo MoE de 35B en tarjetas de 16 GB (RTX 5070 Ti, 5080, 4080, 4070 Ti Super) con formatos GGML estandar, sin runtimes personalizados, y con el codigo de cuantizacion y evaluacion publicado bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | 35.037.607.040 (35,04B); tronco de 34,53B en 40 capas |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible (se evalua con ventana de 4.096 tokens en benchmarks) |
| Tipos de cuantizacion | IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS (formatos GGML estandar: IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Strata); proyector de vision opcional en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35,04B de parametros totales y 3B activos por token, distribuidos en un tronco de 40 capas (34,53B) mas una tabla de embeddings de tokens (`token_embd`) en BF16 de 1,02 GB, que llama.cpp mantiene en RAM del sistema. El pipeline FiskQ aplica asignacion de presupuesto de precision por tensor mediante un problema de mochila (knapsack) guiado por la Fisher information (KL-Fisher), descenso por coordenadas sobre superbloques GGML en CUDA y recuperacion KL sobre el vocabulario completo (248.320 tokens).

No se dispone de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La innovacion tecnica destacable del release es el propio pipeline de cuantizacion: FiskQ es independiente de la arquitectura y esta disenado para adaptarse a otros modelos MoE y densos conectando el pase de capas del modelo objetivo y el mapa de tensores GGUF. La evaluacion se realiza con divergencia KL sobre vocabulario completo (248.320 tokens) y acuerdo Top-1 frente al modelo BF16 en seis dominios: FineWeb, WikiText-2 ciego, matematicas disjuntas, codigo disjunto, chat de razonamiento causal y contexto largo de 4.096 tokens, con enrutado MoE en FP32 y tabla PLE BF16 identica para todos los modelos comparados.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: image-text-to-text).
- Capacidad multimodal de imagen a texto mediante el proyector de vision opcional `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,90 GB), que se activa con la opcion `--mmproj` de llama.cpp.
- Razonamiento y chat multi-turno (etiqueta `conversational`).
- Contexto largo: se evalua explicitamente con ventana de 4.096 tokens en el benchmark de LongCtx.
- Compatible con endpoints y con motores GGUF estandar (llama.cpp, Strata).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: con el tier IQ3_XXS (15,15 GB en GPU, 3,27 bpw) el modelo cabe en una RTX 5070 Ti, 5080, 4080 o 4070 Ti Super de 16 GB, lo que permite ejecutar un MoE de 35B en un PC de escritorio sin infraestructura de servidor.
- Asistente conversacional con contexto largo: la ventana evaluada de 4.096 tokens y el formato GGUF compatible con llama.cpp permiten mantener conversaciones multi-turno con historial extenso en entornos locales.
- Analisis de imagenes con el proyector de vision: cargando el `mmproj` BF16 junto con cualquiera de los cuatro tiers se habilita la entrada de imagenes para descripcion, extraccion de informacion o preguntas sobre documentos escaneados.
- Generacion de codigo asistida en local: el tier IQ4_XS (18,80 GB, 4,12 bpw) es el de mayor fidelidad del release y esta pensado para estaciones de trabajo con 24 GB de VRAM (RTX 3090, 4090, 5090 o Mac con 32+ GB), adecuado para autocompletado y refactorizacion sin enviar codigo a la nube.
- Razonamiento matematico y de chat: los benchmarks de Math KL y Chat KL muestran que el modelo conserva comportamiento de razonamiento incluso en cuantizaciones de 3,27 bpw, lo que lo hace util para tutoria o resolucion de problemas paso a paso en local.
- Investigacion sobre cuantizacion: el codigo de FiskQ publicado en `code/` bajo Apache-2.0 y las recetas por tensor en `allocations/` permiten reproducir el pipeline y adaptarlo a otros modelos MoE o densos, sirviendo como base para experimentos de precision mixta.
- Servidor de inferencia autoalojado: al usar formatos GGML estandar, los ficheros se pueden servir con llama.cpp o Strata en un endpoint interno compatible con clientes OpenAI-like, sin forks ni formatos propietarios.

## Benchmarks y rendimiento

Resultados de divergencia KL frente al modelo BF16 (menor es mejor) y acuerdo Top-1 (mayor es mejor), sobre seis dominios:

| Modelo | Tamano fichero | FineWeb KL | WT2 OOD KL | Math KL | Code KL | Chat KL | LongCtx 4K KL | Media 6 dominios KL | Top-1 medio | PPL WT2 (llama.cpp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FiskQ IQ4_XS | 18,80 GB | 0,04005 | 0,08973 | 0,03128 | 0,02748 | 0,02526 | 0,03157 | 0,04089 | 92,64% | 7,3815 ± 0,122 |
| FiskQ IQ3_S | 16,60 GB | 0,05512 | 0,12186 | 0,04125 | 0,04126 | 0,03381 | 0,04172 | 0,05583 | 91,49% | 7,3563 ± 0,122 |
| Unsloth UD-IQ3_XXS | 16,72 GB (17,22 GB) | 0,05293 | 0,10910 | 0,03976 | 0,03628 | 0,03076 | 0,06091 | 0,05496 | 91,26% | 7,2170 ± 0,117 |
| FiskQ IQ3_XXS | 15,15 GB | 0,07235 | 0,16416 | 0,05758 | 0,05513 | 0,05350 | 0,05700 | 0,07662 | no disponible | no disponible |

Notas de la metodologia publicada: todos los puntos se evaluaron en el mismo hardware y con los mismos splits ciegos; se uso la misma tabla PLE BF16 (`Qwen4-35B-A3B-ngram-BF16.gguf`) para todos los modelos, incluidos Unsloth y bartowski, y enrutado MoE en FP32 identico al de llama.cpp y Strata. El tamano y los bpw "en GPU" excluyen la tabla `token_embd` BF16 de 1,02 GB sobre el tronco de 34,53B. La tabla completa de la model card queda truncada en el material disponible, por lo que no se dispone de las filas restantes (tiers IQ2_S y baselines adicionales) ni de sus valores.

## Requisitos de hardware

- VRAM estimada segun tier (tamano en GPU, excluyendo 1,02 GB de embeddings en RAM):
  - IQ4_XS: 17,78 GB en GPU, fichero de 18,80 GB, 4,12 bpw. Recomendado: 24 GB de VRAM.
  - IQ3_S: 15,58 GB en GPU, fichero de 16,60 GB, 3,61 bpw. Recomendado: 20-24 GB, o 16 GB con offload ligero.
  - IQ3_XXS: 14,13 GB en GPU, fichero de 15,15 GB, 3,27 bpw. Recomendado: 16 GB de VRAM (punto dulce del release).
  - IQ2_S: 12,38 GB en GPU, fichero de 13,40 GB, 2,87 bpw. Recomendado: 16 GB con margen amplio de KV, o 12 GB con offload ligero.
  - Proyector de vision opcional: 0,90 GB en BF16.
- GPU objetivo citadas: RTX 3090, 4090 y 5090 (24 GB) para IQ4_XS; RTX 5070 Ti, 5080, 4080 y 4070 Ti Super (16 GB) para IQ3_XXS; Mac con 32+ GB para IQ4_XS.
- Cabe en GPU de consumo: si, desde 16 GB con IQ3_XXS o IQ2_S y desde 12 GB con offload ligero en IQ2_S.
- Opciones de despliegue: llama.cpp y Strata (formatos GGML estandar, sin formatos personalizados). La model card menciona compatibilidad directa con ambos motores; no se detallan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponible. Como referencia de calidad de inferencia se publica la perplejidad en WikiText-2 con llama.cpp (100 chunks): 7,3815 ± 0,122 para IQ4_XS y 7,3563 ± 0,122 para IQ3_S.
- El propio pipeline de cuantizacion FiskQ requiere una GPU de consumo de 16+ GB de VRAM y "unas pocas horas" para producir el release completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (media 6 dominios KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FiskQ-GGUF (IQ3_XXS) | 35,04B totales / 3B activos | no disponible | 0,07662 KL, Top-1 no disponible | Apache-2.0 | Hugging Face, 0 descargas, 1 like |
| Unsloth UD-IQ3_XXS (Qwen4-35B-A3B) | 35,04B totales / 3B activos | no disponible | 0,05496 KL, Top-1 91,26% | no disponible | Hugging Face (referenciado en la model card) |
| bartowski (Qwen4-35B-A3B, GGUF) | 35,04B totales / 3B activos | no disponible | no disponible (incluye PLE IQ4_NL de 11,5 GB en el mismo fichero) | no disponible | Hugging Face (referenciado en la model card) |
| FiskQ IQ4_XS | 35,04B totales / 3B activos | no disponible | 0,04089 KL, Top-1 92,64% | Apache-2.0 | Hugging Face |

La comparativa directa disponible es con las cuantizaciones publicas de Unsloth y bartowski del mismo modelo base, evaluadas con la misma metodologia. Unsloth UD-IQ3_XXS obtiene mejor KL medio (0,05496 frente a 0,07662) con un fichero ligeramente mayor (17,22 GB frente a 15,15 GB), mientras que FiskQ IQ3_XXS gana en el dominio de contexto largo (0,05700 frente a 0,06091). La model card senala que Unsloth y bartowski incluyen la capa MTP opcional 41 (`blk.40`, ~0,5-0,7 GB) y que bartowski embebe una tabla PLE `IQ4_NL` de 11,5 GB en el mismo fichero, por lo que la comparacion se hace sobre el tronco de 40 capas.

## Limitaciones y advertencias

- El modelo es una cuantizacion de terceros (0xref) sobre Qwen/Qwen4-35B-A3B; no es un release oficial de Qwen, y la calidad final depende del pipeline FiskQ, no del modelo original.
- La cuantizacion introduce perdida de fidelidad medible: la KL media sube de 0,04089 (IQ4_XS) a 0,07662 (IQ3_XXS), y el dominio WikiText-2 OOD es el mas penalizado (0,16416 en IQ3_XXS).
- El tier IQ2_S (2,87 bpw) no tiene resultados de benchmark en el material disponible; se desconoce su degradacion real.
- La tabla de benchmarks de la model card esta truncada en la informacion proporcionada; faltan filas de comparacion y los valores de Top-1 y PPL de algunos tiers.
- No hay datos sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los datasets empleados en la cuantizacion.
- El repo ocupa 80,0 GB en total por incluir los cuatro tiers; descargar solo el fichero necesario.
- La evaluacion se limita a 4.096 tokens de contexto; el rendimiento en ventanas mas largas no esta verificado.
- El release tiene 0 descargas y 1 like en el momento de la consulta: no hay evidencia de comunidad ni de validacion independiente.
- Los formatos GGML estandar garantizan compatibilidad con llama.cpp y Strata, pero no se documentan otras opciones de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xref/Qwen4-35B-A3B-FiskQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Trabajo de referencia ISTA-DASLab (GSQ+RCO): https://huggingface.co/ISTA-DASLab
- Codigo de cuantizacion y evaluacion: carpeta `code/` del repositorio (Apache-2.0)
- Recetas por tensor: carpeta `allocations/` del repositorio
- Checksums: `SHA256SUMS.txt` del repositorio
- Curva Pareto de calidad frente a tamano: `assets/pareto_curve.png` del repositorio
