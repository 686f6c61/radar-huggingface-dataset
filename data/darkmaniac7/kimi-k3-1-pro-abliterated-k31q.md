# darkmaniac7/Kimi-K3.1-Pro-abliterated-k31q

## Resumen

Kimi-K3.1-Pro-abliterated-k31q es una conversión cuantizada del modelo Kimi K3.1 Pro de Moonshot AI (2,8 billones de parámetros totales), publicada por el usuario darkmaniac7. Parte del checkpoint abliterado de moeadham, al que se le aplicó una edición de 111 tensores en BF16 (capas 48 a 84) para eliminar la dirección de rechazo, y sobre el que se aplicó un esquema híbrido de cuantización extrema: cuantización vectorial 2D de 3 bits (`vq_d2_b3`, 1,625 bits por peso) para los expertos enrutados del MoE y EXL3 de 6 bits para las proyecciones densas y el `lm_head`.

El objetivo declarado es servir un modelo de 2,8T en hardware de consumo profesional y GPUs de minería desbloqueadas: 6 tarjetas CMP 170HX de 80 GB (`sm_80`) más 2 RTX PRO 6000 Blackwell (`sm_120`), con un reparto TP2 x PP4. El checkpoint ocupa 599,80 GB en disco repartidos en 97 ficheros safetensors y requiere un parche específico del motor vLLM y cinco extensiones CUDA propias, por lo que no es cargable con `transformers` ni con vLLM estándar.

Es relevante como demostración de ingeniería de cuantización y despliegue distribuido en hardware atípico, no como modelo listo para producción: la licencia es la propietaria de Kimi K3.1 Pro, el formato es propietario y la comunidad es mínima (389 descargas, 1 like).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 93 capas decodificadoras (capa 0 densa + 92 capas MoE), 69 capas de atención lineal KDA y 24 capas de atención dispersa MLA con puerta, más torre de visión de 27 capas |
| Parametros totales | 2,8 billones (2.800.000.000.000) según model card; 555.147.485.424 tensores reales en safetensors del repo cuantizado |
| Parametros activos | 896 expertos enrutados por capa, top-16 activos, más 2 expertos compartidos; `I=3072` |
| Longitud de contexto | 131.072 tokens (según la receta de servicio) |
| Tipos de cuantizacion | Expertos enrutados: VQ 2D de 3 bits (`vq_d2_b3`, 1,625 bpw, codebook de 8 entradas, escalas por grupo de 128 en el eje de entrada); proyecciones densas y `lm_head`: EXL3 de 6 bits (retículo `mul1`, ~35,2 dB SQNR); embeddings, visión, RMSNorm y puertas del router sin cuantizar (BF16/FP32) |
| Idiomas soportados | No disponible |
| Licencia | `other`, nombre `kimi-k3.1-pro` (licencia propietaria de Moonshot AI) |
| Formato de pesos | safetensors (97 ficheros: `layer-000` a `layer-092`, `embed`, `head`, `vision`, `codebooks`); requiere el formato `k31q` y kernels CUDA personalizados |
| Tamano en disco | 599,80 GB (558,61 GiB) |
| Tamano de hidden | 7168 |
| Vocabulario | 163.840 tokens |
| Modalidad | image-text-to-text (visión integrada, `vision.safetensors` de 895 MB con 168 tensores) |

## Arquitectura y entrenamiento

La arquitectura base es la de Kimi K3.1 Pro: un transformer híbrido que combina 69 capas de atención lineal KDA (atención lineal con estado recurrente) con 24 capas de atención MLA dispersa con puerta, sobre un cuerpo MoE de 92 capas con 896 expertos enrutados (top-16) y 2 expertos compartidos, hidden de 7168 y vocabulario de 163.840. La capa 0 es densa. Incluye una torre de visión de 27 capas para entrada image-text.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni las fases de RLHF/DPO del modelo original en la información proporcionada. La innovación de este checkpoint es exclusivamente de compresión y despliegue: cuantización vectorial 2D de 3 bits sobre los expertos enrutados (1,625 bits por peso efectivos, con codebook compartido de 8 entradas en `codebooks.safetensors`), EXL3 de 6 bits sobre proyecciones densas y `lm_head`, y decodificación especulativa mediante un drafter compañero (DSpark, 1,97 GB en EXL3 K6). La edición de abliteración aplica una resta de dirección de rechazo sobre 111 tensores BF16 en las capas 48 a 84 antes de cuantizar.

