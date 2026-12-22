# HyperionGrayAI/cybermodels-windows-2.4t

## Resumen

HyperionGrayAI/cybermodels-windows-2.4t es un adaptador LoRA de rango 8 sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`, especializado en conocimiento tecnico de seguridad defensiva y administracion de sistemas Windows. Lo desarrolla Hyperion Gray y forma parte de la familia Cybermodels v0.4, un catalogo de adaptadores PEFT orientados a dominios concretos de ciberseguridad. El problema que aborda es la mejora de respuestas tecnicas verificables en un dominio acotado sin reentrenar el modelo completo.

El adaptador se entrena con una tecnica poco habitual: optimizacion sin GPU (GPUless) mediante MeZO nativo promediado y pTPU con instrucciones VNNI, lo que reduce drasticamente los requisitos de memoria durante el entrenamiento. La adaptacion se aplica sobre la capa `lm_head` con un patron disperso de rango 8, y se acompaña de un indice SQLite FTS5 offline de referencias que permite recuperacion aumentada en el propio despliegue.

Su relevancia actual es metodologica: demuestra que es posible especializar un modelo de 2,4 billones de parametros (segun la nomenclatura del base) en un dominio tecnico con un adaptador de muy pocos parametros, sin fuga de pasajes entre particiones de entrenamiento y evaluacion, y con artefactos de procedencia y evaluacion reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 8 sobre `lm_head` de `hyperiongray/qwennifer-flash-2.4t`; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA; el modelo base se denomina 2.4t pero no se detalla el conteo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors` + `adapter_config.json`), mas `references.sqlite`, `eval/scores.json` y `release.json` |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT/LoRA de rango 8 aplicado de forma dispersa sobre la capa de salida (`lm_head`) de un modelo base denominado `qwennifer-flash-2.4t`. No se documenta la arquitectura interna del modelo base (transformer denso, MoE u otra), ni su numero de capas, dimensiones o ventana de contexto; toda esa informacion figura como no disponible en la model card.

El entrenamiento se realizo con una combinacion de MeZO (optimizacion zeroth-order sin gradientes) promediado de forma nativa y pTPU con instrucciones VNNI, en modo GPUless. Segun el autor, el proceso garantiza cero fuga de pasajes entre las particiones de entrenamiento y de evaluacion held-out. El adaptador se acompaña de un indice de referencia SQLite FTS5 empaquetado para recuperacion offline, lo que sugiere un flujo de entrenamiento y evaluacion aumentado por recuperacion (RAG) en lugar de ajuste puramente parametrico.

## Capacidades

- Generacion de texto en ingles orientada a conocimiento tecnico de seguridad defensiva y sistemas Windows.
- Recuperacion aumentada sobre un indice FTS5 offline incluido en el repositorio, lo que permite respuestas ancladas en referencias sin conexion a servicios externos.
- Especializacion en administracion y hardening de Windows, diagnostico defensivo y documentacion tecnica de sistemas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multimodal (vision, audio) ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles segun los metadatos del repositorio.

## Casos de uso

- Asistencia en hardening de Windows: el adaptador mejora la seleccion de respuestas correctas sobre configuracion defensiva (por ejemplo, politicas de grupo, superficies de ataque, registro de eventos) apoyandose en el indice FTS5 incluido para citar referencias locales.
- Analisis de alertas y eventos de seguridad: dado un evento o una configuracion concreta, el modelo puede generar explicaciones tecnicas y pasos de mitigacion en un entorno aislado sin acceso a internet, gracias al indice SQLite offline.
- Documentacion tecnica interna: generacion y revision de runbooks y procedimientos de respuesta para equipos de operaciones de seguridad, con vocabulario y convenciones especificas de Windows.
- Soporte a analistas junior: respuestas cerradas sobre conceptos defensivos (permisos, auditoria, controles) donde el modo `test-closed` del adaptador muestra una mejora medible frente al base.
- Despliegue en entornos air-gapped: al no requerir servicios externos y combinar adaptador ligero con indice local, encaja en estaciones de trabajo sin salida a red donde no se permite enviar datos a APIs de terceros.
- Evaluacion comparativa de adaptadores de dominio: el repositorio incluye `eval/scores.json` y `release.json`, lo que permite reproducir y auditar la mejora del adaptador frente al base en condiciones controladas de leakage cero.
- Investigacion sobre entrenamiento sin GPU: sirve como referencia practica para reproducir flujos MeZO + pTPU VNNI en dominios tecnicos acotados con recursos de computo limitados.

