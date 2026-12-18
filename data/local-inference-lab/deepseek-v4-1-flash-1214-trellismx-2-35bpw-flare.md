# local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE

## Resumen
DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE es un paquete de inferencia multimodal publicado por local-inference-lab a partir del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo entrenado desde cero, sino una cuantizacion agresiva a 2,35 bits por peso (bpw) con la tecnica Hybrid TrellisMX, combinada con destilacion QAD (Quantization-Aware Distillation) sobre 201,3 millones de tokens. El resultado se empaqueta en un runtime propietario denominado Flare, orientado a GPUs NVIDIA de arquitectura gb202 (familia Blackwell), con soporte de tensor parallelism TP=1 y TP=2 y decodificacion paralela DCP=2.

El objetivo del proyecto es reducir un modelo multimodal de gran tamano a un unico nucleo de 368,71 GiB que pueda servirse en una o dos GPUs de 96 GB, manteniendo una fidelidad de distribucion razonable frente al modelo original: KLD de 0,0995 a 8K de contexto y 90,36 % de acuerdo top-1 tras la destilacion, segun los datos de la model card. Se distribuye como revision `gb202` con pesos en safetensors y requiere el contenedor `ghcr.io/local-inference-lab/flare:0.7.5-lil-dcp` (o `0.7.5` como version retrocompatible).

Su relevancia actual radica en que demuestra una via practica para servir modelos multimodales de contexto muy largo (hasta ~1M de tokens) en hardware de gama alta de consumo profesional, aunque a costa de atarse a un runtime cerrado y de un proceso de cuantizacion muy especifico que impide usar Transformers, vLLM, SGLang o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base DeepSeek-V4.1-Flash-1214; empaquetado Hybrid TrellisMX con formatos e2m1, e4m3, mxfp8, nvfp4 y fp8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta ~1M de tokens (evaluado con prueba needle en 1M); prefills de 128K, 512K y ~1M verificados |
| Tipos de cuantizacion | 2,350 bpw Hybrid TrellisMX puro {k2, k3, k4}; 2,389 bpw con CSF inline sin perdida; sin expertos p25 ni poda de expertos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime Flare; no compatible con Transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de DeepSeek-V4.1-Flash-1214 (commit `1589ebaad349c28fa53ee02584ff0b48c1728522`) y aplica una cuantizacion híbrida TrellisMX a 2,35 bpw con bloques {k2, k3, k4}, mas un flujo CSF inline sin perdida que eleva el coste efectivo a 2,389 bpw. Sobre esa base se ejecuta una destilacion QAD en dos oleadas (`v5`, 201,3 millones de tokens) que reduce el KLD de 0,1260 a 0,1006 en 2K (-20,2 %) y de 0,1334 a 0,0995 en 8K (-25,4 %), con acuerdo top-1 del 89,66 % y 90,36 % respectivamente. No se podan expertos ni se eliminan expertos p25.

El empaquetado se apoya en la pila `#481` (reduccion de VRAM) y `#1166` (`SharedPhysicalPool` con memoria virtual gestionada) junto con la arquitectura B DCP=2 (Wave 47.3), todo dentro de un unico nucleo `gb202` de 368,71 GiB con LCM=2 canonico. El runtime Flare esta escrito en Rust nativo, sin Python ni compilacion en tiempo de ejecucion, e incluye esperas de host MWAITX/UMWAIT para reducir consumo en reposo. La model card no detalla la composicion del dataset de entrenamiento original ni si el modelo base empleo RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Procesamiento de imagenes junto con texto en la misma conversacion.
- Contexto muy largo: hasta ~1M de tokens, con pruebas needle verificadas a 1M.
- Decodificacion paralela con DCP=2 y tensor parallelism TP=1 / TP=2.
- Soporte de pool de memoria compartida (`SharedPhysicalPool`) y offload por niveles (tiered-offload), con modos de sueno L1/L2 (sleep/wake).
- Ejecucion en un unico nucleo unificado con tres despliegues incluidos (`gb202-tp2`, `gb202-tp2-dcp2`, `gb202-tp1-pool`).
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso
- Analisis de documentos extensos con imagenes: el modelo admite prefills de 128K, 512K y ~1M de tokens, lo que permite ingerir contratos, informes o expedientes completos con figuras y tablas en una sola pasada.
- Inspeccion visual de documentacion tecnica: al ser image-text-to-text, puede recibir capturas de diagramas, planos o esquemas y responder preguntas sobre ellos junto con texto de referencia largo.
- Asistentes de investigacion con memoria larga: el pool de KV de hasta 22,28 millones de tokens en `gb202-tp2-dcp2` permite mantener sesiones muy prolongadas sin reiniciar el contexto.
- Procesamiento batch en una sola GPU de 96 GB: el despliegue `gb202-tp1-pool` con offload a RAM o disco hace viable servir el modelo en una unica GPU con throughput moderado (95,7 a 212,2 tok/s a 32K segun concurrencia).
- Servicio de alta concurrencia en dos GPUs de 96 GB: `gb202-tp2-dcp2` alcanza 1.159,6 tok/s a 32K con C=16, adecuado para atencion al cliente o generacion masiva con contexto largo.
- Evaluacion comparativa de cuantizaciones: el paquete incluye tablas de KLD y top-1 que permiten medir el impacto de la cuantizacion frente al modelo base en flujos de investigacion sobre compresion de modelos.
- Prototipado de pipelines multimodales con contexto de 1M: util para experimentar con recuperacion aumentada sobre corpus muy grandes sin trocear el contexto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion (KLD, top-1 y nucleus TV) frente al modelo base en FP64:

