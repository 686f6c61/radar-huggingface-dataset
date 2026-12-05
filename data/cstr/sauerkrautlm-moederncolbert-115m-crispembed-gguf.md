# cstr/SauerkrautLM-MoEdernColBERT-115M-CrispEmbed-GGUF

## Resumen

SauerkrautLM-MoEdernColBERT-115M-CrispEmbed-GGUF es un empaquetado en formato GGUF del modelo de recuperación ColBERT desarrollado por VAGOsolutions, publicado por el usuario cstr bajo licencia Apache-2.0. No se trata de un modelo generativo, sino de un encoder de recuperación densa basado en la arquitectura ColBERT con late interaction (MaxSim), diseñado para tareas de búsqueda y ranking de documentos. El modelo original tiene 114.696.576 parámetros (aproximadamente 115M) y su nombre sugiere una variante MoE (mixture of experts) con router de hash, aunque la model card no detalla la arquitectura interna más allá de mencionar el router.

La relevancia de este repositorio radica en que ofrece dos empaquetados: un F32 byte-preserving (459,8 MB) verificado contra el original, y un Q4_K_MIX experimental (89,5 MB) que reduce el tamaño a aproximadamente un 20% del F32 manteniendo una similitud de coseno mínima de 0,9793 en vectores de token. Está pensado para la API opt-in de texto crudo de CrispEmbed, con todas las puertas (gates) desactivadas por defecto.

El modelo está orientado a entornos CPU (el motor MoEdern es solo CPU), no dispone de pipeline declarado en Hugging Face, no se han publicado idiomas soportados ni resultados de benchmarks de recuperación (nDCG, MRR, Recall) en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ColBERT con late interaction (MaxSim); variante MoE con router de hash (MoEdern) |
| Parámetros totales | 114.696.576 (aprox. 115M) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F32 (empaquetado byte-preserving) y Q4_K_MIX (experimental); Q8_0 mencionado pero no publicado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamaño del repo | 0,5 GB |
| Archivo F32 | moedern-115m-text-f32.gguf, 459.890.432 bytes (438,59 MiB) |
| Archivo Q4_K_MIX | moedern-115m-text-q4_k-mix.gguf, 89.483.616 bytes (85,34 MiB) |
| SHA256 F32 | 4150412f66caaa058c90ad0ed6cc4e318a0ea146f4ce9e59de62f83975903766 |
| SHA256 Q4_K_MIX | 01d0e507430ba2f839709648272e3e3e622e02cc98aafac5b179e36b145db110 |
| Modelo base | VAGOsolutions/SauerkrautLM-MoEdernColBERT-115M (revisión 66380d2ade3b5027bba83bdcdba052d0bb86dcdb) |
| Descargas | 140 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base es un encoder ColBERT de 115M parámetros con late interaction, donde la puntuación de relevancia se calcula mediante MaxSim entre las representaciones de tokens de consulta y documento. La variante MoEdern incorpora un router de hash para seleccionar los dos expertos principales por token; la model card advierte que este router produce elecciones de experto casi empatadas (near-tie top-2), de modo que una pequeña perturbación numérica puede invertir el experto elegido para un token concreto, lo que domina el error mínimo observado en la cuantización.

El repositorio no entrena ni ajusta nada: es un reempaquetado (packing) del checkpoint upstream, primero en F32 byte-preserving con metadatos de tokenizer, y después una cuantización Q4_K_MIX generada con `tools/moedern-colbert/quantize_q4k_mixed.py` y el cuantizador C portable `tests/moedern-q4k`. En la receta Q4_K_MIX, las 52 matrices multiplicables cuantizables del motor se almacenan en Q4_K (filas de ancho 640 rellenadas con ceros hasta 768), mientras que embeddings, router, normas, convoluciones depthwise y cabeza densa permanecen en F32. No se proporcionan datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Recuperación densa de documentos mediante late interaction ColBERT (puntuación MaxSim entre tokens de consulta y documento).
- Codificación de texto crudo a vectores de token y matrices de similitud, a través de la API opt-in MoEdern de CrispEmbed.
- Expansión de consultas (query expansion) verificada de forma exacta en IDs de token y máscaras.
- Soporte de clientes C, Python y CLI (verificados en Linux x64 CPU); clientes públicos C#, Rust, Dart y HTTP no medidos.
- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-step.
- No se documentan capacidades multilingües ni modo thinking, visión o audio.

## Casos de uso

- Búsqueda semántica en corpus documentales: el modelo genera representaciones de token por documento y consulta, y la puntuación MaxSim permite ranking fino; adecuado por su tamaño reducido (85-438 MiB) para desplegarse en servidores sin GPU.
- Motor de recuperación en pipelines RAG: al ser un encoder ColBERT de 115M, puede integrarse como etapa de retrieval en sistemas de generación aumentada, siempre que se use un único archivo (F32 o Q4_K_MIX) para codificar toda la colección.
- Indexación en entornos con recursos limitados: el archivo Q4_K_MIX de 85,34 MiB permite almacenar el modelo en dispositivos con poca memoria, aunque su calidad de recuperación no está medida.
- Evaluación y reproducibilidad de cuantizaciones: el repositorio incluye recibos (receipts) con hashes SHA256 y comparaciones de similitud de coseno, útil para investigar el impacto de la cuantización 4-bit en encoders ColBERT.
- Despliegue en CPU para servicios de búsqueda internos: el motor MoEdern es solo CPU, lo que encaja en infraestructura sin aceleradores y con latencia predecible.
- Pruebas de integración de la API CrispEmbed: los gates `CRISPEMBED_MOEDERN_*` permiten activar el modelo de forma opt-in para validar la integración antes de producción.

