# doth4580/Inkling-2-Small-VeloQ1-2.00bpw

## Resumen

Inkling-2-Small-VeloQ1-2.00bpw es una cuantización híbrida del modelo multimodal de razonamiento thinkingmachines/Inkling-2-Small, publicada por el usuario doth4580. El modelo base es un transformer MoE de 594.000 millones de parámetros totales con 17.000 millones activos, 48 capas, 384 expertos con enrutamiento top-8 y una ventana de contexto de hasta 1 millón de tokens. Esta versión comprime los pesos a 2,00 bits por peso (bpw) mediante el formato propietario VeloQ1, reduciendo el peso en disco de 393,5 GB (NVFP4/MXFP8 original) a 164,95 GB, un 2,39 veces más pequeño.

La relevancia de esta ficha es doble. Por un lado, demuestra que es posible servir un modelo MoE de casi 600.000 millones de parámetros en hardware de gama relativamente baja: el autor indica que el pack cabe en dos nodos NVIDIA DGX Spark (GB10, 128 GiB de memoria unificada) con tensor parallelism 2, o incluso en configuraciones TP=4/6/8 con latencias muy bajas. Por otro, ilustra una técnica de cuantización muy agresiva (trellis bitshift de 16 niveles, calibración hessiana, asignación variable por experto) que preserva capas críticas en BF16 exacto.

El modelo está pensado para inferencia conversacional multimodal (texto e imagen) y generación de código, con licencia Apache 2.0. No obstante, requiere el runtime propietario veloGB10 v0.8.4 o superior para funcionar, y no es compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención local/global, AttnRes, SConv y SiTU-GLU(4.0, 25.0); incluye ViT de 23 capas para visión y drafter especulativo MTP de 5 capas / 8 taps |
| Parámetros totales | 594.000 millones (modelo base); 6.982.299.648 en el checkpoint cuantizado según safetensors del repo (dato no coherente con el modelo base, ver limitaciones) |
| Parámetros activos | 17.000 millones (top-8 de 384 expertos) |
| Longitud de contexto | 1.000.000 de tokens en el modelo base; 256K por defecto en el runtime veloGB10 |
| Tipos de cuantización | VeloQ1: trellis bitshift Asym-TFQ5 (L=16), RTAQ variable por experto (1,5–4,0 bpw), CMPQ, JointQ, GHA; capas de atención, routers, AttnRes, SConv y ViT en BF16/F32 exacto |
| Idiomas soportados | Inglés y código (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores binarios TFP5 v5 (.tffp5) para expertos MoE, safetensors para el resto, codebook PWV5 v5 (pw_v5_tables.bin), drafter MTP en mtp.safetensors |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Small es un transformer MoE con 48 capas y 384 expertos enrutados top-8, con activación SiTU-GLU(4.0, 25.0). Combina atención local y global con sumideros posicionales relativos, un mecanismo denominado AttnRes (atención residual con normalización de valores) y SConv (convolución estática/dinámica). Incluye además un ViT de 23 capas para entrada de imagen y un drafter especulativo MTP (multi-token prediction) de 5 capas y 8 taps que permite decodificación especulativa sin pérdida con temperature > 0.

El proceso de cuantización VeloQ1 aplica cuatro técnicas sobre los 55.296 matrices de expertos enrutados: RTAQ (asignación variable de tasa por experto con umbral tau = 0,80, calibrada con Hessiano), CMPQ (atenuación de deriva secuencial, lambda = 0,05), JointQ (re-resolución de escalas acopladas con búsqueda Viterbi de trellis L=16 en dos pasadas y calibración SiTU-GLU post-cuantización) y GHA (permutación de signos aprendida, absorbida en las escalas sin coste en tiempo de ejecución). La calibración FragCal-DC usó 393.216 tokens sin solapamiento de 32-gramas con el split de evaluación, incluyendo transiciones de etiquetas de contenido de razonamiento y fin de mensaje. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M de tokens en el modelo base).
- Razonamiento multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text) mediante el ViT de 23 capas.
- Generación de código, con soporte declarado para el dominio "code".
- Modo de razonamiento explícito mediante etiquetas think (según la model card del base).
- Decodificación especulativa integrada mediante el drafter MTP de 5 capas, con preservación exacta de la distribución cuando temperature > 0.
- Capacidades multilingües limitadas a inglés y código.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Razonamiento multimodal sobre documentos extensos: el modelo puede recibir imágenes (capturas, diagramas, páginas escaneadas) junto con texto y razonar sobre ellas dentro de una ventana de hasta 1M de tokens, adecuado para análisis de informes técnicos o auditorías documentales.
- Generación de código en pipelines internos: con soporte declarado para código y una ventana de contexto amplia, puede mantener el contexto de repositorios grandes y generar parches o tests, siempre que se despliegue sobre el runtime veloGB10.
- Asistencia conversacional de largo alcance: atención al cliente o asistentes internos que necesiten recordar cientos de miles de tokens de historial sin truncamiento, aprovechando el contexto de 1M del modelo base y los 256K por defecto del runtime.
- Despliegue en clústeres de bajo consumo: dos nodos DGX Spark (GB10) con TP=2 permiten servir el modelo completo, lo que habilita casos de uso en laboratorios o equipos con presupuesto de hardware reducido frente a soluciones de 8×H100.
- Investigación en cuantización extrema: el pack sirve como referencia reproducible para estudiar técnicas RTAQ/CMPQ/JointQ/GHA y comparar la degradación de calidad a 2 bpw frente a NVFP4 o EXL3.
- Prototipado de decodificación especulativa: el drafter MTP incluido permite medir ganancias de throughput en entornos con temperature > 0 sin pérdida de distribución, útil para evaluar latencia en producción.
- Evaluación de modelos multimodales a gran escala: al caber en un clúster de 8 nodos GB10 con DP4×TP2, se pueden ejecutar barridos de evaluación con múltiples réplicas en paralelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de cuantización: H_SNR de 20,70 dB en la capa L47, 1,9988 bpw medios en las 55.296 matrices enrutadas, 1,8801 bpw en capas interiores NVFP4 (L01–L39) y 2,5130 bpw en las capas límite y de cola MXFP8 (L00 y L40–L47). No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: 153,62 GiB (164,95 GB) en disco para el pack completo; en inferencia, 102–110 GiB por rango con TP=2 y KV en FP8 a 256K con batch 4; 40–50 GiB por rango con TP=8 y KV en FP16 con batch 8.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121a, 128 GiB de memoria unificada coherente); el autor menciona también arquitecturas Blackwell y BF12 en las etiquetas, pero no detalla otras GPU compatibles.
- Cabe en GPU de consumo: no. El modelo completo requiere al menos dos nodos GB10; no hay indicios de que quepa en una RTX 4090 (24 GB) ni en una RTX 5090.
- Opciones de despliegue: exclusivamente el runtime veloGB10 v0.8.4 o superior (comando gb10_inference). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que usa contenedores binarios TFP5 v5 y un codebook PWV5 propio.
- Latencia y throughput: no disponibles. El autor menciona "ultra-low-latency" en TP=4/6/8 y ausencia de stragglers dinámicos en EP gracias al TP de canal interno en bloques de 128, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-VeloQ1-2.00bpw | 594B totales / 17B activos | 1M (256K por defecto en runtime) | 2,00 bpw VeloQ1 | Apache 2.0 | Hugging Face, runtime veloGB10 |
| thinkingmachines/Inkling-2-Small (base) | 594B totales / 17B activos | 1M | NVFP4/MXFP8 (393,5 GB) | Apache 2.0 | Hugging Face |
| doth4580/Kimi-K3.1-Pro-VeloQ1-1.86bpw | no disponible | no disponible | 1,86 bpw VeloQ1 | no disponible | Hugging Face |
| Versión EXL3-3.48bpw del mismo base | 594B totales / 17B activos | 1M | 3,48 bpw EXL3 (273,8 GB) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y a otro pack VeloQ1 del mismo autor, porque no se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la información proporcionada. Frente a la versión EXL3, este pack es 1,66 veces más pequeño; frente al original NVFP4/MXFP8, 2,39 veces más pequeño.

