# Hygaard/Ling-3.3-Flash-Unshackled-oQ3h-v1-3.23bpw-MLX-256GB

## Resumen

Ling 3.3 Flash Unshackled (oQ3h v1, 3,23 BPW) es una cuantizacion MLX del checkpoint FP8 de Ling 3.3 Flash editado por OBLITERATUS, preparada por Hygaard para ejecutar el modelo completo en un Mac con 256 GB de memoria unificada. Es un modelo MoE multimodal (image-text-to-text) construido sobre la arquitectura `bailing_moe_v3_vl`, con atencion hibrida KDA/CSA y torre de vision, segun los tags y el mapa de bloques de la model card.

La version cuantizada reduce los 564.465.283.888 pesos escalares originales a 3,23 bits por peso, con los expertos enrutados en 3 bits y el resto en BF16, F32 o Q8/g64. El repositorio ocupa 446,8 GB e incluye el drafter DSpark para decodificacion especulativa, lo que permite cargar todos los expertos en memoria unificada y dejar margen para el contexto.

Su relevancia practica reside en que demuestra que un MoE multimodal de este tamano puede ejecutarse en hardware Apple Silicon de gama alta: en un M5 Ultra Mac Studio el autor reporta unos 1.000 tokens/s de prefill y 37–38 tokens/s de generacion con DSpark activado. Requiere una build especifica de oMLX con soporte de Ling 3.3 Flash y los kernels nativos oQh, ya que oMLX 0.8.9 estandar no carga el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe_v3_vl` (MoE multimodal con atencion hibrida KDA/CSA y torre de vision) |
| Parametros totales | no disponible (la model card no indica el recuento; los tensores empaquetados suman 564.465.283.888 pesos escalares originales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit oQh v1 con escalas de fila BF16 en expertos enrutados; Q8/g64 (8-bit afino, grupos de 64) en seis proyecciones KDA; resto en BF16 y F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (141 archivos de pesos, 212,01 GiB; descarga completa con DSpark 223,99 GiB) |
| Libreria | mlx |
| Modelo base | OBLITERATUS/Ling-3.3-flash-OBLITERATED (checkpoint FP8 editado, a su vez derivado de inclusionAI/Ling-3.3-flash) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `bailing_moe_v3_vl` de inclusionAI: un transformer de mezcla de expertos con 63 capas de atencion lineal KDA y bloques CSA intercalados, segun se desprende del mapa de bloques y de la descripcion de la cuantizacion. La torre de vision mantiene precision original (BF16) y existe un proyector de vision, de modo que el modelo procesa texto, imagenes y video dentro de un mismo backbone. Los expertos enrutados son 34.816 en total y las proyecciones gate, up y down de todos ellos se cuantizaron a 3 bits; los routers y la torre de vision conservan su precision original.

La rama de cuantizacion que origina esta ficha es un proceso de post-entrenamiento, no un entrenamiento adicional. Hygaard convirtio el checkpoint FP8 de OBLITERATUS (que a su vez parte de Ling 3.3 Flash de inclusionAI) a 3,23 BPW calibrando con 391.636 tokens en 2.014 secuencias, que incluyen chat, codigo, prosa y 26 ejemplos de imagen y video; cada experto enrutado vio al menos 26 tokens y los mas activos hasta 512 activaciones. Fuera de los expertos, seis proyecciones KDA (`q`, `k`, `v`, `f`, `g`, `o`) se guardan en Q8/g64 y el resto se expandio a BF16. El repositorio incluye el drafter BF16 de inclusionAI (`dspark/`) para decodificacion especulativa via MTP con profundidad fija 2. No hay informacion en la model card sobre datos de entrenamiento originales ni sobre procesos de RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: entrada de texto, imagen y video (`pipeline_tag: image-text-to-text`; el autor indica haber probado los tres).
- Mezcla de expertos con 34.816 expertos enrutados, orientada a alto rendimiento por token activo.
- Atencion hibrida con capas KDA (atencion lineal) y bloques CSA, pensada para contexto largo con coste reducido.
- Decodificacion especulativa opcional mediante DSpark (Lightning MTP, profundidad fija 2), que acelera la generacion alrededor de un 50 % segun las mediciones del autor.
- Variante "abliterated" (Unshackled) respecto al modelo original, con las restricciones de rechazo editadas por OBLITERATUS.
- Idiomas concretos: no disponible.
- Soporte de tool calling y comportamiento de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac Studio con 256 GB: ejecucion del modelo completo en memoria unificada mediante oMLX, util para entornos donde no se quiere enviar datos a la nube. El modelo cabe con todos los expertos cargados y margen para contexto.
- Analisis de documentos con imagen y texto: el pipeline image-text-to-text permite describir capturas, diagramas o paginas escaneadas junto a preguntas en lenguaje natural, usando la torre de vision en BF16.
- Procesado de video en local: el autor confirma pruebas con video; sirve para resumenes o preguntas sobre fotogramas en flujos de revision sin infraestructura GPU.
- Generacion de texto y codigo en lote: con 37–38 tokens/s y prefill de ~1.000 tokens/s, es viable para tareas por lotes no interactivas (resumenes, transcripciones, clasificacion) en un solo equipo.
- Evaluacion de modelos abliterated: interesante para investigadores que comparan el efecto de la edicion de rechazo frente al Ling 3.3 Flash original, ya que el autor publica metricas de perplejidad y divergencia KL respecto al FP8 de referencia.
- Investigacion de cuantizacion MoE a muy bajo bit: el modelo documenta una receta reproductible (3 bits en expertos, Q8/g64 en KDA, calibracion de 391.636 tokens) que puede servir de base para experimentos propios en Apple Silicon.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Si ofrece metricas de fidelidad de la cuantizacion frente al checkpoint FP8, calculadas sobre 126 ejemplos de 11 categorias y 35.108 posiciones de siguiente token:

| Metrica | V1 | V2 |
|---|---:|---:|
| Perplejidad (FP8: 7,23662) | 7,12383 | 7,25117 |
| Divergencia KL media respecto a FP8 (nats) | 0,077667 | 0,074841 |
| Misma prediccion top que FP8 | 88,24 % | 88,79 % |
| Prediccion del cuant dentro del top 2 de FP8 | 96,00 % | 96,32 % |
| Prediccion del cuant dentro del top 5 de FP8 | 99,34 % | 99,39 % |
| Predicciones cambiadas donde FP8 tenia >=90 % de confianza | 7 / 12.721 | 8 / 12.721 |

Rendimiento en M5 Ultra Mac Studio, un stream, greedy, 2.048 tokens de salida y modo thinking desactivado:

| Prompt | Prefill (DSpark) | Decode (sin DSpark) | Decode (DSpark) |
|---|---:|---:|---:|
| 4K | 989 | 24,9 | 37,2 |
| 8K | 970 | 24,6 | 38,0 |

Ratas en tokens/s. El DSpark aumenta la velocidad de generacion alrededor de un 50 %; en un prompt de 8K, una respuesta de 2.048 tokens tardo 62 s con DSpark frente a 92 s sin el, incluyendo prefill. El pico de memoria subio de 216 GiB a 228 GiB con el drafter. Los 4.096 tokens de salida coincidieron con y sin DSpark en las pruebas del autor.

## Requisitos de hardware

- Memoria: 212,01 GiB solo en tensores empaquetados; 223,99 GiB de descarga completa con DSpark. El pico medido en inferencia es de 216 GiB sin drafter y 228 GiB con drafter, por lo que se recomienda un Mac con 256 GB de memoria unificada.
- GPU compatibles: Apple Silicon de gama alta; el autor lo probo en un M5 Ultra Mac Studio. No hay datos de ejecucion en GPU NVIDIA o AMD.
- Cabida en consumer GPU: no cabe en ninguna tarjeta de consumo por el tamano del modelo (mas de 200 GiB), ni siquiera en configuraciones multi-GPU de consumo habituales.
- Despliegue: oMLX con la build con soporte de Ling 3.3 Flash y los kernels nativos oQh (probado con la build del PR #7096 de jundot/omlx); oMLX 0.8.9 estandar no puede cargar el modelo. MLX 0.32.5 y paso de prefill de 512 tokens en las pruebas del autor, con carga como VLM y offload de expertos desactivado.
- Decodificacion especulativa: activar Lightning MTP con profundidad fija 2 en oMLX para usar DSpark.
- Latencia y throughput: ~989 tokens/s de prefill con prompt de 4K (970 con 8K) y 24,6–24,9 tokens/s de decode sin DSpark; 37,2–38,0 tokens/s con DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling 3.3 Flash Unshackled oQ3h v1 (esta ficha) | No disponible (564.465.283.888 pesos escalares originales) | no disponible | Perplejidad 7,12383 frente a FP8 de 7,23662; ~38 tokens/s en M5 Ultra | MIT | Hugging Face, formato MLX |
| Ling 3.3 Flash (inclusionAI) | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face (`inclusionAI/Ling-3.3-flash`) |
| Ling 3.3 Flash OBLITERATED (OBLITERATUS) | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face, checkpoint FP8 |
| Ling 3.3 Flash Unshackled oQ3h v2 | No disponible | no disponible | Perplejidad 7,25117; KL 0,074841 | MIT (segun ficha V1; V2 no confirmado) | Hugging Face, repositorio separado |

Algunos datos de los modelos comparados no estaban en la informacion proporcionada; en esos casos se indica "no disponible" en lugar de inferirlos.

## Limitaciones y advertencias

- Es un modelo "abliterated": se han eliminado o reducido los mecanismos de rechazo del modelo original, por lo que puede responder a peticiones que el Ling 3.3 Flash estandar rechazaria. Esto traslada la responsabilidad de filtrado al despliegue.
- Riesgo de alucinacion: no hay evaluaciones de veracidad en la informacion proporcionada; como cualquier modelo generativo y cuantizado agresivamente, puede producir contenido erroneo con aparente confianza.
- Cuantizacion a 3,23 BPW: aunque la perplejidad medida es ligeramente inferior a la del FP8, el autor documenta cambios en predicciones de alta confianza (7 de 12.721) y una coincidencia de top-1 del 88,24 %. Para tareas sensibles conviene validar frente al checkpoint FP8 o BF16.
- Requiere software especifico: oMLX 0.8.9 estandar no carga el modelo; hace falta la build con soporte de Ling 3.3 Flash y kernels oQh nativos, lo que limita la portabilidad a otros runtimes.
- Hardware muy restringido: mas de 200 GiB de pesos implican memoria unificada de 256 GB; no es desplegable en GPU de consumo ni en servidores con menos memoria.
- Idiomas soportados: no disponibles en la informacion proporcionada, por lo que no se puede garantizar calidad multilingue.
- Parametros activos, contexto maximo y comportamiento en tool calling no constan; no deben asumirse.
- Licencia MIT heredada de la cadena de derivados: conviene revisar las condiciones del modelo base de inclusionAI antes de uso comercial. El repositorio es un derivado comunitario (Hygaard), sin garantia de mantenimiento.
- El recuento de parametros no esta verificado; la model card pide no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hygaard/Ling-3.3-Flash-Unshackled-oQ3h-v1-3.23bpw-MLX-256GB
- Version V2: https://huggingface.co/Hygaard/Ling-3.3-Flash-Unshackled-oQ3h-v2-3.23bpw-MLX-256GB
- Checkpoint base OBLITERATED: https://huggingface.co/OBLITERATUS/Ling-3.3-flash-OBLITERATED
- Modelo original Ling 3.3 Flash: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Build de oMLX con soporte de Ling 3.3 Flash: https://github.com/Hygaard/omlx/tree/ecb187e826b3fb9be23709d9ca8a965928c38dda
- PR #7096 de oMLX: https://github.com/jundot/omlx/pull/7096
