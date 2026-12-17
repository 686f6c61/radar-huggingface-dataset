# AngelSlim/Hy-MT3-1.8B-1.25bit-GGUF

## Resumen

Hy-MT3-1.8B-1.25bit-GGUF es una cuantizacion ternaria de muy baja precision (aproximadamente 1,31 bits por peso, kernel STQ1_0) del checkpoint de traduccion Hy-MT3-1.8B de Tencent, publicada por AngelSlim. El modelo base pertenece a la tercera generacion de la familia Hy-MT de traduccion multilingue de Tencent (junto con variantes de 7B y 30B-A3B-MoE), que amplia la cobertura de 38 a 102 idiomas respecto a Hy-MT2. La arquitectura es `hunyuan_v1_dense`, con 32 capas y un tamano oculto de 2048, y el checkpoint completo tiene 1.791.080.448 parametros.

La relevancia de esta variante reside en su huella de memoria: el repositorio GGUF ocupa 0,5 GB, lo que permite ejecutar un modelo de traduccion de 102 idiomas en CPU o en hardware muy limitado, con una perdida de calidad moderada frente a la version BF16 (80,06 frente a 82,15 en FLORES-200). Es una cuantizacion experimental de AngelSlim, no cubierta por el informe tecnico oficial de Hy-MT3, y requiere una compilacion de llama.cpp con el kernel ternario STQ1_0 (PR #22836), que no dispone de SIMD nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso, 32 capas, hidden size 2048) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF ternario STQ1_0, ~1,31 bpw (1.25-bit); existen variantes Q8, Q4_K_M y 2-bit del mismo modelo base |
| Idiomas soportados | 102 idiomas (33 heredados de Hy-MT2, 5 lenguas minoritarias y dialectos chinos, 64 nuevos) |
| Licencia | no disponible |
| Formato de pesos | GGUF (pesos BF16 previos al empaquetado en AngelSlim/Hy-MT3-1.8B-1.25bit) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Hunyuan (`hunyuan_v1_dense`) con 32 capas y dimension oculta de 2048, disenado especificamente para traduccion automatica multilingue. Hy-MT3 es la tercera generacion de la familia Hy-MT de Tencent y amplia la cobertura linguistica de 38 a 102 idiomas, incluyendo 5 lenguas minoritarias y dialectos chinos (tibetano, mongol tradicional, cantonés, kazajo en alfabeto arabe y uigur) y 64 idiomas nuevos como griego, rumano, catalan, euskera, galés o sánscrito. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta variante concreta es la cuantizacion ternaria STQ1_0 a ~1,31 bits por peso, implementada mediante un kernel especifico en llama.cpp (PR #22836) que debe compilarse manualmente porque aun no esta fusionado en master. El kernel carece de SIMD nativo y opera por ruta generica portable, lo que explica el rendimiento medido en CPU. La model card advierte que los resultados de las variantes 1.25-bit y 2-bit son trabajo propio de AngelSlim y no aparecen en la ablacion de cuantizacion del informe tecnico de Hy-MT3 (que usa TransRubric en lugar de GEMBA y no incluye filas para estas precisiones en el modelo de 1.8B).

## Capacidades

- Traduccion automatica multilingue entre 102 idiomas, incluyendo pares de baja recursos y lenguas minoritarias chinas.
- Traduccion con instrucciones (IFMTBench), es decir, seguir indicaciones sobre estilo o restricciones de traduccion.
- Generacion de texto conversacional (el repositorio incluye la etiqueta `conversational` y soporte de plantilla Jinja via `--jinja`).
- Manejo de lenguas nuevas no presentes en Hy-MT2 (64 idiomas adicionales).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion en el borde o en dispositivos sin GPU: con 0,5 GB de pesos, el modelo cabe en Raspberry Pi, moviles o portatiles antiguos y puede traducir localmente sin conexion, usando llama.cpp en CPU.
- Traduccion por lotes de documentacion tecnica: el modelo puede procesar grandes volumenes de texto en servidores sin GPU dedicada, con un throughput medido de 110 t/s en generacion y 269 t/s en prefill sobre Apple Silicon (8 hilos, ruta CPU generica).
- Traduccion de contenido para comunidades linguisticas minoritarias: cubre tibetano, uigur, cantonés y 64 idiomas nuevos, util para digitalizacion de contenidos en lenguas con poca representacion en modelos generalistas.
- Integracion en pipelines de localizacion de software: al ser un GGUF compatible con llama.cpp y con plantilla Jinja, puede invocarse desde scripts para traducir cadenas de interfaz o ficheros de recursos con instrucciones de estilo.
- Prototipado y evaluacion de traduccion en entornos de investigacion con recursos limitados: permite comparar calidad frente a cuantizaciones Q4_K_M o Q8 sin necesidad de GPU.
- Servicio de traduccion en contenedores ligeros: el bajo consumo de memoria facilita desplegar instancias multiples en un mismo nodo CPU para atender peticiones concurrentes de traduccion.

## Benchmarks y rendimiento

Resultados de la ejecucion propia de AngelSlim por precision (modelo base Hy-MT3-1.8B):

| Variante | FLORES-200 | NewLang | WMT26 | Minority | Translation | IFMTBench |
|---|---|---|---|---|---|---|
| Hy-MT3-1.8B bf16 | 82,15 | 73,21 | 70,39 | 60,88 | 71,66 | 68,34 |
| Hy-MT3-1.8B Q8 | 82,00 | 73,26 | 70,42 | 60,60 | 71,57 | 66,74 |
| Hy-MT3-1.8B Q4_K_M | 81,10 | 70,94 | 68,83 | 58,35 | 69,81 | 66,01 |
| Hy-MT3-1.8B 2bit | 80,12 | 64,08 | 67,42 | 63,68 | 68,86 | 60,96 |
| Hy-MT3-1.8B 1.25bit | 80,06 | 63,08 | 67,11 | 62,74 | 68,25 | no disponible |

Rendimiento medido con `llama-bench` en Apple Silicon (8 hilos, ruta CPU, sin kernel SIMD nativo STQ1_0):

| Test | Throughput |
|---|---|
| pp512 | 269,35 ± 1,85 t/s |
| tg128 | 110,20 ± 1,82 t/s |

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa aproximadamente 0,5 GB, por lo que la inferencia cabe en menos de 1 GB de memoria en CPU o GPU.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM libre (GTX 1050, RTX 3050, RTX 4090, etc.); tambien funciona en A100/H100, aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU consumer y en dispositivos sin GPU (CPU, Apple Silicon, Raspberry Pi).
- Opciones de despliegue: llama.cpp (obligatorio compilar con el PR #22836 para el kernel STQ1_0); no se documenta soporte en vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 269,35 t/s en prefill (pp512) y 110,20 t/s en generacion (tg128) en Apple Silicon con 8 hilos y ruta CPU generica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FLORES-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-1.25bit-GGUF (este) | 1,79B | no disponible | 80,06 | no disponible | GGUF, requiere PR #22836 |
| Hy-MT3-1.8B bf16 | 1,79B | no disponible | 82,15 | no disponible | safetensors en tencent/Hy-MT3-1.8B |
| Hy-MT3-1.8B Q4_K_M | 1,79B | no disponible | 81,10 | no disponible | GGUF estandar |
| Hy-MT3-1.8B 2bit | 1,79B | no disponible | 80,12 | no disponible | GGUF (AngelSlim) |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion ternaria a ~1,31 bpw degrada la calidad respecto a BF16: pierde 2,09 puntos en FLORES-200, 10,13 en NewLang y 3,28 en WMT26.
- El kernel STQ1_0 no esta fusionado en llama.cpp master; requiere compilar una rama con el PR #22836 y resolver conflictos de enumeracion, lo que complica el despliegue en produccion.
- No hay SIMD nativo para STQ1_0, por lo que el rendimiento en CPU depende de codigo portable generico.
- Los resultados de 1.25-bit y 2-bit son trabajo de AngelSlim no validado por el informe tecnico de Hy-MT3.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- La longitud de contexto no esta documentada.
- El modelo esta orientado a traduccion; no se documentan capacidades de tool calling, agentes ni vision, y su uso como modelo conversacional general puede ser limitado.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-1.25bit-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Pesos BF16 previos al empaquetado: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-1.25bit
- Variante 2-bit: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-2bit
- Coleccion Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Coleccion Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.27673
- GitHub Hy-MT3: https://github.com/Tencent-Hunyuan/Hy-MT3
- GitHub AngelSlim: https://github.com/Tencent/AngelSlim/tree/main
- PR de llama.cpp con kernel STQ1_0: https://github.com/ggml-org/llama.cpp/pull/22836
- Web oficial: https://aistudio.tencent.com/llm/en?tabIndex=0
