# MarxistLeninist/AGILLM-GB10-1PF

## Resumen

AGILLM-GB10-1PF es un modelo de lenguaje de aproximadamente 1.990 millones de parametros (1,990,038,784 convencionales) desarrollado por el usuario MarxistLeninist y publicado bajo licencia Apache 2.0. Se trata de un diseno de arquitectura de mezcla de expertos (MoE) concebido desde cero para el hardware NVIDIA GB10 / SM121, aprovechando el formato NVFP4 con esparsidad estructurada 4:8 y las instrucciones MMA dispersas nativas, en lugar de adaptar un Transformer generico. La arquitectura esta congelada de forma legible por maquina en `ARCHITECTURE_LOCK.json`.

El modelo resuelve un problema especifico de co-diseno hardware-software: el GB10 dispone de un pool de memoria unificada de 128 GB pero con un ancho de banda menor del que su capacidad de emision de tensor cores FP4 dispersas sugeriria. Por ello, la arquitectura convierte el entrenamiento en grandes GEMM dispersas NVFP4 reutilizables, con 16 etapas secuenciales y 6 expertos top-1 por etapa (96 expertos en total), anchura de modelo 1280 y matrices de experto de 1280 a 5120 a 1280 con SwiGLU.

El objetivo de entrenamiento es de 600.000 millones de tokens (unas 302 tokens por parametro) y el objetivo declarado es exclusivamente la prediccion autorregresiva del siguiente token. El repositorio ocupa 606,1 GB e incluye el tokenizer, los binarios del runtime disperso para GB10 y las fuentes CUDA. Se trata de un proyecto de investigacion en fase temprana de entrenamiento, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE secuencial de 16 etapas, esparsidad estructurada 4:8 en NVFP4, NoPE, GQA con FlashAttention-2 |
| Parametros totales | 1.990.038.784 (~1,99B) |
| Parametros activos | 6 expertos top-1 por etapa, 96 expertos en total (parametros activos exactos no disponibles) |
| Longitud de contexto | Ventanas locales 256, 512 y 1024, seguidas de cuatro etapas globales (longitud maxima efectiva no disponible) |
| Tipos de cuantizacion | NVFP4 empaquetado con esparsidad 4:8 en matrices de experto; BF16 en el flujo residual |
| Idiomas soportados | no disponible (tokenizer BPE AGILLM de 129.280 IDs, sin desglose por idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch (libreria pytorch); no se mencionan safetensors ni GGUF |

Otros datos tecnicos: anchura de modelo 1280; 20 cabezas de consulta, 5 cabezas KV y dimension de cabeza 64; interfaz de token de 256 dimensiones proyectada al nucleo de computo de 1280; vocabulario de salida con distribucion afina de rango 16 normalizada sobre factores de token de 505 por 256; geometria de produccion de lote 24 por secuencia 2048 (49.152 tokens por microstep).

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 16 etapas secuenciales, cada una con 6 expertos top-1 (96 expertos en total) y enrutamiento balanceado exacto. Cada experto implementa un SwiGLU de 1280 a 5120 a 1280 cuyas matrices estan empaquetadas en NVFP4 con esparsidad estructurada 4:8 (paired-4:8), atacando la ruta caliente de las MMA dispersas nativas `mxf4nvf4` de SM121. El flujo residual se mantiene en BF16 y la atencion usa GQA con FlashAttention-2 (20 cabezas de consulta, 5 KV, dimension 64). El esquema posicional es NoPE, con estructura causal y de ventana unicamente: ventanas locales de 256, 512 y 1024 seguidas de cuatro etapas globales. La actualizacion es por etapas rotativas (de la 15 a la 0, una a la vez) mas una fase de cabeza/interfaz, sin ancla de gradiente sobre todo el modelo, con un banco estatico de 16 optimizadores PagedAdamW8bit locales por etapa y un optimizador para la cabeza.

El entrenamiento previsto usa 600.000 millones de tokens con una mezcla ponderada de FineWeb-Edu, FineWeb, Wikipedia, C4, Cosmopedia, Proof-Pile-2, Dolma y fuentes de codigo, con tolerancia a fallos de fuente. Se ha verificado un canary de entrenamiento real sobre HuggingFaceFW/fineweb-edu con 512 tokens reales, entropia cruzada y norma de gradiente finitas, ejecucion de las 288 lineales de experto dispersas y paso de optimizador completado. El checkpoint de recuperacion verificado en Hugging Face corresponde al paso 1856 (91.226.112 tokens vistos). La tasa de entrenamiento medida en ciclo completo es de 42.018,5 tokens/s tras el calentamiento del decodificador, un 44,6% mas que la arquitectura anterior de cabeza plana localmente atada (29.060,5 tokens/s). El pico de microbenchmark de MMA dispersa alcanzado es de 992,018 TFLOP/s equivalentes densos, el 99,20% del objetivo de 1 PFLOP/s.

## Capacidades

- Generacion de texto autorregresiva: el unico objetivo declarado es la prediccion del siguiente token.
- Razonamiento y conocimiento general: previsto a traves de la mezcla de datos de entrenamiento (FineWeb-Edu, Wikipedia, Cosmopedia, Proof-Pile-2), aunque el entrenamiento esta en fase temprana.
- Codigo: las fuentes de datos incluyen repositorios de codigo; no se detallan capacidades especificas de generacion de codigo.
- Matematicas: Proof-Pile-2 forma parte de la mezcla de datos prevista.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el tokenizer BPE de 129.280 IDs no incluye desglose por idioma.
- Capacidades especiales: no se declaran modos de razonamiento, vision ni audio.

## Casos de uso

- Investigacion en co-diseno hardware-software: el modelo sirve como banco de pruebas reproducible para estudiar el rendimiento real de GEMM dispersas NVFP4 en GB10, con receipts de busqueda en `evidence/1pf_search/` y binarios y fuentes CUDA incluidos en el repositorio.
- Experimentacion con esparsidad estructurada 4:8: permite medir el impacto de matrices de experto empaquetadas en la ruta caliente de MMA dispersa frente a alternativas densas, comparando tasas de tokens por segundo y TFLOP/s utiles por paso.
- Estudio de esquemas posicionales sin codificacion (NoPE): la combinacion de ventanas locales 256/512/1024 con cuatro etapas globales permite investigar el comportamiento de la atencion sin posiciones explicitas en tareas de contexto largo.
- Pruebas de tokenizers BPE de vocabulario grande: el bundle AGILLM de 129.280 IDs y la cabeza de producto afin de rango 16 sobre factores 505 por 256 permiten evaluar estrategias de factorizacion del vocabulario de salida.
- Entrenamiento distribuido con actualizacion por etapas: el banco de 16 optimizadores PagedAdamW8bit locales por etapa es un caso de estudio para reducir la memoria de estados del optimizador en GPUs con memoria unificada.
- Reproduccion de pipelines de datos a gran escala: el cargador en streaming con failover sobre FineWeb-Edu, FineWeb, Wikipedia, C4, Cosmopedia, Proof-Pile-2, Dolma y codigo sirve para validar infraestructuras de mezcla de datasets de 600.000 millones de tokens.
- Evaluacion de recuperacion de checkpoints: el checkpoint verificado en el paso 1856 (91.226.112 tokens vistos) permite practicar flujos de recuperacion y auditoria de estado de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento publicados son de sistema:

| Metrica | Valor |
|---|---|
| Pico de MMA dispersa en GB10 (equivalente denso) | 992,018 TFLOP/s (99,20% del objetivo de 1 PFLOP/s) |
| Evidencia historica de partida | 969,794609 TFLOP/s |
| Tasa de entrenamiento en ciclo completo | 42.018,5 tokens/s |
| Tasa de la arquitectura anterior (cabeza plana localmente atada) | 29.060,5 tokens/s (+44,6%) |
| Tokens vistos en checkpoint verificado | 91.226.112 (paso 1856) |
| Tokens vistos en recuperacion local | 103.809.024 (paso 2112) |

Condiciones del microbenchmark: 34 acumuladores, 20 bloques por SM, 128 hilos y 1200 iteraciones. El contenedor Vast no tiene permiso para elevar el reloj bloqueado de la GPU, por lo que la brecha restante se atribuye al reloj del host.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 606,1 GB, pero incluye binarios, fuentes CUDA, receipts y checkpoints; el peso del modelo en si no se desglosa.
- GPU objetivo: NVIDIA GB10 (SM121), unica plataforma para la que existen los kernels dispersos NVFP4 empaquetados y la ruta `mxf4nvf4`.
- GPU recomendadas: GB10 con 128 GB de memoria unificada; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no consta; el diseno depende de instrucciones MMA dispersas SM121 y de memoria unificada de 128 GB.
- Opciones de despliegue: el repositorio incluye el script `agillm_gb10_1pf.py` con subcomandos `profile`, `dataset-probe` y `train`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 42.018,5 tokens/s en entrenamiento de ciclo completo y 992,018 TFLOP/s de pico en microbenchmark; no hay datos de latencia de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (MoE de ~2B parametros con esparsidad NVFP4 para GB10) ni datos de rendimiento de calidad que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- Modelo en fase temprana de entrenamiento: el checkpoint verificado ha visto 91.226.112 tokens de los 600.000 millones previstos (aproximadamente el 0,015% del objetivo), por lo que la calidad del lenguaje no es representativa.
- No es un modelo listo para produccion: no se han publicado evaluaciones de calidad, y el objetivo declarado es exclusivamente la prediccion del siguiente token.
- Dependencia de hardware: los kernels dispersos NVFP4 empaquetados y la ruta MMA SM121 estan disenados para GB10; el modelo puede no ejecutarse o hacerlo de forma ineficiente en otras GPU.
- Esquema posicional NoPE: la ausencia de codificacion posicional explicita puede limitar tareas que requieren localizacion precisa; no hay evaluaciones publicadas al respecto.
- Riesgo de alucinacion: no cuantificado; con un entrenamiento tan temprano, la generacion fiable de hechos no esta garantizada.
- Idiomas: no se especifican idiomas soportados ni cobertura multilingue del tokenizer.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre los datos de entrenamiento subyacentes.
- Procedencia y mantenimiento: repositorio con 13 descargas y 0 likes, publicado por un autor individual; la continuidad del proyecto no esta garantizada.
- Cifras de rendimiento: el objetivo de 1 PFLOP/s es un techo hardware de emision FP4 dispersa, no una tasa de paso de entrenamiento completo; cualquier cifra de 2 PFLOP/s debe etiquetarse como computo efectivo algoritmico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarxistLeninist/AGILLM-GB10-1PF
- Checkpoint de recuperacion: `recovery/rpv16-affine-step00001856.ckpt` (dentro del repositorio de Hugging Face)
- Evidencia de busqueda del objetivo de 1 PFLOP/s: `evidence/1pf_search/` (dentro del repositorio)
- Receipts del canary de entrenamiento: `evidence/canary/` (dentro del repositorio)
- Contrato de arquitectura: `ARCHITECTURE_LOCK.json` (dentro del repositorio)
- Dataset de entrenamiento de referencia: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios externos ni demos.
