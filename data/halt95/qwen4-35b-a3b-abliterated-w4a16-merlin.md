# halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin

## Resumen

Qwen4-35B-A3B-abliterated-W4A16-Merlin es una cuantizacion W4A16 (INT4 en pesos, activaciones en 16 bits) del modelo Qwen4-35B-A3B en su variante abliterated publicada por huihui-ai. El modelo original es un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, con torre de vision y una ventana de contexto de 1.048.576 tokens (1M). La cuantizacion la firma halt95 y esta empaquetada especificamente para el motor de inferencia Merlin (version 3.0.3.0), con un formato de pesos rotado mediante transformada de Hadamard que solo dicho motor puede leer.

El objetivo de este checkpoint es hacer viable el despliegue del modelo completo con su contexto de 1M de tokens en dos o cuatro GPU de consumo de 24 GB (RTX 3090), algo que un checkpoint en BF16 no permite. El paquete ocupa 42,3 GiB en disco, residiendo la tabla de embeddings n-grama (PLE, 20.000 millones de parametros) en RAM de host en formato FP8. El modelo base fue editado por huihui-ai para eliminar los mecanismos de rechazo (abliteration) entre las capas 3 y 31, por lo que su comportamiento de seguridad difiere del Qwen4 original.

La relevancia actual radica en que combina tres tendencias: cuantizacion agresiva de expertos en MoE, decodificacion especulativa con un drafter (DFlash2) y gestion de cache KV en FP8 con escalas calibradas, todo orientado a hardware Ampere (sm86) sin necesidad de GPU de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet y 10 capas de atencion completa; 256 expertos enrutados por capa en 40 capas |
| Parametros totales | 35B (aproximadamente, segun el nombre del modelo) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16 (expertos enrutados en INT4 g128 simetrico en base rotada Hadamard); tabla PLE en FP8 E4M3 con escala global; capas Gated DeltaNet, atencion completa, expertos compartidos, routers, embeddings, lm_head y torre de vision en BF16; capa MTP en BF16; cache KV en FP8 con escalas calibradas |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria vllm, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer MoE con 40 capas, de las cuales 30 emplean Gated DeltaNet (mecanismo de atencion lineal/recurrente) y 10 usan atencion completa. Cada capa contiene 256 expertos enrutados, lo que da lugar a los 35B de parametros totales con solo 3B activos por token. Ademas incluye una torre de vision que habilita el pipeline image-text-to-text, una capa MTP (multi-token prediction) y una tabla de embeddings n-grama PLE de 20.000 millones de parametros.

La cuantizacion aplicada por halt95 es un recipe propio de Merlin: los expertos enrutados se almacenan en INT4 con grupo de 128 y cuantizacion simetrica en una base rotada mediante Hadamard, formato que solo el motor Merlin puede interpretar. El resto de componentes criticos (atencion, routers, vision, lm_head) permanecen en BF16 para preservar calidad. La cache KV se cuantiza a FP8 con escalas calibradas almacenadas en `qsa_kv_scales.json`. El checkpoint incluye soporte de decodificacion especulativa mediante un drafter DFlash2, aunque la model card advierte que dicho drafter fue entrenado sobre el modelo base y acepta menos tokens en este fine-tune (caida de 3,7 % en decodificacion de un stream y 4,6 % con 8 streams concurrentes frente al pack por defecto). No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo original en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso con modo de pensamiento ("thinking on, effort high" segun los benchmarks del autor).
- Comprension de imagenes: pipeline image-text-to-text con torre de vision en BF16.
- Procesamiento de contexto largo: ventana de 1M de tokens, con pool de cache KV de hasta 4,6M de tokens en 4x RTX 3090.
- Decodificacion especulativa mediante capa MTP y drafter DFlash2 (soporte en el motor Merlin).
- Capacidad multilingue limitada al ingles segun la model card.
- Comportamiento sin rechazos (abliterated): el modelo no rechaza peticiones como lo haria el Qwen4 base.
- No se menciona soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar hasta 1M de tokens de contexto, lo que permite cargar libros completos, expedientes o bases de codigo enteras en una sola pasada sin tecnicas de retrieval. Es adecuado porque la arquitectura hibrida DeltaNet + atencion completa reduce el coste de atencion a esa escala.
- Procesamiento de imagenes con contexto textual largo: al combinar torre de vision con 1M de contexto, sirve para tareas como analisis de informes con graficos, revision de capturas de pantalla junto a documentacion o inspeccion de diagramas tecnicos con preguntas de seguimiento.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated, es util para estudiar como la edicion de rechazos afecta al comportamiento del modelo, comparando respuestas frente al Qwen4 original en entornos controlados.
- Despliegue en laboratorio con GPU de consumo: el checkpoint cabe en 2x o 4x RTX 3090 con P2P, lo que permite experimentar con un MoE de 35B y contexto de 1M sin acceso a A100 o H100. Es adecuado para grupos con hardware Ampere de gama alta.
- Generacion de texto en ingles a alta velocidad: con 274 tok/s en un stream y 941-1.063 tok/s con 8 streams concurrentes en 2x/4x RTX 3090, es viable para prototipos de asistentes conversacionales o generacion de contenido en lote.
- Evaluacion de cuantizacion W4A16 en MoE: el checkpoint sirve para medir la perdida de calidad de INT4 en expertos enrutados frente a BF16, con la ventaja de que el autor documenta el impacto del drafter especulativo sobre el fine-tune.
- Servir una API compatible con OpenAI en local: el script de setup de Merlin levanta un servidor en `127.0.0.1:8000` con el nombre de modelo `qwen4-35b-a3b-abliterated`, util para integrar en pipelines internos sin depender de la nube.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor (thinking on, effort high; 8 at  streams con prompt de 4K; prefill = prompt frio de 32K):

