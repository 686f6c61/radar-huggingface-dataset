# kqbee/DeepSeek-V4.1-Flash-1214-MMQ-speed

## Resumen

DeepSeek-V4.1-Flash-1214-MMQ-speed es una cuantización del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek AI y publicado con licencia MIT) realizada por el usuario kqbee. Emplea el formato propietario `mmq_v1` con el preset `mmq-speed`, diseñado específicamente para el motor de inferencia MacMoE sobre Apple Silicon. El modelo base es un transformer MoE multimodal de 40 capas con 384 expertos enrutados más un experto compartido, ventana de contexto de 1.048.576 tokens y capacidad de entrada de texto e imagen.

La cuantización reduce los pesos a 4 bits en los expertos enrutados (formato `sc_mxfp4`, aproximadamente 4,06 bits por peso incluyendo escalas), mantiene la torre de visión y conserva 3 capas MTP para decodificación especulativa. El repositorio ocupa 507,47 GB en disco, de los cuales 296,61 GB corresponden a expertos enrutados y 202,76 GB a dos tablas engram en `mxfp8`.

Es relevante ahora porque permite servir un modelo de más de 500 GB en un par de Macs con memoria unificada (128 GB + 256 GB) mediante paralelismo tensorial sobre Thunderbolt RDMA. No obstante, el motor MacMoE no está publicado todavía, por lo que los archivos no son ejecutables en la actualidad con ningún cargador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`DeepseekV41ForCausalLM`, `model_type: deepseek_v41`), 40 capas, hidden 5120, vocabulario 129.280; 384 expertos enrutados + 1 compartido, 6 activos por token, ancho de experto 2304; atención con 64 cabezas y 1 KV head, head dim 512, q-LoRA rango 1280, o-LoRA rango 1024, sliding window 128, YaRN factor 16 |
| Parametros totales | no disponible |
| Parametros activos | 6 de 384 expertos enrutados más 1 compartido (no se indica el número total de parámetros activos) |
| Longitud de contexto | 1.048.576 tokens (original 65.536 con YaRN factor 16) |
| Tipos de cuantizacion | `mmq_i4`/`sc_mxfp4` (~4,06 bpw) en expertos enrutados; `mmq_i4`/`ie_mx4_b8` en tronco denso; `mmq_t` STQ trellis (codebook `spec1-w15`, 6,0 bpw) en LM head; `mxfp8` grupo 32 (8,25 bpw efectivos) en tablas engram; precisión original en embeddings, normas, gates y routers |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (82 shards: 80 de tronco de 304,71 GB + 2 tablas engram de 202,76 GB), formato `mmq_v1`, alineación 64 KiB, headers de shard a 65.536 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE denso en su tronco y disperso en sus capas de expertos: 40 capas decodificadoras con hidden size 5120, 384 expertos enrutados más uno compartido, 6 expertos enrutados por token y ancho de experto 2304. El enrutado usa scoring `sqrtsoftplus` con `noaux_tc` top-k y factor de escala 1,5. La atención combina 64 cabezas de consulta con una única KV head (GQA agresivo), head dim 512 y RoPE de dimensión 64, con q-LoRA de rango 1280, o-LoRA de rango 1024 en 8 grupos, sliding window de 128 y ratios de compresión por capa; además hay cabezas de índice dispersas (32 × 128, top-k 512). El contexto largo se obtiene mediante YaRN con factor 16 desde 65.536 posiciones originales.

