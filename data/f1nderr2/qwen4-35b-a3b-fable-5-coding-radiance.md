# F1nderr2/Qwen4-35B-A3B-Fable-5-Coding-Radiance

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Radiance es una coleccion de cuantizaciones en formato Radiance RAD2 del fine-tune Fable-5 Coding Distilled, construido sobre el checkpoint base Qwen4-35B-A3B en BF16. Lo publica el usuario F1nderr2 y su objetivo es hacer viable la inferencia local de un modelo MoE de 35.000 millones de parametros en hardware de consumo, manteniendo la capacidad de vision y la decodificacion especulativa nativa MTP de Qwen4.

El modelo emplea una arquitectura Qwen4 MoE con 256 expertos enrutados, de los cuales 8 se activan por token, lo que reduce el coste computacional por token pese al tamano total. El fine-tune original (Fable-5 Coding Distilled, de banyohavlusu23) esta orientado a tareas de codigo y depuracion, derivado de trazas de agente del dataset Claude Fable 5 Agent Traces. Esta version concreta no anade entrenamiento nuevo: fusiona el adaptador LoRA sobre el checkpoint BF16 y convierte el resultado a seis niveles de cuantizacion IQ2R a IQ8R.

Su relevancia radica en que ofrece una via practica para ejecutar un MoE de 35B en GPU de 16 GB (el autor indica pruebas en AMD Radeon RX 9070 XT), algo imposible con pesos BF16, a costa de depender de un runtime especifico (Radiance) y no del formato GGUF habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mixture-of-experts) |
| Parametros totales | 35B |
| Parametros activos | 8 de 256 expertos enrutados por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2R-V1, IQ3R-V4, IQ4R-V4, IQ5R-V1, IQ6R-V1, IQ8R-V1 (GPTQ Trellis) |
| Idiomas soportados | en, pl |
| Licencia | apache-2.0 |
| Formato de pesos | Radiance RAD2 (`.rad`), no GGUF |
| Modelo base | banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF |
| Vision | incluida |
| Decodificacion especulativa | MTP nativo de Qwen4 (MTP2) |
| Tamano del repo | 427,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y 256 expertos enrutados, 8 activos por token. El fine-tune Fable-5 Coding Distilled se aplico como adaptador LoRA sobre el checkpoint BF16 original y se centro en tareas de codigo y depuracion, a partir de trazas de agente del dataset Claude Fable 5 Agent Traces. No se ha realizado fine-tuning adicional ni fusion de task vectors durante la conversion a Radiance.

La conversion a RAD2 emplea recetas GPTQ Trellis con datos de calibracion locales (RADGRAM2, `calibration/radgram2/bf16-grams`). Se verifico que los 250 pares de pesos objetivo del LoRA se modificaron, que los tensores de vision originales permanecieron intactos y que se conservaron tokenizer y ficheros de compatibilidad. Los modelos reconstruidos incorporan los pesos MTP actualizados de Qwen4 (revision `e45bb9529f2e6c3f4c2c91984926a3e1619f296d`), lo que permite decodificacion especulativa nativa con `num-speculative-tokens: 2` sin drafter separado. La variante IQ2R-V1 es experimental: usa GPTQ Trellis U2 con TCQ15/MAD y transformadas FWHT128 en los expertos enrutados principales, retiene diez valores atipicos en BF16 y presenta un error de conversion sustancialmente mayor que IQ3R-V4.

## Capacidades

