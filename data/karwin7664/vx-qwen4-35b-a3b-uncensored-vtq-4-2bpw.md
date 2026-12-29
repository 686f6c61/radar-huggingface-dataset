# karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-4.2bpw

## Resumen

VX-Qwen4-35B-A3B-Uncensored-VTQ-4.2bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (4,2 bits por peso, esquema `VTQ_T4`) del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, elaborada por el usuario de Hugging Face karwin7664. El modelo base deriva de la familia Qwen4-35B-A3B, una arquitectura MoE (`qwen4exp`) de 40 capas corporales (30 GDN más 10 QSA) con 256 expertos enrutados y 8 activos, una capa MTP embebida (`blk.40`) y una tabla PLE de n-gramas en la capa 1.

El paquete se distribuye en tres fragmentos GGUF con un tamaño total de repositorio de 32,5 GB: un núcleo de truncado (`trunk`) de 20,458 GB a 4,6711 bpw y un fragmento de tabla PLE (`per_layer_token_embd.weight`) en `IQ4_NL` de 11,520 GB. La cuantización es "calibration-free" y se generó directamente desde los tensores safetensors del autor original, sin pasar por `llama.cpp`, mediante la herramienta VTQ 1.0 y la librería `libvtq_enc.so` sobre GPU.

Su relevancia estriba en que ofrece una versión sin censura (uncensored) del Qwen4-35B-A3B con una compresión lo suficientemente agresiva como para ejecutarse en GPUs de generaciones anteriores (Volta, Turing) mediante el ecosistema CUDAXceed/VoltaXceed, algo poco habitual en modelos MoE de este tamaño con ventana de 1M de contexto. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido (`qwen4exp`): 40 capas corporales (30 GDN + 10 QSA) + 1 capa MTP embebida (`blk.40`), 256 expertos enrutados / 8 activos, tabla PLE de n-gramas en capa 1 |
| Parametros totales | 56.376.626.816 (según metadatos del Hub); la etiqueta del modelo indica 35B-A3B |
| Parametros activos | 3B (según denominación `35B-A3B`); número exacto de parámetros activos no disponible |
| Longitud de contexto | 1M (1.000.000 tokens) |
| Tipos de cuantizacion | VTQ 1.0 (`VTQ_T4`, 4,2 bpw), bloques superiores de 128 elementos; `Q8_0` en proyecciones densas y `output.weight`; `IQ4_NL` en expertos MTP y fragmento PLE; `BF16` en `token_embd`, HyperConnection (`hc_*`), router y `indexer.{q,k}_proj`; `F32` en normas, `ssm_a`, `ssm_conv1d`, `ssm_dt.bias`, `ssm_{alpha,beta}` y `ffn_gate_inp_shexp` |
| Idiomas soportados | Inglés (en), coreano (ko), chino (zh), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (3 fragmentos: `00001-of-00003`, `00002-of-00003`, `00003-of-00003`) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `qwen4exp`, un transformer MoE con atención híbrida: 30 capas GDN (probablemente atención lineal/Gated Delta Network) y 10 capas QSA (atención estándar con índice, con proyecciones `indexer.q_proj` e `indexer.k_proj` separadas). Cada capa MoE contiene 256 expertos enrutados con 8 activos por token, lo que da un total de 10.240 expertos enrutados a lo largo de las 40 capas corporales. Adicionalmente incorpora una tabla de n-gramas PLE (`per_layer_token_embd.weight`) ubicada en la capa 1, que se distribuye en un fragmento GGUF propio en `IQ4_NL` de 11,520 GB. La capa `blk.40` es una capa MTP (Multi-Token Prediction) embebida que habilita decodificación especulativa nativa mediante `nextn.eh_proj`.

