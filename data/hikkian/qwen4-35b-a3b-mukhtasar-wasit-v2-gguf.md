# hikkian/Qwen4-35B-A3B-Mukhtasar-Wasit-v2-GGUF

## Resumen

Mukhtasar Wasit v2 es una cuantizacion post-entrenamiento (formato GGUF) del modelo MoE Qwen4-35B-A3B, publicada por el usuario hikkian. Su objetivo es reducir el peso del modelo hasta unos 15,20 GB de nucleo (16,19 GB de GGUF independiente) para que pueda ejecutarse en un PC de gama de jugador con GPU de 16 GB, 32 GB de DDR4 y CPU de 6 nucleos, sin recurrir a QAT ni a poda de expertos: se conservan las 40 capas y las 30.720 matrices de expertos del modelo base.

El metodo empleado es MKHTCQ1, una cuantizacion con trellis de L=16, companding 1MAD_COMPAND, Block-LDLQ ponderado en float64 y refresco de X_quant en la mitad superior de la pila (L20..L39), acompanado de un token_embd Q8_0 en CPU. El autor publica resultados propios comparando esta cuantizacion con otras alternativas (GSQ-RCO-IQ3_XXS, UD-IQ4_XS, UD-IQ3_XXS) sobre Qwen4-35B-A3B.

Es relevante porque propone una via para desplegar un modelo MoE grande en hardware de consumo manteniendo la fidelidad de distribucion frente a Q8_0, con soporte de ventana de contexto larga (verificado hasta 196K en NIAH) y vision mediante un mmproj aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen/Qwen4-35B-A3B): 40 capas, 30.720 matrices de expertos |
| Parametros totales | 16.580.287.872 segun los metadatos del Hub; el modelo base se denomina Qwen4-35B-A3B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el autor reporta pruebas NIAH de hasta 196K tokens |
| Tipos de cuantizacion | MKHTCQ1 (trellis L=16, 1MAD_COMPAND code=4, T=256, Block-LDLQ ponderado en float64) para expertos; token_embd en Q8_0 en CPU; mmproj en F16 |
| Idiomas soportados | en, ru; soporte de codigo |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (incluye cabecera MTP) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion pura post-entrenamiento del MoE Qwen4-35B-A3B, sin QAT (0 %) y sin poda de expertos. El autor afirma que conserva las 40 capas y las 30.720 matrices de expertos completas. La cuantizacion aplica un esquema MKHTCQ1 con trellis de L=16, companding 1MAD_COMPAND (code=4), T=256, y una cuantizacion Block-LDLQ con ponderacion H_18 en float64, junto con un refresco de X_quant en las capas L20..L39 ( mitad superior de la pila) y el token_embd en Q8_0 en CPU. El kernel MKHTCQ1 y el motor de inferencia pertenecen a hikkian/shura.cpp, que el autor publica junto con una interfaz de escritorio nativa llamada hikkian/shura-rahl.

No se detallan datos de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO), que no aparecen en la informacion disponible. El autor reporta que la cuantizacion no altera la arquitectura del modelo base y que el rendimiento medido se acerca al de Q8_0 en fidelidad KL.

## Capacidades

- Generacion de texto conversacional en ingles y ruso, con soporte de codigo.
- Razonamiento multietapa y modo de pensamiento, según las menciones a etiquetas think de la model card.
- Contexto largo: el autor reporta 15/15 en NIAH a 128K y 196K tokens.
- Vision multimodal mediante mmproj-F16.gguf (858 MB), con 5/5 tareas aprobadas segundo el autor.
- Tool calling / agente: las pruebas D5 de la model card evaluan tareas de agentic tool-use.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Despliegue local en un PC de gama de jugador: con 15,20 GB de nucleo cabe en una GPU de 16 GB dejando poco margen; el autor lo orienta a GPU de 16 GB, 32 GB de DDR4 y CPU de 6 nucleos.
- Asistente de chat en ingles y ruso: el modelo cubre ambos idiomas y puede gestionar conversaciones multi-turno con contexto largo.
- Analisis de documentos largos: el autor reporta NIAH a 196K tokens; permitiria resumir o consultar repositorios de codigo, informes extensos o actas.
- Generacion y revision de codigo: el modelo base esta etiquetado como code; puede integrarse en editores o pipelines locales.
- Agentes con tool calling: las pruebas D5 muestran puntuaciones parciales de higiene de esquema, util para prototipos de agentes que llaman a herramientas.
- Vision aplicada a OCR ligero o descripcion de imagenes: con mmproj-F16 en CPU, el coste extra de VRAM es de +4 MiB segundo el autor.
- Experimentacion en investigacion: comparar cuantizaciones GGUF de un MoE en hardware de consumo con metricas KL frente a Q8_0.

## Benchmarks y rendimiento

El autor publica resultados propios sobre SHURA-BENCH-V2 (353 tareas publicas, evaluacion emparejada con temperatura 0,0, presence_penalty 0,3 y seed 20261230):

| Modelo | Tamano | Resueltas (353) | Nota | Media macro | Delta vs IQ4 | p_perm | Tiempo D1-D6 | Tiempo total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Mukhtasar Wasit v2 (RC3E) | 15,20 GB | 303/353 (85,84%) | 89,90% | 88,67% | +2,38 pp | 0,00315 | 20m 35s | 31m 24s |
| GSQ-RCO-IQ3_XXS | 15,54 GB | 303/353 (85,84%) | 89,66% | 88,41% | +2,15 pp | 0,01715 | 31m 20s | 42m 13s |
| Wasit v2 (RC3, IQ4_NL embd) | 15,20 GB | 299/353 (84,70%) | 88,88% | 87,87% | +1,37 pp | 0,14814 | 20m 38s | 31m 24s |
| UD-IQ4_XS (referencia) | 20,50 GB | 302/353 (85,55%) | 87,51% | 85,92% | 0,00 pp | 1,000 | 30m 44s | 48m 26s |
| UD-IQ3_XXS | 17,00 GB | 299/353 (84,70%) | 86,85% | 85,57% | -0,66 pp | 0,49213 | 39m 05s | 54m 31s |

