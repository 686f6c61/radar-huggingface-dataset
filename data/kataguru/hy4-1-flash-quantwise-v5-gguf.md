# kataguru/Hy4.1-Flash-QuantWise-v5-GGUF

## Resumen

Hy4.1-Flash-QuantWise-v5-GGUF es una redistribución cuantizada en formato GGUF del modelo base tencent/Hy4.1-flash, publicada por el usuario kataguru. El modelo original es un sistema multimodal de razonamiento, generación de código y escritura creativa de 218.938.353.741 parámetros totales (aproximadamente 220B), de los cuales 155,5B corresponden a una arquitectura LatentMoE con 41 capas y 512 expertos enrutados por capa, y 63,5B a una tabla Engram. El modelo activa unos 11,3B de parámetros por token y soporta una longitud de contexto de 1M tokens.

La aportación de esta variante QuantWise 5.0 es una receta de cuantización personalizada que mantiene el backbone denso always-active en Q8_0 v2 con ponderación Hessiana exacta (556/556 tensores, con una reducción del 20,14% en error cuadrático medio Hessiano frente al Q8_0 estándar), conserva los pesos críticos de enrutamiento e hiperconexión en F32 y aplica una rotación Paley H_1536 en precisión FP64 sobre los expertos latentes enrutados. Se distribuye en tres niveles de calidad (Good, Medium y Small) con tamaños de 107,11 GiB, 90,19 GiB y 73,89 GiB respectivamente, más dos proyectores de visión (mmproj) opcionales.

El interés actual de esta ficha reside en que permite ejecutar un modelo de 220B con arquitectura MoE latente y ventana de 1M tokens en hardware de consumo (GPU de 16 GB combinada con 96-128 GB de RAM) mediante streaming de expertos desde RAM y caché KV compacta basada en MLA, manteniendo compatibilidad total con llama.cpp estándar, LM Studio y Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con LatentMoE (41 capas × 512 expertos enrutados), Engram, MLA y MTP |
| Parámetros totales | 218.938.353.741 (~220B: 155,5B LatentMoE + 63,5B Engram) |
| Parámetros activos | ~11,3B |
| Longitud de contexto | 1M tokens (verificado con caché KV de ~36-55 MiB por 1K tokens en Q8_0 con `--swa-full`) |
| Tipos de cuantización | GGUF Q8_0 v2 (backbone), IQ4_NL, IQ3_S, IQ2_S, IQ1_M, MXFP4 (Engram), F32 (pesos críticos), BF16 (mmproj alternativo) |
| Idiomas soportados | No disponible (la model card menciona el tag `finnish`, sin lista completa de idiomas) |
| Licencia | tencent-hy-license |
| Formato de pesos | GGUF (llama.cpp, LM Studio) y mmproj para visión |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash emplea una arquitectura híbrida LatentMoE con 41 capas y 512 expertos enrutados por capa, complementada con una tabla Engram de 63,5B parámetros y mecanismos de atención MLA (Multi-head Latent Attention) con `kv_lora_rank=512`. Usa atención de ventana deslizante de 512 tokens en tres cuartas partes de las capas, lo que reduce drásticamente el tamaño de la caché KV. También incorpora predicción multi-token (MTP) y un proyector de visión basado en SigLIP2.

La variante QuantWise 5.0 no modifica los pesos del modelo base, sino que aplica una cuantización diferencial: los 556 tensores del backbone denso always-active se cuantizan a Q8_0 v2 con ponderación Hessiana exacta (imatrix) en lugar del Q5_K/Q5_1 usado en GGUF estándar, mientras que los pesos de enrutamiento e hiperconexión (`hc_attn_fn`, `hc_ffn_fn`, `indexer.proj`, `ffn_gate_inp`) permanecen en F32. Los expertos latentes enrutados (41 × 512, con 276,75 GiB en precisión original) se almacenan con una rotación ortogonal Paley H_1536 = H_12^(Paley q=11) ⊗ H_128^(Sylvester) en FP64, con un error de ortogonalidad máximo de 2,66 × 10^-15. El proyector de visión Q8_0 v2 logra un 15,83% menos de MSE que el Q8_0 estándar y mantiene paridad exacta de OCR frente a BF16.

No se dispone de información sobre el dataset de entrenamiento del modelo base (composición, número de tokens, uso de RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 1M tokens.
- Razonamiento complejo y razonamiento multi-paso, con soporte de modo de pensamiento (etiquetas think).
- Generación y revisión de código.
- Capacidades multimodales: procesamiento de imágenes mediante `mmproj` (SigLIP2), con OCR de gráficos multi-panel.
- Escritura creativa.
- Predicción multi-token (MTP) para aceleración de decodificación.
- Compatibilidad con la API de chat de llama.cpp y LM Studio (`endpoints_compatible`).
- Capacidad de streaming de expertos desde RAM para despliegue híbrido GPU+CPU.
- El autor describe el modelo como "uncensored" (sin censura), lo que implica menor rechazo a peticiones sensibles.
- Soporte de tool calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Atención al cliente automatizada: con 1M de tokens de contexto, el modelo puede mantener conversaciones multi-turno extensas con historial completo de tickets y documentación de producto sin truncar.
- Análisis de documentos largos y búsqueda semántica: la ventana de 1M tokens permite procesar manuales técnicos, contratos o expedientes completos en una sola pasada, especialmente útil en entornos legales o de auditoría.
- Generación de código en producción: puede integrarse en pipelines donde se requiera generar o revisar código con contexto de repositorio amplio, aunque el soporte de tool calling no está confirmado.
- OCR y análisis de gráficos: el proyector mmproj Q8_0 v2 ofrece paridad exacta con BF16 en OCR de gráficos multi-panel a 453 ms por imagen, adecuado para extracción de datos de informes escaneados.
- Escritura creativa y generación de contenido largo: el modelo está orientado a escritura creativa con contexto muy amplio, útil para novelas, guiones o documentación extensa.
- Investigación y prototipado en hardware de consumo: desarrolladores con un Mac Studio de 96 GB o una GPU de 16 GB más 128 GB de RAM pueden ejecutar un modelo de 220B localmente para experimentación sin costes de API.
- Razonamiento matemático y técnico: plausible dado el perfil del modelo, aunque no hay benchmarks publicados que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de inferencia y cuantización:

| Métrica | Valor |
|---|---|
| Error Hessiano MSE de Q8_0 v2 vs Q8_0 estándar | −20,14% |
| Error MSE de mmproj Q8_0 v2 vs Q8_0 estándar | −15,83% |
| Latencia OCR (mmproj Q8_0 v2) | 453 ms/imagen |
| Latencia OCR (mmproj BF16) | 586 ms/imagen |
| Throughput tier Good (híbrido CPU-exps) | 11,8-11,9 tok/s |
| Throughput tier Medium (híbrido CPU-exps) | 10,2-12,7 tok/s |
| Throughput tier Small (híbrido CPU-exps) | 12,5-15,2 tok/s |
| Error de ortogonalidad Paley H_1536 | 2,66 × 10^-15 |
| Caché KV por 1K tokens (Q8_0, --swa-full) | 36-55 MiB |

## Requisitos de hardware

- VRAM estimada para el backbone always-active: 12-16 GB en GPU; los expertos enrutados y la tabla Engram pueden transmitirse desde RAM del sistema.
- Configuración híbrida recomendada: 16 GB de GPU + 96-128 GB de RAM para tier Medium; 12-16 GB de GPU + 64-96 GB de RAM para tier Small.
- GPU recomendadas: RTX 5070 Ti 16 GB, RTX 5060 Ti 16 GB, RTX 4090, RTX 5090 (en configuración híbrida); 2× RTX PRO 6000 para despliegue 100% GPU.
- Apple Silicon: Mac Studio de 96 GB o MacBook Pro de 96 GB para tier Small; Mac Studio de 128 GB para tier Medium; Mac Studio de 128-192 GB para tier Good.
- Opciones de despliegue: llama.cpp (b13709 o superior), LM Studio, `llama-mtmd-cli` para visión.
- La aceleración GPU requiere `-ngl 99` y el flag `-ot "\\.ffn_.*_exps\\.=CPU,per_layer_token_embd\\.weight=CPU"` para el streaming de expertos.
- Existe una versión companion `.basalt` para GPU NVIDIA Blackwell con NVFP4 que reporta 53-70 tok/s frente a 10,2-15,2 tok/s de la versión GGUF.
- Throughput observado en configuración híbrida CPU-exps: 10,2-15,2 tok/s.
- La caché KV de 256K+ tokens cabe en GPUs de 24-32 GB con cuantización Q8_0.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Hy4.1-Flash QuantWise v5 (este) | ~220B (155,5B MoE + 63,5B Engram) | ~11,3B | 1M | tencent-hy-license | GGUF, mmproj |
| Hy4.1-Flash QuantWise v5 Basalt | ~220B | ~11,3B | 1M | tencent-hy-license | .basalt (NVFP4) |
| GGUF estándar de Hy4.1-flash | ~220B | ~11,3B | 1M | tencent-hy-license | GGUF (126-157 GiB) |

La comparativa con modelos de otros proveedores no está disponible en la información proporcionada. La única comparación interna posible es con la versión `.basalt` del mismo autor, que ofrece mayor throughput (3-5×) en GPU Blackwell a cambio de depender de hardware NVIDIA específico y del formato `.basalt`, y con los GGUF estándar del modelo base, que ocupan 50 GiB más de disco y usan cuantizaciones Q5_K/Q5_1 en el backbone.

## Limitaciones y advertencias

- Alucinación: como todo modelo de lenguaje generativo, existe riesgo de generar información incorrecta; no hay tasas publicadas.
- Sesgos: no se dispone de información sobre sesgos evaluados; el model card lo describe como "uncensored", lo que puede implicar menor alineación de seguridad.
- Idiomas: la lista completa de idiomas no está disponible; solo se menciona el tag `finnish` además del inglés (por el corpus de evaluación).
- Licencia: tencent-hy-license con restricciones desconocidas en detalle; es necesario revisar los términos concretos antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; madurez del paquete no verificada por terceros.
- El rendimiento de descarga desde RAM depende de la velocidad de DDR5 y del número de hilos; los valores de throughput reportados son de un equipo específico (BIGIPA: RTX 5070 Ti + 2× RTX 5060 Ti + 122 GiB DDR5).
- El modelo requiere flags específicos de llama.cpp para streaming de expertos; una configuración incorrecta puede provocar OOM o caída de rendimiento.
- La cuantización de expertos a IQ1_M/IQ2_S en los tiers Small y Medium puede degradar la calidad respecto al tier Good.
- La variante `.basalt` companion no es interoperable con llama.cpp estándar.
- No hay benchmarks públicos verificados que permitan comparar este modelo con alternativas de su categoría.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/Hy4.1-Flash-QuantWise-v5-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Versión companion Basalt: https://huggingface.co/kataguru/Hy4.1-Flash-QuantWise-v5-Basalt
- Paper QuantWise 5.0: https://zenodo.org/record/25823124 (DOI: 10.5281/zenodo.25823124)
- Paper QuantWise v4.1: https://zenodo.org/record/25700661 (DOI: 10.5281/zenodo.25700661)
- Issue de llama.cpp sobre imatrix en quantize_q8_0: https://github.com/ggml-org/llama.cpp/issues/36379