- Generacion de texto y codigo, con enfasis en tareas de programacion y depuracion por el fine-tune Fable-5.
- Capacidad de vision incluida (tensores de vision preservados del modelo base).
- Decodificacion especulativa nativa mediante MTP de Qwen4 (MTP2), configurable en Radiance.
- Razonamiento multi-paso y flujos de agente derivados de trazas de agente del dataset de entrenamiento.
- Soporte multilingue limitado a ingles y polaco segun los metadatos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local: el modelo puede generar y depurar codigo en un equipo con GPU de 16 GB usando las cuantizaciones IQ3R o IQ4R, lo que permite trabajar sin enviar codigo propietario a servicios externos.
- Depuracion asistida por agente: al estar entrenado sobre trazas de agente de depuracion, es adecuado para ciclos iterativos de identificar error, proponer parche y verificar, ejecutados en local.
- Revision de codigo en pipelines de CI: puede integrarse como paso de analisis estatico asistido por modelo en entornos donde no se permite salida a la nube, usando la cuantizacion IQ5R o IQ6R para mayor fidelidad.
- Prototipado en estaciones de trabajo con GPU AMD: al haberse probado en Radeon RX 9070 XT, encaja en flujos de desarrollo sobre hardware AMD con el runtime Radiance.
- Analisis de capturas o diagramas tecnicos: la capacidad de vision permite describir diagramas de arquitectura o capturas de errores en documentacion tecnica.
- Generacion de codigo con latencia reducida: la decodificacion especulativa MTP2 acelera la generacion en escenarios interactivos de autocompletado o chat de programacion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece seis niveles IQ2R-IQ8R, util para medir el compromiso entre tamano (31,72 GiB a 54,52 GiB) y calidad en tareas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero): IQ2R-V1 31,72 GiB; IQ3R-V4 36,10 GiB; IQ4R-V4 39,66 GiB; IQ5R-V1 44,48 GiB; IQ6R-V1 48,45 GiB; IQ8R-V1 54,52 GiB. A estos tamanos hay que sumar el overhead de contexto y runtime.
- GPU probada por el autor: AMD Radeon RX 9070 XT de 16 GB (con la cuantizacion mas agresiva y posible descarga parcial de capas).
- GPU recomendadas: no disponible de forma explicita; por tamano, las cuantizaciones IQ4R en adelante requieren GPUs de 48 GB o superiores (A6000, A100 80GB, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en el limite, con IQ2R-V1 (experimental) e IQ3R-V4 sobre GPUs de 16 GB con offload; las variantes superiores no caben en 16-24 GB sin descarga a RAM.
- Opciones de despliegue: exclusivamente el runtime Radiance (formato RAD2); no es compatible con llama.cpp, Ollama, vLLM ni TGI en su forma actual.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP2 con `num-speculative-tokens: 2` esta pensada para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Radiance | 35B MoE (8/256 activos) | no disponible | Radiance RAD2 | apache-2.0 | Cuantizaciones IQ2R-IQ8R, vision y MTP nativo |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35B MoE | no disponible | GGUF | no disponible | Fine-tune original en GGUF, sin conversion Radiance |
| Qwen/Qwen4-35B-A3B | 35B MoE | no disponible | safetensors/BF16 | no disponible | Modelo base sin fine-tune de codigo |

## Limitaciones y advertencias

- Requiere el runtime Radiance: los ficheros `.rad` no son GGUF y no funcionan en llama.cpp, Ollama o vLLM.
- IQ2R-V1 es experimental y su error de conversion es sustancialmente mayor que IQ3R-V4; el propio autor recomienda evaluar calidad antes de usarla en tareas exigentes.
- Idiomas limitados a ingles y polaco; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible en la informacion proporcionada, lo que impide planificar cargas de contexto largo.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible.
- El fine-tune esta orientado a codigo; su rendimiento fuera de ese dominio no esta verificado.
- Licencia apache-2.0 declarada, pero el modelo base y el fine-tune tienen condiciones propias que conviene revisar antes de uso comercial.
- El repositorio ocupa 427 GB; hay que descargar solo la cuantizacion deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/F1nderr2/Qwen4-35B-A3B-Fable-5-Coding-Radiance
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune original Fable-5 Coding Distilled: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Dataset Claude Fable 5 Agent Traces: https://huggingface.co/datasets/greghavens/fable-5-coding-and-debugging-traces
- Copia del dataset (DSFFGFG456): https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Receta IQ4R-V4 de referencia: https://huggingface.co/StillDeadcode/qwen3.8-next-flash-iqr-v4/blob/679c943216e5a33da5f458b5da378586219e874b/qwen4exp-iqr-v4.recipe
- Referencia IQ5R: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-radiance
- Referencia IQ6R: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-radiance
- Referencia IQ3R-V4: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ3R-V4-DFlash2
- Revision de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
