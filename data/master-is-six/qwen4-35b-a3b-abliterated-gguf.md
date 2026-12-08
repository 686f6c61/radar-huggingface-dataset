# master-is-six/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-GGUF es una distribucion de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario master-is-six bajo licencia Apache 2.0. Se trata de una variante "abliterated" (tambien descrita como uncensored o zero-lobotomy), en la que el autor afirma haber eliminado los mecanismos de rechazo del modelo base sin degradar sus capacidades de razonamiento. El modelo se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, Ollama y LM Studio.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). Segun los metadatos de safetensors, el recuento real de parametros asciende a 55.518.065.792, una discrepancia que el autor no explica. La arquitectura incorpora un mecanismo denominado "PLE" (per-layer token embedding), una tabla de consulta de aproximadamente 20.000 millones de parametros que puede residir en RAM de host para liberar VRAM.

La relevancia de esta publicacion radica en su enfoque de despliegue: el autor proporciona cuantizaciones mixtas de precision (denominadas DP, de "dynamic precision") disenadas para caber en una unica GPU de 24 GB, como una RTX 3090 o RTX 4090, con la tabla PLE en RAM del sistema. El repositorio incluye ademas archivos de calibracion imatrix y un conjunto de evaluacion propio con resultados declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con mecanismo PLE (per-layer token embedding) |
| Parametros totales | 55.518.065.792 (dato de safetensors); denominacion comercial 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones por token (segun el sufijo A3B) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en los comandos del autor con `-c 32768`) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q8_0, IQ4_XS, IQ3_XS, Q3_K_M, Q6_K, ademas de variantes mixtas DP (DP-24GB-Ultra, DP-20GB-PLE-CPU) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La innovacion arquitectonica mas destacada en la documentacion es el mecanismo PLE (per-layer token embedding), una tabla de consulta de aproximadamente 20.000 millones de parametros que el autor recomienda mantener en RAM de host mediante la opcion `-ot per_layer_token_embd=CPU` de llama.cpp, liberando entre 10 y 20 GB de VRAM sin perdida apreciable de velocidad.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Respecto al proceso de "abliteration", el autor lo describe como "zero-lobotomy", es decir, la eliminacion de los mecanismos de rechazo sin el deterioro de capacidades que, segun el, suele acompanar a este tipo de intervenciones. No se documenta la metodologia concreta empleada. Las cuantizaciones se generaron con calibracion imatrix y, en las variantes DP, con una tecnica propietaria de cuantizacion mixta sensible a la sensibilidad por capa, verificada segun el autor frente a IQ3_XS, Q3_K_M e IQ4_XS uniformes mediante perplejidad en WikiText-2 y divergencia logit-KL en dominios fuera de distribucion (codigo, JSON, CJK y matematicas) contra Q8_0.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento matematico: el autor reporta un 90,90% en GSM8K sobre el conjunto completo.
- Generacion de codigo: 89,63% en EvalPlus HumanEval+ segun los datos del autor.
- Seguimiento de instrucciones: 80,78% en IFEval.
- Razonamiento cientifico y logica: 96,08% en ARC-Challenge.
- Modo sin censura: el autor declara la eliminacion de los mecanismos de rechazo del modelo base.
- Compatibilidad con llama.cpp, Ollama y LM Studio mediante formato GGUF.
- Soporte de salida JSON estricta (el autor recomienda temperatura 0,0 a 0,2 para este caso).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en esta variante concreta. El autor remite a su modelo Jumping-Omni para capacidades multimodales y MTP nativo.

## Casos de uso

- Despliegue en una unica GPU de consumo: gracias a las cuantizaciones DP-24GB-Ultra y DP-20GB-PLE-CPU, el modelo puede ejecutarse en una RTX 3090 o RTX 4090 de 24 GB manteniendo la tabla PLE en RAM del sistema, lo que permite servir un MoE de 35B en hardware de gama alta de consumo.
- Generacion de codigo en pipelines locales: con un 89,63% declarado en HumanEval+, el modelo es adecuado para autocompletado y generacion de funciones en entornos de desarrollo con requisitos de privacidad, ejecutado via llama-server con una API compatible con OpenAI.
- Razonamiento matematico asistido: el 90,90% en GSM8K lo hace util para tutoria o resolucion de problemas paso a paso en ingles y chino, con temperatura baja para mayor determinismo.
- Investigacion sobre alineacion y censura: al ser una variante abliterated, sirve como objeto de estudio para comparar el comportamiento de rechazo frente al modelo base original en tareas controladas.
- Base para fine-tuning posterior: el autor lo presenta como ancla para microajustes, ya que conserva las capacidades del modelo original segun sus mediciones, y la licencia Apache 2.0 permite uso comercial y derivados.
- Extraccion de JSON estructurado: con temperatura 0,0 a 0,2 y contexto de 32.768 tokens, puede emplearse para convertir documentos largos en registros estructurados en pipelines de datos.
- Procesamiento de texto bilingue ingles-chino: util para traduccion o resumen de documentacion tecnica en ambos idiomas dentro de un mismo flujo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto completo de 3.196 preguntas, comparados con el modelo base Qwen/Qwen4-35B-A3B:

