# kabcnd/Kenzan-Muse-Glimmer-1.5-30B-PinGrid-GGUF

## Resumen

Kenzan-Muse-Glimmer-1.5-30B-PinGrid-GGUF es una cuantizacion GGUF de terceros del modelo denso Muse-Glimmer-1.5-30B (27.855B parametros, 52 capas), publicada por el usuario kabcnd. El trabajo no se limita a convertir pesos: aplica una estrategia de cuantizacion selectiva denominada PinGrid, con calibracion imatrix directa desde BF16 sobre un corpus multilingue (ingles, ruso y codigo), y empaqueta ademas el borrador especulativo DFlash-2 de 5 capas (2.772B) en un fichero separado de 1.25 GiB.

El objetivo declarado es ejecutar un modelo de casi 28.000 millones de parametros con contexto largo (hasta 64K, con ventana deslizante de 2048) dentro de 16 GB de memoria unificada en Apple Silicon (Mac mini M6, Metal 4), manteniendo una perplejidad de 8.5334 en el conjunto de holdout frente a 9.5941 de un Q2_K convencional. El repositorio ocupa 24.8 GB e incluye dos variantes principales de 10.25-10.26 GiB con 3.159 bits por peso.

Es relevante porque demuestra una via practica de cuantizacion estructurada para modelos con decodificacion especulativa: proteger las capas de las que el borrador extrae estados ocultos (blk.2, 14, 26, 38 y 50) en Q4_K permite que la aceptacion del borrador se mantenga alta (hasta 78.2% en Python) y que la velocidad pase de 12.14 t/s sin borrador a 42.35 t/s con el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, hidden 6656, FFN 19968, vocabulario 202.048 no atado; patron hibrido [SWA local 2048 x 3, GQA global NoPE 32/2] x 13 |
| Parametros totales | 27.854.794.240 (27.855B) en el modelo base; el borrador DFlash-2 anade 2.772B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 64K; ventana deslizante de 2048 en capas locales; recuperacion de aguja verificada al 100% hasta 55.4K tokens |
| Tipos de cuantizacion | GGUF con mezcla por tensor: Q2_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, Q3_K, Q4_K, Q5_K, Q8_0, IQ1_M (variante B1_Ultra); 3.159 bpw en A2_Pro |
| Idiomas soportados | No disponible de forma oficial; la calibracion imatrix cubre ingles, ruso y codigo |
| Licencia | other (heredada del modelo base meta-models/Muse-Glimmer-1.5-30B) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con atencion hibrida: tres capas de ventana deslizante local de 2048 tokens seguidas de una capa de atencion global con GQA (32 cabezas de consulta, 2 de clave/valor) y sin codificacion posicional (NoPE), repetido 13 veces. El vocabulario es de 202.048 tokens con embeddings no atados. Sobre el modelo se acopla un borrador especulativo DFlash-2 de 5 capas y 2.772B parametros que toma estados ocultos de las capas 2, 14, 26, 38 y 50 del modelo objetivo para proponer tokens en paralelo.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO al modelo base. La innovacion tecnica de esta publicacion es la cuantizacion PinGrid: los tensores estructuralmente sensibles se mantienen en precisiones altas (output.weight y las 52 proyecciones attn_output en Q5_K; las 5 capas de las que extrae el borrador en Q4_K; token_embd, attn_k, attn_v y 18 capas criticas de attn_q/attn_gate en Q4_K) mientras el nucleo FFN baja a IQ3_XXS, IQ2_XXS e IQ2_XS. El borrador se cuantiza tambien de forma selectiva (selector_hidden, selector_predecessor, selector_successor, conv_proj y fc.weight en Q8_0; attn y ffn_down en Q3_K; ffn_gate/up en Q2_K), lo que reduce 512 MiB y aumenta la velocidad un 3.4%. Existen dos variantes: A2_Pro-BF16, calibrada directamente desde BF16 con imatrix de 52 capas, y A2_Pro, derivada de pesos INT4-QAT.

## Capacidades

- Generacion de texto conversacional y razonamiento general.
- Generacion de codigo, con la variante derivada de QAT optimizada para velocidad en Python (42.35 t/s, 78.2% de aceptacion del borrador).
- Soporte multilingue, con calidad verificada en ingles y ruso; el resto de idiomas no esta documentado.
- Contexto largo: recuperacion de aguja del 100% hasta 55.4K tokens, con ventana efectiva de 64K.
- Decodificacion especulativa nativa mediante el borrador DFlash-2 acoplado (hasta 7 tokens propuestos por paso).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo ocupa 10.25 GiB mas 1.25 GiB de borrador, dejando margen para KV cache en F16 y contexto de decenas de miles de tokens; es el escenario para el que se diseno.
- Generacion de codigo en portatiles Apple Silicon: con la variante A2_Pro (QAT) y KV en Q4_0 se alcanzan 42.35 t/s en Python con 78.2% de aceptacion, suficiente para autocompletado interactivo en editores.
- Analisis de documentos largos en local: la ventana de 64K con recuperacion perfecta hasta 55.4K permite resumir o consultar contratos, informes o codebases sin enviar datos a la nube.
- Traduccion y procesamiento en ingles y ruso: la calibracion imatrix multilingue protege la perplejidad en ruso (13.36 t/s con 15.3% de aceptacion), aunque a menor velocidad que en Python.
- Chat multi-turno sin conexion en entornos con requisitos de privacidad: el modelo cabe en memoria unificada de un equipo de escritorio, evitando dependencias de API externas.
- Servidor de inferencia ligero con llama.cpp: el formato GGUF y las etiquetas endpoints_compatible permiten desplegarlo en un endpoint HTTP local para equipos pequenos.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica una escalera completa de compresion (de 8.11 GiB a 10.26 GiB con perplejidades medidas) util como referencia para investigacion en cuantizacion selectiva.

## Benchmarks y rendimiento

Escalera de compresion sobre wt2_holdout_128k.txt (20 fragmentos, c=512):

| Build | Tamano | BPW | Perplejidad holdout | Notas |
|---|---:|---:|---:|---|
| INT4-Q4_K oficial (referencia) | 14.61 GiB | 4.50 | 7.7079 (dev) | Demasiado grande con borrador y KV largo en 16 GB |
| Kenzan A2_Pro-BF16 | 10.25 GiB | 3.159 | 8.5334 +/- 0.325 | Mejor calidad (-1.061 PPL frente a Q2_K) |
| Kenzan A2_Pro (desde INT4-QAT) | 10.26 GiB | 3.159 | 9.0163 +/- 0.340 | Mayor aceptacion del borrador en codigo (78.2%) |
| Kenzan A1_SweetSpot | 9.03 GiB | 2.78 | 9.4571 +/- 0.359 | Sustituido por A2_Pro |
| Q2_K estandar (sin imatrix) | 9.94 GiB | 3.07 | 9.5941 +/- 0.362 | Linea base |
| Kenzan B1_Ultra (IQ1_M) | 8.11 GiB | 2.50 | 10.6843 +/- 0.401 | Degradacion apreciable |

Rendimiento especulativo en vivo (draft-dflash2, n_max=7, 192 tokens, temperatura 0, Mac mini M6 16 GB):

| Configuracion | Python (t/s / aceptacion) | Ingles (t/s / aceptacion) | Ruso (t/s / aceptacion) |
|---|---:|---:|---:|
| A2_Pro-BF16 + dflash-BF16-smart-Q2 (KV F16, p_min=0.15) | 32.89 (56.9%) | 17.15 (22.6%) | 13.36 (15.3%) |
| A2_Pro QAT + dflash-smart-Q2 (KV F16, p_min=0.25) | 42.35 (78.2%) | 16.41 (24.3%) | 12.30 (19.3%) |
| A2_Pro QAT + dflash-smart-Q2 (KV Q4_0, p_min=0.25) | 39.29 (71.9%) | 28.03 (51.8%) | 11.31 (17.2%) |
| A2_Pro sin borrador (linea base) | 12.14 | 12.20 | 12.04 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 10.25-10.26 GiB para el modelo principal mas 1.25 GiB de borrador DFlash-2; el total cabe en 16 GB con margen para KV cache y sistema operativo.
- Hardware objetivo: Apple Silicon de 16 GB (Mac mini M6 con Metal 4); no se proporcionan mediciones para GPU NVIDIA o AMD.
- GPU consumer: en tarjetas discretas de 16 GB o mas (por ejemplo RTX 4080/4090 de 16-24 GB) el tamano de pesos encaja, pero no hay datos de rendimiento publicados para esos entornos.
- Despliegue: llama.cpp con soporte Metal; las etiquetas indican compatibilidad con endpoints. No hay datos sobre vLLM, Ollama o TGI.
- Throughput medido: 42.35 t/s en Python con borrador y 12.14 t/s sin borrador en Mac mini M6 16 GB; en ingles y ruso el borrador rinde menos (hasta 28.03 t/s y 13.36 t/s respectivamente).
- Variantes de menor tamano: B1_Ultra (8.11 GiB) reduce requisitos de memoria a costa de perplejidad (10.6843).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Muse-Glimmer-1.5-30B-PinGrid (A2_Pro-BF16) | 27.855B denso + 2.772B borrador | 64K (SWA 2048) | PPL 8.5334; 32.89 t/s Python | other | GGUF en HF (0 descargas) |
| Muse-Glimmer-1.5-30B INT4-Q4_K oficial | 27.855B denso | 64K (SWA 2048) | PPL 7.7079 (dev); 14.61 GiB | other | Referencia del autor |
| Q2_K estandar sin imatrix | 27.855B denso | 64K (SWA 2048) | PPL 9.5941; 9.94 GiB | other | Cuantizacion generica |
| Kenzan B1_Ultra (IQ1_M) | 27.855B denso | 64K (SWA 2048) | PPL 10.6843; 8.11 GiB | other | Variante del mismo repo |

No se dispone de datos de modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other" heredada del modelo base; no se detallan las condiciones de uso comercial, por lo que debe revisarse la licencia de meta-models/Muse-Glimmer-1.5-30B antes de desplegarlo en produccion.
- La cuantizacion a 3.159 bpw implica una perdida de calidad medible: 8.5334 de perplejidad frente a 7.7079 de la referencia INT4-Q4_K, y el nucleo FFN queda en IQ2_XXS/IQ2_XS en la mayoria de capas.
- El rendimiento especulativo depende mucho del idioma: la aceptacion del borrador cae del 78.2% en Python al 15-19% en ruso, con velocidades cercanas a la linea base sin borrador.
- Los benchmarks se midieron en un unico entorno (Mac mini M6, 16 GB, Metal 4); no hay verificacion independiente ni datos en GPU NVIDIA.
- Solo se documenta calidad en ingles, ruso y codigo; el comportamiento en castellano u otros idiomas no esta evaluado.
- El repositorio tiene 0 descargas y 0 likes, y la model card incluye peticiones del autor a asistentes de IA; conviene tratar el contenido promocional con cautica y validar los numeros de forma independiente.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- El contexto efectivo depende de la ventana deslizante de 2048 en capas locales; la recuperacion perfecta solo se verifico hasta 55.4K tokens, no en los 64K completos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Muse-Glimmer-1.5-30B-PinGrid-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Discusiones del repositorio: https://huggingface.co/kabcnd/Kenzan-Muse-Glimmer-1.5-30B-PinGrid-GGUF/discussions
- Donaciones al autor (Ko-fi): https://ko-fi.com/kabcpc
