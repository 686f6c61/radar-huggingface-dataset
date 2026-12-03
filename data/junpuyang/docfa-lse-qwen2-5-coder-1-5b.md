# junpuyang/DocFA-LSE-Qwen2.5-Coder-1.5B

## Resumen

DocFA-LSE-Qwen2.5-Coder-1.5B es un adaptador LoRA de rango 12 publicado por el usuario junpuyang sobre el modelo base Qwen/Qwen2.5-Coder-1.5B. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación (3.268.608 parametros entrenables, un 0,21 % de los 1.500 millones del modelo base) que implementa una tecnica de memoria documental denominada DocFA-LSE: codificacion offline de cada documento como un slot de KV-cache de atencion completa, montable y desmontable a demanda.

El problema que aborda es el coste de contexto en agentes de IA que deben verificar multiples documentos largos de forma precisa. La propuesta consiste en precomputar el KV-cache de cada documento por separado y fusionarlo en la atencion nativa mediante un desplazamiento RoPE constante de 7,61 ms y una fusion LSE exacta, en lugar de concatenar todos los documentos en el prompt. Segun la model card, esto permite reducir el contexto activo y la VRAM de KV en un 86,4 % con 8 documentos en memoria, manteniendo una exactitud de coincidencia exacta (EM) del 100 % en tareas de extraccion de entidades no vistas.

La relevancia actual reside en que las tecnicas de KV esparcido (por ejemplo H2O al 20 %) degradan la extraccion precisa de cifras y tablas hasta valores de 0,0 % a 1,8 % de EM, mientras que este adaptador afirma conservar precision casi total con un coste de contexto muy inferior. El modelo se distribuye con licencia MIT y esta orientado a tareas de generacion de texto en chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B) con adaptadores LoRA y mecanismo DocFA-LSE de memoria KV documental |
| Parametros totales | 1.500 millones (modelo base) + 3.268.608 parametros entrenables del adaptador (0,21 %) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no especificada de forma explicita; los experimentos usan documentos de hasta ~4.900 tokens y sesiones de 20 turnos con hasta 107.580 tokens acumulados en contexto completo |
| Tipos de cuantizacion | no disponible (los pesos se publican en bf16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch) y `.safetensors` (espejo) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B, un transformer decoder-only con atencion de tipo RoPE. El entrenamiento se realiza con LoRA de rango 12 y escala 1,0 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, sumando 3.268.608 parametros entrenables. Se publican dos checkpoints: `fullctx_lora_step400` (adaptador principal para documento unico largo y ahorro de contexto) y `route_c_multidoc_lora` (LoRA del lado de la query, conmutable, para verificacion simultanea de varios documentos con el KV documental congelado).

La innovacion tecnica central es DocFA-LSE: cada documento se codifica offline de forma independiente en un slot de KV-cache de atencion completa, que puede montarse o desmontarse del contexto activo. La integracion en la atencion nativa se hace mediante un desplazamiento RoPE constante (7,61 ms) y una fusion log-sum-exp exacta, de modo que el resultado numerico equivale a la atencion completa sobre el documento. El entrenamiento y la evaluacion se realizaron en una unica GPU de 8 GB en bf16 con SDPA, con particiones train/test estrictamente disjuntas a nivel de entidad. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y extraccion precisa de entidades, cifras y tablas en documentos largos.
- Memoria documental montable y desmontable: cada documento se codifica una vez y se reutiliza en multiples turnos sin recomputar.
- Verificacion simultanea de varios documentos independientes con KV congelado y fusion LSE.
- Eliminacion del sesgo de orden en la comparacion multi-documento (diferencia `lse_AB` frente a `lse_BA` de 0,000).
- Razonamiento multi-turno en sesiones de agente de hasta 20 turnos con recall intacto en el turno 15 tras 13 turnos sin el documento.
- Capacidades de codigo heredadas del modelo base Qwen2.5-Coder-1.5B (no evaluadas de forma especifica en la model card).
- Soporte bilingue chino e ingles.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Verificacion multi-documento en agentes financieros: el adaptador `route_c_multidoc_lora` permite comparar simultaneamente varios informes anuales manteniendo el KV de cada documento congelado y sin sesgo de orden, lo que resulta adecuado para tareas de conciliacion de cifras entre documentos.
- Extraccion de tablas y cifras exactas en pipelines de auditoria: con 96,3 % de EM en tareas respondibles sobre documentos de ~4.900 tokens, el modelo sirve para extraer importes y campos estructurados donde el KV esparcido falla.
- Agentes de atencion al cliente con base documental: el montaje y desmontaje de slots KV permite mantener 8 documentos en memoria con un 86,4 % menos de contexto activo y 8,28 veces mas velocidad extremo a extremo.
- Sesiones largas de soporte tecnico: en una sesion de 20 turnos con el documento usado solo en los turnos 1 y 15, el consumo acumulado de contexto baja un 81,7 % y la VRAM media de KV un 81,9 %, lo que reduce coste de inferencia en produccion.
- Analisis de contratos y documentacion legal: la codificacion offline por documento permite precargar un corpus de contratos y consultarlos bajo demanda sin reconstruir el prompt en cada peticion.
- Recuperacion aumentada con precision estricta: como alternativa a RAG con chunks, el slot KV completo del documento evita la perdida de contexto entre fragmentos en preguntas que requieren cruzar informacion de varias secciones.
- Despliegue en hardware limitado: al entrenar y evaluar en una GPU de 8 GB, el conjunto es viable en estaciones de trabajo modestas para prototipos de agentes documentales.