## Benchmarks y rendimiento

La model card publica una evaluacion held-out con cero fuga de pasajes entre entrenamiento y test:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 173 | 45,66 % | 46,82 % | 3,393 | 3,174 |
| Con recuperacion FTS5 (`test-rag`) | 369 | 71,54 % | 72,90 % | 1,759 | 1,669 |

La mejora del adaptador es consistente pero moderada: +1,16 puntos porcentuales en Top-1 en modo cerrado y +1,36 puntos con recuperacion, con reducciones de NLL de 0,219 y 0,090 respectivamente. El salto principal de rendimiento proviene de la recuperacion FTS5 (+25,88 puntos en Top-1 sobre el base en modo cerrado), no del adaptador en si. No se publican resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM para inferencia del adaptador: no disponible; el adaptador LoRA de rango 8 sobre `lm_head` ocupa muy pocos parametros, pero el requisito real lo determina el modelo base `qwennifer-flash-2.4t`, cuyo tamano efectivo no se detalla.
- GPU recomendadas: no disponibles. El autor enfatiza el entrenamiento GPUless, pero no especifica requisitos de inferencia.
- Encaje en GPU de consumo: no disponible; depende del modelo base y de la cuantizacion elegida, ninguno de los cuales se documenta.
- Opciones de despliegue: PEFT con la libreria `transformers` es la via natural al ser un adaptador LoRA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El indice FTS5 offline anade una etapa de recuperacion local cuyo coste no se cuantifica.
- Almacenamiento: el repositorio ocupa 0,0 GB segun los metadatos, coherente con un adaptador ligero y un indice SQLite pequeno.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-windows-2.4t | LoRA sobre base propietario | No disponible | No disponible | Top-1 46,82 % cerrado / 72,90 % con RAG | Apache 2.0 | Hugging Face, 0 descargas |
| Modelo base `hyperiongray/qwennifer-flash-2.4t` | Modelo base | No disponible | No disponible | Top-1 45,66 % cerrado / 71,54 % con RAG | No disponible | Referenciado por el autor |
| Otros adaptadores de la familia Cybermodels v0.4 | LoRA de dominio | No disponible | No disponible | No disponible por adaptador | Apache 2.0 | Dataset publico `cybermodels-v0.4` |

No se dispone de datos suficientes para comparar con modelos de ciberseguridad de proposito general (por ejemplo, variantes de Llama o Qwen afinadas en seguridad), ya que la model card no ofrece cifras de esos modelos ni del base en benchmarks estandar.

## Limitaciones y advertencias

- El adaptador solo modifica `lm_head` con rango 8; la mejora observada es pequena (+1,16 a +1,36 puntos de Top-1) y no debe esperarse un salto cualitativo en capacidad general.
- El dominio esta estrictamente acotado a seguridad defensiva y sistemas Windows; fuera de ese ambito el adaptador no aporta ventaja y puede degradar ligeramente el comportamiento del base.
- Solo ingles: no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion presente como en cualquier modelo generativo; el indice FTS5 reduce el riesgo solo si el flujo de despliegue lo consulta correctamente, y la model card no detalla el protocolo de uso.
- La licencia Apache 2.0 cubre el adaptador, pero la licencia y condiciones del modelo base `qwennifer-flash-2.4t` no se especifican, lo que debe verificarse antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en la misma marca temporal (2026-12-22), lo que indica ausencia de validacion comunitaria independiente.
- No se documentan requisitos de hardware, contexto maximo ni cuantizaciones soportadas, lo que dificulta planificar un despliegue en produccion.
- El termino "2.4t" en el nombre no viene acompanado de conteo de parametros verificado; no debe asumirse un tamano concreto del base.
- El enfasis en "GPUless" y "pTPU VNNI" describe el metodo de entrenamiento, no una garantia de que la inferencia pueda ejecutarse sin GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-windows-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset del catalogo v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base referenciado: `hyperiongray/qwennifer-flash-2.4t` (sin URL directa en la informacion disponible)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
