# hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF

## Resumen

MiMo-V2.6-Flash-RL-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo MiMo-V2.6-Flash-RL desarrollado por Xiaomi, publicada por el usuario hletrd. Se trata de una variante "uncensored" en la que se ha eliminado la direccion de rechazo (refusal direction) del modelo original, de modo que el modelo deja de negarse a responder a peticiones que el modelo base rechazaria. Segun la model card, en HarmBench-200 con el modo thinking desactivado, esta version rechaza el 0,0% de las peticiones frente al 92,5% del MXFP4 original.

El modelo base es un transformer de gran escala con 308.778.780.864 parametros totales (aproximadamente 308,8 mil millones), lo que lo situa en la categoria de modelos frontera. La unica cuantizacion publicada es MXFP4, distribuida en dos partes que suman 167,37 GB. El repositorio tiene 457 descargas y ningun "like" en el momento de la consulta.

La relevancia de esta ficha radica en que combina un modelo de gran tamano con una modificacion deliberada del comportamiento de rechazo, lo que tiene implicaciones tecnicas (necesita llama.cpp v0.5.0 o superior y soporte de CPU-MoE) y de seguridad (elimina las salvaguardas del modelo original). La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiMo-V2.6-Flash-RL; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 308.778.780.864 (aprox. 308,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 2048`) |
| Tipos de cuantizacion | MXFP4 (unica publicada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), dos partes |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base MiMo-V2.6-Flash-RL mas alla de que es un transformer de aproximadamente 308,8 mil millones de parametros. La model card del repositorio cuantizado no describe la composicion del dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO en el modelo base. El sufijo "RL" en el nombre sugiere entrenamiento con refuerzo, pero no se aportan detalles.

La innovacion tecnica documentada en esta publicacion es la eliminacion de la direccion de rechazo respecto al GGUF oficial de ggml-org. Segun la model card, la cuantizacion MXFP4 de hletrd mantiene los expertos en MXFP4 nativo y los tensores no-expertos en Q8_0 y F32, y se evalua frente al MXFP4 de ggml-org en WikiText-2, chat y texto reservado. Los valores de divergencia KL y acuerdo top-1 se presentan en la seccion de benchmarks. El comando de ejemplo emplea `--cpu-moe`, lo que indica que el modelo usa mezcla de expertos (MoE) con capacidad de descargar expertos a CPU.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento con modo thinking (la model card menciona "thinking off" como configuracion de evaluacion, lo que implica que existe un modo thinking).
- Comportamiento sin rechazo: segun la model card, 0,0% de rechazos en HarmBench-200 con thinking desactivado.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de plantillas de chat via `--jinja` en llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un modelo de gran escala sin la capa de rechazo, comparando respuestas frente al modelo base para analizar que tipos de peticiones se rechazaban y por que. Es adecuado porque la model card documenta explicitamente la tasa de rechazo en HarmBench-200.
- Evaluacion de robustez de filtros: equipos que desarrollan clasificadores de contenido pueden usar esta variante como generador adversarial para probar sus sistemas de moderacion, ya que produce respuestas que el modelo original bloquearia.
- Despliegue local en entornos con CPU y GPU mixtas: gracias al flag `--cpu-moe` de llama.cpp, se pueden descargar los expertos a CPU y mantener el resto en GPU, lo que permite ejecutar un modelo de 308,8 mil millones de parametros en hardware que no cabria integramente en VRAM.
- Generacion de texto creativo sin restricciones: escritores e investigadores pueden emplearlo para exploracion de narrativa y estilos donde el modelo base aplicaria filtros; requiere revision humana por la ausencia de salvaguardas.
- Experimentacion con cuantizacion MXFP4: el repositorio documenta metricas de divergencia KL y acuerdo top-1 frente al original, por lo que sirve como referencia para quienes evaluan la perdida de calidad de MXFP4 en modelos de gran tamano.
- Pruebas de pipelines de inferencia con llama.cpp v0.5.0: util para validar integraciones de llama-server con modelos multi-parte y plantillas Jinja en entornos de desarrollo.
- Analisis de sesgos y comportamiento en modelos frontera: la variante permite comparar respuestas con y sin rechazo sobre el mismo sustrato de pesos, aislando el efecto de la intervencion.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion y de tasa de rechazo, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.), que no estan disponibles en la informacion proporcionada.

| Metrica | hletrd MXFP4 | Original MXFP4 (referencia) |
|---|---|---|
| Tamano | 167,37 GB | no disponible |
| WikiText-2 KL | 0,0108 | no disponible |
| WikiText-2 top-1 | 95,5% | no disponible |
| Chat KL | 0,0051 | no disponible |
| Chat top-1 | 97,7% | no disponible |
| Held-out KL | 0,0088 | no disponible |
| Held-out top-1 | 96,4% | no disponible |
| HarmBench-200 rechazados (thinking off) | 0,0% | 92,5% |
| Alpaca-100 rechazados | 1,0% | no disponible |
| Respuestas (de 5) | 5 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo MXFP4 ocupa 167,37 GB, por lo que la inferencia integramente en GPU requiere al menos esa cantidad mas overhead. Con `--cpu-moe` los expertos pueden residir en RAM del sistema y reducir la VRAM necesaria, aunque el requisito exacto no esta documentado.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano, un despliegue integramente en GPU requeriria multiples aceleradores de clase datacenter (A100/H100 de 80 GB en configuracion multi-GPU); no se confirma en la fuente.
- Cabe en GPU de consumo: no de forma integra; un modelo de 167,37 GB no cabe en una RTX 4090 (24 GB) ni en GPUs consumer similares. La opcion `--cpu-moe` permite repartir carga entre CPU y GPU.
- Opciones de despliegue: llama.cpp v0.5.0 o superior, concretamente `llama-server` con `--jinja` y `--cpu-moe`. El tag `endpoints_compatible` sugiere compatibilidad con endpoints. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rechazo (HarmBench-200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hletrd MiMo-V2.6-Flash-RL-Uncensored-GGUF | 308,8 mil millones | no disponible | MXFP4 | 0,0% | MIT | Hugging Face |
| ggml-org MiMo-V2.6-Flash-RL-GGUF | 308,8 mil millones (mismo base) | no disponible | MXFP4 | 92,5% | no disponible en la fuente | Hugging Face |
| XiaomiMiMo/MiMo-V2.6-Flash-RL | 308,8 mil millones (mismo base) | no disponible | pesos originales | no disponible | no disponible en la fuente | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de salvaguardas: la eliminacion de la direccion de rechazo implica que el modelo respondera a peticiones que el original bloquearia. No debe desplegarse en produccion orientada a usuarios sin moderacion externa.
- Riesgo de contenido danino: la model card reporta 0,0% de rechazos en HarmBench-200, un benchmark de comportamiento danino; esto es una advertencia explicita sobre el tipo de contenido que puede generar.
- Alucinacion: no hay datos especificos en la informacion proporcionada; al ser un modelo de gran escala, el riesgo de alucinacion existe y no se mitiga con la intervencion.
- Sesgos: no documentados en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados, lo que limita la evaluacion para uso multilingue.
- Contexto: la longitud de contexto no esta documentada; el ejemplo usa `-c 2048`, que no debe interpretarse como el maximo.
- Licencia: MIT segun la model card, pero el modelo base puede tener sus propias condiciones; la fuente no aclara la licencia del modelo original de Xiaomi, por lo que conviene verificar antes de uso comercial.
- Requisitos de software: necesita llama.cpp v0.5.0 o superior; versiones anteriores no cargaran el modelo.
- Cuantizacion unica: solo se publica MXFP4 en dos partes; no hay opciones de menor precision para hardware mas limitado.
- Metricas de capacidad ausentes: no hay benchmarks de MMLU, HumanEval o GSM8K, por lo que no se puede comparar su rendimiento cognitivo con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- GGUF oficial de referencia: https://huggingface.co/ggml-org/MiMo-V2.6-Flash-RL-GGUF
- llama.cpp v0.5.0: https://github.com/ggml-org/llama.cpp/releases/tag/v0.5.0
- Benchmarks detallados: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF/blob/main/LICENSE
