# mavis-ai/MiniCPM-V-4.7-35B-MoE-Q4T

## Resumen

mavis-ai/MiniCPM-V-4.7-35B-MoE-Q4T es una cuantizacion data-free del checkpoint multimodal MiniCPM-V-4.7-35B-A3B de OpenBMB, publicada por mavis-ai para su sistema R.E.V.I.S. (Cognitive OS local para IA multiagente en Mac con Apple silicon). El modelo base combina un backbone de texto MoE (`qwen3_5_moe_text`, 40 capas con proporcion 3 Gated DeltaNet : 1 atencion, 256 expertos enrutados con 8 activos mas un experto compartido, vocabulario de 248.144 tokens y contexto de 262.144 tokens) con una torre de vision de tipo SigLIP y un merger, lo que le permite procesar entradas de texto e imagen.

La relevancia de esta publicacion radica en el formato Q4T: los expertos enrutados se almacenan como tensores codificados con trellis (K4, 4 bits por peso, codebook MCG estilo EXL3, rotacion Hadamard de 128 puntos), mientras que el resto de lineales del modelo de texto usan cuantizacion afina de 6 bits con grupo 64 (N6). El peso resultante ocupa 19,39 GB (18,1 GiB), lo que permite ejecutar un MoE multimodal de 35B parametros totales en equipos Apple silicon, a cambio de depender exclusivamente del motor de inferencia Q.E.L.V.A.R.I. de R.E.V.I.S. v1.3.4 o superior.

