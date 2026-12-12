# mvdbos/Qwen3.8-Flash-Next-Q5-GGUF

## Resumen

Qwen3.8-Flash-Next-Q5 es una cuantizacion GGUF de precision mixta del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario mvdbos. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 179.551.050.368 parametros totales, disenado para tareas de imagen-a-texto y conversacion multimodal. Esta version concreta combina expertos enrutados en Q5_K/Q5_1 con atencion, expertos compartidos y cabeza de salida en Q8_0, y mantiene sin cuantizar (BF16) la tabla n-gram por capa.

La cuantizacion esta pensada originalmente para Splash, un runtime para Apple silicon, aunque tambien es cargable en llama.cpp 1.1.1 o posterior. El objetivo es permitir ejecutar un modelo de gran tamano en un Mac de 128 GB con la ventana de contexto completa de 256K, con un peso residente de aproximadamente 87 GiB y la tabla n-gram transmitida desde SSD.

Su relevancia actual radica en que demuestra que es posible mantener una calidad cercana al modelo BF16 (KL medio de 0,0638 frente a la referencia) en hardware de consumo de gama alta, con una perdida de fidelidad inferior a la de otras cuantizaciones dinamicas comparables como UD-Q5_K_XL de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atencion, GDN y mecanismo QSA |
| Parametros totales | 179.551.050.368 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | Q5_K, Q6_K, Q5_1, Q8_0, F32, F16, BF16, Q4_K, MXFP4 (mezcla de precision) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 |
| Formato de pesos | GGUF (con safetensors en el repo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de tipo Mixture of Experts. La cuantizacion distribuida conserva la estructura completa: 48 capas con expertos enrutados, atencion, capas GDN, expertos compartidos, cabeza de salida, un bloque MTP (bloque 48) y una tabla n-gram por capa denominada `per_layer_token_embd` de 320M x 160. Tambien incluye proyecciones Q/K del indexador QSA y matrices de inyeccion de hiperconexion.

La receta de cuantizacion es de precision mixta y se describe con detalle en la model card: los expertos enrutados gate/up usan los mismos tipos que UD-Q5_K_XL (Q5_K, con Q6_K en la capa 2), los expertos down usan los tipos de UD-Q4_K_XL (Q5_1, con Q8_0 en las capas 2, 4, 30, 46 y 47), la atencion, GDN, expertos compartidos y cabeza de salida van en Q8_0, las proyecciones Q/K del indexador QSA y las matrices de inyeccion de hiperconexion se mantienen en F32 exacto, las hiperconexiones up/down en F16, y la tabla n-gram por capa permanece en BF16 sin cuantizar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card del derivado no los detalla.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text).
- Razonamiento de varios pasos y uso como agente.
- Soporte de contexto largo de hasta 256K tokens.
- Capacidades de codigo y texto estructurado, segun los conjuntos de evaluacion empleados (Rust, Python, SQL, agent code).
- Compatibilidad con llama.cpp y con el runtime Splash.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte explicito de tool calling: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas y contexto largo gracias a su ventana de 256K tokens, adecuado para historiales extensos de incidencias.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, permite extraer y razonar sobre contenido visual combinado con texto, util en digitalizacion de facturas o informes.
- Asistente de programacion en local: con 87 GiB residentes en un Mac de 128 GB, permite ejecutar un modelo de gran tamano sin depender de la nube, con soporte para Rust, Python y SQL.
- Agentes autonomos de varios pasos: la combinacion de contexto largo y capacidades de razonamiento permite mantener estado de tareas complejas en un solo contexto.
- Procesamiento de codigo en pipelines: la cuantizacion mantiene buena fidelidad en tareas de codigo estructurado, lo que permite integrarlo en flujos de revision o generacion de parches.
- Investigacion sobre cuantizacion: sirve como referencia reproducible para estudiar el impacto de la precision mixta en modelos MoE de gran tamano, con metricas KL y top-1 publicadas.
- Despliegue en Apple silicon para prototipado: el runtime Splash permite probar el modelo en hardware de consumo de gama alta sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (KL y top-1) frente a las logits BF16 de referencia, no benchmarks de tareas estandar.

| Metrica | UD-Q4_K_XL | Este modelo | UD-Q5_K_XL |
|---|---:|---:|---:|
| KL medio vs BF16 (24 textos, 37.236 posiciones) | 0,0869 | 0,0638 | 0,0751 |
| KL medio relativo a este modelo (IC 95%) | +36% (+11% a +62%) | — | +18% (+3% a +32%) |
| KL 99% / 99,9% | 1,48 / 5,50 | 0,89 / 5,31 | 1,16 / 4,94 |
| Acuerdo top-1 con BF16 | 92,50% | 93,69% | 93,62% |
| Top-1 relativo a este modelo (IC 95%) | −1,2 pt (−1,7 a −0,8) | — | −0,1 pt (−0,4 a +0,2) |
| Textos con menor KL que este modelo | 4 de 24 | — | 13 de 24 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/residencia estimada: aproximadamente 87 GiB de pesos residentes en el caso de uso documentado (Mac de 128 GB con contexto completo de 256K).
- La tabla n-gram por capa se transmite desde SSD, por lo que se recomienda almacenamiento rapido.
- GPU recomendadas: no disponible de forma explicita; el caso documentado es Apple silicon con 128 GB de memoria unificada. Para CUDA no se aportan datos.
- Cabe en GPU de consumo: no en GPUs consumer convencionales de 24 GB; si en configuraciones Apple silicon de 128 GB.
- Opciones de despliegue: Splash (runtime principal), llama.cpp 1.1.1 o posterior.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (mvdbos Q5) | 179,55 B | 256K | GGUF mixto | qwen-community-1.0 | Tabla n-gram en BF16; menor KL medio |
| Unsloth UD-Q5_K_XL | mismo base | 256K | GGUF dinamico | qwen-community-1.0 | KL medio 0,0751; top-1 similar |
| Unsloth UD-Q4_K_XL | mismo base | 256K | GGUF dinamico | qwen-community-1.0 | KL medio 0,0869; menor calidad |
| Variante Uncensored de mvdbos | mismo base | 256K | GGUF mixto | qwen-community-1.0 | Version sin censura del mismo autor |

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al modelo BF16; el KL medio es de 0,0638, no nulo.
- En comparacion con UD-Q5_K_XL el resultado es mixto: este modelo gana en KL medio y en textos largos, pero pierde en 13 de 24 textos, incluidos prosa, SQL y Python.
- La licencia qwen-community-1.0 es de tipo "other" y puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE antes de desplegar en produccion.
- El modelo esta optimizado para Splash en Apple silicon; el rendimiento en otras plataformas no esta documentado.
- Riesgo de alucinacion inherente al modelo base; no se aportan datos especificos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- El bloque MTP (bloque 48) se conserva pero no lo usa Splash; puede afectar a otros runtimes.
- Existe una variante "uncensored" del mismo autor que elimina filtros de seguridad; debe elegirse conscientemente.
- El repo ocupa 248,5 GB, lo que exige planificacion de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mvdbos/Qwen3.8-Flash-Next-Q5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/mvdbos/Qwen3.8-Flash-Next-Q5-Uncensored-GGUF
- Runtime Splash: https://github.com/incoai/splash
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Donante de expertos: https://huggingface.co/Vardaan97/Qwen3.8-Flash-Next-Splash-GGUF
- Logits de referencia (jyohukuchan): https://huggingface.co/datasets/jyohukuchan/qwen38-flash-next-bf16-logits
- Logits de referencia (nitinpanj): https://huggingface.co/nitinpanj/Qwen3.8-Flash-Next-reference-logits
