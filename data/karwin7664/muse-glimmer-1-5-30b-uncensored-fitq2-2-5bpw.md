# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-2.5bpw

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-FITQ2-2.5bpw es un checkpoint cuantizado del modelo multimodal image-text-to-text OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el autor karwin7664 el 27 de diciembre de 2026. La cuantizacion emplea el formato FITQ 2.0 (v2.0.1), un esquema trellis de 15 codigos con redondeo bilateral H_out a 2,50 bits por peso (bpw). El objetivo declarado es ejecutar el modelo en GPUs de 12 GB de VRAM priorizando la calidad en tareas de solo texto.

Los pesos en formato trellis cuantizado ocupan 9,53 GiB para el codificador de texto y 1,35 GiB para el codificador de vision en fq6, sumando 10,88 GiB en GPU, lo que deja margen para cache KV de 32k o mas. El repositorio completo ocupa 11,7 GB. El modelo base pertenece a la familia Muse-Glimmer 1.5 de 30B con licencia Apache-2.0 y variante "uncensored" (sin filtros de contenido), orientado a conversaciones multimodales.

Su relevancia practica es que permite desplegar un VLM de 30B parametros nominales en hardware de consumo de gama alta cuando el modelo FP16/BF16 no cabria, y en Camel con soporte nativo de inferencia en los forks de CUDAXceed (destinados a sm_61..sm_121a). La cuantizacion reportada reduce la KL de validacion un 9,95 % (media macro -10,82 %) tras el "scale healing" con +0 B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta muse_glimmer; formato de cuantizacion trellis FITQ 2.0) |
| Parametros totales | 3.931.761.808 (contados en los tensores del checkpoint); el nombre indica base de 30B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona margen para cache KV de 32k+) |
| Tipos de cuantizacion | FITQ 2.0 (trellis 15 codigos), 2,50 bpw; vision encoder en fq6 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato trellis FITQ 2.0) |

## Arquitectura y entrenamiento
El checkpoint es una cuantizacion de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. La arquitectura interna del modelo base (capas, tipo de atencion, dimensiones) no se detalla en la model card: la etiqueta muse_glimmer y la pipeline image-text-to-text indican un modelo de lenguaje con vision (image-text-to-text) conversacional. El modelo base es una variante "uncensored", es decir, con el alignment de seguridad atenuado o eliminado respecto al original.

El proceso de cuantizacion lo realiza Morrowmake/fitq v2.0.1 con redondeo trellis bilateral H_out. Incluye una comprobacion de "scale healing" marcada como +0 B (sin filas anadidas) y evaluacion directa contra el modelo original en BF16 mediante `fitq eval`. No se reportan datos sobre los datos de entrenamiento de pretraining, SFT, RLHF o DPO del modelo base.

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno, segun aspiración conversacional del pipeline image-text-to-text.
- Comprension imagen-texto: el modelo recibe imagenes y texto (codificador de vision cuantizado en fq6 de 1,35 GiB).
- Generacion de codigo, matematicas, tool calling o agentes: no disponible (no se documentan en la model card).
- Capacidades multilingues: no disponible.
- Variante "uncensored": sin restricciones de filtro de contenido, adecuada para escenarios donde se requiere generacion sin rechazos.
- Inferencia nativa prevista en CUDAXceed v1.1 y sus forks por arquitectura (Volta, Turing, Ampere, Ada, Hopper, Blackwell).

## Casos de uso
- Despliegue de un VLM de 30B en GPU de consumo de 12 GB: al ocupar 10,88 GiB en GPU (texto + vision), permite ejecutar el modelo con cuantizacion a 2,5 bpw en tarjetas como la RTX 3060 12 GB o la RTX 4070, escenario inviable con el BF16 original.
- Analisis de imagenes y documentos en local: el codificador de vision permite procesar capturas, fotos o diagramas y responder preguntas sobre ellos en entornos sin conexion.
- Asistentes conversacionales con contexto largo: la model card indica que los 9,53 GiB de pesos de texto dejan espacio para cache KV de 32k+ tokens en GPU de 12 GB, habilitando dialogos largos o ingesta de documentos extensos.
- Generacion sin restricciones de contenido: la variante uncensored resulta util para investigacion de seguridad, red-teaming o narracion creativa sin rechazos del modelo.
- Evaluacion de tecnicas de cuantizacion trellis: el checkpoint incluye el evaluador de referencia de FITQ y metricas KL frente al BF16, por lo que sirve como caso de estudio reproducible de cuantizacion a 2,5 bpw.
- Inferencia en infraestructura heterogenea con CUDAXceed: los forks cubren GPUs desde Volta (sm_70) hasta Blackwell (sm_121a), permitiendo usar el modelo en flotas con generaciones de GPU mezcladas.
- Benchmark de codigos trellis de 15 niveles: util para investigadores que comparan esquemas de cuantizacion trellis frente a GPTQ, AWQ o bitsandbytes a presupuestos equivalentes de ~2,5 bpw.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es de cuantizacion: el "scale healing" con +0 B redujo la KL de validacion un 9,95 % (media macro -10,82 %) frente al checkpoint antes de aplicar el healing.

## Requisitos de hardware
- VRAM para inferencia: 10,88 GiB de pesos en GPU (9,53 GiB texto + 1,35 GiB vision) a 2,50 bpw; el objetivo de diseno son GPUs de 12 GB, dejando ~1 GB para activaciones y cache KV.
- GPU recomendadas (segun forks de CUDAXceed): Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200), Blackwell (B200, RTX 50, RTX PRO 6000) y compatibilidad con Volta (V100) y Turing (T4, 2080 Ti) mediante ejecucion portable.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070 12 GB) siempre que las activaciones y la cache KV encajen en el margen libre; con 8 GB no cabe.
- Opciones de despliegue: inferencia nativa FITQ 2.0 mediante CUDAXceed v1.1 y sus forks por arquitectura; el formato trellis no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible. Herramientas de cuantizacion y evaluacion: Morrowmake/fitq v2.0.1.
- Latencia y throughput: no disponibles (la model card indica "native Tensor-Core speed" sin cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | VRAM aprox. | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ2-2.5bpw (este) | 3,93B en checkpoint (base 30B) | FITQ 2.0 trellis, 2,5 bpw | 10,88 GiB | no disponible | Apache-2.0 | Hugging Face + CUDAXceed |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B nominales | sin cuantizar (BF16) | ~60 GiB | no disponible | Apache-2.0 | Hugging Face |
| Otros VLM de 30B con GPTQ/AWQ a 4 bits | No disponible | 4 bits lineal | ~17-20 GiB | No disponible | Variable | No disponible |

La comparativa con alternativas concretas de la misma categoria no puede completarse con los datos proporcionados; solo se dispone del propio modelo y su base sin cuantizar, de la que este checkpoint es una version reducida en memoria a cambio de una perdida de precision medida en KL.

## Limitaciones y advertencias
- La cuantizacion a 2,5 bpw introduce perdida de precision medible: la propia model card reporta una KL de validacion residual frente al BF16, aunque reducida un 9,95 % por el scale healing.
- La etiqueta "uncensored" implica que el modelo no rechaza contenido sensible; requiere moderacion externa o politicas de uso en produccion para evitar generacion de contenido danino.
- No hay datos sobre sesgos, composicion de datos, idiomas ni alucinacion del modelo base.
- Discrepancia de parametros: los metadatos del Hub cuentan 3,93B parametros en el checkpoint mientras el nombre del modelo indica una base de 30B; conviene verificar la arquitectura antes de planificar el despliegue.
- Compatibilidad de software restringida: el formato trellis FITQ 2.0 necesita CUDAXceed v1.1 (o sus forks) y no funcionaria con los runners habituales (llama.cpp, vLLM, Ollama).
- No se documentan datos de evaluacion de tareas downstream, por lo que el impacto real en calidad frente al BF16 en uso productivo no esta cuantificado.
- Licencia Apache-2.0 en el checkpoint y en el modelo base; el formato FITQ se especifica bajo CC BY 4.0 y el codigo de fitq bajo Apache-2.0, lo que debe respetarse si se redistribuye.

## Enlaces
- https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-2.5bpw
- https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- https://github.com/wjsghk7664/CUDAXceed
- https://github.com/wjsghk7664/CUDAXceed/discussions
- https://wjsghk7664.github.io/CUDAXceed/
- https://github.com/Morrowmake/fitq
- https://x.com/CudaXceed
- https://github.com/sponsors/wjsghk7664
- https://github.com/wjsghk7664/AmpereXceed-Dense
- https://github.com/wjsghk7664/AdaXceed-Dense
- https://github.com/wjsghk7664/HopperXceed-Dense
