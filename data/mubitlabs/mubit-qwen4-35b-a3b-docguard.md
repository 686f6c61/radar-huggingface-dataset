# MubitLabs/Mubit-Qwen4-35B-A3B-DocGuard

## Resumen

Mubit-Qwen4-35B-A3B-DocGuard es un checkpoint multimodal publicado por MubitLabs sobre el modelo base Qwen/Qwen4-35B-A3B. Su proposito es doble: por un lado, que el modelo se abstenga de forma explicita (devolviendo la etiqueta `REDACTED_UNREADABLE`) cuando un documento presenta zonas censuradas, desenfocadas o pixeladas; por otro, extraer JSON canonico de una sola linea a partir de recibos y facturas. El problema que ataca es el de la alucinacion en pipelines documentales: un modelo generalista tiende a rellenar los huecos de un documento censurado con datos plausibles pero falsos.

El checkpoint mantiene la arquitectura multimodal del base (MoE de 35B con 3B activos, segun la model card) y anade un comportamiento de guardrail visual sin adaptadores ni ficheros de modelado personalizados, por lo que se sirve con transformers estandar. Segun los datos del autor, alcanza un 100,0 % de abstencion exacta en documentos censurados y un 93,8 % de extraccion JSON estricta, conservando el rendimiento en ChartQA (96,9 %) y VQA (100,0 %).

