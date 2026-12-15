# BobClawblaw/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-dense6bpw-mcg es una cuantización EXL3 de precisión mixta publicada por el usuario BobClawblaw sobre el checkpoint Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8, que a su vez deriva de deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo entrenado desde cero, sino una receta de cuantización orientada a ejecución local en Apple Silicon de gama alta (M3 Ultra y M5 Ultra de 256 GB y 512 GB), con una ventana de contexto declarada de 1.048.576 tokens.

La propuesta técnica consiste en aplicar EXL3 con codebook `mcg` y calibración de Hessian completa en cascada: 2,5 bits por peso para los expertos MoE enrutados (384 expertos, top-6), 6,0 bpw para las proyecciones densas y 8,0 bpw para la cabeza LM, dejando sin modificar embeddings, normas, routers, torre de visión y los módulos DSpark. El resultado reduce el checkpoint de 475,3 GiB a 175,4 GiB (167,3 GiB de pesos residentes en memoria), lo que permite cargar el modelo completo con KV cache de 1M en un Mac de 512 GB.

Su relevancia es práctica: demuestra que un modelo de la familia DeepSeek V4.1 puede ejecutarse en hardware de consumo profesional con pérdida medida de calidad (+2,064 % de ΔPPL global, 95,19 % de Top-1 en código) y con decodificación especulativa DSpark que multiplica por 2,12 el throughput. La licencia MIT y el formato safetensors con kernel Metal específico lo hacen interesante para experimentación local, aunque la dependencia de TensorFold y de Apple Silicon limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 384 expertos enrutados (top-6), proyecciones densas, torre de visión y módulos DSpark de decodificación especulativa; familia `deepseek_v41` |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | no disponible (top-6 sobre 384 expertos enrutados, cifra exacta no publicada) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 con codebook `mcg`: 2,5 bpw en expertos MoE (`halves=5`), 6,0 bpw en proyecciones densas (`halves=12`), 8,0 bpw en `lm_head` (`halves=16`, `mul1_16`, 42,97 dB SNR); embeddings, normas, routers, torre de visión y DSpark sin modificar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, kernel Metal `dsv41_metal` de TensorFold) |
| Tamano del repo | 188,3 GB |
| Modelo base | Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 |
| Hardware objetivo | Apple Silicon M3 Ultra / M5 Ultra (256 GB y 512 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de la familia DeepSeek V4.1, con 384 expertos enrutados y selección top-6 por token, acompañado de proyecciones densas, una torre de visión integrada, tablas externas Engram en L1 y L14 y tres módulos DSpark (`mtp.0..2`) para decodificación especulativa. El checkpoint base DERISKED-FP8 incorpora una modificación de pesos de dominio puro con α = 4,0 respecto al modelo original deepseek-ai/DeepSeek-V4.1-Flash-1214, y almacena los expertos en FP4 nativo y las proyecciones densas en FP8 con escalado UE8M0 de bloques 32×32.

Sobre ese checkpoint, la cuantización EXL3 aplica calibración con Hessians completos en cascada sobre 256 muestras mixtas de prosa, código, matemáticas y razonamiento, usando el codebook `mcg` con distintos números de mitades (`halves`) según la sensibilidad de cada componente. Los embeddings, normas, routers, torre de visión y módulos DSpark se mantienen en su precisión nativa, y las tablas Engram externas (shards 00047 y 00048, unos 188 GiB) permanecen empaquetadas en SSD sin ocupar RAM residente. La inferencia se realiza con el kernel `dsv41_metal` de TensorFold sobre Metal 4 NAX Wave 5+ (commit `ec9cca41e`), que soporta la ventana de 1M tokens con KV cache por chunks de 8K.

## Capacidades

- Generación de texto y razonamiento en modo directo y con modo de pensamiento (thinking on/off), con etiquetas think gestionadas por el runtime.
- Generación de código con calidad medida del 95,19 % de Top-1 sobre el split de código en evaluación FP64 de vocabulario completo.
- Razonamiento matemático: 50/50 en GSM8K-50 en modo thinking off.
- Conocimiento general: 48/57 (84,2 %) en MMLU-57 estratificado en modo thinking off.
- Visión integrada: soporte de entrada de imágenes en PNG, JPEG y WebP, con 6/6 en la prueba de cualificación.
- Tool calling y function calling: prueba `tools` 1/1 PASS en el harness de cualificación.
- Uso agéntico multi-paso: prueba Hermes agéntica de 12K a 22K tokens con 4/4 módulos, 0 lecturas repetidas y 88,8 % de acierto de caché caliente.
- Decodificación especulativa DSpark con paridad greedy bit-exacta en 4/4 casos (prosa, código, estructurado y listas), con 3,05 tokens por ronda y 62 % de tasa de aceptación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Mac de 512 GB: el modelo mantiene 95,19 % de Top-1 en código tras la cuantización a 2,5 bpw y alcanza 125,6 tok/s con DSpark en generación de código, lo que permite integrarlo en editores y flujos de revisión sin depender de la nube.
- Análisis de repositorios completos con contexto de 1M tokens: la ventana de 1.048.576 tokens y el prefill de 4.372 tok/s a 128K permiten cargar múltiples ficheros y documentación en una sola pasada para tareas de comprensión y refactorización.
- Agentes autónomos multi-paso: las pruebas agénticas Hermes (12K a 22K, 4/4 módulos, 0 lecturas repetidas) indican que el modelo es adecuado para bucles de planificación y ejecución con tool calling sobre entornos locales.
- Procesamiento de documentos con visión: la torre de visión nativa procesa PNG, JPEG y WebP con 6/6 de acierto a 34 tok/s, útil para extracción de información de capturas, diagramas y documentos escaneados.
- Razonamiento matemático y analítico en modo thinking: el 100 % en GSM8K-50 con thinking off y el modo thinking on habilitado permiten usarlo como asistente de cálculo y verificación de problemas estructurados.
- Prototipado de investigación en IA sobre hardware de consumo profesional: la licencia MIT y la receta reproducible (recipe-harness, dossier de telemetría y logic gate públicos) facilitan experimentos de cuantización, evaluación de PPL y comparación de bitrates hermanos (2,5, 3,0, 3,5 y 4,0 bpw).
- Servicio de generación de texto de baja latencia en estación de trabajo: el TTFT de 4 ms en caliente y los 66,6 tok/s en modo directo permiten uso interactivo en aplicaciones de escritorio.

## Benchmarks y rendimiento

Evaluación FP64 de logits sobre vocabulario completo (129.280 tokens) con 65.472 tokens de evaluación, comparando la cuantización 2,5 bpw mcg frente al checkpoint nativo DERISKED-FP8:

| Split | PPL nativo | PPL 2,5 bpw | ΔPPL | KL FP64 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Global | 7,186 | 7,335 | +2,064 % | 0,0667 | 90,02 % | 99,45 % |
| Código | 2,230 | 2,252 | +0,983 % | 0,0453 | 95,19 % | 99,66 % |
| Técnico | 12,527 | 12,727 | +1,601 % | 0,0660 | 88,67 % | 99,50 % |
| Wiki | 7,101 | 7,294 | +2,712 % | 0,0798 | 88,65 % | 99,33 % |
| C4 | 13,447 | 13,847 | +2,972 % | 0,0756 | 87,57 % | 99,31 % |

Cualificación funcional en Apple M5 Ultra de 512 GB con TensorFold `ec9cca41e`:

| Prueba | Resultado | Notas |
|---|---|---|
| Logic Gate (10 preguntas) | 10/10 PASS | Thinking off 66,6 tok/s; thinking on 52,3 tok/s, 0 fugas |
| GSM8K-50 | 50/50 (100 %) | Thinking off, 58,1 tok/s, 41 s |
| MMLU-57 estratificado | 48/57 (84,2 %) | Thinking off, 37,4 tok/s, 36 s |
| Visión (PNG/JPEG/WebP) | 6/6 (100 %) | 34,0 tok/s, 5,2 s totales |
| Hermes agéntico (12K→22K) | PASS | 4/4 módulos, 0 lecturas repetidas, 3.467 tok/s en turno 1, 88,8 % caché caliente, 9,4 s |
| DSpark especulativo | 2,12× | 114,6 vs 54,0 tok/s; paridad greedy 4/4; 62 % de aceptación |
| Prefill en frío | 4.387 tok/s a 32K; 4.372 tok/s a 128K | TensorFold `ec9cca41e` |
| TTFT en caliente | 4 ms | Prueba `ttft-hello` |

## Requisitos de hardware

- VRAM/RAM unificada estimada: 167,3 GiB de pesos residentes, más 5,4 GiB de NAX, 31,2 GiB de KV cache por chunks de 8K y 8,1 GiB de DSpark, para un total de aproximadamente 212 GiB en configuración de 1M de contexto con 8 réplicas de KV. El repo ocupa 188,3 GB en disco.
- Hardware recomendado: Apple M3 Ultra o M5 Ultra con 256 GB o 512 GB de memoria unificada. La configuración de 512 GB es la validada en la cualificación.
- GPU de consumo: no cabe en GPU consumer convencionales (RTX 4090 de 24 GB, RTX 5090 de 32 GB) ni en estaciones de trabajo x86 estándar; el kernel `dsv41_metal` es específico de Metal 4 NAX sobre Apple Silicon.
- Opciones de despliegue: TensorFold con el kernel `dsv41_metal` (commit `ec9cca41e` o posterior) y `recipe-harness` para cualificación. No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput estimado: 4.387 tok/s de prefill a 32K y 4.372 tok/s a 128K en frío; 66,6 tok/s en generación directa, 52,3 tok/s en modo thinking, 114,6 tok/s con DSpark (2,12× sobre 54,0 tok/s sin especulación).
- Almacenamiento: las tablas Engram externas (shards 00047 y 00048, unos 188 GiB) se leen desde SSD empaquetado y no consumen RAM residente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw (este) | no disponible | 1.048.576 | MIT | Apple Silicon 256/512 GB | 167,3 GiB residentes, +2,064 % ΔPPL frente a FP8 |
| DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-mcg | no disponible | 1M | MIT | Apple Silicon | Hermano de mayor bitrate, mayor fidelidad y mayor tamaño |
| DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-mcg | no disponible | 1M | MIT | Apple Silicon | Hermano de bitrate intermedio |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | no disponible | 1M | no disponible | Servidor de alta memoria | Checkpoint nativo de referencia, 475,3 GiB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | 1M | no disponible | Servidor de alta memoria | Modelo original antes de la modificación de dominio |

No se dispone de datos de benchmarks de los modelos hermanos ni del checkpoint FP8 más allá de los valores de PPL y KL usados como referencia en la tabla de evaluación.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: +2,064 % de ΔPPL global y hasta +2,972 % en el split C4, con KL FP64 de 0,0667. En tareas sensibles a la fidelidad de distribución conviene considerar los bitrates superiores (3,0, 3,5 o 4,0 bpw).
- El modelo está diseñado y validado exclusivamente para Apple Silicon con Metal 4 NAX y TensorFold; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- La licencia MIT del repositorio de cuantización no necesariamente cubre los derechos del modelo base ni del checkpoint DERISKED-FP8, cuya licencia no está indicada en la información disponible; conviene verificar antes de uso comercial.
- Los idiomas soportados no están documentados, por lo que no hay garantía de rendimiento multilingüe más allá del inglés implícito en los benchmarks.
- Las tablas Engram externas requieren los shards 00047 y 00048 (unos 188 GiB) accesibles en SSD; sin ellos el modelo no funciona correctamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado; se trata de una publicación reciente sin validación comunitaria independiente.
- Las cifras de rendimiento proceden de un único harness y una única máquina (M5 Ultra de 512 GB); la variabilidad en otras configuraciones de memoria o versiones de TensorFold no está documentada.
- Riesgo de alucinación no cuantificado en la información disponible; las pruebas de cualificación son de conjunto pequeño (10 preguntas de lógica, 50 de GSM8K, 57 de MMLU).

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta turnkey: https://recipes.c21r.com/recipe/deepseek-v41-flash-1214-exl3-m5-ultra/
- Dossier de telemetría: https://recipes.c21r.com/target/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/20261215-155544-quick/
- Logic Gate de 10 preguntas: https://recipes.c21r.com/logic/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/
- Repositorio de recetas en GitHub: https://github.com/BobClawblaw/deepseek-v41-flash-1214-exl3-m5-ultra
- Commit de TensorFold: https://github.com/BobClawblaw/TensorFold/commit/ec9cca41e
- Pull request de TensorFold: https://github.com/ashhart/TensorFold/pull/7717
- Hermano 4.0 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-dense6bpw-mcg
- Hermano 3.5 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-dense6bpw-mcg
- Hermano 3.0 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg
- Hermano 2.5 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg
