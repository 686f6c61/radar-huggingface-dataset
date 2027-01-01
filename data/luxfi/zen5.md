# luxfi/zen5

## Resumen

Zen 5 (9B) en su variante Lux Network Edition es una cuantizacion MLX de 4 bits del checkpoint canonico `zenlm/zen5`, un modelo de lenguaje multimodal de 9.000 millones de parametros en arquitectura densa desarrollado por Hanzo AI y Zoo Labs Foundation. El modelo combina texto y vision sobre una arquitectura denominada Zen 5 Multimodal Hybrid Gated DeltaNet Transformer y declara una ventana de contexto de hasta 262.144 tokens.

La relevancia de esta publicacion concreta (`luxfi/zen5`) radica en que redistribuye el modelo en formato MLX affine 4-bit (`group_size=64`, 9,36 GB en cuatro shards safetensors) pensado para nodos L0/L1 de Lux Network, con atestacion post-cuantica e inferencia verificable on-chain, segun la model card. Es, por tanto, una edicion de distribucion orientada a Apple Silicon y a entornos de computo soberano, no un entrenamiento nuevo.

La ficha se limita a los datos disponibles en la informacion proporcionada; no se han publicado resultados de benchmarks ni detalles de composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 5 Multimodal Hybrid Gated DeltaNet Transformer (densa, texto + vision) |
| Parametros totales | 9B (dense) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 262.144 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX; 4 shards, 9,36 GB) |
| Capas / tamano oculto | 32 capas / 4.096 |
| Modelo base | zenlm/zen5 (finetune) |
| Libreria | mlx (`mlx-lm`, `hanzo-engine`) |

## Arquitectura y entrenamiento

Zen 5 emplea una arquitectura descrita por el autor como Multimodal Hybrid Gated DeltaNet Transformer, con 32 capas y un tamano oculto de 4.096. El termino "hybrid" y la referencia a Gated DeltaNet sugieren una mezcla de mecanismos de atencion y capas recurrentes/lineales de tipo delta, si bien la model card no detalla el reparto exacto de capas ni el mecanismo de fusion multimodal texto-vision.

La informacion disponible no incluye el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. El checkpoint publicado es una cuantizacion MLX 4-bit (`group_size=64`) derivada del checkpoint canonico en BF16 de 16 bits, con un peso total de 9,36 GB repartido en cuatro ficheros safetensors y verificable mediante `SHA256SUMS`.

## Capacidades

- Generacion de texto y conversacion multi-turno (`pipeline_tag: text-generation`, `conversational`).
- Procesamiento multimodal texto + vision, segun la descripcion del modelo ("multimodal text + vision").
- Razonamiento y generacion de codigo: la model card incluye un ejemplo de prompt para implementar una busqueda binaria determinista en Rust con tests unitarios.
- Capacidad multilingue, con soporte declarado de ingles y chino y etiqueta generica `multilingual`.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones con historial amplio.
- Ejecucion local en Apple Silicon mediante MLX (`mlx-lm` y `hanzo-engine`).
- Inferencia verificable on-chain y atestacion post-cuantica en el contexto de Lux Network (segun la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estacion de trabajo Apple Silicon: con `mlx-lm` o `hanzo-engine`, el modelo puede generar funciones, tests unitarios y refactorizaciones en local sobre un Mac con memoria unificada, sin depender de API externa.
- Analisis de repositorios y documentos largos: la ventana de 262.144 tokens permite cargar varios ficheros o un manual tecnico completo y hacer preguntas sobre el conjunto sin troceado agresivo.
- Atencion al cliente multilingue en ingles y chino: el soporte declarado de `en` y `zh` y la naturaleza conversacional lo hacen apto para bots de soporte con historial largo de conversacion.
- Procesamiento de documentos con imagenes: al ser multimodal texto-vision, puede extraer informacion de capturas, diagramas o formularios escaneados y combinarla con el texto del documento.
- Despliegue en nodos de computo soberano: la edicion Lux Network esta pensada para nodos L0/L1 con inferencia verificable on-chain y atestacion post-cuantica, util en entornos donde se requiere trazabilidad criptografica de la inferencia.
- Prototipado rapido de agentes con contexto extenso: la combinacion de 262.144 tokens y ejecucion local permite iterar sobre flujos multi-paso sin coste por token, aunque el soporte de tool calling no esta confirmado en la informacion disponible.
- Investigacion reproducible: al publicarse con licencia Apache-2.0, checksums SHA256 y pesos safetensors, es adecuado para experimentos academicos que exijan auditar el artefacto descargado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el artefacto MLX 4-bit ocupa 9,36 GB en cuatro shards safetensors; se necesita memoria unificada suficiente para los pesos mas la cache KV asociada al contexto elegido (no se proporcionan cifras de cache KV para 262.144 tokens).
- GPU recomendadas: Apple Silicon con memoria unificada (la libreria declarada es `mlx`, orientada a chips Apple M-series). No se indica soporte ni requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada igual o superior al peso del modelo mas margen para cache y overhead; no se especifica el minimo exacto.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model luxfi/zen5 ...`) y `hanzo-engine serve --model luxfi/zen5`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la informacion proporcionada para construir una comparativa con cifras verificables. La siguiente tabla recoge unicamente los atributos conocidos de este modelo y marca como no disponible cualquier comparacion cuantitativa.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luxfi/zen5 (Lux Network Edition) | 9B dense | 262.144 tokens | MLX affine 4-bit (`group_size=64`) | Apache-2.0 | Hugging Face (`luxfi/zen5`) |
| zenlm/zen5 (canonico) | 9B dense | 262.144 tokens (segun model card del derivado) | BF16 16-bit | Apache-2.0 | Hugging Face (`zenlm/zen5`) |
| Alternativas de 9B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el modelo se distribuye sin model card de sesgos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan cuantificarlo.
- Idiomas: el soporte explicito se limita a ingles y chino; el castellano no aparece declarado, por lo que su calidad no esta garantizada.
- Contexto: aunque se declara una ventana de hasta 262.144 tokens, no se indica si se aplican tecnicas de extension (RoPE scaling, atencion lineal) que degraden la calidad en posiciones lejanas.
- Licencia: Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; la model card remite a `NOTICE` para atribuciones de terceros que deben respetarse.
- Formato: los pesos se publican solo en MLX 4-bit; no se ofrecen GGUF, AWQ ni GPTQ en este repositorio, lo que limita su uso fuera de Apple Silicon.
- Naturaleza del repositorio: es una cuantizacion derivada de `zenlm/zen5`, no un modelo entrenado por separado; las mejoras o correcciones del modelo canonico no se reflejaran automaticamente.
- Verificacion: la model card recomienda validar la descarga con `shasum -a 256 -c SHA256SUMS`; sin esa comprobacion no hay garantia de integridad del artefacto.
- Soporte de agentes y tool calling: no confirmado en la informacion disponible; no conviene asumirlo en disenos de produccion.
- Repositorio recien creado (1 de enero de 2027) con 0 descargas y 0 likes registrados: no existe evidencia publica de uso ni de validacion por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/luxfi/zen5
- Modelo base canonico: https://huggingface.co/zenlm/zen5
- Licencia del modelo base: https://huggingface.co/zenlm/zen5/raw/main/LICENSE
- Avisos y atribuciones: https://huggingface.co/zenlm/zen5/raw/main/NOTICE
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Lux Network: https://lux.network