| GPUs | Decode, 1 stream (4K / 1M) | 8 streams concurrentes | Prefill (frio) | Contexto maximo |
|---|---|---|---|---|
| 4x RTX 3090 | 268 / 241 tok/s | 1.063 tok/s | 15.750 tok/s | 1M |
| 2x RTX 3090 | 274 / 254 tok/s | 941 tok/s | 9.093 tok/s | 1M |

El autor indica que la decodificacion cae un 3,7 % (un stream) y un 4,6 % (8 streams) frente al pack por defecto en una comparativa A/B del mismo dia sobre las mismas tarjetas, atribuido a que el drafter DFlash2 fue entrenado sobre el modelo base y acepta menos tokens en este fine-tune. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 42,3 GiB en disco; una sola tarjeta de 24 GB no es suficiente. Se necesita un minimo de 2x RTX 3090 (24 GB) con P2P operativo (`nvidia-smi topo -p2p r` debe mostrar `OK`).
- Configuraciones probadas: 2x RTX 3090 con layout TP2+EP y pool KV de 1.477.361 tokens (5 de 6 needles a 1M en esta build FP8 n-gram; la rama `ple-bf16` encontro 6 de 6); 4x RTX 3090 con layout TP2xPP2+EP y pool KV de 4.644.803 tokens.
- RAM de host: 69 GiB disponibles, de los cuales unos 20 GiB se destinan a la tabla n-grama y el embedding de tokens (la tabla PLE se sirve desde RAM de host).
- Disco: 42,3 GiB para el checkpoint, mas el motor y las caches.
- GPU recomendadas: RTX 3090 (Ampere, sm86) segun la model card; el autor remite a una matriz de hardware del motor Merlin para otras tarjetas.
- Opciones de despliegue: exclusivamente el motor Merlin 3.0.3.0 (repositorio `halt95/merlin-engine`); el formato de pesos rotado por Hadamard no es legible por vLLM estandar, llama.cpp, Ollama ni TGI, pese a que el repo declare `library_name: vllm` y `compressed-tensors`.
- Latencia y throughput: ver tabla de benchmarks (268-274 tok/s en un stream, 941-1.063 tok/s con 8 streams, 9.093-15.750 tok/s de prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-W4A16-Merlin (este) | 35B MoE, 3B activos | 1M | W4A16 + PLE FP8 + KV FP8 | Apache-2.0 | Hugging Face, motor Merlin |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (base) | 35B MoE, 3B activos | 1M (segun modelo base) | BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base original) | 35B MoE, 3B activos | 1M (segun modelo base) | BF16 | Apache-2.0 | Hugging Face |
| Rama `ple-bf16` de este checkpoint | 35B MoE, 3B activos | 1M | W4A16 + PLE BF16 | Apache-2.0 | Hugging Face (rama del repo) |

La diferencia clave frente a los dos primeros es el formato: el checkpoint Merlin reduce el peso a 42,3 GiB y permite 1M de contexto en 2x/4x RTX 3090, pero queda atado al motor Merlin. La rama `ple-bf16` mantiene la tabla n-grama en BF16 (mayor calidad, 6 de 6 needles a 1M) a cambio de mayor requisito de RAM/VRAM. No se dispone de datos de comparativas con otros MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: huihui-ai edito las capas 3 a 31 para eliminar los rechazos; el comportamiento de seguridad difiere del Qwen4 original y el usuario es responsable del uso. No es apto para aplicaciones donde se requieran filtros de seguridad del modelo base.
- Idiomas: solo ingles segun la model card; el rendimiento en castellano no esta documentado.
- Formato propietario: los pesos estan en base rotada Hadamard y solo los lee el motor Merlin; no hay soporte para vLLM estandar, llama.cpp, Ollama ni TGI pese a las etiquetas del repo.
- Dependencia de P2P entre GPU: sin P2P operativo no funciona en la configuracion probada; una sola tarjeta de 24 GB no basta.
- Calidad de cuantizacion: no hay benchmarks de calidad publicados para esta build W4A16; la perdida frente a BF16 es desconocida.
- Decodificacion especulativa degradada: el drafter DFlash2 fue entrenado sobre el modelo base y acepta menos tokens en este fine-tune (3,7-4,6 % menos throughput que el pack por defecto).
- Recuperacion a 1M: en la build FP8 n-gram de 2x RTX 3090 se encontraron 5 de 6 needles a 1M; la rama `ple-bf16` encontro 6 de 6.
- Requisito de RAM de host elevado (69 GiB) por la tabla PLE de 20B parametros servida desde host.
- Sin datos sobre tool calling, function calling ni soporte de agentes en la informacion disponible.
- Riesgo de alucinacion: no documentado en la model card; aplican los riesgos habituales de un modelo de 35B cuantizado a INT4 en expertos.

## Enlaces

- Hugging Face: https://huggingface.co/halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin
- Rama `ple-bf16`: https://huggingface.co/halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin/tree/ple-bf16
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/main/benchmarks/2026-12-14/Qwen4-35B-A3B-abliterated-BENCH-CARD.md
- Changelog del motor: https://github.com/halt95/merlin-engine/blob/main/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/main/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin/blob/main/LICENSE
