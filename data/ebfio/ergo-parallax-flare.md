# ebfio/Ergo-Parallax-FLARE

## Resumen

Ergo-Parallax-FLARE es un runtime core preparado por el usuario ebfio para ejecutar el modelo Amazon Ergo (1,1 billones de parametros, 55B activos) en una unica GPU NVIDIA GB300 Blackwell Ultra. No se trata de un checkpoint de pesos en formato estandar, sino de un paquete que combina pesos preparados, kernels CUDA compilados especificamente para la arquitectura SM103 y grafos de ejecucion CUDA capturados, todo empaquetado para el runtime Flare de NVIDIA (hyperflare-inference). El modelo base es Amazon-FMR/Ergo, un transformer de tipo Mixture-of-Experts con 64 capas, 256 expertos enrutados mas un experto compartido ReLU², y una ventana de contexto nativa de 1.048.576 tokens.

La relevancia de este artefacto radica en que demuestra la viabilidad de servir un modelo de escala trillonaria en precision MXFP4 nativa (4,25 bits por peso) sobre un solo acelerador, apoyandose en streaming de pesos desde la memoria Grace LPDDR5X a traves de NVLink-C2C (319,64 GiB mapeados en host) y en decodificacion especulativa de 5 capas Ergo-dspark con k=7. Incorpora ademas compresion de KV cache en CPU sin perdida mediante el esquema Selene ZKV1 de 172 campos.

El paquete esta orientado exclusivamente a hardware DGX Station GB300 con arquitectura aarch64 y no es cargable por Transformers, vLLM, SGLang ni llama.cpp. Para checkpoints estandar deben consultarse los repositorios oficiales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 64 capas, 256 expertos enrutados + 1 experto compartido ReLU² |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | MXFP4 nativo para expertos enrutados (4,25 bpw); MXFP8 en el cuerpo del draft especulativo; BF16 exacto en el anillo SWA-8192 del draft; KV cache FP8 en GPU y compresion ZKV1 en CPU |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weights-license (licencia "other", enlace en LICENSE del repo) |
| Formato de pesos | Formato propietario Flare (pesos preparados + kernels CUDA SM103 + grafos de ejecucion capturados); no compatible con safetensors, GGUF ni otros formatos estandar |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo es un transformer MoE de 64 capas con enrutamiento disperso: 256 expertos enrutados por capa mas un experto compartido con activacion ReLU², lo que da 55B parametros activos sobre un total de 1,1T. La ventana de contexto nativa alcanza 1.048.576 tokens. El paquete FLARE no modifica los pesos del modelo base: mantiene el 100% de los expertos enrutados en su precision MXFP4 oficial (4,25 bpw) sin re-cuantizacion EXL3, distribuyendo 11.811 proyecciones up_proj y 522 down_proj en HBM de la GB300 y 319,64 GiB de pesos mapeados en la memoria Grace LPDDR5X, accedidos por NVLink-C2C con TMA 1D disperso para el down_proj del experto compartido.