## Benchmarks y rendimiento

Resultados de la model card sobre Qwen2.5-Coder-1.5B en bf16 con SDPA, en una GPU de 8 GB y con particiones disjuntas por entidad.

Biblioteca multi-documento del agente (exp13, mismos pesos):

| Documentos en memoria | Tokens contexto completo | Tokens DocFA-LSE | Contexto ahorrado | KV completo | KV DocFA-LSE | Aceleracion E2E | EM completo | EM H2O-20% | EM DocFA-LSE |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2.061 | 2.061 | 0,0 % | 56,4 MB | 56,4 MB | 2,18x | 1,000 | 0,000 | 1,000 |
| 2 | 3.918 | 2.057 | 47,5 % | 107,1 MB | 56,2 MB | 3,32x | 0,812 | 0,000 | 1,000 |
| 4 | 7.648 | 2.059 | 73,1 % | 209,1 MB | 56,3 MB | 6,21x | 0,812 | 0,000 | 1,000 |
| 8 | 15.094 | 2.058 | 86,4 % | 412,7 MB | 56,3 MB | 8,28x | 0,812 | 0,000 | 1,000 |

Sesion de agente de 20 turnos (exp13, documento de ~4.900 tokens):

| Metrica | Contexto completo | DocFA-LSE | Ganancia |
|---|---:|---:|---:|
| Tokens de contexto activo acumulados (20 turnos) | 107.580 | 19.671 | -81,7 % |
| VRAM media de KV en GPU | 146,7 MB | 26,5 MB | -81,9 % |
| Recall en mitad de documento en turno 15 | 100,0 % | 100,0 % | sin perdida |
| Tiempo total de 20 turnos (incluye codificacion) | 9,27 s | 8,69 s | 1,07x mas rapido |

Precision en documento unico largo, 144 tareas con entidades no vistas (exp8-exp11):

| Metodo | KV montable | EM global | EM respondible | Corto (~490) | Medio (~2,1k) | Largo (~4,9k) | Latencia de decodificacion |
|---|---:|---:|---:|---:|---:|---:|---:|
| `sparse_h2o_20_lora` (20 % KV) | No | 0,250 | 0,018 | 0,000 | 0,000 | 0,056 | 135,8 ms |
| `full_context` (base) | No | 0,458 | 0,565 | 0,750 | 0,611 | 0,333 | 314,6 ms |
| `DocFA-Add` (slot aditivo) | Si | 0,799 | 0,861 | 0,917 | 0,889 | 0,778 | 490,1 ms |
| `full_context_lora` (conjunto) | No | 0,889 | 0,917 | 0,833 | 0,972 | 0,944 | 242,9 ms |
| **DocFA-LSE** | **Si** | **0,917** | **0,963** | **0,944** | **1,000** | **0,944** | **236,9 ms** |

Verificacion cruzada multi-documento simultanea (exp12, 60 tareas con empresas no vistas, KV documental congelado):

| Configuracion | Base sin entrenar | Contexto conjunto | DocFA-LSE + LoRA conmutable |
|---|---:|---:|---:|
| Documento unico (`lse_A`) | 0,917 | 0,967 | 1,000 (60/60) |
| 2 documentos: A antes de B (`lse_AB`) | 0,200 | 0,933 | 1,000 (60/60) |
| 2 documentos: B antes de A (`lse_BA`) | 0,767 | no disponible | 1,000 (60/60) |
| Sesgo de orden `|lse_AB - lse_BA|` | 0,567 | no disponible | 0,000 |
| 3 documentos simultaneos (pos 0/1/2) | no disponible | no disponible | 0,983 / 1,000 / 1,000 (media 0,994) |

## Requisitos de hardware

- Entrenamiento y evaluacion documentados en una unica GPU de 8 GB con el modelo base en bf16 y SDPA.
- VRAM estimada de inferencia: no disponible de forma cerrada; el KV completo de 8 documentos ocupa 412,7 MB y el de DocFA-LSE 56,3 MB, a lo que hay que sumar el modelo base en bf16 (aproximadamente 3 GB) y activaciones.
- GPU recomendadas: no especificadas en la model card; por tamano del modelo base, cabe en RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4090 y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, segun la propia model card se ejecuto en una GPU de 8 GB.
- Opciones de despliegue: la model card solo documenta el uso con PyTorch y los scripts del repositorio GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.pt` del adaptador no es directamente compatible con esos motores sin conversion.
- Latencia de decodificacion: 236,9 ms por token con DocFA-LSE frente a 314,6 ms con contexto completo y 135,8 ms con H2O al 20 %.
- Throughput: aceleracion extremo a extremo de 2,18x con 1 documento, 3,32x con 2, 6,21x con 4 y 8,28x con 8 documentos en memoria; 1,07x en la sesion de 20 turnos incluyendo la codificacion del documento.

## Comparativa con modelos similares

No se dispone de comparativas con otros adaptadores de memoria documental en la informacion proporcionada. La model card compara contra variantes del propio modelo base y tecnicas de KV esparcido:

| Alternativa | Parametros | Contexto | EM respondible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DocFA-LSE-Qwen2.5-Coder-1.5B | 1,5 B + 3,27 M adaptador | Documentos hasta ~4,9k tokens en las pruebas | 0,963 | MIT | Hugging Face y GitHub |
| `full_context_lora` (mismo base) | 1,5 B + 3,27 M | Igual al contexto completo | 0,917 | MIT (derivada) | Incluido en el mismo repo |
| `sparse_h2o_20_lora` (mismo base) | 1,5 B + LoRA | KV al 20 % | 0,018 | no disponible | no disponible |
| Qwen2.5-Coder-1.5B base | 1,5 B | Ventana nativa de Qwen2.5 | 0,565 | Apache 2.0 (modelo base) | Hugging Face |

## Limitaciones y advertencias

- Se trata de un adaptador LoRA, no de un modelo autonomo: requiere cargar Qwen2.5-Coder-1.5B y aplicar los pesos con los scripts del repositorio; no funciona como checkpoint independiente en motores estandar.
- Los experimentos se limitan a documentos de hasta ~4.900 tokens y a 3 documentos simultaneos; el comportamiento con documentos mucho mas largos o decenas de documentos no esta documentado.
- La evaluacion se realizo en una unica GPU de 8 GB y con particiones disjuntas por entidad, pero no se reportan resultados en dominios distintos al de las pruebas (empresas y entidades sinteticas).
- Riesgo de alucinacion inherente al modelo base de 1,5 B; la model card no reporta evaluaciones de robustez frente a preguntas no respondibles mas alla del EM respondible.
- Idiomas limitados a chino e ingles; no se documenta rendimiento en castellano.
- La licencia del adaptador es MIT, pero el uso comercial debe verificar tambien la licencia del modelo base Qwen2.5-Coder-1.5B.
- El repositorio tiene 78 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- No se documentan sesgos conocidos, comportamiento en tool calling ni evaluacion de capacidades de codigo del adaptador.
- El despliegue en produccion requiere implementar el mecanismo de montaje y desmontaje de slots KV y la fusion LSE; no es un reemplazo directo del modelo base en un servidor de inferencia convencional.

## Enlaces

- Hugging Face: https://huggingface.co/junpuyang/DocFA-LSE-Qwen2.5-Coder-1.5B
- Repositorio GitHub: https://github.com/Aaron0000000/DocFA-LSE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