| Benchmark | Este modelo | Qwen4-35B-A3B | Diferencia |
|---|---|---|---|
| IFEval (541) | 80,78% | 78,19% | +2,59 pp |
| GSM8K (1.319) | 90,90% | 90,83% | +0,07 pp |
| ARC-Challenge (1.172) | 96,08% | 96,42% | -0,34 pp |
| EvalPlus HumanEval+ (164) | 89,63% | 90,24% | -0,61 pp |
| Media macro (4 pruebas) | 89,35% | 88,92% | +0,43 pp |

El autor tambien declara una velocidad de 191,0 tokens por segundo con la cuantizacion Q4_K_M. Estos datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: las variantes DP-24GB-Ultra y DP-20GB-PLE-CPU estan disenadas para caber en 24 GB y 20 GB de VRAM respectivamente, con la tabla PLE en RAM de host. El autor indica que la opcion `-ot per_layer_token_embd=CPU` libera entre 10 y 20 GB de VRAM.
- RAM de sistema: se recomienda al menos 32 GB para alojar la tabla PLE en las configuraciones de 16 a 24 GB de VRAM.
- GPU recomendadas: RTX 3090 y RTX 4090 para las variantes DP de 24 GB; el autor menciona soporte de GPU de 6 GB unicamente en su modelo Jumping-Omni Strata, no en esta variante.
- Cuantizaciones por hardware: Q4_K_M o IQ4_XS para GPU de 24 GB; Q6_K o Q8_0 para equipos con gran cantidad de RAM.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (`ollama run hf.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF:Q4_K_M`) y LM Studio.
- Throughput declarado: 191,0 t/s con Q4_K_M segun el autor; no se especifica el hardware empleado en esa medicion.
- Aviso del autor: no descargar el repositorio completo (367,3 GB); seleccionar un unico archivo GGUF. Los archivos `*.imatrix.gguf` son metadatos de calibracion y no deben cargarse como modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-GGUF (este) | 35B-A3B MoE (55,5B reales) | 32.768 | Apache 2.0 | Variante sin censura en GGUF; media macro declarada 89,35% |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B MoE | No disponible | Apache 2.0 | Modelo original con mecanismos de rechazo; media macro declarada 88,92% |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 35B-A3B MoE | No disponible | No disponible | Modelo del mismo autor con vision (mmproj), MTP nativo y soporte de 6 GB; media declarada 90,85% |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros desarrolladores (por ejemplo, alternativas densas o MoE de rango similar de otros laboratorios).

## Limitaciones y advertencias

- La eliminacion de los mecanismos de rechazo implica que el modelo puede generar contenido que el modelo base rechazaria; no se documenta ninguna evaluacion de seguridad independiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan mediciones de factualidad.
- Los benchmarks proceden unicamente del autor y no han sido replicados de forma independiente en la informacion disponible.
- Existe una discrepancia entre la denominacion comercial (35B) y el recuento real de parametros en safetensors (55,5B) que el autor no explica.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- El contexto de 32.768 tokens corresponde al valor de ejemplo de los comandos del autor, no a una especificacion oficial verificada.
- El repositorio ocupa 367,3 GB; una descarga completa es inviable en la mayoria de entornos y el autor recomienda descargar un unico archivo.
- La licencia Apache 2.0 permite uso comercial, pero la condicion de modelo derivado sin censura puede entrar en conflicto con las politicas de aceptacion de algunas plataformas de despliegue.
- Las afirmaciones sobre cuantizacion mixta propietaria y sus ventajas de perplejidad no han sido verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante uncensored intermedia: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Coleccion 35B-A3B MoE Flagship: https://huggingface.co/collections/master-is-six/35b-a3b-moe-flagship-series-qwen4-35b-a3b-6b15a8d88661322c185ab9df
- Coleccion 9B Multimodal and Agent: https://huggingface.co/collections/master-is-six/9b-multimodal-and-agent-series-qwen35-9b-6b15a8d6a6e51ed5b8d52ff3
- Coleccion 35B Big Cup Specialists: https://huggingface.co/collections/master-is-six/qwen4-35b-a3b-uncensored-suite-bf16-day-0-gguf-6b136ce5ed01aac5897ff9f2
- Coleccion Legacy Archive: https://huggingface.co/collections/master-is-six/legacy-and-early-iterations-archive-6b15a8db251a3378e05eb214
- Galeria web en vivo: https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery
- Repositorio de codigo y suite de evaluacion: https://github.com/h1neolzr7f/Qwen4-35B-A3B-PostTrain-Suite
- Perfil de GitHub del autor: https://github.com/h1neolzr7f
- Modelo Jumping-Omni (vision y MTP): https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo Jumping-Omni Strata (6 GB+): https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata
