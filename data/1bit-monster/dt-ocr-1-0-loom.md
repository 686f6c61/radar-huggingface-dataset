# 1bit-MONSTER/DT-OCR-1.0-loom

## Resumen
DT-OCR-1.0-loom es un port en formato GGUF del modelo de vision-lenguaje inclusionAI/DT-OCR-1.0, orientado a extraccion de texto en imagenes (OCR) y comprension de documentos. Lo publica 1bit-MONSTER bajo licencia Apache 2.0 y usa la libreria `loom` para ejecutarse sobre GPU AMD (RDNA 4 / RDNA 3.5) mediante `loom-serve`. El modelo base tiene 752.393.024 parametros y sigue la arquitectura `Qwen3_5ForConditionalGeneration`, con un tronco de texto hibrido GatedDeltaNet + atencion de 24 capas (hidden 1024) y una torre de vision Qwen3-VL de 12 capas con fusionado 2x2.

Esta version empaqueta el tronco textual en cuantizacion Q8_0 y el proyector de vision en BF16, ocupando un repositorio de aproximadamente 1,0 GB. El autor indica que el conjunto Q8_0 + proyector BF16 cabe en una Radeon RX 9070 XT (16 GB) o una Radeon 8060S, con un presupuesto de memoria de 7 GB configurado en las instrucciones de despliegue.

Su relevancia actual radica en que demuestra una via de despliegue de OCR multimodal 100 % local sobre GPU AMD consumer, con metricas de calidad frente al modelo BF16 de referencia (KLD de 0,001484 y 97,843 % de coincidencia top-1 en la prueba de perplejidad) y un rendimiento medido en Radeon 8060S de ~219 tok/s en decodificacion corta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal: tronco de texto GatedDeltaNet + atencion (`Qwen3_5ForConditionalGeneration`, 24 capas, hidden 1024) con torre de vision Qwen3-VL de 12 capas y fusionado 2x2 |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens configurados; el autor advierte de que no es un maximo verificado |
| Tipos de cuantizacion | Q8_0 (tronco de texto); BF16 (proyector de vision). El autor documenta tambien Q6_K, Q5_K_M, Q4_K_M y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros `DT-OCR-1.0-Q8_0.gguf` y `DT-OCR-1.0-mmproj-BF16.gguf`) |

## Arquitectura y entrenamiento
El modelo es un VLM de tipo `Qwen3_5ForConditionalGeneration` con 752 M de parametros. El tronco de texto combina capas GatedDeltaNet con capas de atencion clasica en 24 capas y dimension oculta 1024; el codificador visual procede de Qwen3-VL y descarta mediante un fusionado 2x2 de parches antes de proyectar a la espacio del modelo textual. El proyecto `loom` reempaqueta el modelo desde el snapshot `5013ff115d34528a2b99fe664cc7c03041f9bb15` de `inclusionAI/DT-OCR-1.0`, convierte a BF16 con `convert_hf_to_gguf.py` y cuantiza con `llama-quantize` desde el fork `1bit-MONSTER/llama.cpp` (commit `260742e4c871927ed7d17eb1c1138b5264407ac9`).

El autor no documenta el volumen ni la composicion del dataset de entrenamiento, la existencia de RLHF o DPO ni innovaciones de decodificacion especulativa. En el port no hay tensores MTP ni nextn, y el autor recomienda desactivar la decodificacion especulativa. La validacion de calidad del cuantizado se hizo con `llama-perplexity --kl-divergence` frente a la referencia BF16 sobre dos bloques de 512 tokens (510 posiciones puntuadas) en CPU x86 AVX512.

## Capacidades
- Extraccion de texto en imagenes (OCR) para paginas, capturas y documentos renderizados.
- Comprension de imagen y texto a texto en pipeline `image-text-to-text` (entrada multimodal, salida textual).
- Interfaz conversacional de tipo chat con formato de mensajes multi-partes (`text` + `image_url` en base64).
- Generacion de respuestas en streaming y no streaming (consistentes en las pruebas del autor, salvo en la peticion de conteo).
- Compatibilidad con endpoints OpenAI (`/v1/chat/completions`).
- Soporte de etiquetas think desactivables en el servidor (`thinking off` en las pruebas).
- Idiomas: no disponible (el autor no documenta la cobertura linguistica).
- Tool calling y agentes: no disponible (no documentado en la informacion proporcionada).

## Casos de uso
- Digitalizacion de facturas y recibos: pasar cada PDF escaneado a PNG y solicitar al modelo la extraccion del texto con `temperature=0`. El formato GGUF Q8_0 + BF16 del proyector permite ejecutarlo en una GPU AMD de 16 GB sin depender de la nube.
- Indexacion de archivo documental historico: procesar paginas a traves de `loom-serve` en bucle, guardando el texto extraido para busqueda posterior. El bajo coste de inferencia local (~219 tok/s en decodificacion corta sobre Radeon 8060S) facilita volcados por lotes.
- Extraccion de formulas y notacion LaTeX en articulos cientificos: el autor reporta CER normalizada 0 tras eliminar delimitadores LaTeX, llaves y barras invertidas, lo que resulta practico para convertir documentos cientificos a Markdown/TeX revisable.
- Extraccion de texto en pantallas y capturas para pipelines de accesibilidad o automatizacion de escritorio: el modelo acepta imagenes via `image_url` en base64, encajando en un cliente que capture la pantalla y llame al endpoint local.
- Servicio OCR autoalojado en estaciones de trabajo con GPU AMD: compatible con la API de chat completions de OpenAI, se puede integrar como sustituto local en aplicaciones existentes sin modificar el codigo cliente mas alla de la URL base.
- Clasificacion preliminar y limpieza de lotes OCR: usando `max_tokens=256` y `temperature=0` en prompts fijos, sirve para normalizar salidas antes de la revision humana, aunque el autor advierte que hay que verificar saltos de linea, puntuacion y mayusculas.
- Experimentacion de cuantizacion: el autor publica una receta reproducible con `llama-quantize` y metricas KLD comparativas entre Q8_0, Q6_K, Q5_K_M y Q4_K_M, util para quien quiera adaptar el modelo a un presupuesto de memoria concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica las siguientes mediciones propias:

| Prueba | Resultado |
|---|---:|
| OCR, 18 fixtures renderizados, Q8_0 vs referencia esperada (raw) | 10/18 |
| OCR, 18 fixtures, Q8_0 tras normalizacion NFKC, case folding, espacios y LaTeX | 18/18 (CER normalizada 0) |
| OCR, Q8_0 vs Transformers 5.27.1 CPU BF16 (raw) | 15/18 |
| OCR, Q8_0 vs Transformers 5.27.1 CPU BF16 (normalizado) | 18/18 |
| Respuestas fijas de texto | 4/4 coincidentes con la referencia |
| Streaming vs no streaming | 5/5 prompts coincidentes (en "Count to five." ambos devuelven "1") |

Calidad de cuantizacion frente a BF16 (KLD, 510 posiciones puntuadas):

| Cuantizacion | Tamano (GiB) | Top-1 coincidente (%) | KLD medio |
|---|---:|---:|---:|
| BF16 | 1,4126 | 100,000 | 0 |
| Q8_0 | 0,7561 | 97,843 | 0,001484 |
| Q6_K | 0,5865 | 93,922 | 0,011047 |
| Q5_K_M | 0,5305 | 91,373 | 0,018694 |
| Q4_K_M | 0,4778 | 87,059 | 0,046739 |

Throughput medido con Q8_0 y `loom-serve 0.2.0` en Radeon 8060S (gfx1151), thinking off, pool de 7 GB:

| Prueba | Mediana (tok/s) | Rango (tok/s) |
|---|---:|---:|
| Decode corto | 219,16 | 198,58–224,41 |
| Decode 2k | 206,42 | 198,37–210,29 |
| Decode 32k | 150,06 | 149,66–150,34 |
| Prefill 1k | 11223,35 | 11056,40–13222,30 |