Destacan dos mecanismos adicionales: las capas **engram** de 1 y 14, tablas de memoria n-grama de unos 384 millones de filas cada una (8 cabezas × 256), que en esta cuantización ocupan 202,76 GB en `mxfp8`; y las **MTP** (3 capas de predicción del siguiente token) más un cabezal de borrador DSpark (128 expertos, 3 por token, capas objetivo 37 a 39). La torre de visión tiene 32 capas, hidden size 1024, patch 14 y hasta 1024 tokens de imagen. La cuantización parte de una conversión MLX del checkpoint original y conserva la precisión original en normas, gates, embeddings, routers y tensores pequeños; los expertos enrutados se agrupan en tiers (`tier0/tier1/tier2`: 0-96 / 96-288 / 288-384) con `inverse_expert_perm` para recuperar los ids originales. No se dispone de datos sobre volumen de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`) y a texto, con salida solo textual.
- Razonamiento y conocimiento general a través de un MoE de 384 expertos con 6 activos por token.
- Generación y análisis de código en contextos de hasta 1.048.576 tokens.
- Ventana larga de casi un millón de tokens: resúmenes, Q&A sobre documentos extensos y recuperación en contextos masivos.
- Memoria n-grama persistente vía engram tables en capas 1 y 14, orientada a la recuperación de componentes raros.
- Decodificación especulativa con 3 capas MTP (drafting a profundidad 3) y cabezal DSpark incluido.
- Procesamiento de imágenes: hasta 1024 tokens por imagen con un encoder de 32 capas.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Atención al cliente con contexto largo: el modelo puede gestionar conversaciones multi-turno con historiales de cientos de miles de tokens gracias a la ventana de 1.048.576 tokens y al soporte de entrada de imágenes para documentación adjunta.
- Procesamiento de documentos técnicos extensos: indexación y Q&A sobre bloques de ingeniería, patentes o bases documentales que superen los 500.000 tokens en una sola pasada, explotando YaRN a factor 16.
- Análisis de código y revisión en monorepos: la ventana larga permite adjuntar múltiples módulos y dependencias en un mismo prompt para detectar inconsistencias o proponer refactorizaciones.
- Análisis multimodal de fichas técnicas y capturas: la torre de visión de 32 capas permite extraer información de diagramas, esquemas o capturas de pantalla junto con texto de contexto.
- Servicio local en Mac Studio o Mac Pro sobre Apple Silicon: con el motor MacMoE, el checkpoint se distribuye en dos máquinas (M5 Max de 128 GB + M5 Ultra de 256 GB) mediante paralelismo tensorial sobre Thunderbolt RDMA, habilitando un despliegue privado sin acceso a nube.
- Decodificación especulativa para reducir latencia en generación larga: el modelo conserva 3 capas MTP y el cabezal DSpark, lo que permite servirlo con drafting a profundidad 3 en el motor MacMoE.
- Evaluación interna de modelos `deepseek_v41` con cuantización agresiva: útil como referencia para comparar qué se pierde al cuantizar los expertos a 4 bits (`sc_mxfp4`) frente al checkpoint original.

No obstante, estos usos quedan condicionados a la publicación del motor MacMoE, que actualmente no está disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria unificada para servicio en dos Macs: 307,9 GB de pesos residentes (M5 Max 116,9 GB + M5 Ultra 191,0 GB), con un sobre de memoria total de 384 GB (128 GB + 256 GB) y 337,9 GB planificados (131,9 + 206,0 GB).
- En disco: 507,47 GB para todo el repositorio (80 shards de tronco de 304,71 GB más 2 tablas engram de 202,76 GB).
- Las tablas engram (≈202,8 GB) no se cargan completamente; se leen desde SSD mediante caché de filas con presupuesto de 1,85 GB.
- GPU: diseñado exclusivamente para Apple Silicon (Metal) con el motor MacMoE; no hay rutas probadas para A100, H100, RTX 4090 ni otros aceleradores.
- No cabe en ninguna GPU de consumo actual: 307,9 GB de pesos residentes exceden por amplio margen la VRAM de RTX 4090 (24 GB) o incluso de configuraciones multi-GPU típicas.
- Opciones de despliegue: MacMoE sobre Apple Silicon; vLLM, llama.cpp, TGI, Ollama, MLX-LM y Transformers no han sido probados y no se garantiza compatibilidad.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MMQ-speed (esta ficha) | 384 expertos enrutados + 1 compartido, 6 activos; totales no disponibles | 1.048.576 | No publicado | MIT | Repo público, no ejecutable hasta que se publique MacMoE |
| DeepSeek-V4.1-Flash-1214 (original) | Misma arquitectura MoE | 1.048.576 | No disponible | MIT | Repo oficial en Hugging Face |
| Otros modelos MoE multimodal de ventana larga | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **No ejecutable actualmente:** MacMoE no está publicado, por lo que los archivos no pueden cargarse con ningún motor conocido. Este es el caveat más importante.
- **Formato propietario `mmq_v1`:** usa layouts de tensores propios (expertos empaquetados a 4 bits con `qweight` u32 + `qmult` u8 + escala f32 por fila, LM head con cuantización trellis STQ, engram en `mxfp8`) que ningún otro loader (Transformers, vLLM, llama.cpp, MLX-LM) ha probado.
- **Requisitos de hardware muy restringidos:** 307,9 GB residentes y 384 GB de memoria total en dos Macs con Thunderbolt RDMA; no viable en GPU convencional ni en una sola máquina de consumo.
- **Dependencia de caché de filas y SSD:** las tablas engram se leen parcialmente desde disco con un presupuesto de 1,85 GB de caché, lo que puede degradar la latencia en consultas que toquen regiones frías.
- **Idiomas:** la información proporcionada no detalla qué idiomas están cubiertos, por lo que no se puede garantizar calidad multilingüe.
- **Sesgos y alucinaciones:** no hay información publicada sobre sesgos del modelo base ni tasas de alucinación; con 4 bits en expertos enrutados cabe esperar cierta pérdida de precisión frente al bfloat16 original, aunque no se aporta evaluación.
- **Licencia MIT:** permite uso comercial, pero la operatividad real depende de la licencia del motor MacMoE (no publicada).
- **Uso de decodificación especulativa:** las capas MTP se conservan, pero el borrador DSpark es un modelo aparte de DeepSeek; su integración en MacMoE no está verificada.
- **Contexto extremo:** la ventana de 1.048.576 tokens con YaRN factor 16 requerirá pruebas de degradación de calidad; no hay benchmarks publicados que lo respalden.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kqbee/DeepSeek-V4.1-Flash-1214-MMQ-speed
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Página del autor en Hugging Face: https://huggingface.co/kqbee
- Motor MacMoE: no publicado a fecha de esta ficha
- Paper o blog técnico: no disponible
- Repositorio de referencia: no disponible