El paquete incluye ademas drafters de decodificacion especulativa (un MTP de Qwen3.6-35B-A3B con un proposal head especifico para este modelo, y el drafter oficial DSpark), con un total de 1,56 GB adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal: backbone de texto `qwen3_5_moe_text` (40 capas, 3 Gated DeltaNet : 1 atencion, hidden size 2048, 256 expertos enrutados con 8 activos + 1 experto compartido) + torre de vision tipo SigLIP + merger |
| Parametros totales | 35B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | 3B (segun el sufijo A3B del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4T: expertos enrutados K4 (trellis 4 bits, codebook MCG, rotacion Hadamard 128 puntos, receta `v3-gss110`); lineales densos/atencion/experto compartido/embeddings/LM head N6 (afina 6 bits, grupo 64); routers, capas de seleccion, torre de vision y merger en BF16; KV cache en 8 bits en tiempo de ejecucion |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1 fichero core de 3,13 GB + 8 ficheros de expertos de 2,03 GB cada uno), con manifiestos `q4t_manifest.json`, `dense_n6_manifest.json`, `q4t-split-lineage.json`, `q4t_sources.json` y `qelvari-pack.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE hibrido con atencion lineal: de las 40 capas del backbone de texto, tres de cada cuatro usan Gated DeltaNet y una usa atencion estandar, con un hidden size de 2048 y 256 expertos enrutados de los que se activan 8 por token, mas un experto compartido. El vocabulario es de 248.144 tokens y la ventana de contexto alcanza los 262.144 tokens. La rama de vision emplea una torre tipo SigLIP seguida de un merger que proyecta las representaciones visuales al espacio del modelo de texto.

Esta version concreta no ha recibido entrenamiento alguno: es una cuantizacion data-free del checkpoint BF16 oficial `openbmb/MiniCPM-V-4.7-35B-A3B` (revision `f0e255279f110702b24e4cb67eddb137ee00ec30`). El esquema Q4T asigna un ancho fijo por clase de modulo segun una regla escrita: los expertos enrutados se codifican con trellis 16x16 (4 bits por peso, codebook MCG, rotacion Hadamard de 128 puntos, minimizando el error cuadratico medio sobre pesos rotados), sin conjunto de calibracion, sin redondeo tipo Hessian, sin matriz de importancia y sin entrenamiento consciente de cuantizacion. El resto de lineales del modelo de texto se cuantiza a 6 bits afinos con grupo 64 desde BF16. Las normas se almacenan en convencion MLX (RMSNorm centrada en cero con +1,0) y la conv1d de atencion lineal como [C, K, 1].

Como innovacion operativa, el paquete incorpora dos drafters para decodificacion especulativa: el MTP de Qwen3.6-35B-A3B en Q8 con un proposal head creado especificamente para este modelo (opcion por defecto) y el drafter oficial DSpark del modelo base, ambos en 8 bits afinos con grupo 64. El checkpoint no incluye pesos MTP propios.

## Capacidades

- Generacion de texto conversacional y razonamiento multimodal a partir de entradas de texto e imagen (pipeline `image-text-to-text`).
- Comprension de imagenes mediante torre de vision SigLIP y merger en BF16.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Modelo MoE con 3B parametros activos, lo que reduce el coste computacional por token frente a un denso de 35B.
- Decodificacion especulativa integrada mediante drafters MTP y DSpark, orientada a acelerar la generacion en Apple silicon.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think), audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede gestionar conversaciones sobre imagenes y texto sin salir del equipo, gracias a sus 262.144 tokens de contexto y a su tamano de 18,1 GiB, que cabe en equipos Apple silicon con memoria unificada suficiente.
- Analisis de documentos extensos con imagenes intercaladas: informes con graficos, capturas o diagramas pueden procesarse en una sola ventana de contexto, evitando troceado y perdida de coherencia entre paginas.
- Agente local multi-paso en R.E.V.I.S.: el sistema anfitrion esta disenado para IA multiagente, y el modelo actua como cerebro multimodal con decodificacion especulativa para reducir latencia en bucles de razonamiento.
- Automatizacion de extraccion de informacion visual: transcripcion de tablas, formularios o capturas a texto estructurado en flujos internos, aprovechando la rama de vision en BF16 sin perdida adicional por cuantizacion.
- Prototipado de aplicaciones de vision-lenguaje en entornos sin GPU NVIDIA: al ejecutarse sobre Q.E.L.V.A.R.I. en Apple silicon, permite desarrollar y probar pipelines `image-text-to-text` en portatiles y equipos de escritorio Mac.
- Evaluacion comparativa de cuantizacion: el paquete incluye manifiestos de linaje y hashes (`q4t_sources.json`, `q4t-split-lineage.json`), lo que facilita reproducir y auditar el impacto de Q4T frente al BF16 original en tareas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un apartado titulado "Benchmarks" que solo contiene la palabra "Preliminary".

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el peso del modelo ocupa 19,39 GB (18,1 GiB) y los drafters 1,56 GB adicionales; a ello hay que sumar la KV cache en 8 bits y las activaciones, por lo que se recomienda un minimo de 24-32 GB de memoria unificada en Apple silicon (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el modelo esta pensado para Apple silicon; no esta soportado en GPU NVIDIA porque los expertos enrutados requieren los kernels de decodificacion trellis de Q.E.L.V.A.R.I.
- Compatibilidad con GPU de consumo: no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM; solo se ejecuta en R.E.V.I.S. v1.3.4 o superior.
- Opciones de despliegue: exclusivamente R.E.V.I.S. con su motor Q.E.L.V.A.R.I.; no hay soporte para llama.cpp, Ollama, TGI ni vLLM.
- Latencia y throughput: no disponible. La decodificacion especulativa con drafters MTP y DSpark esta orientada a mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/MiniCPM-V-4.7-35B-MoE-Q4T | 35B totales / 3B activos | 262.144 | Texto + imagen | Apache-2.0 | Solo R.E.V.I.S. v1.3.4+ (Q.E.L.V.A.R.I.) |
| openbmb/MiniCPM-V-4.7-35B-A3B | 35B totales / 3B activos | 262.144 | Texto + imagen | Apache-2.0 (segun este paquete) | Checkpoint BF16 oficial; ecosistema estandar no verificado en esta informacion |
| Qwen3.6-35B-A3B (solo el modulo MTP) | no disponible | no disponible | Texto | no disponible | Usado aqui unicamente como drafter MTP en Q8 |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de R.E.V.I.S. v1.3.4 o superior: los expertos enrutados usan tensores trellis (`.trellis`, `.suh`, `.svh`) que exigen los kernels de Q.E.L.V.A.R.I.; el modelo no arranca en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.
- Cuantizacion data-free: no hay conjunto de calibracion, redondeo Hessian, matriz de importancia ni QAT, por lo que la degradacion frente al BF16 original no esta cuantificada.
- Sin benchmarks publicados: el apartado de rendimiento de la model card esta marcado como "Preliminary" y vacio.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue concreta.
- Recuento de parametros sin verificar: el tamano de 35B totales / 3B activos procede del nombre del modelo base, no de un recuento auditado.
- Licencia: Apache-2.0 segun la model card upstream, que no incluye fichero LICENSE separado; mavis-ai no reclama propiedad sobre el modelo y redistribuye bajo la licencia declarada por OpenBMB.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al ser una cuantizacion, se heredan los sesgos del modelo base.
- Uso en produccion: el paquete depende de un ecosistema propietario (R.E.V.I.S.), con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Los drafters incluidos (MTP de Qwen3.6-35B-A3B y DSpark) son componentes adicionales de terceros; el proposal head del MTP fue creado especificamente para este modelo y su calidad no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/MiniCPM-V-4.7-35B-MoE-Q4T
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Perfil en X de mavis-ai: https://x.com/mavis_ai_jp
- arXiv referenciado en tags (2607.05147): no disponible como enlace verificado en la informacion proporcionada
