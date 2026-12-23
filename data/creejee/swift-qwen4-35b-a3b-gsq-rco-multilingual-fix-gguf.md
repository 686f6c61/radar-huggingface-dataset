# CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF es una distribucion cuantizada en formato GGUF de un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) basado en la familia Qwen4, publicada por el usuario CreeJee en Hugging Face. El paquete combina el modelo base ukisai/Swift-Qwen4-35B-A3B con la matriz de cuantizacion GSQ-RCO de ISTA-DASLab y dos LoRA fusionados: Baguvics langleak-fix (correccion de fugas de contexto largo) y LPFchan Multilingual-Fix v3.2 (mejora multilingue en la cabeza de salida).

El resultado es un modelo de aproximadamente 56.376 millones de parametros totales (denominacion comercial 35B-A3B, es decir, unos 35.000 millones totales con unos 3.000 millones activos por token) que se ofrece en cuatro niveles de cuantizacion de 2 a 3,5 bits por peso, con un shard separado para los embeddings por capa (PLE) y un proyector visual BF16. La relevancia principal es que permite ejecutar un MoE multimodal de gran tamano en equipos de consumo con 8-12 GB de VRAM y 32 GB de RAM, manteniendo compatibilidad directa con llama.cpp, LM Studio, Ollama, Unsloth y Strata.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no se dispone de evaluaciones independientes ni de resultados de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (GDN/attention) y bloque MTP (multi-token prediction) para decodificacion especulativa; pipeline image-text-to-text |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); denominacion comercial 35B-A3B |
| Parametros activos | No disponible de forma explicita; la denominacion A3B sugiere del orden de 3.000 millones activos por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); PLE en IQ4_NL u opcional Q8_0; proyector visual BF16; tensores de tronco y cabeza en Q8_0 |
| Idiomas soportados | No disponible (la model card menciona un parche multilingue y la etiqueta korean, sin lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards 00001-of-00002 y 00002-of-00002), mas mmproj BF16 y drafters MTP en GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts con atencion hibrida: la model card menciona proyecciones GDN (gated delta network) junto con atencion clasica, y un bloque MTP (blk.40) que actua como drafter para decodificacion especulativa. El modelo incluye un proyector visual (mmproj-Qwen4-35B-A3B-BF16.gguf, 0,84 GiB) que habilita la entrada de imagen junto con texto, y un shard independiente para los embeddings por capa (PLE / Engram), lo que reduce la huella de memoria del tronco principal.

El proceso de construccion descrito por el autor es un merge en una sola pasada en FP32 a partir de pesos BF16 puros: se aplicaron los deltas de Baguvics langleak-fix (scale 1.0, 190 modulos del tronco) y LPFchan Multilingual-Fix v3.2 (rank 37, scale 0.80, sobre lm_head), se mapearon al layout GGUF de qwen4exp (PERM32 / gdn_index) y se cuantizaron una sola vez a Q8_0 para evitar la deriva de doble cuantizacion en 2 y 3 bits. Los informes de fidelidad incluidos en el repositorio reportan un coseno medio de 0,999977 (minimo 0,999943) en los 130 tensores del tronco frente al objetivo FP32, y 0,999984 en output.weight. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline conversational).
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector visual BF16.
- Soporte multilingue mejorado respecto al base gracias al LoRA Multilingual-Fix v3.2 fusionado en lm_head.
- Correccion de fugas de contexto largo (langleak-fix) aplicada sobre 190 modulos del tronco.
- Decodificacion especulativa mediante drafters MTP incluidos (dflash-Qwen4-35B-A3B en Q8_0 de 431 MB y Q4_K_M de 240 MB).
- Compatibilidad con endpoints y herramientas de inferencia habituales: llama.cpp, Unsloth, LM Studio, Ollama, Strata (v0.2.29+) y Basalt.
- No se documenta de forma explicita soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente conversacional multilingue en local: el modelo puede atender conversaciones multi-turno en varios idiomas gracias al parche Multilingual-Fix, y su cuantizacion IQ2_S/Q2_K_XL permite desplegarlo en un portatil con 8-12 GB de VRAM y 32 GB de RAM.
- Analisis de imagenes con descripcion textual: el proyector visual BF16 permite enviar capturas, diagramas o documentos escaneados y obtener resumenes o extraccion de informacion, integrándose en pipelines de procesamiento documental.
- Generacion de codigo asistida en estaciones de trabajo sin GPU de datacenter: al ser compatible con llama.cpp y LM Studio, puede usarse como backend local de extensiones de editor con cuantizacion IQ3_S para mayor fidelidad.
- Razonamiento sobre contextos largos en entornos con memoria limitada: el parche langleak-fix corrige fugas de contexto, lo que lo hace adecuado para resumir documentos extensos siempre que se confirme la ventana real (no disponible en la informacion).
- Despliegue en servidores modestos con Ollama o Strata: el formato GGUF y los shards separados permiten servir el modelo en maquinas de 64 GB de RAM usando el shard PLE en Q8_0 (20,27 GiB) para mayor precision.
- Aceleracion de inferencia en produccion: los drafters MTP incluidos permiten decodificacion especulativa en llama.cpp, reduciendo la latencia por token en tareas de generacion larga.
- Evaluacion comparativa de tecnicas de cuantizacion: al ofrecer cuatro niveles GSQ-RCO con informes de fidelidad, es util como banco de pruebas para medir el impacto de la cuantizacion en un MoE multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye una figura de benchmarks upstream (assets/plots/Qwen4-35B-A3B-benchmarks_bars.png) procedente de ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, pero los valores concretos no aparecen en el texto proporcionado y no deben inferirse.

