# 0xref/MiniCPM5-15B-A2.5B-FiskQ-GGUF

## Resumen

MiniCPM5-15B-A2.5B-FiskQ-GGUF es una cuantizacion en formato GGUF del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario 0xref. Se trata de un modelo de tipo Mixture of Experts (MoE) con 15.002.556.640 parametros totales y 2.5B parametros activos, orientado a generacion de texto y razonamiento, con especial enfasis en matematicas de competicion. La cuantizacion utiliza el metodo FiskQ (Fisher-Knapsack Quantization), una extension del trabajo de ISTA-DASLab (GSQ+RCO), y se distribuye en una unica variante Q4_K de 9.12 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 15B en una GPU de 12 GB de VRAM con una perdida de fidelidad medida de 0.02218 de KL medio en cuatro dominios y un resultado de 96.67% en AIME 2025 (1-shot), frente al 97.3% reportado por OpenBMB para la version BF16 de 30 GB. El autor descarta deliberadamente cuantizaciones por debajo de 4 bits al detectar degradacion en tareas matematicas.

La licencia es Apache 2.0 y el formato de pesos es GGUF, compatible con llama.cpp y con el endpoint de Hugging Face. No se dispone de informacion sobre la longitud de contexto oficial del modelo base en los datos proporcionados, aunque el ejemplo de despliegue utiliza `-c 131072`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) dispersa, segun los tags del repositorio |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.5B |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-server usa 131072) |
| Tipos de cuantizacion | Q4_K (pure K-quant), ~4.86 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer de tipo Mixture of Experts con 15B parametros totales y 2.5B activos por token. La model card del cuantizador no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor destaca que el modelo tiene una "densidad de razonamiento extraordinaria por parametro", con resultados de nivel oro en matematicas de competicion (IMO/CMO), lo que sugiere un entrenamiento orientado a razonamiento y matematicas.

La innovacion tecnica de esta publicacion es el metodo de cuantizacion FiskQ (Fisher-Knapsack Quantization), una extension del trabajo GSQ+RCO de ISTA-DASLab. El codigo de cuantizacion es abierto (Apache 2.0) en github.com/daboisadasd/fiskq y esta disenado para ser adaptable a modelos MoE y densos, manteniendo compatibilidad con motores de inferencia estandar (sin forks personalizados). El autor indica que las cuantizaciones sub-4-bit (IQ3_XXS y menores) mostraban degradacion matematica notable, e incluso IQ4_XS (8.36 GB) perdia ~4 puntos en AIME 2025 respecto a BF16, por lo que solo se publica la variante Q4_K.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento matematico de competicion: 96.67% en AIME 2025 (1-shot) con Q4_K.
- Razonamiento con etiquetas think, segun el tag `reasoning` del repositorio.
- Codigo y matematicas: la evaluacion de KL incluye un dominio especifico Code+Math con 94.67% de acuerdo Top-1.
- Contexto largo: el ejemplo de despliegue configura 131072 tokens de contexto y la evaluacion incluye un dominio LongCtx con 93.30% de acuerdo Top-1.
- Compatibilidad con llama.cpp y llama-server, incluyendo `--jinja` para plantillas de chat.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible explicitamente, aunque el tag `reasoning` y el rendimiento en matematicas de competicion son indicativos.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Razonamiento matematico y resolucion de problemas de competicion: el modelo alcanza 96.67% en AIME 2025 con la cuantizacion Q4_K, lo que lo hace adecuado para tutoria matematica avanzada, generacion de soluciones paso a paso y verificacion de problemas olimpicos en entornos con GPU de 12 GB.
- Generacion de codigo asistida por razonamiento: el dominio Code+Math muestra un 94.67% de acuerdo Top-1 con BF16, por lo que puede usarse en asistentes de programacion que requieren razonamiento previo a la generacion de codigo, desplegado via llama-server con plantilla Jinja.
- Procesamiento de documentos largos: con la configuracion de 131072 tokens de contexto y el dominio LongCtx evaluado (93.30% Top-1), es apto para resumen y analisis de documentos extensos, contratos o informes en una sola pasada.
- Despliegue en estaciones de trabajo con GPU consumer: al caber en 12 GB de VRAM (RTX 3080 Ti, 4070, 5070) y alcanzar 177.3 tok/s, sirve para prototipado local de aplicaciones de razonamiento sin depender de la nube.
- Evaluacion y benchmarking de cuantizaciones: el repositorio incluye logs de evaluacion (bench_minicpm5_q4_k_s1_aime25.json, SHA256SUMS.txt, allocations/minicpm5_alloc_Q4_K.json) que permiten reproducir y comparar la fidelidad de la cuantizacion frente a BF16.
- Integracion en pipelines de inferencia estandar: al ser GGUF compatible con llama.cpp y con el endpoint de Hugging Face (tag endpoints_compatible), puede integrarse en servicios existentes sin modificar el motor de inferencia.
- Chat conversacional con razonamiento: el tag conversational y el soporte de `--jinja` permiten usarlo como backend de un chatbot que requiera modo de razonamiento con etiquetas think.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del cuantizador y comparan la cuantizacion Q4_K con el BF16 oficial reportado por OpenBMB.