Nota del autor sobre D5 (agentic tool-use, 44 tareas): el prompt no enumeraba todos los nombres de clave y herramienta, por lo que el exact-match fue 0/44 en los cinco modelos; con credito parcial, RC3E y GSQ-RCO empatan en 30,7% y UD-IQ4_XS y UD-IQ3_XXS en 13,6%. Excluyendo D5 (309 tareas), RC3E y GSQ-RCO empatan 303/309 (98,1%) y UD-IQ4_XS 302/309 (97,7%).

Otros datos reportados por el autor:

| Prueba | Resultado |
|---|---|
| Examen en vivo de 121 tareas (temp=0) | 111/121 (91,7%), puntuacion media 0,9604, 0 timeouts de etiquetas think |
| Matematicas (15 tareas) | 12/15 (0,9000) |
| Fidelidad KL frente a Q8_0 (CORE-6) | media 145,49 por mil (frente a 147,65 por mil de UD-IQ4_XS; 2,00-2,60 veces menor KL que GSQ-RCO-IQ3_XXS en ru/en/code) |
| NIAH 128K | 15/15 (122.726 tokens) |
| NIAH 196K | 15/15 (195.961 tokens) |
| Vision con mmproj-F16 | 5/5 aprobadas, +4 MiB de VRAM |

No se dispone de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion proporcionada; todos los datos son del arnes SHURA-BENCH-V2 publicado por el autor.

## Requisitos de hardware

- VRAM estimada: 15,20 GB de nucleo (12,90 GB de expertos cuantizados); el GGUF independiente ocupa 16,19 GB por incluir token_embd en Q8_0 y cabecera MTP; el mmproj-F16 anade unos 858 MB si se ejecuta en CPU o +4 MiB de VRAM segundo el autor.
- GPU objetivo: GPU de consumo de 16 GB (por ejemplo, RTX 4080 / 4090 o similar), con 32 GB de DDR4 y CPU de 6 nucleos como entorno de referencia del autor.
- Encaje en GPU de consumo: si, en tarjetas de 16 GB, con margen limitado; el token_embd se puede dejar en CPU para no consumir VRAM.
- Opciones de despliegue: el autor publica el motor shura.cpp con kernels MKHTCQ1 y una interfaz de escritorio (shura-rahl). El formato GGUF es soportado en general por llama.cpp y Ollama, aunque la cuantizacion MKHTCQ1 requiere kernels especificos de shura.cpp segun la model card; no se confirma compatibilidad con vLLM o TGI.
- Latencia y throughput: el autor mide 20m 35s en las tareas D1-D6 y 31m 24s en el total de SHURA-BENCH-V2, 1,52 veces mas rapido que GSQ-RCO-IQ3_XXS; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tamano | Resueltas (353) | Nota | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| Mukhtasar Wasit v2 (RC3E) | 15,20 GB | 303/353 | 89,90% | no disponible (NIAH 196K) | apache-2.0 | Hugging Face (hikkian) |
| GSQ-RCO-IQ3_XXS | 15,54 GB | 303/353 | 89,66% | no disponible | no disponible | no disponible |
| UD-IQ4_XS | 20,50 GB | 302/353 | 87,51% | no disponible | no disponible | no disponible |
| UD-IQ3_XXS | 17,00 GB | 299/353 | 86,85% | no disponible | no disponible | no disponible |

Las cuatro alternativas son cuantizaciones del mismo modelo base Qwen4-35B-A3B y se comparan en el arnes del autor. No hay datos de modelos de otros desarrolladores en la informacion disponible.

## Limitaciones y advertencias

- Los datos de benchmarks, KL y NIAH son del autor del repositorio y no de terceros independientes; deben tratarse como resultados auto-reportados.
- La evaluacion D5 de tool-use fue 0/44 en exact-match por un defecto del prompt del arnes; la puntuacion parcial de 30,7% no debe extrapolarse a calidad de tool calling en produccion.
- La cuantizacion MKHTCQ1 requiere kernels especificos (shura.cpp); la compatibilidad con otros motores GGUF como llama.cpp u Ollama no esta confirmada en la model card.
- El conteo de parametros del Hub (16,58 mil millones) no coincide con la denominacion 35B-A3B del modelo base; el autor explica que el Hub estima los parametros a partir de los bytes empaquetados.
- Los idiomas evaluados son ingles, ruso y codigo; no hay datos de rendimiento en castellano.
- La licencia apache-2.0 se hereda del modelo base; conviene verificar los terminos del modelo Qwen4-35B-A3B antes de uso comercial.
- La ventana de contexto del modelo base no se detalla en la model card; los resultados NIAH hasta 196K son del autor y no sustituyen la documentacion oficial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica para esta cuantizacion; los riesgos del modelo base no se documentan en la informacion disponible.
- El repositorio tiene 2 descargas y 0 likes; es una publicacion reciente (creada el 27 de diciembre de 2026) sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/hikkian/Qwen4-35B-A3B-Mukhtasar-Wasit-v2-GGUF
- Motor de inferencia shura.cpp: https://github.com/hikkian/shura.cpp
- Interfaz de escritorio shura-rahl: https://github.com/hikkian/shura-rahl
- Modelo base: Qwen/Qwen4-35B-A3B (no se proporciona URL en la informacion disponible)
