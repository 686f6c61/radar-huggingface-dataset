# CanadaApollo6/Ornith-1.5-122B-M3TiS-v2

## Resumen

Ornith-1.5-122B-M3TiS-v2 es un paquete de inferencia publicado por CanadaApollo6 para el modelo Ornith-1.5-122B, un transformer MoE con vision (pipeline image-text-to-text) de 122.000 millones de parametros nominales, 48 capas y 256 expertos por capa, de los cuales se activan 8 por token. El bundle empaqueta el checkpoint cuantizado en EXL3 (expertos enrutados a 3 bits, tronco a 6 bits), el codificador visual, los tensores de atencion y cabeza, y un side-adapter opcional Block-Exit Ark-GDN V3 para inferencia de contexto largo.

Su relevancia practica es que permite ejecutar un modelo de 122B en una unica RTX 3090 de 24 GiB de VRAM, descargando los expertos enrutados a RAM del sistema (hasta 30 GiB de cache de expertos) mediante el motor M3TiS. El side-adapter Ark-GDN reduce la retencion de KV global al 15% con un coste de 27,47 MiB (14.285.760 parametros, menos del 0,012% del modelo), habilitando ventanas de hasta 131.072 tokens con calidad medida en tareas de needle retrieval.

El modelo se distribuye bajo licencia MIT, con aviso Apache 2.0 de los pesos fundacionales Qwen. El repo ocupa 50,4 GB y el autor recomienda 47 GiB de NVMe para el bundle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (Gated DeltaNet) y capas de atencion completa; codificador visual incluido |
| Parametros totales | 122B (nominal, segun nombre del modelo; recuento no verificado) |
| Parametros activos | 8 de 256 expertos por capa, en 48 capas (numero exacto de parametros activos no disponible) |
| Longitud de contexto | Hasta 131.072 tokens con el side-adapter Ark-GDN (`--max-ctx 131072`); contexto nativo no disponible |
| Tipos de cuantizacion | EXL3: expertos enrutados a 3 bits, tronco a 6 bits, escalas FP16; side-adapter en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT (checkpoint y cuantizacion); pesos Qwen fundacionales bajo Apache 2.0 |
| Formato de pesos | `experts.m3tis` (pack propietario M3TISPK1, 40,50 GiB) + safetensors (2 shards) + index JSON |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 48 capas que enruta cada token a 8 de 256 expertos. La arquitectura combina 12 capas de atencion completa con 36 capas recurrentes nativas (tipo Gated DeltaNet), lo que reduce el coste de atencion en secuencias largas. El bundle incluye el codificador visual y los tensores de cabeza y vision provenientes de Mia-AiLab, y omite la red MTP (multi-token prediction) del checkpoint original.

La cuantizacion EXL3 fue realizada por davetha: expertos enrutados a 3 bits y tronco a 6 bits, con escalas en FP16 almacenadas en los shards densos. El side-adapter Block-Exit Ark-GDN V3 (27,47 MiB, 14.285.760 parametros) fue destilado contra `ornith-ai/Ornith-1.5-122B` y adapta solo las 12 capas de atencion completa, dejando intactas las 36 capas recurrentes. Su funcion es mantener una retencion de KV global del 15% con una rama Gated DeltaNet de coste O(1) para los bloques expulsados. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `conversational`).
- Comprension de imagen y texto (pipeline `image-text-to-text`, con `preprocessor_config.json` para el codificador visual).
- Razonamiento y generacion de codigo: el side-adapter se evaluo en tareas de code-haystack y needle retrieval sobre contexto largo.
- Recuperacion de informacion en contexto largo: needle retrieval simple y multi-key medido hasta 32K tokens con el side-adapter activo.
- Seguimiento de variables (variable tracking) en secuencias largas.
- Inferencia con ventana extendida a 131.072 tokens mediante `--max-ctx 131072` y `--ark-gdn`.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar contratos, informes o articulos de hasta 131.072 tokens combinando texto y capturas, usando el side-adapter Ark-GDN para mantener el KV global al 15% y liberar VRAM.
- Busqueda de agujas en corpus largos: con needle retrieval medido en 8/8 a 4K, 16K y 32K (escala 1,00), es adecuado para localizar pasajes concretos en logs, expedientes o bases documentales.
- Seguimiento de variables en cadenas de razonamiento: la evaluacion de variable tracking (11/12 a escala 1,00, 68/68 a escala 0,85) lo hace util para tareas de estado multi-paso sobre contexto largo.
- Asistente de codigo sobre repositorios: las pruebas de code-haystack (8/8 en single-needle a 32K y 8/8 en multi-key a 16K) indican viabilidad para responder preguntas sobre codebases extensos.
- Despliegue en estacion de trabajo con una sola GPU consumer: con una RTX 3090 de 24 GiB y 64 GiB de RAM del sistema, permite servir un 122B MoE en local sin cluster, util para prototipado y evaluacion privada de datos.
- Chat multimodal con contexto largo: el pipeline image-text-to-text y el chat template Jinja permiten construir asistentes conversacionales que alternan imagenes y texto en hilos extensos.
- Evaluacion de tecnicas de compresion de KV: el side-adapter Ark-GDN con `--ark-gdn-threshold-scale` ajustable (por ejemplo 0,85) sirve como banco de pruebas para estudiar el compromiso entre velocidad de decodificacion y recall multi-hop.