## Benchmarks y rendimiento

La model card incluye una tabla de calidad de cuantización frente al modelo original congelado (diez casos de texto crudo, builds portables en CPU):

| Paquete | Tamaño | Estado | IDs/máscaras | Coseno mínimo vector token x86 / ARM | Coseno mínimo matriz por caso | Error máx. MaxSim | SciFact nDCG@10 | Clientes públicos |
|---|---:|---|---|---|---|---|---|---|
| F32 | 438,59 MiB | referencia | exacto | 1,000000 | 1,000000 | 5,7e-06 | no medido | C/Python/CLI |
| Q8_0 (no publicado) | 134,55 MiB | falla umbral 0,97 | exacto | 0,9670 | 0,9949 | 0,539 | no medido | no medido |
| Q4_K_MIX (publicado) | 85,34 MiB | experimental | exacto | 0,9793 / 0,9789 | 0,9933 | 0,520 | no medido | no medido |

Puntuaciones MaxSim en tres pares congelados: q-de|d-de 14,806 frente a 14,842 del original; q-empty|d-one 16,210 frente a 16,203; q-markers|d-unicode 15,992 frente a 16,512. Los presupuestos estrictos de 0,002 absoluto y 0,99999 de coseno no se cumplen (esperado en 4 bits). No se han publicado resultados de benchmarks de recuperación (nDCG, MRR, Recall, top-1 agreement) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el motor MoEdern es solo CPU. El modelo F32 ocupa 438,59 MiB y el Q4_K_MIX 85,34 MiB en disco/memoria.
- GPU: no soportada (el motor es CPU-only); no se han verificado ejecuciones en GPU.
- Consumer GPU: no aplica por la restricción de CPU del motor; el tamaño del modelo cabría en cualquier GPU moderna, pero no está soportado.
- Plataformas verificadas: Linux x64 CPU (C/Python/CLI); ARM Neoverse-N2 verificado para el Q4_K_MIX.
- Opciones de despliegue: API opt-in de CrispEmbed con los gates `CRISPEMBED_MOEDERN_PUBLIC_TEXT`, `_PACKED`, `_TEXT_COMPOSED`, `_TEXT_FRONTEND`, `_COLBERT`, `_FAMILY`, `_FAST`, `_QUANT`, `_Q4_K_PADDED` y `_Q4_K_MIXED`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SauerkrautLM-MoEdernColBERT-115M (este) | 114,7M | no disponible | GGUF (F32, Q4_K_MIX) | Apache-2.0 | ColBERT MoE con router de hash; solo CPU vía CrispEmbed |
| VAGOsolutions/SauerkrautLM-MoEdernColBERT-115M (base) | 114,7M | no disponible | safetensors | Apache-2.0 | Checkpoint original upstream |
| ColBERTv2 (referencia de la familia) | no disponible | no disponible | safetensors | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativo con alternativas en la información disponible.

## Limitaciones y advertencias

- El paquete Q4_K_MIX es experimental: la calidad de recuperación no se ha medido y no debe mezclarse con índices construidos con el paquete F32; hay que recodificar toda la colección con un único archivo.
- El router de hash del MoE produce elecciones top-2 casi empatadas; pequeñas perturbaciones pueden invertir el experto de un token y dominar el error mínimo.
- Los presupuestos estrictos de fidelidad (0,002 absoluto / 0,99999 coseno) no se cumplen en Q4_K_MIX.
- No verificado en GPU, otras plataformas distintas de Linux x64 y ARM Neoverse-N2, ni en entradas largas más allá del panel de diez casos.
- No se han medido clientes públicos C#, Rust, Dart ni HTTP.
- No es un modelo generativo: no sirve para chat, tool calling ni razonamiento; su uso es exclusivamente de recuperación.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación (no aplica al no generar texto).
- Licencia Apache-2.0 permite uso comercial, pero el aviso de cambios (sección 4(b)) debe respetarse; los archivos upstream se mantienen sin modificar en `upstream/`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/SauerkrautLM-MoEdernColBERT-115M-CrispEmbed-GGUF
- Modelo base: https://huggingface.co/VAGOsolutions/SauerkrautLM-MoEdernColBERT-115M/tree/66380d2ade3b5027bba83bdcdba052d0bb86dcdb
- Documentación de la cuantización Q4_K_MIX: `docs/moedern-q4k-mixed.md` (referenciada en la model card, sin URL pública)
- Recibo de calidad: `tests/results/moedern-colbert/q4k-lane-115m.json` (referenciado, sin URL pública)