La innovacion tecnica principal es la pila de decodificacion especulativa Ergo-dspark de 5 capas con k=7 (anchura 8), que combina un cuerpo MXFP8 con una cabeza de confianza en GPU y un anillo aislado SWA-8192 en BF16 exacto con factor α=0,4. Se anade compresion de KV cache en CPU Selene ZKV1 (172 campos, sin perdida, ratios de 1,59x a 2,63x, hasta 48 GiB locales) y una cache de prefijo en Grace que alcanza 303.104 tokens (2.368 paginas, 10,9 GiB), 2,06 veces la del PR #149 estandar. El runtime requiere hyperflare-inference en el commit be4092d7 con el PR #710 (coalescencia VMA de huge pages para los pesos mapeados en Grace y correcciones de coste/confianza del scheduler) y el parche zero_kv_pages para evitar colas NaN en la V-cache FP8 de SM103. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las fases de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y no-think, con modos separados para codigo, prosa y STEM segun las metricas publicadas.
- Generacion de codigo en modo greedy no-think con hasta 172,36 tok/s en un solo flujo.
- Decodificacion especulativa integrada (Ergo-dspark, k=7) que acelera la generacion autoregresiva.
- Procesamiento de contexto ultralargo: hasta 1.048.576 tokens nativos, con cache de prefijo en Grace de 303.104 tokens.
- Servicio concurrente: soporta C=8 peticiones simultaneas con un agregado de 218,13 tok/s.
- Compresion de KV cache en CPU sin perdida (Selene ZKV1) para liberar VRAM.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Servicio de generacion de codigo en produccion sobre DGX Station GB300: el runtime entrega 158,15 tok/s en modo greedy no-think con C=1, lo que permite integrarlo en asistentes de autocompletado o pipelines de CI/CD que requieran baja latencia por token en un unico acelerador.
- Analisis de repositorios completos: con 1.048.576 tokens de contexto nativo y una cache de prefijo en Grace de 303.104 tokens, el modelo puede ingerir bases de codigo extensas o documentacion tecnica completa en una sola pasada sin truncamiento.
- Razonamiento STEM con modo thinking: los modos Thinking y Prose (81,34 tok/s en prosa-think) permiten tareas de analisis matematico y cientifico donde prima la calidad sobre la latencia, con la pila especulativa dspark reduciendo el coste por token generado.
- Atencion a usuarios concurrentes: con C=8 y 218,13 tok/s agregados (34,43 tok/s por peticion, cero errores), el despliegue es adecuado para entornos de oficina tecnica o equipos de investigacion que compartan una unica estacion GB300.
- Procesamiento por lotes de documentos largos: la compresion ZKV1 en CPU (hasta 48 GiB, ratios de 1,59x a 2,63x) permite mantener sesiones de contexto largo en memoria sin agotar los 250,7 GiB de HBM3e de la GPU.
- Investigacion en inferencia de modelos trillonarios: el paquete sirve como referencia reproducible de serving MoE de 1,1T en MXFP4 sobre un solo acelerador, util para estudiar el equilibrio entre streaming C2C, especulacion y compresion de KV.
- Despliegue en entornos con restricciones de energia: al liberar la RTX PRO 6000 y desbloquear los 1.600 W del modulo GB110, el runtime mantiene 140,03 tok/s a 950 W, lo que permite ajustar el consumo segun el presupuesto termico de la instalacion.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a mediciones del runtime, no a benchmarks academicos estandar. Se recogen a continuacion tal como aparecen en la model card.

| Metrica | GB300 1.600 W | GB300 950 W |
|---|---|---|
| C=1 coding no-think (n=3, greedy, 1.024 tok) | 158,15 ± 16,76 tok/s (rango 139,67–172,36; 5,29 tok/paso) | 140,03 ± 12,46 tok/s |
| C=1 coding-think | 76,80 ± 9,87 tok/s | 81,90 tok/s |
| C=1 prose-think | 81,34 ± 4,72 tok/s | 77,09 tok/s |
| C=8 agregado E2E (n=2) | 218,13 ± 34,46 tok/s (rango 193,76–242,50; 34,43 ± 1,50 tok/s por peticion; 0 errores) | 213,05 ± 20,62 tok/s |
| Cold prefill (~24K tokens) | 2.060,47 ± 3,35 tok/s | no disponible |
| Cold prefill (~49K tokens) | 2.042,12 ± 23,88 tok/s | no disponible |
| Consumo en cold prefill | 695,1 W medios GPU (735,9 W pico) / 890,5 W medios modulo (933,3 W pico); 2.070,0 MHz planos | no disponible |
| KV cache FP8 activa en GPU | 303.104 tokens (2.368 paginas, 10,9 GiB; 2,06x el PR #149 estandar) | no disponible |
| Arranque en frio | 60–63 s | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU: una unica NVIDIA GB300 Blackwell Ultra (SM103) con 250,7 GiB de HBM3e. No se requiere ni se utiliza GPU companion RTX PRO 6000 (0 MiB de uso).
- CPU y memoria host: Grace LPDDR5X aarch64 con 496 GiB, de los cuales 319,64 GiB se mapean para streaming de pesos por NVLink-C2C.
- Almacenamiento: paquete de aproximadamente 553 GiB (70 ficheros nativos, maximo 10,07 GB por fichero); el repositorio completo ocupa 593,0 GB.
- Sistema: DGX Station GB300 con arquitectura aarch64; no hay soporte para GPUs de consumo (RTX 4090, etc.) ni para x86.
- Despliegue: exclusivamente mediante el binario standalone `bin/linux-aarch64/flare` incluido en el repo o compilado desde `recipe/`, sobre NVIDIA/hyperflare-inference@be4092d7 con PR #710 y zero_kv_pages. No es compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni SGLang.
- Potencia: desbloquea el envelope completo de 1.600 W del modulo GB110 al no instalar la RTX companion; a 950 W mantiene 140,03 tok/s en C=1.
- Latencia y throughput: ver tabla de benchmarks; arranque en frio de 60–63 s.

## Comparativa con modelos similares

El autor publica una comparativa directa con su runtime alternativo de dos GPUs para el mismo modelo base.

| Dimension | Ergo-Parallax-FLARE (este repo) | Ergo-EXL3-Kuiper-FLARE |
|---|---|---|
| GPUs requeridas | 1x GB300 (SM103); 0 MiB de RTX | 2 GPUs: 1x GB300 + 1x RTX PRO 6000 (SM120) |
| Envelope de potencia | 1.600 W completos del GB110 | Limitado a 950 W por vsloshd con la RTX instalada |
| Precision de expertos enrutados | MXFP4 oficial puro (4,25 bpw), sin re-cuantizacion | EXL3 (2,75 bpw efectivos) |
| Streaming C2C desde Grace | 319,64 GiB mapeados | 0 GiB (256/256 expertos residentes en VRAM) |
| Especulacion | DSpark k=7 (anchura 8), cuerpo MXFP8, α=0,4 | DSpark k=8 (anchura 9), cuerpo BF16, α=0,5 |
| C=1 coding no-think | 158,15 ± 16,76 tok/s (1.600 W) | 169,46 ± 3,74 tok/s (950 W) |
| C=8 agregado | 218,13 ± 34,46 tok/s (1.600 W) | 138,37 ± 3,85 tok/s (950 W) |

Frente a modelos de la misma categoria (MoE de escala trillonaria como DeepSeek-V3 o Kimi K2), no se dispone de datos de benchmarks comparables en la informacion proporcionada; ademas, este artefacto es un runtime especifico de hardware y no un checkpoint portable, por lo que la comparacion directa no es posible con los datos disponibles.

## Limitaciones y advertencias

- El paquete no es un checkpoint estandar: Transformers, vLLM, SGLang y llama.cpp no pueden cargar estos ficheros. Para uso general deben utilizarse Amazon-FMR/Ergo (MXFP4) o Amazon-FMR/Ergo-dspark.
- Dependencia estricta de hardware: solo funciona en DGX Station GB300 (SM103, aarch64) con el binario y los parches exactos indicados; cualquier otra GPU o version del runtime invalida las garantias de funcionamiento.
- Dependencia de version del runtime: requiere hyperflare-inference@be4092d7 con PR #710 y zero_kv_pages; sin ellos pueden aparecer colas NaN en la V-cache FP8 de SM103.
- Licencia amazon-ergo-open-weights-license: es una licencia "other" con terminos propios recogidos en LICENSE; deben revisarse las restricciones de uso comercial antes de cualquier despliegue en produccion.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue ni calidad por idioma.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion en la informacion disponible.
- Sesgos: no se han documentado sesgos conocidos del modelo base en la informacion proporcionada.
- El rendimiento medido corresponde a configuraciones concretas (n=3, greedy, longitudes de 1.024–2.048 tokens); cargas con otros parametros de muestreo o longitudes pueden diferir.
- El consumo en cold prefill alcanza 890,5 W medios y 933,3 W de pico en el modulo, lo que exige infraestructura electrica y termica adecuada.
- El arranque en frio de 60–63 s y el tamano del paquete (553 GiB) impiden despliegues efimeros o con almacenamiento limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ebfio/Ergo-Parallax-FLARE
- Rama del runtime preparado: https://huggingface.co/ebfio/Ergo-Parallax-FLARE/tree/gb300
- Runtime alternativo de dos GPUs: https://huggingface.co/ebfio/Ergo-EXL3-Kuiper-FLARE
- Modelo base Amazon Ergo: https://huggingface.co/Amazon-FMR/Ergo
- Draft especulativo Ergo-dspark: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Runtime Flare (hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