## Capacidades

- Generación de texto y razonamiento multietapa sobre contextos de hasta 131.072 tokens.
- Generación de código (la receta reporta 77,9 tok/s en modo código).
- Procesamiento de imágenes: pipeline image-text-to-text con torre de visión de 27 capas, hasta 8 imágenes por prompt según la configuración de servicio.
- Decodificación especulativa con drafter externo DSpark, que acelera la generación.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado explícitamente; la ventana de 131k y el modo de salida estructurada (105,0 tok/s) son compatibles con flujos agénticos.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de investigación en clústeres de GPUs de minería desbloqueadas: el checkpoint está diseñado específicamente para servir un modelo de 2,8T en 6 CMP 170HX de 80 GB más 2 RTX PRO 6000, un escenario de coste muy inferior al de un nodo H100. Adecuado para laboratorios que ya dispongan de ese hardware.
- Procesamiento de documentos largos con visión: con 131.072 tokens de contexto y hasta 8 imágenes por prompt, permite analizar informes escaneados, contratos o papers con figuras en una sola pasada.
- Generación de código en pipelines internos: el rendimiento de 77,9 tok/s en modo código y la decodificación especulativa lo hacen viable para autocompletado y revisión de código en entornos controlados.
- Salida estructurada a alta velocidad: los 105,0 tok/s en modo estructurado (JSON, esquemas) permiten alimentar pipelines de extracción de datos o agentes que requieran respuestas parseables.
- Evaluación de robustez y seguridad: al ser un checkpoint abliterado, sirve para estudiar el efecto de la eliminación de la dirección de rechazo sobre el comportamiento del modelo y calibrar filtros externos.
- Servicio con caché de prefijos y offload de KV: la receta documenta un pool híbrido HBM+RAM de ~1,35M tokens dedicado (o ~1,09M co-residente) con 18,1 GB/s de DMA, útil para cargas con prompts repetidos y TTFT en caliente de 5,03 s frente a 128,4 s en frío.
- Reproducción de técnicas de cuantización extrema: el manifiesto `k31q_manifest.json` con digests SHA-256 y SQNR por matriz permite validar y estudiar el impacto de VQ de 3 bits sobre un MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de throughput y latencia de la receta de servicio:

| Metrica | Valor |
|---|---|
| Throughput mediano, salida estructurada (T=0, un stream) | 105,0 tok/s |
| Throughput mediano, código (T=0, un stream) | 77,9 tok/s |
| Throughput mediano, prosa (T=0, un stream) | 55,8 tok/s |
| TTFT en frío (128k contexto) | 128,4 s |
| TTFT en caliente con caché de prefijos | 5,03 s |
| SQNR de las proyecciones densas EXL3 6 bits | ~35,2 dB |
| Ancho de banda DMA del offload de KV | 18,1 GB/s |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 599,80 GB en disco; en inferencia necesita al menos ~600 GB de memoria agregada entre HBM y RAM para pesos, más el pool de KV. La receta usa 6 CMP 170HX de 80 GB (480 GB) más 2 RTX PRO 6000 Blackwell, con offload de 64 GiB de KV a RAM del host.
- GPUs recomendadas: 6x NVIDIA CMP 170HX 80 GB (`sm_80`) + 2x RTX PRO 6000 Blackwell (`sm_120`), repartidas como TP2 x PP4 sobre PCIe Gen4 x16 y 100 GbE en pares socket-local/PHB.
- No cabe en ninguna GPU de consumo individual (RTX 4090, 3090, etc.); el modelo completo exige un nodo multi-GPU con al menos 8 aceleradores.
- Opciones de despliegue: exclusivamente vLLM con el parche `k31q` y las cinco extensiones CUDA personalizadas del repositorio `darkmaniac7/kimi-k31-cmp170hx-recipe`. No compatible con `transformers` estándar, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 105,0 / 77,9 / 55,8 tok/s medianos (estructurado / código / prosa) en un solo stream a T=0; TTFT de 128,4 s en frío y 5,03 s en caliente con caché de prefijos a 128k de contexto.
- Decodificación especulativa: requiere el drafter `darkmaniac7/Kimi-K3.1-Pro-DSpark-EXL3-K6` (1,97 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-abliterated-k31q (este) | 2,8T (555,1B en safetensors del repo) | 131.072 | safetensors `k31q` (VQ 3 bits + EXL3 6 bits) | Propietaria `kimi-k3.1-pro` | Requiere parche vLLM y kernels CUDA propios |
| moonshotai/Kimi-K3.1-Pro | 2,8T | No disponible en la información | safetensors original | Propietaria `kimi-k3.1-pro` | Requiere hardware de datacenter de gran escala |
| moeadham/Kimi-K3.1-Pro-abliterated | 2,8T | No disponible en la información | safetensors BF16 | Propietaria `kimi-k3.1-pro` | Requiere hardware de datacenter de gran escala |
| darkmaniac7/Kimi-K3.1-Pro-DSpark-EXL3-K6 | Drafter auxiliar (1,97 GB) | No aplica | EXL3 6 bits | No disponible | Complemento de decodificación especulativa |

No se dispone de datos de benchmarks que permitan comparar rendimiento cualitativo con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo en 111 tensores de las capas 48 a 84; esto reduce o anula las negativas del modelo ante peticiones dañinas y traslada toda la responsabilidad de filtrado a la capa de aplicación. No es apto para exposición directa a usuarios finales sin moderación externa.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados en la información disponible.
- La cuantización VQ de 3 bits sobre los expertos enrutados (1,625 bpw) y EXL3 de 6 bits sobre proyecciones densas introduce degradación medible (SQNR ~35,2 dB en densas; sin dato para los expertos). El impacto en razonamiento y código no está cuantificado.
- El formato `k31q` es propietario y no lo parsean `transformers` ni vLLM sin parche; la portabilidad a otros motores es nula.
- La licencia `kimi-k3.1-pro` es propietaria y puede restringir el uso comercial; debe revisarse el fichero `LICENSE` antes de cualquier despliegue productivo.
- Idiomas soportados no disponibles; no se puede garantizar calidad en castellano.
- El hardware objetivo (CMP 170HX desbloqueadas) es de disponibilidad limitada y fuera de garantía de soporte del fabricante; la receta depende de extensiones CUDA mantenidas por un único autor.
- Comunidad mínima (389 descargas, 1 like) y creado en noviembre de 2026: sin validación independiente conocida.
- El recuento de parámetros de la model card (2,8T) no coincide con la suma de tensores del repo (555,1B), lo que refleja la compresión extrema pero dificulta comparaciones directas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkmaniac7/Kimi-K3.1-Pro-abliterated-k31q
- Modelo base original: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Checkpoint abliterado de partida: https://huggingface.co/moeadham/Kimi-K3.1-Pro-abliterated
- Drafter especulativo compañero: https://huggingface.co/darkmaniac7/Kimi-K3.1-Pro-DSpark-EXL3-K6
- Drafter upstream: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Repositorio de receta (parche de motor, kernels CUDA, lanzadores): https://github.com/darkmaniac7/kimi-k31-cmp170hx-recipe
- Wiki de la receta en CMP 170HX: https://cmp.wiki/wiki/Kimi_K3.1_Pro_on_6x_8_GB_plus_2x_RTX_PRO_6000_(vLLM_TP2_x_PP4)