## Benchmarks y rendimiento

Datos del side-adapter Ark-GDN V3 sobre validacion FineWeb-Edu (perplejidad, ventanas 1K / 2K):

| Configuracion | Perplejidad 1K / 2K | KV global retenido |
|---|---|---|
| Teacher (sin compresion) | 8,530 / 8,025 | 100% |
| Con side-adapter Ark-GDN | 8,649 / 8,128 | 14,9% |
| Sin rama GDN | 8,901 / 8,520 | 14,9% |

FineWeb-Edu streaming needle retrieval (escala 1,00, 11,1%-19,4% de KV global):

| Tarea | 4K | 8K | 16K | 32K |
|---|---|---|---|---|
| Single-needle | 8/8 | 7/8 | 8/8 | 8/8 |
| Multi-key | 24/24 (4K-16K) | - | - | - |
| Variable tracking | 11/12 | - | - | - |

A escala 0,85 el total combinado de las tres tareas es 68/68. En code-haystack streaming (escala 1,00, 14,5%-17,0% de KV global): 8/8 en single-needle a 32K y 8/8 en multi-key a 16K (24/24 multi-key en 4K-16K a escala 0,85).

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: RTX 3090 de 24 GiB como referencia del autor; los expertos enrutados (40,50 GiB) residen en RAM del sistema con cache de hasta 30 GiB.
- RAM del sistema: 64 GiB en la estacion de referencia, mas espacio adicional para el loader y el sistema operativo.
- Almacenamiento: 47 GiB en NVMe para el bundle, mas espacio para drafter, adapter o caches locales.
- GPU recomendadas: RTX 3090 (24 GiB) segun el autor; no se documentan otras configuraciones.
- Despliegue: motor M3TiS (`metis pull` / `metis run`, servidor local en `http://127.0.0.1:8080`; `m3tis serve` con `--ark-gdn` y `--max-ctx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Drafter opcional: el catalogo M3TiS empareja el modelo con `incoai/Ornith-1.5-122B-DFlash2` para decodificacion especulativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-M3TiS-v2 | 122B (MoE, 8/256 expertos) | 131.072 con Ark-GDN | EXL3 3/6 bits | MIT + Apache 2.0 | Hugging Face (39 descargas) |
| ornith-ai/Ornith-1.5-122B | 122B | no disponible | BF16 (checkpoint base) | MIT | Hugging Face |
| davetha/Ornith-1.5-122B-EXL3-3bpw-mixed | 122B | no disponible | EXL3 3 bpw mixto | MIT | Hugging Face |
| Mia-AiLab/Ornith-1.5-122B-EXL3-EAQv1-4-bpw | 122B | no disponible | EXL3 EAQv1 4 bpw | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros de 122B no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El bundle esta orientado exclusivamente al motor M3TiS y al formato `experts.m3tis`; no es directamente cargable en vLLM, llama.cpp u otros runners estandar.
- Requiere Linux y una RTX 3090 de 24 GiB con 64 GiB de RAM; el rendimiento depende de la cache de expertos en RAM del sistema.
- El side-adapter Ark-GDN introduce una degradacion de perplejidad de aproximadamente 0,10-0,12 puntos frente al teacher (8,649/8,128 frente a 8,530/8,025) al retener solo el 14,9% del KV global.
- La escala 1,00 del side-adapter falla en 1 de 8 casos de needle retrieval a 8K y en 1 de 12 de variable tracking; bajar `--ark-gdn-threshold-scale` a 0,85 recupera el 68/68 pero reduce la velocidad de decodificacion.
- Se omite la red MTP del checkpoint original, lo que puede afectar a tecnicas de decodificacion especulativa nativas.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- La licencia MIT cubre el checkpoint Ornith y la cuantizacion, pero los pesos Qwen fundacionales mantienen el aviso Apache 2.0; revisar ambos terminos antes de uso comercial.
- El modelo tiene 39 descargas y 0 likes; es un artefacto reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/CanadaApollo6/Ornith-1.5-122B-M3TiS-v2
- Checkpoint base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Checkpoint EXL3: https://huggingface.co/davetha/Ornith-1.5-122B-EXL3-3bpw-mixed
- Checkpoint donante: https://huggingface.co/Mia-AiLab/Ornith-1.5-122B-EXL3-EAQv1-4-bpw
- Drafter emparejado: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
- Side-adapter Ark-GDN: https://github.com/CanadaApollo6/ark-gdn
