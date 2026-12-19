# barrel-slapper-grass/ORBN-V2-Primitive

## Resumen

ORBN v2 (Octree Refined Basis Network) es una arquitectura de secuencias experimental, publicada por el usuario de Hugging Face barrel-slapper-grass, que prescinde por completo del mecanismo de atencion transformer. En lugar de calcular productos escalares entre tokens, cada capa opera sobre un octree espacio-temporal global de cuatro dimensiones, de modo que los tokens nunca interactuan directamente entre si ni existe un bucle de ventana deslizante.

El modelo se presenta como una "primitiva matematica" de proposito general: el repositorio incluye configuracion, bloques, motor de octree fusionado en PyTorch, un kernel opcional de Triton con B-splines, decodificacion en streaming de coste logaritmico, utilidades de mascaras y una linea base GPT con FlashAttention-2 para comparar. Las configuraciones verificadas que se citan son pequenas (4 capas, d_model=384, unos 6,19 millones de parametros no de embedding; y una variante de 12 capas con 112 millones), entrenadas durante 1.000 pasos sobre CodeParrot-Clean y evaluadas en RepoBench v1.1 y PG-19.

Su relevancia es fundamentalmente de investigacion: propone una alternativa sin atencion para contexto largo con decodificacion en tiempo casi constante y una cache de estado muy reducida (31,3 MB en fp32 para 4 capas), lo que resulta interesante para estudiar eficiencia en inferencia y escalado a contextos de cientos de miles de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-less; Octree Refined Basis Network (octree espacio-temporal 4D global por capa, sin atencion Q·Kᵀ) |
| Parametros totales | 6,19M no-emb (config 4L, d_model=384); 112M en la variante de 12 capas citada en benchmarks |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens en streaming (max_cache_levels=20); entrenamiento verificado hasta 16K, con curriculum citado hasta 256K |
| Tipos de cuantizacion | No disponible (solo se mencionan fp32 y bf16 para la cache de streaming) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio de Hugging Face no publica pesos; el codigo se distribuye como paquete Python instalable con pip) |

## Arquitectura y entrenamiento

La arquitectura sustituye la atencion por un octree global de cuatro dimensiones (espacio-temporal) que se aplica en cada capa. Las interacciones se modelan mediante bases espaciales refinadas por niveles diadicos: por defecto se usa una B-spline compacta C^1 fusionada y sin ramas, con como maximo 27 de 64 componentes activas. El modelo admite niveles diadicos en distribucion (max_level_buckets=16, que cubre hasta 64K) y un decaimiento geometrico acotado para niveles fuera de distribucion (ood_gate_decay=0.25), ademas de un modo opcional de tres niveles (ultra_start_level) para densidad espacial 8 -> 64 -> 125.

El repositorio incluye un motor de octree 4D fusionado con autograd en PyTorch puro (fused_octree.py), un kernel opcional de Triton con Tensor Cores y B-splines que cae automaticamente a PyTorch, y un modulo de streaming con anillo de 4 ranuras, prefill O(log N), decode_step, ring_f de bajo rango y soporte de CUDA Graph. Tambien incorpora SpectralHingeLoss y un perfilador espectral con ajuste de subespacios por SVD, y utilidades de document packing con mascaras causales. Como linea base se ofrece un GPT estilo Llama con SwiGLU, RMSNorm, RoPE y FlashAttention-2.

El entrenamiento verificado se realizo con seq_len=8192, semilla 42, SwiGLU de 1024, RMSNorm, lr=3e-4, warmup=100, decaimiento coseno y AdamW con wd=0.1, durante 1.000 pasos (8,19M tokens) sobre CodeParrot-Clean empaquetado por repositorios. No se mencionan fases de RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva con decodificacion en streaming de coste O(log N) y paso greedy.
- Modelado de lenguaje sobre codigo empaquetado por repositorios (document packing con mascaras causales).
- Razonamiento de dependencias a larga distancia: el benchmark RTDR (Recursive Trace & Dependency Resolution) prueba el rango de 4K a 1M tokens.
- Contexto largo: prefill y decode verificados hasta 512K tokens, con cache de niveles configurable hasta 1.048.576 tokens.
- Extraccion de caracteristicas espectrales y ajuste de subespacios por SVD (modulo spectral.py).
- Capacidad multilingue: limitada a ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion de arquitecturas sin atencion: el modelo sirve como banco de pruebas reproducible para comparar octrees refinados frente a GPT con FlashAttention-2 bajo entrenamiento estrictamente emparejado (misma semilla, batch y optimizador), gracias a la linea base incluida en baselines.py.
- Modelado de codigo en repositorios: el entrenamiento con document packing por repositorios y la evaluacion en RepoBench v1.1 (in_file, cross_file_first, cross_file_random) lo hacen adecuado para experimentos de autocompletado y recuperacion de identificadores a distancia de 4K-16K tokens.
- Pruebas de contexto ultralargo: con streaming de 4 ranuras y cache de 31,3 MB en fp32 para 4 capas, permite experimentar con libros completos de PG-19 (>=262K tokens) y trazas de dependencias de hasta 1M tokens en una unica GPU de 24 GB.
- Decodificacion de baja latencia en produccion experimental: el decode con CUDA Graph reporta aproximadamente 0,90 ms por token de forma plana entre 1K y 512K tokens, util para estudiar servicios de generacion con latencia estable independiente de la longitud del contexto.
- Analisis espectral de representaciones: el modulo spectral.py permite aplicar SpectralHingeLoss por chart y ajustar subespacios SVD para diagnosticar la geometria interna del modelo en tareas de interpretabilidad.
- Prototipado de kernels: la implementacion dual PyTorch/Triton con paridad verificada por tests (test_orbn_v2.py, test_streaming_decode.py) sirve para validar kernels de octree en Tensor Cores antes de portarlos a otros modelos.
- Educacion y divulgacion: al ser un paquete pequeno y autocontenido con benchmarks y tests, es util para ensenar alternativas a la atencion con codigo ejecutable en una RTX 4090.