El autor reporta que la medicion de prefill se trunco y el rango no consta completo en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el tronco Q8_0 ocupa 0,7561 GiB y el proyector BF16 unos 0,19 GiB (207.346.144 bytes), por lo que el modelo cabe en alrededor de 1–2 GB de pesos. El autor configura un pool de memoria de 7 GB en `loom-serve` para contexto largo.
- GPU probadas por el autor: Radeon RX 9070 XT (16 GB, RDNA 4) y Radeon 8060S (RDNA 3.5 / gfx1151, Strix Halo).
- Cabe en GPU consumer: si, al menos en las dos AMD indicadas; no hay datos de NVIDIA en la informacion proporcionada.
- Despliegue: `loom-serve` (libreria `loom`), con `hf download` y `loom-fetch` para preparar las instalaciones. El autor indica usar `--parameter_mode=preload` en la tarjeta de 16 GB probada y desactivar decodificacion especulativa (no hay tensores MTP ni nextn).
- No hay cualificacion para NPU segun el autor.
- Latencia y throughput: segun la tabla anterior, ~219 tok/s en decodificacion corta y ~150 tok/s a contexto 32k en Radeon 8060S. La latencia no se reporta de forma explicita.
- Conversiones: se puede reproducir el GGUF con `convert_hf_to_gguf.py` y `llama-quantize` del fork de llama.cpp documentado, disponible en el modelo base original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---:|---|---|---|---|
| DT-OCR-1.0-loom (este) | 752 M | 262.144 configurados (no verificado) | GGUF Q8_0 + proyector BF16, `loom-serve` | Apache 2.0 | Port optimizado para AMD RDNA 3.5/4 |
| inclusionAI/DT-OCR-1.0 | 752 M | no disponible | Safetensors (modelo original) | Apache 2.0 | Modelo base; sirve de referencia BF16 del port |
| Modelos VLM genericos de tamano ~1B | no disponible | no disponible | GGUF / safetensors | variable | No hay comparativa de rendimiento en la informacion disponible |

Los datos del modelo base no incluyen contexto declarado ni benchmarks de comparacion frente a alternativas, por lo que no se puede elaborar una tabla comparativa de rendimiento entre familias.

## Limitaciones y advertencias
- El autor advierte que la capacidad de 262.144 tokens esta configurada pero no es un maximo verificado; usar contextos muy largos puede degradar la calidad o exceder la presupuestacion de memoria (con carga on-demand fallo el presupuesto en contexto largo).
- No hay tensores MTP ni nextn: la decodificacion especulativa no esta soportada y el autor recomienda desactivarla.
- Sesgos conocidos: no se declaran en la informacion disponible.
- El OCR exigio normalizacion (NFKC, case folding, eliminacion de espacios y delimitadores LaTeX, llaves y barras invertidas) para coincidir 18/18 en los fixtures; sin normalizar solo coincide 10/18. El autor recomienda revisar saltos de linea, puntuacion y mayusculas antes de confiar en el formato.
- Errores documentados: en la peticion "Count to five." tanto en modo streaming como no streaming devuelve solo "1", lo que indica debil seguimiento de instrucciones de conteo.
- Riesgo de alucinacion: el modelo es pequeno (752 M) y especializado en OCR; no hay evaluaciones de fidelidad en dominios abiertos. Debe revisarse la salida en documentos con estructura compleja.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales declaradas en la model card; verificar los terminos del modelo base y de la libreria `loom` por separado.
- Cobertura de idiomas no documentada; no asumir calidad en idiomas no probados por el autor.
- El cuantizado Q8_0 se valido sobre una muestra pequena (510 posiciones) en un unico corpus; la propia model card lo califica como calibracion limitada.
- No hay cualificacion para NPU ni datos de soporte en GPU NVIDIA; el despliegue esta documentado exclusivamente para AMD con `loom-serve`.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin validacion amplia de la comunidad.

## Enlaces
- Hugging Face (port): https://huggingface.co/1bit-MONSTER/DT-OCR-1.0-loom
- Modelo base: https://huggingface.co/inclusionAI/DT-OCR-1.0/tree/5013ff115d34528a2b99fe664cc7c03041f9bb15
- Informe tecnico del port: REPORT.md en el repositorio del propio modelo
- Fork de llama.cpp referenciado: 1bit-MONSTER/llama.cpp, commit `260742e4c871927ed7d17eb1c1138b5264407ac9`
