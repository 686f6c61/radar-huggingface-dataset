# mradermacher/Muse-Glimmer-1.5-30B-uncensored-lucid2-v1-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-uncensored-lucid2-v1 (formato i1-GGUF) es una recuantizacion en GGUF publicada por mradermacher a partir del modelo original de electroglyph/Muse-Glimmer-1.5-30B-uncensored-lucid2-v1. Su caracteristica principal no es un fichero de pesos unico, sino un repositorio que agrupa multiples variantes GGUF (Q2_K, IQ3_M, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, entre otros) generadas con imatrix y pesos ponderados, pensadas para ejecutar un modelo de 30.000 millones de parametros en hardware con recursos limitados de VRAM o RAM.

El nombre indica que el modelo base pertenece a la familia Muse-Glimmer 1.5 de 30B, en una variante "uncensored" que ha pasado por un proceso de fine-tuning con ajustes "lucid2-v1". Sin embargo, la model card no documenta arquitectura, datos de entrenamiento, contexto ni licencia, y el repositorio aparece sin descargas ni likes en el momento de su creacion (30 de diciembre de 2026).

Su relevancia para desarrolladores e investigadores radica en que ofrece cuantizaciones listas para usar con llama.cpp y derivados, lo que facilita probar un modelo de esta escala en local. Al tratarse de una publicacion reciente y poco documentada, conviene tratarla como material experimental: el model card carece de especificaciones tecnicas detalladas y no se aportan benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base del hub: 6.661.408 parametros de pesos completos segun metadatos; el nombre comercial indica 30B) |
| Parametros totales | no disponible con precision (nombre: 30B; metadatos de pesos completos del Hub: 6.661.408) |
| Parametros activos | no disponible (no se documenta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (weighted/imatrix): Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, small-IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado), generado desde el modelo en formato HF (convert_type: hf, quantize_version: 2) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base. Lo unico que se indica en la model card es que se trata de cuantizaciones "weighted/imatrix" del modelo electroglyph/Muse-Glimmer-1.5-30B-uncensored-lucid2-v1, con convert_type "hf" y quantize_version 2. No se detallan tipo de transformer, mecanismos de atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF, DPO o similar.

El proceso de cuantizacion usa imatrix ponderada, tecnica que asigna importancia a los tensores para reducir el impacto de la cuantizacion en capas sensibles. La etiqueta "uncensored" del nombre sugiere que el modelo base ha recibido un ajuste orientado a relajar rechazos, pero no hay documentacion tecnica que describa ese procedimiento. La ausencia de ficha tecnica en el repositorio impide verificar capacidades concretas.

## Capacidades

- Generacion de texto generica (inferida del tipo de modelo; sin documentacion especifica).
- Capacidad de razonamiento y codigo: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles.
- Ejecucion local en CPU/GPU mediante runtime compatible con GGUF (llama.cpp y derivados).

## Casos de uso

- Prueba de modelos de 30B en equipos de consumo: usar las variantes Q4_K_M o Q4_K_S con llama.cpp para evaluar el comportamiento del modelo base sin disponer de GPUs de centro de datos.
- Investigacion sobre modelos "uncensored": analizar como afecta el ajuste lucid2-v1 a la tasa de rechazos en un entorno controlado y no productivo.
- Evaluacion comparativa de cuantizaciones: probar distintas variantes del mismo modelo (de IQ1_S a Q6_K) para medir perdida de calidad frente a reduccion de memoria, aprovechando que el repo ofrece mas de veinte variantes.
- Prototipado de asistentes locales en estaciones de trabajo con 16-32 GB de RAM/VRAM: usar Q3_K_M o Q4_K_S como base para prototipos de generacion de texto sin fines regulatorios.
- Experimentos educativos sobre cuantizacion: estudiar las diferencias entre cuantizaciones ponderadas (imatrix) y no ponderadas empleando este repositorio como banco de pruebas.
- Integracion en entornos aislados (air-gapped) donde no se puede depender de APIs externas: desplegar la variante GGUF adecuada en un servidor local con llama.cpp y exponer una API compatible.

No se recomienda su uso en produccion orientada a clientes sin una evaluacion previa, dada la falta de documentacion sobre licencia, idiomas, seguridad y comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (orientativa, según tamaño 30B y cuantizacion; no confirmada por el autor): Q2_K y Q2_K_S en torno a 9-11 GB; Q3_K_M/IQ3_M en torno a 13-15 GB; Q4_K_S/Q4_K_M en torno a 17-19 GB; Q5_K_M en torno a 21-23 GB; Q6_K en torno a 24-26 GB. Sumar ~1-2 GB para el contexto KV cache.
- GPUs recomendadas: NVIDIA A100 40GB, H100 80GB, RTX 6000 Ada (48 GB), RTX 4090 (24 GB, permite Q4_K_M con contexto moderado o Q5_K_M con contexto reducido); L40S o RTX A6000 (48 GB) para las variantes altas.
- GPU de consumo: si, cabe en RTX 4090 con Q4_K_M/Q4_K_S, y en tarjetas de 16 GB (RTX 4080/4070 Ti Super) con Q3_K_M o cuantizaciones IQ3. En 12 GB (RTX 3070/4070) solo con Q2_K o IQ2_M y contexto corto.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, text-generation-webui; vLLM requiere convertir o recomponer pesos GGUF y no es el camino natural para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mradermacher/Muse-Glimmer-1.5-30B-uncensored-lucid2-v1-i1-GGUF | ~30B (nombre; metadatos del hub: 6.661.408) | no disponible | GGUF (multiples quants i1) | no disponible | Objeto de esta ficha |
| electroglyph/Muse-Glimmer-1.5-30B-uncensored-lucid2-v1 | ~30B segun nombre | no disponible | safetensors (HF) | no disponible | Modelo base a partir del cual se cuantiza este repo |
| Otras cuantizaciones GGUF de mradermacher (p. ej. variantes i1 de modelos 30B del hub) | 30B | variable | GGUF | segun el modelo origen | El propio autor publica este patron de repositorio; comparar el base y la licencia |

No hay datos suficientes para comparar contextos, benchmarks ni rendimiento con alternativas concretas. Se recomienda tomar como referencia las cifras oficiales del modelo base electroglyph/Muse-Glimmer-1.5-30B-uncensored-lucid2-v1 una vez disponible su documentacion.

## Limitaciones y advertencias

- Licencia no especificada en el repositorio: no se puede confirmar si se permite uso comercial; asumir que no hasta verificarlo con el modelo base.
- Idiomas no documentados: se desconoce si employ un tokenizer multilingue amplio.
- Modelo "uncensored": el ajuste busca relajar rechazos, lo que aumenta el riesgo de contenido inapropiado o dañino y de alucinaciones sin filtros. No apto para aplicaciones orientadas al publico sin moderacion adicional.
- Cero descargas y cero likes en el momento de la ficha: proyecto muy reciente y sin validacion comunitaria.
- Repo de 0.0 GB: es posible que las cuantizaciones no esten completamente subidas o que el peso real difiera del tamaño del nombre; verificar antes de descargar.
- Metadatos del Hub (6.661.408 parametros de pesos completos) no coinciden con el "30B" del nombre; dato ambiguo sobre el tamaño real del modelo.
- Sin benchmarks ni evaluacion de calidad: la perdida por cuantizacion en las variantes IQ2/IQ1 puede ser considerable y no se documenta.
- Sin informacion sobre sesgos, alucinacion, contexto efectivo ni comportamiento en tareas de codigo o tool calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-uncensored-lucid2-v1-i1-GGUF
- Modelo base: https://huggingface.co/electroglyph/Muse-Glimmer-1.5-30B-uncensored-lucid2-v1
- Autor: https://huggingface.co/mradermacher
