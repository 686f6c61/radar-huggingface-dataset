# eliorodr2104/c2si-qwen4-35b-a3b-compiled-m4

## Resumen

C2Si-Qwen4-35B-A3B Compiled M4 es un bundle ejecutable nativo para macOS arm64 generado con la herramienta C2Si (checkpoint-to-silicon) a partir del modelo MoE Qwen4-35B-A3B, con el borrador de decodificacion especulativa DFlash2 embebido y soporte de atencion dispersa QSA. Lo publica el usuario eliorodr2104 en Hugging Face y su proposito es ejecutar un MoE de 35.000 millones de parametros con unos 3.000 millones activos en equipos Apple Silicon de 16 GiB de memoria unificada, algo inviable con checkpoints en BF16.

No se distribuye como pesos safetensors ni GGUF, sino como binario `model` ad-hoc firmado acompañado de `model.experts` (expertos enrutados cuantizados) y `model.ple` (tabla de embeddings por capa). El build mezcla 4 bits en capas densas, entre 3 y 4 bits en expertos (media de unos 3,3 bits) y entre 3 y 6 bits en PLE (media de unos 3,6 bits), con un total de descarga de 24,36 GiB.

Es relevante porque demuestra una ruta de despliegue fuera del ecosistema habitual (llama.cpp/Ullama) para modelos MoE grandes en portatiles Apple, con decodificacion especulativa integrada y una ventana declarada de hasta 1.048.576 tokens mediante QSA. Su caracter experimental, la ausencia de notarizacion y la falta de pruebas fisicas en M2 y M3 obligan a tratarlo como prototipo de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen4-35B-A3B) con atencion dispersa QSA y decodificacion especulativa DFlash2 embebida |
| Parametros totales | 35B (según nombre del modelo base; no se detalla desglose en la model card) |
| Parametros activos | 3B (según nombre del modelo base; no disponible el detalle exacto) |
| Longitud de contexto | Hasta 1.048.576 tokens con soporte QSA |
| Tipos de cuantizacion | Capas densas INT4; expertos enrutados en precision mixta de ternario a 4 bits (~3,3 bits de media); PLE en precision mixta INT3-INT8 (~3,6 bits de media) |
| Idiomas soportados | No disponibles (la evaluacion de calidad cubre en, it, code, math y reasoning) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario nativo macOS arm64 (`model`) mas `model.experts` y `model.ple`; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una adaptacion del MoE Qwen4-35B-A3B, con 10.240 expertos enrutados segun la model card. Sobre esa base, el autor aplica cuantizacion de precision mixta sensible a la sensibilidad por proyeccion: las capas densas (atencion, cabeza de salida y otras) se fijan a INT4, mientras que cada proyeccion de los expertos enrutados puede bajar hasta ternario, con mas de la mitad de los expertos mantenidos a 4 bits. La tabla PLE, que ocupa 8,600 GiB del bundle, se comprime a una media de 3,6 bits con rangos INT3-INT8. El binario `model` integra soporte QSA para atencion dispersa en contextos de hasta 1.048.576 tokens y embebe el drafter DFlash2 de incoai/Qwen4-35B-A3B-DFlash2 para decodificacion especulativa.

No se publican en la model card datos sobre volumen o composicion del dataset de entrenamiento, ni si el modelo base recibio RLHF o DPO. La validacion entregada por el autor es una puerta de calidad de retencion en cinco dominios (en, it, code, math, reasoning) que exige no superar un +5% de perplejidad frente al checkpoint BF16 original, con informe detallado en el repositorio de C2Si. La compilacion se realizo con C2Si, commit `dd39852`, objetivo de despliegue minimo macOS 14.4 y deteccion en tiempo de ejecucion del flag `hw.optional.arm.FEAT_SME2` para caer a rutas NEON cuando no hay SME2.

## Capacidades