## Benchmarks y rendimiento

Resultados verificados en RTX 4090 (24 GB), entrenamiento emparejado de 1.000 pasos (8,19M tokens) con seq_len=8192 sobre CodeParrot-Clean empaquetado por repositorios. Configuracion 4L, d=384, SwiGLU 1024, RMSNorm. Fuente citada: V2/output/codeparrot_1000step/summary.json.

| Metrica | ORBN v2 (6,19M no-emb) | ModernGPT (7,08M no-emb, FlashAttn-2, RoPE 500k) | Delta |
|---|---:|---:|---:|
| PPL valid_8k (in-dist, 131K objetivos) | 20,04 | 21,04 | -4,8% |
| PPL valid_16k (2x OOD, 164K objetivos) | 11,19 | 12,43 | -10,0% |
| PPL bin OOD 8K-16K (82K objetivos) | 8,60 | 9,54 | -9,9% |
| Reuso de identificadores a larga distancia val8K (dist 4K-16K) | 1.114 (485) | 1.353 (650) | -17,7% (-25,4%) |
| Reuso de identificadores a larga distancia val16K (dist 4K-16K) | 445 (638) | 511 (711) | -13,0% (-10,3%) |
| RepoBench v1.1 in_file PPL | 48,65 | 50,56 | -3,8% |
| RepoBench v1.1 cross_file_first PPL | 65,71 | 68,30 | -3,8% |
| RepoBench v1.1 cross_file_random PPL | 86,27 | 83,73 | +3,0% |

Ablaciones citadas (texto truncado en la model card): eliminar el refinamiento fino (coarse_only) o los niveles lejanos (no_far_levels) degrada de forma medible el rendimiento. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la configuracion de 4 capas y 6,19M parametros no de embedding ocupa del orden de decenas de MB en pesos; la cache de streaming declarada es de 31,3 MB en fp32 y 15,7 MB en bf16 para 4 capas con max_cache_levels=20.
- GPU recomendadas: los benchmarks se ejecutaron en una RTX 4090 de 24 GB; no se reportan pruebas en A100 ni H100.
- Cabe en GPU de consumo: si, la configuracion de 4 capas cabe con holgura en cualquier GPU consumer moderna; la variante de 12 capas (112M) tambien es apta para GPU de consumo, aunque no se detalla su huella exacta.
- Opciones de despliegue: el modelo se distribuye como paquete Python (pip install -e V2) con PyTorch y un kernel opcional de Triton; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos en formatos GGUF o safetensors en el repositorio de Hugging Face.
- Latencia y throughput: decode greedy de aproximadamente 0,90 ms por token, plano entre 1K y 512K tokens, con CUDA Graph; el prefill es O(log N). Los scripts de benchmark cubren escalado de 512 a 128K en forward+backward (4L) y de 8K a 512K en decode (12L), pero no se publican cifras agregadas de throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ORBN v2 (4L) | 6,19M no-emb | Hasta 1.048.576 en streaming; entrenado hasta 16K verificado | Sin atencion; octree 4D refinado | Apache 2.0 | Codigo en GitHub y ficha en Hugging Face; sin pesos publicados |
| ModernGPT (linea base incluida) | 7,08M no-emb | 500k RoPE (entrenado a 8K) | GPT con SwiGLU, RMSNorm, RoPE y FlashAttention-2 | No especificada | Incluido en el repositorio como baseline |
| Transformers con atencion completa de tamano similar | No disponible | No disponible | Atencion Q·Kᵀ con cache KV | No disponible | No disponible |

La unica comparativa con datos es frente a la linea base ModernGPT del propio repositorio; no se dispone de comparaciones con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion de escala muy reducida (6,19M parametros no de embedding en la configuracion verificada): no es competitivo con LLM de produccion en conocimiento general, matematicas o instrucciones.
- Solo ingles; no hay datos de rendimiento multilingue.
- Riesgo de alucinacion no evaluado: no se han publicado metricas de fidelidad factual ni evaluaciones de seguridad.
- El rendimiento en RepoBench cross_file_random es un 3,0% peor que la linea base, por lo que la ventaja no es uniforme en todas las tareas.
- La model card esta truncada en la seccion de ablaciones y no detalla la composicion completa del dataset ni el numero total de tokens de entrenamiento.
- No se publican pesos ni formatos de cuantizacion; el uso practico exige entrenar desde cero o reproducir los scripts del repositorio.
- La licencia Apache 2.0 permite uso comercial del codigo, pero al no haber pesos ni evaluaciones de robustez, no se recomienda su despliegue en produccion sin validacion propia.
- El soporte de contexto extremo (256K-1M) se apoya en decaimiento geometrico para niveles fuera de distribucion; su calidad mas alla de 16K no esta cuantificada en los datos disponibles.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/barrel-slapper-grass/ORBN-V2-Primitive
- GitHub: https://github.com/barrel-slapper-grass/ORBN
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