### AIME 2025 (evaluacion 1-shot)

| Modelo | Tamano | Compresion | KL medio | Code+Math KL (Top-1) | AIME 2025 | Velocidad (RTX 3080 Ti 12 GB) |
|---|---:|---:|---:|---:|---:|---:|
| OpenBMB Base BF16 (reportado) | 30.03 GB | 1.00x | 0.00000 | 0.00000 (100%) | 97.3% | no disponible |
| FiskQ Q4_K | 9.12 GB | 3.29x | 0.02218 | 0.02809 (94.67%) | 96.67% (29/30) | 177.3 tok/s |

### Divergencia KL exacta en cuatro dominios (vocabulario completo)

| Modelo | FineWeb KL (Top-1) | WT2 OOD KL (Top-1) | Code+Math KL (Top-1) | LongCtx KL (Top-1) | KL medio 4 dominios |
|---|---:|---:|---:|---:|---:|
| FiskQ Q4_K (9.12 GB) | 0.02103 (92.93%) | 0.02350 (92.31%) | 0.02809 (94.67%) | 0.01609 (93.30%) | 0.02218 |

Las condiciones de evaluacion fueron: llama.cpp estandar (`llama-server -ngl 99 -fa on -c 131072 -ctk q8_0 -ctv q8_0 --jinja`), temperature=1.0, top_p=0.95, min_p=0.0, max_tokens=125000, sin truncamientos.

## Requisitos de hardware

- VRAM estimada: 12 GB para la cuantizacion Q4_K (9.12 GB de archivo).
- GPU recomendadas segun el autor: RTX 3080 Ti, RTX 4070, RTX 5070, o Mac con 16+ GB de memoria unificada.
- Cabe en GPU consumer de 12 GB; no se indica soporte para GPUs de menor VRAM (el autor descarta cuantizaciones sub-4-bit por degradacion).
- Opciones de despliegue: llama.cpp / llama-server (comando de ejemplo con `-ngl 99 -fa on -c 131072 -ctk q8_0 -ctv q8_0 --jinja`), compatible con endpoints de Hugging Face.
- Throughput medido: 177.3 tok/s en RTX 3080 Ti de 12 GB con la configuracion anterior.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B BF16 (OpenBMB) | 15B totales / 2.5B activos | no disponible | Apache 2.0 | safetensors (presumible, no confirmado) | 30.03 GB, AIME 2025 97.3% |
| MiniCPM5-15B-A2.5B-FiskQ Q4_K (esta ficha) | 15B totales / 2.5B activos | no disponible (ejemplo usa 131072) | Apache 2.0 | GGUF | 9.12 GB, AIME 2025 96.67%, 177.3 tok/s en 12 GB |
| IQ4_XS del mismo modelo base | 15B totales / 2.5B activos | no disponible | Apache 2.0 | GGUF | 8.36 GB, ~4 puntos menos en AIME 2025 segun el autor |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado tasas de alucinacion en la informacion disponible; como todo modelo generativo, existe riesgo en tareas factuales.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: los idiomas soportados no estan declarados en el repositorio; la longitud de contexto oficial del modelo base no se indica, aunque el ejemplo de despliegue usa 131072 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el cuantizador indica que los quants y el codigo se proporcionan "as-is" sin obligacion de mantenimiento.
- El autor declara que las cuantizaciones sub-4-bit degradan el rendimiento matematico y no se publican; no hay alternativas de menor tamano en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-19; se trata de una publicacion reciente sin validacion comunitaria.
- La evaluacion AIME 2025 se realizo con una unica semilla (s1) y 30 problemas; el resultado de 96.67% corresponde a 29/30, por lo que la varianza estadistica es alta.
- El rendimiento de 177.3 tok/s se midio con cuantizacion de cache KV a q8_0 y `-fa on`; configuraciones distintas pueden variar el throughput.
- La evaluacion frente a BF16 utiliza el resultado de AIME 2025 reportado por OpenBMB en su model card, no una reproduccion independiente del BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xref/MiniCPM5-15B-A2.5B-FiskQ-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Codigo de cuantizacion FiskQ: https://github.com/daboisadasd/fiskq
- Trabajo de referencia ISTA-DASLab (GSQ+RCO): https://huggingface.co/ISTA-DASLab
- Checksums SHA-256: ./SHA256SUMS.txt (en el repositorio)
- Receta de asignacion por tensor: ./allocations/minicpm5_alloc_Q4_K.json (en el repositorio)
- Log de evaluacion AIME 2025: ./bench_minicpm5_q4_k_s1_aime25.json (en el repositorio)
- Contacto del autor: Discord `x_ref`