- Generacion de texto en prosa y en formato estructurado: la model card reporta 48,4 tok/s en tareas JSON, el mejor resultado de su bateria de 11 pruebas.
- Razonamiento matematico: 32,3-34,7 tok/s en tareas de tipo GSM8K dentro de la medicion de decodificacion.
- Generacion de codigo: 31,2 tok/s medidos en la misma bateria.
- Soporte multilingue parcial confirmado por la evaluacion de calidad (ingles e italiano); el listado oficial de idiomas no esta disponible.
- Contexto largo: atencion dispersa QSA declarada hasta 1.048.576 tokens, con prefill medido de 136,8 tok/s sobre 8.467 tokens en la TUI de C2Si.
- Decodificacion especulativa integrada con DFlash2, que aporta un +19% de velocidad de decodificacion frente a no usar borradores (29,9 tok/s frente a 25,1 tok/s de media armonica).
- Ejecucion como binario nativo arm64 con interfaz de terminal (TUI) gestionada por C2Si, incluido modo de chat persistente con configuracion guardada.
- Tool calling, function calling, capacidades de agente, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de desarrollo en un MacBook con 16 GiB: el bundle cabe en memoria unificada con un presupuesto de 9 GiB asignado a la inferencia, lo que permite generar codigo y razonar sobre fragmentos de repositorio sin salir del portatil.
- Generacion de JSON estructurado en pipelines locales: con 48,4 tok/s en tareas JSON, el modelo es adecuado para extraer campos, normalizar registros o producir respuestas estrictamente formateadas en scripts de automatizacion en macOS.
- Analisis de documentos extensos: la ventana declarada de hasta 1.048.576 tokens via QSA y los 136,8 tok/s de prefill sobre 8.467 tokens permiten ingerir contratos, informes o expedientes completos y hacer preguntas sobre ellos en local.
- Razonamiento matematico asistido en escritorio: el rendimiento de 32,3-34,7 tok/s en tareas tipo GSM8K lo hace util para resumen deliberativo de problemas, siempre que se asuma el caracter experimental del build.
- Evaluacion y prototipado de cuantizacion mixta: investigadores que comparen tecnicas de presion de bits (ternario a 4 bits en expertos, INT3-INT8 en PLE) pueden reproducir la puerta de calidad del autor y medir perplejidad frente al BF16.
- Demostracion de decodificacion especulativa en Apple Silicon: el bundle integra DFlash2 y permite medir la ganancia del drafter (+19% en la medicion del autor) frente a generar sin borradores, sin montar infraestructura GPU.
- Chat en italiano o ingles de baja latencia para uso interno: la TUI reporta 26,4 tok/s de decodificacion sostenida sobre 700 tokens en chat en italiano, suficiente para interaccion conversacional en pruebas internas.
- Referencia para portar otros MoE al patron de C2Si: el flujo de compilacion de checkpoint-to-silicon y los ficheros de configuracion publicados sirven de plantilla para otros modelos Qwen4.

## Benchmarks y rendimiento

No se han publicado resultados academicos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta mediciones de velocidad y de retencion de calidad, recogidas a continuacion.

| Medicion | Valor |
|---|---|
| Decodificacion media armonica (11 textos, NEON, 9 GiB, 128 tok, DFlash2 activado) | 29,9 tok/s |
| Decodificacion media armonica sin borradores | 25,1 tok/s |
| JSON | 48,4 tok/s (pico 50,1) |
| Copia | 41,5 tok/s |
| Razonamiento tipo GSM8K | 32,3-34,7 tok/s |
| Codigo | 31,2 tok/s |
| Prosa | 24,3 tok/s |
| Italiano | 23,1 tok/s |
| Prefill en TUI de chat (8.467 tokens, SME, ~disk5) | 136,8 tok/s |
| Decodificacion en TUI de chat (700 tokens, SME) | 26,4 tok/s |
| Perdida de calidad maxima admitida | +5% de perplejidad sobre el BF16 original |

Las cifras corresponden a un Apple M4 de 16 GiB con macOS 27.3; el autor no publica comparaciones con modelos alternativos.

## Requisitos de hardware