## Limitaciones y advertencias

- Dependencia total del runtime veloGB10: los pesos en formato TFP5 v5 y el codebook PWV5 no son legibles por herramientas estándar; sin ese runtime el modelo es inutilizable.
- Idiomas limitados a inglés y código; no hay soporte declarado de castellano ni de otras lenguas.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser una cuantización a 2 bpw, es esperable cierta degradación frente al modelo base, aunque el autor afirma preservar capas críticas en BF16.
- Incoherencia en el recuento de parámetros: el campo de safetensors del repo indica 6.982.299.648 parámetros, mientras que la model card describe 594B totales / 17B activos. Conviene verificar el contenido real del repositorio antes de desplegarlo.
- El modelo se publicó el 10 de diciembre de 2026 y no tiene descargas ni likes; no hay validación independiente de la calidad de la cuantización.
- Aunque la licencia es Apache 2.0, el uso comercial está condicionado por la dependencia del runtime veloGB10, cuya licencia no se detalla en la información proporcionada.
- El contexto por defecto en el runtime es de 256K, no 1M; para aprovechar la ventana completa hay que configurarlo explícitamente y asumir el coste de memoria correspondiente.
- No hay datos de tool calling, agentes ni benchmarks, por lo que no se recomienda su uso en producción sin una evaluación previa propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/Inkling-2-Small-VeloQ1-2.00bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Runtime veloGB10 v0.8.4: https://github.com/sf-stav/veloGB10/releases/tag/v0.8.4
- Guía de despliegue: https://github.com/sf-stav/veloGB10/blob/v0.8.4/docs/usage-guides/INKLING_2_SMALL_SETUP.md
- Metodología VeloQ: https://veloengine.ai/veloq.html
- Paper GHA: arXiv:2612.01389
- Paper adicional citado: arXiv:2612.02036
- Paper adicional citado: arXiv:2611.22019
- Pack VeloQ1 de referencia: https://huggingface.co/doth4580/Kimi-K3.1-Pro-VeloQ1-1.86bpw
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