La cuantización VTQ 1.0 utiliza bloques canónicos de 128 elementos y se generó directamente desde BF16 en GPU con `libvtq_enc.so`, sin fase de calibración. Según la ficha del autor, la fidelidad medida en los expertos MoE cuantizados es de SQNR = 22,313 dB tanto en las proyecciones `gate/up` como en `down`; las proyecciones densas y `output.weight` en `Q8_0` alcanzan un SQNR medio de 43,499 dB. Los tensores sensibles (normas, parámetros SSM de escala, router y proyecciones del indexador QSA) se mantienen en BF16 o F32 para preservar la precisión de enrutamiento y estabilidad numérica. No se especifican datos sobre el conjunto de entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional en formato multirrol (`conversational`).
- Razonamiento y matemáticas: el modelo base Qwen4 incorpora capacidad de razonamiento estándar de la familia Qwen; el detalle específico de la variante uncensored no está documentado.
- Generación de código: heredada del Qwen4 base; no se documenta benchmark específico.
- Multilingüe: inglés, coreano, chino y japonés.
- Decodificación especulativa nativa mediante la capa MTP embebida (`blk.40`), con proyección `nextn.eh_proj`.
- Contexto muy largo: 1M de tokens, lo que permite tareas de resumen de documentos largos, análisis de repositorios o procesamiento de libros completos.
- Enrutamiento MoE eficiente: solo 8 de 256 expertos activos por token, lo que reduce cómputo en inferencia.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Tag `uncensored`: el modelo base está diseñado para minimizar rechazos en contenido adulto o sensible; esto es una característica intencional, no una limitación menor.

## Casos de uso

- Atención al cliente de múltiples turnos en idiomas asiáticos: con 1M de contexto en inglés, coreano, chino y japonés, el modelo puede mantener conversaciones largas con historial completo, resúmenes de tickets previos y knowledge base embebido, reduciendo la necesidad de RAG estricta.
- Análisis de documentos largos en producción: 1M de tokens permite procesar manuales técnicos, expedientes o contratos completos en una sola pasada; la variante uncensored evita filtros restrictivos en dominios legales o médicos.
- Generación de código en pipelines de desarrollo: al ser un modelo de 3B activos, puede ejecutarse en GPUs modestas para autocompletado o revisión de código en CI/CD; sin embargo, no está documentado soporte explícito de tool calling en la model card.
- Investigación sobre models de lenguaje sin filtros: útil para estudios de jailbreaking, alineación, sesgos y comportamiento de modelos sin censura en entornos controlados.
- Fine-tuning y adaptación LoRA: el paquete GGUF v3 permite la carga en herramientas como llama.cpp (aunque el autor recomienda su propio runtime) y el modelo base en safetensors puede utilizarse para entrenamiento posterior.
- Despliegue en GPUs Volta/Turing legacy: el tag `sm_70/sm_75` y la existencia de foros como VoltaXceed y TuringXceed habilitan el modelo en hardware que no soporta cuantizaciones modernas como MXFP4 o NVFP4.
- Procesamiento multi-turno con memoria larga: aplicaciones de agentes conversacionales donde se requiere retener contexto de miles de interacciones sin truncamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica técnica publicada por el autor es la fidelidad de cuantización: SQNR de 22,313 dB en expertos MoE (`gate/up` y `down`) y SQNR medio de 43,499 dB en proyecciones densas en `Q8_0`. No se aportan resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 32,5 GB; con el núcleo de 20,458 GB y el fragmento PLE de 11,520 GB, la inferencia requiere al menos unos 24 GB de VRAM para el núcleo y aproximadamente 36-40 GB si se cargan ambos shards completos, más el overhead de contexto KV (el modelo con 1M de contexto requiere VRAM adicional para la caché KV, que no se cuantifica de forma separada en el repositorio).
- GPUs recomendadas según el ecosistema CUDAXceed: Volta (V100, Titan V, `sm_70`), Turing (Quadro RTX 6000/8000, 2080 Ti, T4, `sm_75`), Ampere (A100, RTX 30, `sm_80/86`), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada, `sm_89`), Hopper (H100 SXM5, H100 PCIe, H100 NVL, H200, GH200, `sm_90a`) y Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark, `sm_100a/103a/120a/121a`).
- ¿Cabe en GPU de consumo? En GPUs de 24 GB (RTX 3090, 4090) no cabe completo con los shards tal como se distribuye (32,5 GB); sería necesario cargar solo el núcleo y prescindir del fragmento PLE o reducir el contexto. En GPUs de 48 GB (RTX A6000, RTX 6000 Ada, RTX PRO 6000) sí cabría con los dos shards y contexto moderado.
- Opciones de despliegue: el autor recomienda los runtimes propietarios CUDAXceed (hub principal) y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). El formato GGUF v3 es compatible en principio con `llama.cpp`/`Ollama` en el caso de GGUF estándar, pero el autor indica explícitamente que la conversión se construyó sin `llama.cpp` y que la herramienta VTQ 1.0 es necesaria para la codificación; la inferencia en runtimes estándar no está garantizada. Para hardware portable (Ampere/Ada/Blackwell/Metal), el autor ofrece checkpoints `.fitq` separados (`karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-*`).
- Latencia y throughput: no disponibles.
- Nota sobre decodificación especulativa: la capa MTP `blk.40` está embebida en los shards, por lo que el runtime debe soportar MTP para aprovechar su ganancia de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / nota |
|---|---|---|---|---|
| VX-Qwen4-35B-A3B-Uncensored-VTQ-4.2bpw (este modelo) | 56,4B totales / 3B activos (etiqueta) | 1M | Apache 2.0 | Hugging Face, 1.760 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B-A3B | 1M | Apache 2.0 (según autor) | Hugging Face; pesos completos en BF16/F16, sin cuantizar |
| Qwen/Qwen4-35B-A3B (upstream) | 35B-A3B | 1M | Apache 2.0 (Qwen4) | Hugging Face; versión oficial con alineación estándar |
| karwin7664/Qwen4-35B-A3B-Uncensored-FITQ-* | 35B-A3B (equivalente) | 1M | Apache 2.0 | Hugging Face; checkpoints `.fitq` portables para Ampere/Ada/Blackwell/Metal |