- Memoria unificada: minimo 16 GiB recomendado; las mediciones usan un presupuesto de 9 GiB para la inferencia.
- Disco: unos 25 GiB libres; el bundle ocupa 24,36 GiB (26,16 GB).
- GPU: Apple Silicon M4 o M5 o posteriores para el soporte SME2; M2 y M3 estan previstos con caida a rutas NEON, pero no se han probado en hardware fisico; M1 no es compatible por Carecer de I8MM y USDOT.
- Sistema operativo: macOS arm64 con objetivo de despliegue minimo 14.4 (SDK 27.3); probado en macOS 27.3.
- No cabe en GPU consumer discrete ni en GPUs de datacenter: el formato es un binario arm64 de macOS y no existe ruta de despliegue en CUDA.
- Opciones de despliegue: exclusivamente C2Si (checkpoint-to-silicon) con su TUI; vLLM, llama.cpp, Ollama y TGI no aplican porque los pesos no estan en safetensors ni GGUF.
- Latencia y throughput: 29,9 tok/s de media armonica en decodificacion y 136,8 tok/s de prefill sobre 8.467 tokens, medidos en M4 de 16 GiB.
- Firma: binario ad-hoc firmado y sin notarizar; Gatekeeper puede poner cuarentena, y la model card recomienda verificar los SHA-256 antes de eliminar el atributo `com.apple.quarantine`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| C2Si-Qwen4-35B-A3B Compiled M4 | 35B (3B activos) | Hasta 1.048.576 tokens (QSA) | Apache 2.0 | Binario macOS arm64 mas `model.experts` y `model.ple` | Hugging Face, experimental, no notarizado |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B (3B activos) | No disponible | Apache 2.0 | Safetensors (presumible, no confirmado) | Hugging Face |
| incoai/Qwen4-35B-A3B-DFlash2 (drafter) | No disponible | No disponible | Apache 2.0 | No disponible | Hugging Face |

No se dispone de datos de rendimiento del modelo base ni del drafter en la informacion proporcionada, por lo que no procede comparacion numerica. Alternativas cuantizadas en GGUF para Apple Silicon no aparecen en los datos disponibles; la comparativa queda limitada a los tres componentes de la misma familia.

## Limitaciones y advertencias

- Build experimental: el propio autor lo etiqueta como resultado temprano de investigacion, no como version de produccion, y el binario no esta notarizado.
- Seguridad: el ejecutable esta firmado ad-hoc; sin verificacion de los SHA-256 publicados no debe levantarse su cuarentena ni ejecutarse en entornos sensibles.
- Plataforma: solo M4/M5 o posteriores estan recomendados; M2 y M3 no estan validados en hardware fisico; M1 no es compatible.
- Idiomas: la lista oficial no esta publicada y la evaluacion solo cubre ingles e italiano; el rendimiento en otras lenguas es desconocido.
- Calidad de cuantizacion: la garantia de retencion es una puerta de perplejidad con margen de +5% en cinco dominios; es una cota estadistica, no una evaluacion exhaustiva por tarea.
- Alucinacion y sesgos: no hay informacion sobre mitigaciones (RLHF/DPO) ni sobre evaluaciones de sesgo del modelo base en la documentacion disponible.
- Contexto largo: aunque QSA declare 1.048.576 tokens, las mediciones publicadas solo llegan a 8.467 tokens de prefill; el comportamiento real en ventanas cercanas al millon de tokens no esta verificado.
- Licencia: Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base y del drafter, y el build no incluye garantia de soporte ni correcciones del autor.
- Reproducibilidad: el artefacto esta ligado a commit, SDK y target de macOS concretos; cambios de version de la herramienta o de Python pueden invalidar el flujo de instalacion descrito.

## Enlaces

- Hugging Face: https://huggingface.co/eliorodr2104/c2si-qwen4-35b-a3b-compiled-m4
- Repositorio C2Si (checkpoint-to-silicon): https://github.com/eliorodr2104/checkpoint-to-silicon
- Informe de mediciones de la cuantizacion mixta: https://github.com/eliorodr2104/checkpoint-to-silicon/blob/main/docs/measurements/qwen4-mixed-report-it.md
- Documentacion de la TUI: https://github.com/eliorodr2104/checkpoint-to-silicon/blob/main/docs/tui.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter especulativo DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