Si se dispone de datos de fidelidad del merge (no son benchmarks de tarea):

| Ambito | Metrica | Valor |
|---|---|---|
| 130 tensores del tronco GGUF | Coseno de pesos vs objetivo FP32 | medio 0,999977 / minimo 0,999943 |
| 130 tensores del tronco GGUF | Ratio de proyeccion direccional | medio 1,000207 / minimo 0,985433 |
| Capas muestreadas (blk.0, 3, 20, 39) | Coseno del subespacio de entrada LoRA | minimo 0,970685 |
| output.weight (248.320 x 2.048) | Coseno de pesos / ratio de proyeccion | 0,999984 / 0,999999 |
| output.weight, filas activas (223.789) | Coseno fila a fila del delta | medio 0,999490 |

## Requisitos de hardware

- VRAM/RAM estimada por variante (excluyendo vision):
  - IQ2_S: 13,19 GiB (shard 1) + 10,73 GiB (PLE IQ4_NL) = 23,91 GiB totales.
  - Q2_K_XL: 14,12 GiB + 10,73 GiB = 24,85 GiB.
  - IQ3_XXS: 15,08 GiB + 10,73 GiB = 25,81 GiB.
  - IQ3_S: 16,02 GiB + 10,73 GiB = 26,75 GiB.
  - PLE opcional Q8_0: 20,27 GiB (sustituye al shard 2 IQ4_NL en equipos con 64 GB o mas de RAM).
  - Proyector visual mmproj BF16: 0,84 GiB.
  - Drafters MTP: 431 MB (Q8_0) o 240 MB (Q4_K_M).
- Escenario recomendado por el autor: GPU de 8-12 GB + 32 GB de RAM con IQ2_S o Q2_K_XL, manteniendo el PLE en RAM del host si es necesario.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: si, en el rango de 8-12 GB de VRAM con las variantes de 2 bits y descargando el shard PLE a RAM; las variantes de 3,5 bits requieren mas VRAM o offload parcial.
- Opciones de despliegue: llama.cpp, Unsloth, LM Studio, Ollama, Strata (v0.2.29+) y Basalt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, las alternativas directas dentro del propio ecosistema son las variantes upstream del mismo modelo:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF | 56,38 B totales (A3B) | no disponible | Apache-2.0 | GGUF, 23.721 descargas |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | Hugging Face (base) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | Hugging Face (matriz GSQ-RCO) |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | LoRA | no disponible | no disponible | Hugging Face (adaptador) |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA | no disponible | no disponible | Hugging Face (adaptador) |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de tarea para esta variante concreta; el rendimiento real tras el merge y la cuantizacion a 2-3,5 bits no esta verificado de forma independiente.
- Las cuantizaciones IQ2_S y Q2_K_XL (2,75-3,00 bpw) implican perdida de precision notable en tareas sensibles; el autor recomienda IQ3_S como la de mayor precision GSQ.
- La longitud de contexto real no esta documentada; el parche langleak-fix mitiga fugas, pero no se especifica la ventana soportada.
- No hay lista de idiomas soportados; el parche multilingue mejora el comportamiento, pero no garantiza cobertura completa.
- El modelo es un merge de terceros sobre un modelo base comunitario (Qwen4-35B-A3B), no una publicacion oficial del laboratorio original; la trazabilidad de datos de entrenamiento es limitada.
- La licencia Apache-2.0 se aplica al paquete, pero deben verificarse las licencias de los componentes fusionados (LoRA de Baguvics y LPFchan, matriz GSQ-RCO de ISTA-DASLab y drafters DFlash, que incluyen DFLASH_LICENSE y DFLASH_NOTICE).
- El despliegue requiere gestionar dos shards y, opcionalmente, el shard PLE en RAM; una configuracion incorrecta de nombres de archivo impide la carga.
- Riesgo de alucinacion no cuantificado; al ser un modelo multimodal, los errores en la interpretacion de imagenes pueden propagarse a la respuesta textual.
- El repositorio ocupa 97,6 GB, lo que exige planificar el almacenamiento antes de descargar todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Matriz GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