La comparativa con modelos de otros fabricantes de tamaño equivalente (como Mixtral 8x7B, DeepSeek-V2-Lite o Qwen3-MoE) no se puede establecer con datos de la ficha, ya que no se publican benchmarks. La ventaja competitiva declarada del modelo es doble: (1) licencia Apache 2.0 sin restricciones comerciales y (2) soporte explícito de GPUs Volta/Turing, algo inusual en MoE de 35B.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una versión "uncensored" del modelo base, se eliminan rechazos por contenido sensible; el modelo puede generar contenido inapropiado, ofensivo o ilegal según la jurisdicción de uso. No se documentan mitigaciones de sesgos en la ficha.
- Riesgo de alucinación: no se han publicado benchmarks de veracidad en la información disponible; los modelos MoE cuantizados a 4,2 bpw con SQNR de 22 dB pueden presentar degradación superior a la de cuantizaciones más conservadoras (por ejemplo, Q4_K_M).
- Limitaciones de idioma: solo se declaran inglés, coreano, chino y japonés. No se declara soporte de español; el rendimiento en castellano puede ser inferior al de los idiomas entrenados.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial y modificación, pero conviene verificar la licencia del modelo base original (`Qwen/Qwen4-35B-A3B`) y del modelo uncensored intermedio (`OpenUncensored/Qwen4-35B-A3B-Uncensored`), pues la cadena de licencias puede ser más restrictiva que la declarada en el repo cuantizado.
- Ecosistema propietario: el modelo está optimizado para el runtime CUDAXceed/VoltaXceed del mismo autor; usarlo en `llama.cpp`, Ollama, vLLM o TGI no está garantizado y podría requerir conversiones adicionales. Los checkpoints `.fitq` son la alternativa portable declarada para otros backends.
- Tamaño del paquete: 32,5 GB de repositorio para un modelo "35B" se debe a la inclusión de la tabla PLE en `IQ4_NL` (11,5 GB) y del MTP en cuantizaciones más altas; si no se necesita la capa MTP ni la tabla PLE completa, la carga parcial no está documentada oficialmente.
- Contexto de 1M: la ventana de 1M de tokens no es práctica en GPUs con VRAM limitada; la caché KV a esa longitud puede consumir decenas de GB adicionales, y el autor no publica estimaciones de VRAM para contexto largo.
- Mantenimiento: el modelo fue creado el 25/12/2026 y tiene 0 likes y 1.760 descargas; es un proyecto de un solo autor, sin garantías de soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-4.2bpw
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Herramienta VTQ 1.0 (cuantizador): https://github.com/wjsghk7664/VTQ
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) del autor: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
