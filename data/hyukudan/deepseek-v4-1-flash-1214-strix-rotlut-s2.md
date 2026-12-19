# hyukudan/DeepSeek-V4.1-Flash-1214-strix-rotlut-S2

## Resumen

DeepSeek-V4.1-Flash-1214-strix-rotlut-S2 es una cuantizacion de terceros del modelo DeepSeek-V4.1-Flash-1214 (un MoE de 550,7B parametros segun la model card; los metadatos del Hub reportan 211.057.099.904 parametros de pesos completos), publicada por el usuario hyukudan bajo el formato propietario Strix `rot-lut` S2. El paquete pesa 429 GB en total y se distribuye como un weight pack binario junto a un GGUF base "slim" con Engram nativo y un drafter especulativo DSpark en MXFP4.

El objetivo del autor no es ofrecer una cuantizacion generica, sino un artefacto optimizado para su propio motor, `strix-halo-engine-lab`, verificado sobre configuraciones de 2x AMD Strix Halo (gfx1151, 2x128 GB UMA, enlace USB4 GPU-direct) y sobre una NVIDIA RTX PRO 6000 Blackwell de 96 GB. La cuantizacion logra 3,0242 bpw efectivos con una fidelidad declarada frente al checkpoint FP8 oficial de KLD medio 0,0452 y Top-1 del 90,38%.

Su relevancia practica es acotada pero clara: demuestra que un modelo MoE de este tamano puede ejecutarse en hardware consumer/workstation de gran memoria unificada con decodificacion especulativa nativa, a costa de depender de un motor no estandar y no ser compatible con llama.cpp de serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), segun tags del repo; detalles internos no disponibles |
| Parametros totales | 550,7B segun la model card; 211.057.099.904 parametros en metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion usada en el lanzamiento de referencia) |
| Tipos de cuantizacion | Strix `rot-lut` S2 a 3,0242 bpw efectivos; clases por tensor `rot-lut6` (5,10 GiB), `rot-lut325` (95,98 GiB), `rot-lut275` (92,81 GiB); drafter DSpark en MXFP4; GGUF base slim |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | weight pack `.rotlut-pack` (193,92 GiB), GGUF base slim (198,21 GiB), GGUF drafter DSpark MXFP4 (7,42 GiB), TSV de informe por tensor |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base DeepSeek-V4.1-Flash-1214; se limita a su cuantizacion. Los datos disponibles indican una arquitectura MoE con 40 capas y matrices `w1`/`w2`/`w3` por experto enrutado, ademas de componentes densos, de atencion, de cabeza de salida y compartidos. El esquema de cuantizacion asigna precision distinta por clase de matriz: `rot-lut6` (321 matrices densas/atencion/cabeza/compartidas, error relativo medio 0,0474%), `rot-lut325` (21.504 matrices `w2` de las 40 capas y `w1`/`w3` de las capas L0-L1 y L34-L39, error medio 2,7356%) y `rot-lut275` (24.576 matrices `w1`/`w3` de L2-L33, error medio 5,3616%).

La innovacion tecnica principal es el par formado por el formato `rot-lut` S2 y el drafter especulativo DSpark-MXFP4, ambos consumidos por el motor `strix-halo-engine-lab` y no por llama.cpp estandar. El paquete incluye 46.401 matrices verificadas por SHA-256 con 0 outliers, y la model card reporta paridad exacta de logits (16.769/16.769 huellas) entre ejecuciones de referencia y CUDA. La cuantizacion se valida contra el checkpoint FP8 oficial mediante comparacion teacher-forced sobre 129.280 tokens de vocabulario completo.

## Capacidades

- Generacion de texto y razonamiento general, con resultados declarados en dominios de prosa, codigo y matematicas.
- Generacion de codigo: HumanEval pass@1 del 97,56% (160/164 tareas, temperatura 0,0, 0 timeouts) medido end-to-end sobre el servidor HTTP compatible con OpenAI.
- Razonamiento matematico: KLD medio de 0,0396 y Top-1 del 93,68% frente a la referencia FP8 en el subconjunto de matematicas.
- Decodificacion especulativa nativa mediante el drafter DSpark-MXFP4, con ganancias de velocidad de decodificacion C1 frente a decodificacion plana.
- Servicio multi-slot: el motor soporta `--slots 8` con agregacion de throughput en concurrencia C8.
- Contexto largo: configuracion de 131.072 tokens con decodificacion sostenida de 51,4-61,2 tok/s en el rango de 14,5K-29,7K tokens.
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de codigo asistida en produccion: el modelo alcanza 97,56% en HumanEval con temperatura 0,0 y expone un servidor HTTP compatible con OpenAI, lo que permite integrarlo en pipelines de CI/CD o en asistentes de autocompletado que ya hablan ese protocolo.
- Razonamiento sobre repositorios y documentos extensos: con 131.072 tokens de contexto y decodificacion sostenida por encima de 50 tok/s en ventanas de 14,5K-29,7K tokens, es adecuado para tareas de analisis de codigo o resumen de documentacion larga sin troceado agresivo.
- Servicio multiusuario en estacion de trabajo de gran memoria: con 8 slots concurrentes y 103 tok/s agregados en C8 (`8x128`), puede atender a un equipo pequeno de desarrolladores sobre una o dos maquinas Strix Halo sin GPU dedicada de centro de datos.
- Despliegue en nodo unico con GPU Blackwell de 96 GB: en una RTX PRO 6000 la carga tarda 33,5 s y la decodificacion C1 con DSpark alcanza 182 tok/s, lo que sirve para prototipado rapido y evaluacion de calidad antes de escalar.
- Evaluacion de cuantizaciones y fidelidad de modelos MoE: el paquete incluye el informe TSV por tensor y las metricas KLD/Top-1 frente al FP8 oficial, util para investigacion en compresion de pesos y en esquemas de precision mixta.
- Inferencia especulativa en hardware de memoria unificada: el drafter DSpark-MXFP4 y el motor `strix-halo-engine-lab` permiten experimentar con decodificacion especulativa sobre APU con 128 GB de UMA, un escenario poco cubierto por los motores habituales.
- Investigacion en arquitecturas MoE a gran escala: la separacion de clases de cuantizacion por capa y tipo de matriz (`w1`/`w2`/`w3`) facilita estudiar el impacto de la precision en expertos enrutados frente a capas densas.

## Benchmarks y rendimiento

Calidad (HumanEval, 2x AMD Strix Halo, DSpark-MXFP4 EP2, temperatura 0,0, 164 tareas):

| Benchmark | Superadas | pass@1 | Timeouts | Tiempo total | Tokens medios/tarea |
|---|---:|---:|---:|---:|---:|
| HumanEval (164) | 160 / 164 | 97,56% | 0 | 1.029,7 s | 480,0 |

Fidelidad frente a la referencia FP8 oficial (312 posiciones multi-dominio, vocabulario completo de 129.280 tokens):

| Dominio | Tokens | KLD medio | KLD mediano | p99 KLD | Top-1 | PPL ref -> cand | Delta NLL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Prosa | 104 | 0,0694 | 0,0528 | 0,2428 | 83,65% | 10,500 -> 10,494 | -0,0005 |
| Codigo | 113 | 0,0276 | 0,00077 | 0,3407 | 93,81% | 2,752 -> 2,664 | -0,0327 |
| Matematicas | 95 | 0,0396 | 0,0105 | 0,4404 | 93,68% | 2,930 -> 3,055 | +0,0418 |
| Global | 312 | 0,0452 | 0,0166 | 0,3409 | 90,38% | 4,3829 -> 4,3860 | +0,00071 (+0,07%) |

Top-5 y Top-10 de la referencia contenidos en el candidato: 100,00% en ambos casos. Solapamiento de conjuntos Top-5/Top-10: 86,54% / 86,51%.

Velocidad en 2x AMD Strix Halo (gfx1151, 2x128 GB UMA, USB4 GPU-direct, `--profile turbo`, DSpark-MXFP4 EP2, 8 slots):

| Metrica | Resultado |
|---|---|
| Prefill 6K (5.812 tok) | 1.423,6 tok/s (4,08 s) |
| Prefill 12K (11.574 tok) | 1.885,3 tok/s (6,14 s) |
| Prefill 15,5K (15.416 tok) | 1.945,6 tok/s (7,92 s, 95,7% GPU busy) |
| Prefill 24K (24.051 tok) | 2.019,5 tok/s (11,91 s) |
| Prefill 31K (30.771 tok) | 1.948,3 tok/s (15,79 s) |
| Decode C1 codigo (512 tok, temp=0) | 50,12 tok/s |
| Decode C1 prosa (512 tok, temp=0) | 38,60 tok/s |
| Decode C1 codigo largo (14,5K-29,7K tok, 128K ctx) | 51,4-61,2 tok/s sostenidos |
| Decode C8 prosa (8x128) | 103,04 tok/s agregados (12,88 tok/s por usuario) |
| Decode C8 codigo/prosa (8x512) | 89,83 / 89,94 tok/s agregados (11,23 tok/s por usuario) |

Velocidad en 1x NVIDIA RTX PRO 6000 Blackwell (sm_120a, 96 GB VRAM, TierSite + DSpark-MXFP4):

| Metrica | Resultado |
|---|---|
| Tiempo de carga (`direct=1`) | 33,5 s |
| Decode C1 con DSpark | 182,0 tok/s (16.769 hashes de logits exactos) |
| Decode C1 plano | 55-58 tok/s |
| Prefill en caliente (R=2048/4096) | 591,3 tok/s (2K) / 588,1 tok/s (4K) |
| Prefill en frio (NVMe/RAM -> VRAM) | 150-159 tok/s (2K) / 237-239 tok/s (4K) |

## Requisitos de hardware

- VRAM/memoria estimada: el paquete completo ocupa 429 GB en disco; en ejecucion requiere aproximadamente 194 GiB para el weight pack, 198 GiB para el GGUF base slim y 7,42 GiB para el drafter DSpark, es decir, del orden de 400 GB de memoria combinada si se cargan todos los componentes. No se dispone de estimaciones para cuantizaciones mas agresivas.
- GPU recomendadas: 2x AMD Strix Halo con 2x128 GB de memoria unificada y enlace USB4 GPU-direct (configuracion verificada por el autor) o 1x NVIDIA RTX PRO 6000 Blackwell de 96 GB (configuracion verificada, presumiblemente con descarga parcial o streaming de pesos, dado que 96 GB no cubren el total).
- Cabe en GPU consumer: no en el sentido habitual; no hay datos de ejecucion en RTX 4090 (24 GB) ni en GPUs de 48 GB. El modelo esta disenado para memoria unificada de gran capacidad o para GPUs de 96 GB con soporte de streaming.
- Opciones de despliegue: exclusivamente `strix-halo-engine-lab` (`strix-deepseek41-serve`), con transporte `usb4-gpu`, `--profile turbo`, `--context 131072`, `--slots 8`, `--prefill-rows 4096` y servidor HTTP compatible con OpenAI. La model card indica explicitamente que estos ficheros no son consumidos por llama.cpp estandar; no hay soporte declarado en vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: prefill de hasta 2.019,5 tok/s a 24K de contexto en 2x Strix Halo; decodificacion C1 de 50,12 tok/s (codigo) y 38,60 tok/s (prosa); agregado C8 de 103,04 tok/s. En RTX PRO 6000, 182,0 tok/s con DSpark y 55-58 tok/s en modo plano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-strix-rotlut-S2 (esta ficha) | 550,7B MoE (card) / 211,06B en metadatos Hub | 131.072 | HumanEval 97,56%; KLD 0,0452 vs FP8 | MIT | Hugging Face, formato propietario Strix |
| DeepSeek-V4.1-Flash-1214 (base, FP8 oficial) | 550,7B MoE (card) | no disponible | Referencia de fidelidad | MIT (heredada) | Hugging Face (referenciado como base_model) |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | no disponible | MIT | no disponible en la informacion proporcionada |
| Alternativas de la misma categoria (otros MoE de ~500B) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos concretos (parametros, contexto, benchmarks y licencia de terceros). La unica comparacion documentada es frente al checkpoint FP8 oficial del propio modelo base.

## Limitaciones y advertencias

- Dependencia total del motor: los ficheros solo son consumidos por `strix-halo-engine-lab`; no funcionan con llama.cpp estandar ni, segun la informacion disponible, con vLLM, TGI u Ollama. Esto limita portabilidad y soporte a largo plazo.
- Requisitos de memoria muy altos: 429 GB de repo y del orden de 400 GB de memoria para cargar todos los componentes, lo que excluye cualquier GPU consumer convencional.
- Formato de cuantizacion propietario: `rot-lut` S2 no es un estandar abierto documentado en la informacion disponible; la reproducibilidad depende del codigo del autor.
- Fidelidad no perfecta: KLD medio de 0,0452 y Top-1 del 90,38% frente al FP8 oficial implican divergencias en la distribucion de salida; en prosa el Top-1 baja al 83,65%, con p99 KLD de 0,2428.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad, calibracion ni tasas de alucinacion en la informacion disponible.
- Idiomas soportados: no disponible; no hay evaluacion multilingue.
- Sesgos conocidos: no disponible; no se documenta ninguna evaluacion de sesgo o seguridad.
- Restricciones de licencia: MIT segun la model card, heredada del modelo base; conviene verificar la licencia del checkpoint DeepSeek-V4.1-Flash-1214 original antes de uso comercial, ya que la ficha solo cita la del derivado.
- Caveats de produccion: los benchmarks se han medido en configuraciones muy especificas (temperatura 0,0, `--profile turbo`, DSpark EP2); el rendimiento en otros entornos puede diferir sustancialmente. El proyecto tiene 0 likes y 2.085 descargas en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.
- Ausencia de datos de tool calling, agentes y modo thinking: no se puede asumir su disponibilidad sin verificacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyukudan/DeepSeek-V4.1-Flash-1214-strix-rotlut-S2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor de inferencia (repositorio del autor): https://github.com/hyukudan/strix-halo-engine-lab
- Informe de cuantizacion por tensor: `ds41-1214-s2-rotlut-report.tsv` (incluido en el repositorio del modelo)