| Checkpoint | 2K KLD | 2K Top-1 | 2K Nucleus TV | 8K KLD | 8K Top-1 | 8K Nucleus TV |
|---|---:|---:|---:|---:|---:|---:|
| Pre-QAD (v3, 5-Pass Seq-GPTQ) | 0,1260 | 88,77 % | 0,0886 | 0,1334 | 89,20 % | 0,0811 |
| Post-QAD (v4, 201,3M-tok 2-Wave Hybrid QAD) | 0,1006 (-20,2 %) | 89,66 % | 0,0779 | 0,0995 (-25,4 %) | 90,36 % | 0,0709 |

Tambien se publican metricas de rendimiento por despliegue (prefill y decode a distintas concurrencias), recogidas en la tabla siguiente:

| Despliegue | Hardware | KV en GPU | Prefill 128K / 512K / ~1M | Decode 32K (C=1/4/8/16) | Decode 128K (C=1/4/8/16) |
|---|---|---:|---:|---:|---:|
| gb202-tp2 (residente) | 2x 96 GB | 11,27M tok | 32,5K / 32,9K / 30,3K | 325,0 / 612,3 / 835,0 / 1.159,7 | 280,3 / 599,6 / 822,5 / 1.144,1 |
| gb202-tp2-dcp2 | 2x 96 GB | 22,28M tok | 31,8K / 32,6K / 29,8K | 283,2 / 583,3 / 797,0 / 1.159,6 | 261,3 / 590,8 / 798,3 / 1.152,1 |
| gb202-tp2 (retrocompatible) | 2x 96 GB | 10,35M tok | 32,1K (128K) | 224,6 / 515,3 / 735,2 / 1.084,4 | 228,1 / 504,1 / 719,4 / 1.044,5 |
| gb202-tp1-pool (64G VRAM) | 1x 96 GB | 12,45M tok | 10,0K (128K) | 95,7 / 160,4 / 142,3 / 212,2 | 97,9 / 153,3 / 196,1 / 163,0 |
| gb202-tp1-pool (69G VRAM, disco 16G) | 1x 96 GB | 6,42M tok | 9,3K (128K) | 82,1 / 160,7 / 180,4 / 178,6 | 86,9 / 163,4 / 198,3 / 236,5 |

## Requisitos de hardware
- VRAM: el nucleo ocupa 368,71 GiB en total, pero se distribuye entre GPU, RAM y disco segun el despliegue. En `gb202-tp2` y `gb202-tp2-dcp2` se sirve en 2x 96 GB; en `gb202-tp1-pool` cabe en 1x 96 GB con offload a RAM (64-69 GB de VRAM) o a disco (16 GB adicionales).
- GPU recomendadas: NVIDIA de arquitectura gb202 (familia Blackwell), segun la model card. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no hay evidencia de que quepa en GPUs de consumo como RTX 4090; el minimo documentado es una GPU de 96 GB.
- Despliegue: exclusivamente mediante el runtime Flare en contenedor Docker (`ghcr.io/local-inference-lab/flare:0.7.5-lil-dcp` o `0.7.5`). No es compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni Transformers.
- Latencia y throughput: prefill de 29,8K a 32,9K tok/s en 2x 96 GB y de 9,3K a 10,0K tok/s en 1x 96 GB; decode de 82,1 a 1.159,7 tok/s segun despliegue y concurrencia (C=1 a C=16).
- Requiere descargar la revision `gb202` y el fichero `model.safetensors`; el repositorio completo ocupa 566,5 GB.

## Comparativa con modelos similares
No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria. Como referencia estructural, la model card solo menciona el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (sin cuantizar) y la rama `source` con pesos QAD de ~159 GiB para reconstruir exportaciones TP personalizadas (TP 1/2/3/4/6). No se aportan parametros, contexto ni rendimiento de esos pesos fuente mas alla del KLD y top-1 ya tabulados.

## Limitaciones y advertencias
- Dependencia total del runtime Flare: no se puede cargar en Transformers, vLLM, SGLang ni llama.cpp, lo que limita la portabilidad y ata el despliegue a un contenedor Docker concreto.
- Hardware restringido: solo se documenta soporte en GPUs gb202 (Blackwell); no hay garantia de funcionamiento en A100, H100 ni RTX 4090.
- Cuantizacion muy agresiva (2,35 bpw): aunque el KLD es bajo (0,0995 a 8K), implica perdida de fidelidad frente al modelo base; no se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) que confirmen el impacto en calidad real.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica ni evaluacion de factualidad; el modelo base es de tipo generativo y el proceso de cuantizacion puede amplificar errores.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingue sin datos.
- Tamano del repositorio: 566,5 GB, con una rama `source` adicional de ~159 GiB; requiere almacenamiento considerable y descarga selectiva por fichero.
- Licencia MIT del empaquetado, pero conviene verificar la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de uso comercial, ya que la model card no la detalla.
- Sin datos de sesgos conocidos ni de evaluaciones de seguridad en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Rama `source` (pesos QAD reconstruibles): https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE/tree/source
- README de la revision `gb202`: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE/blob/gb202/README.md
- Contenedor recomendado: ghcr.io/local-inference-lab/flare:0.7.5-lil-dcp
- Contenedor retrocompatible: ghcr.io/local-inference-lab/flare:0.7.5
- Repositorio JMNI-Labs: https://github.com/JMNI-labs
- Perfil de nero: https://github.com/nero-
- Perfil de FujitsuPolycom: https://github.com/FujitsuPolycom
- Perfil de AzallazA: https://github.com/AzallazA