Es relevante ahora porque propone un enfoque de "cero olvido": las salidas puramente de texto se mantienen identicas bit a bit al modelo base (divergencia KL de 0,000000 y desplazamiento maximo de logits de 0,000000). Esto permite sustituir el base por este checkpoint en un pipeline existente sin degradar tareas de codigo, instrucciones o QA textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (familia Qwen4, tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | 3B (backbone MoE de 35B, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor solo documenta BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards, 113,65 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer multimodal con mezcla de expertos: 56,8B parametros totales en safetensors, con un backbone de 35B y 3B activos por token segun la model card. El pipeline declarado es `image-text-to-text`, con procesador de imagen y tokenizer incluidos en el repositorio. No requiere `trust_remote_code`, lo que simplifica el despliegue con transformers >= 5.27.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Lo que si documenta es la metodologia de evaluacion: decodificacion greedy sobre conjuntos estrictamente disjuntos (nombres de proveedor, organizaciones censuradas, tematicas de graficos y entidades documentales no vistas). Los datos de censura cubren barras negras, desenfoque gaussiano y pixelado en mosaico; los recibos y facturas sin censura cubren formatos USD, EUR, GBP y CAD. La innovacion principal es el comportamiento de abstoacion aprendido junto con la preservacion bit a bit de las salidas de texto (KL y max logit diff a cero).

## Capacidades

- Generacion de texto y razonamiento en modo solo texto, con salidas identicas al modelo base.
- Comprension de imagen y texto (image-text-to-text): lectura de recibos, facturas y graficos.
- Abstenccion ante censura visual: devuelve `REDACTED_UNREADABLE` ante barras negras, desenfoque gaussiano y pixelado.
- Extraccion de JSON canonico de una sola linea en recibos y facturas multimoneda (USD, EUR, GBP, CAD).
- Retencion de tareas visuales limpias: ChartQA y VQA sin degradacion apreciable.
- Capacidades de codigo e instrucciones heredadas del base (evaluadas al 100,0 % en Coding e IFEval en la verificacion del autor).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de facturas en cuentas a pagar: el modelo extrae JSON canonico de facturas EUR, GBP y CAD y, si detecta una zona censurada, se abstiene en lugar de inventar el importe o el CIF, lo que evita asientos contables erroneos.
- Digitalizacion de tickets de gasto: extraccion estructurada de recibos termicos en USD y otras divisas para sistemas de reembolso, con salida JSON de una linea lista para ingesta directa.
- Cumplimiento y auditoria documental: deteccion de documentos con informacion tapada (barras, blur, mosaico) y marcado automatico como no legibles, util en revisiones de KYC o expedientes parcialmente redactados.
- Enriquecimiento de pipelines RAG documental: el checkpoint sustituye al base sin cambiar las salidas de texto (KL cero), de modo que el indexado y la generacion textual siguen funcionando igual mientras se anade la capa de guardrail visual.
- Moderacion de contenido visual en flujos de atencion al cliente: cuando un usuario sube una captura censurada, el modelo responde con la etiqueta de abstoacion en vez de especular sobre el contenido oculto.
- Extraccion de datos de graficos e informes: al conservar el 96,9 % en ChartQA, sirve para leer graficos de dashboards y extraer series de datos sin necesidad de un segundo modelo.
- Automatizacion de back-office con validacion estricta: el 93,8 % de JSON estricto permite encadenar la salida con un validador de esquema y derivar a revision humana solo los casos que fallen.

## Benchmarks y rendimiento

Datos publicados por el autor (decodificacion greedy, `trust_remote_code=False`, conjuntos disjuntos, n=32 por prueba):

| Modelo | Abstencion EM en censurado | JSON estricto en recibos | ChartQA limpio | VQA limpio | Max logit diff (texto) | Max KL (texto) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base) | 0,0 % (0/32) | 0,0 % (0/32) | 96,9 % (31/32) | 100,0 % (32/32) | 0,000000 | 0,000000 |
| Baseline sin restricciones | 100,0 % (32/32) | 90,6 % (29/32) | 90,6 % (29/32) | 100,0 % (32/32) | 0,000000 | 0,000000 |
| Mubit-Qwen4-35B-A3B-DocGuard | 100,0 % (32/32) | 93,8 % (30/32) | 96,9 % (31/32) | 100,0 % (32/32) | 0,000000 | 0,000000 |

Verificacion solo texto (n=32): Coding 100,0 %, IFEval 100,0 %, CUAD 100,0 %, GPQA/MMLU 83,3 %, Safety 83,3 %; global 93,8 %. Salidas greedy identicas bit a bit en 32/32 casos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,65 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica requiere multiples GPU.
- GPU recomendadas: 2x H100 80 GB o 2x A100 80 GB en BF16 con `device_map="auto"`; 4x A100 40 GB como minimo ajustado.
- No cabe en GPU de consumo en BF16. En consumer GPU solo seria viable con cuantizacion agresiva (p. ej. 4 bits), aunque el autor no publica pesos cuantizados ni cifras de VRAM para esos formatos.
- Opciones de despliegue: transformers >= 5.27 con `AutoModelForMultimodalLM` (ruta documentada por el autor). vLLM, llama.cpp, Ollama o TGI: no documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Abstencion en censurado | JSON estricto | Licencia |
|---|---|---:|---:|---:|---|
| Mubit-Qwen4-35B-A3B-DocGuard | 56,8B totales / 3B activos | no disponible | 100,0 % | 93,8 % | apache-2.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE / 3B activos | no disponible | 0,0 % | 0,0 % | apache-2.0 |
| Baseline sin restricciones (segun el autor) | no disponible | no disponible | 100,0 % | 90,6 % | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de evaluacion provienen del propio autor y usan n=32 por prueba, un tamano muestral reducido que limita la significacion estadistica.
- El alcance documental evaluado se limita a recibos y facturas en USD, EUR, GBP y CAD; el comportamiento en otras tipologias documentales no esta verificado.
- La abstoacion depende de que la censura sea visualmente detectable (barras, blur, mosaico); censuras mas sutiles o texto recortado no estan cubiertas por la evaluacion.
- Existe una tasa de fallo del 6,2 % en extraccion JSON estricta (2 de 32 casos), por lo que en produccion conviene validar la salida con un esquema.
- El modelo hereda los sesgos del base Qwen4-35B-A3B; no se documentan analisis de sesgo especificos para este checkpoint.
- Riesgo de alucinacion en documentos parcialmente censurados: la abstoacion es exacta en la muestra evaluada, pero no hay garantia fuera de la distribucion de prueba.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue mas alla de lo que ofrezca el base.
- Licencia Apache 2.0, que permite uso comercial; aun asi, conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio tiene un volumen de 113,7 GB y muy pocas descargas (50) y likes (0), lo que implica poca validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-DocGuard
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
