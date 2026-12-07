# kaiye21/qwen4-35b-a3b-sft-ours-500-no-subagent-fulltrain-8ep-iter208

## Resumen

El modelo `kaiye21/qwen4-35b-a3b-sft-ours-500-no-subagent-fulltrain-8ep-iter208` es un ajuste fino supervisado (SFT) del modelo base Qwen4-35B-A3B, publicado por el usuario kaiye21 en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (Mixture of Experts), entrenado sobre 500 trayectorias completas de agente sin subagentes. El checkpoint liberado corresponde a la epoca 8, paso de optimizador 208/208, con una perdida de entrenamiento final de 0,651155.

El modelo parte de la revision `849378c8db0d4537b7c6731738147378729d8920` del Qwen4-35B-A3B original y ha sido entrenado con Megatron sobre el backbone de texto, manteniendo congelados los componentes de vision. La ventana de contexto declarada es de 262.144 tokens, lo que lo posiciona en la categoria de modelos de contexto largo orientados a tareas de agente y uso de herramientas (tool-use).

La relevancia de esta publicacion radica en que documenta de forma muy detallada la configuracion de entrenamiento (paralelismo, tokens supervisados, hiperparametros) y expone un caso de ajuste fino sobre trayectorias de agente reales. Sin embargo, no se ha medido el rendimiento en el benchmark DeepSWE para esta release, y el modelo no cuenta aun con descargas ni valoraciones en la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se confirma en la informacion) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con backbone de texto y componentes de vision. El ajuste fino se aplico exclusivamente al backbone de texto mediante Megatron, mientras que los componentes de vision permanecieron congelados. Los 31 tensores MTP (multi-token prediction) se copiaron de la revision base original porque el entrenamiento MTP estaba desactivado. Se mantuvieron la configuracion de modelo y tokenizador originales.

El entrenamiento utilizo las 500 trayectorias completas del dataset (las 477 de entrenamiento y 23 de validacion combinadas), sin split de validacion reservado. Solo los tokens del asistente contribuyeron a la perdida del modelo de lenguaje. La configuracion fue: 8 epocas, 26 pasos de optimizador por epoca (208 pasos totales), 208 packs por epoca y 8 packs por actualizacion, con 26.224.544 tokens por epoca de los cuales 6.610.583 fueron supervisados. Se uso AdamW con entrenamiento en BF16 y optimizador en FP32 sobre CPU, weight decay de 0,01, 15 pasos de warmup y decaimiento coseno de 5e-6 a 5e-7, con recorte de gradiente de 3,0. El paralelismo se configuro con 8 GPUs en TP 2, CP 4, EP 8 y PP 1. La perdida final fue de 0,651155.

## Capacidades

- Generacion de texto y razonamiento sobre el backbone de texto ajustado.
- Procesamiento multimodal image-text-to-text (hereda la capacidad de vision del modelo base, aunque los componentes de vision no se ajustaron).
- Uso de herramientas (tool-use), segun la etiqueta del modelo y el entrenamiento sobre trayectorias de agente.
- Ejecucion de trayectorias de agente sin subagentes (el dataset excluye explicitamente subagentes).
- Contexto largo de hasta 262.144 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de flujos de agente de un solo nivel: el modelo fue entrenado sobre trayectorias sin subagentes, por lo que encaja en pipelines donde un unico agente ejecuta secuencialmente llamadas a herramientas sin delegar en subagentes.
- Procesamiento de documentos extensos con imagen y texto: gracias a su ventana de 262.144 tokens y su naturaleza image-text-to-text, puede analizar informes largos con figuras incrustadas en una sola pasada.
- Asistentes de soporte tecnico con acceso a herramientas: el ajuste sobre tool-use permite integrarlo en sistemas que consultan APIs o bases de datos durante la conversacion.
- Analisis de capturas de pantalla y logs en tareas de operaciones: la combinacion de vision heredada y contexto largo permite correlacionar imagenes de interfaz con trazas textuales extensas.
- Generacion asistida en entornos de desarrollo: puede utilizarse para proponer secuencias de acciones sobre repositorios o entornos, apoyandose en las trayectorias de agente del entrenamiento.
- Investigacion sobre SFT de agentes: la documentacion exhaustiva de hiperparametros y metricas lo convierte en un punto de referencia reproducible para estudiar el efecto del ajuste sobre trayectorias completas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el rendimiento en DeepSWE no se ha medido para esta release. El unico dato de rendimiento reportado es la perdida de entrenamiento final de 0,651155.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 56.823.261.843 parametros totales, la inferencia en BF16 requeriria del orden de 113 GB solo para pesos, lo que excede cualquier GPU consumer.
- GPU recomendadas: no disponibles en la informacion. Por tamano, el despliegue en BF16 requiere multiples aceleradores de clase A100 o H100.
- Cabe en GPU consumer: no en BF16. No se dispone de informacion sobre cuantizaciones que permitan reducir el requisito.
- Opciones de despliegue: la libreria declarada es transformers; no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kaiye21/qwen4-35b-a3b-sft-ours-500-no-subagent-fulltrain-8ep-iter208 | 56.823.261.843 | 262.144 | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | Hugging Face (referencia base) |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El modelo no cuenta con split de validacion reservado: se entrenaron las 500 trayectorias completas, incluidas las 23 anteriormente de validacion, por lo que no hay evaluacion held-out.
- El rendimiento en el benchmark DeepSWE no se ha medido; no hay evidencia publicada de su calidad en tareas de agente.
- El dataset contiene credenciales redactadas en 10 trayectorias, lo que puede introducir ruido o patrones incompletos en el aprendizaje.
- Los componentes de vision estan congelados y no se ajustaron, por lo que su comportamiento es el del modelo base, no el de este SFT.
- El entrenamiento MTP esta desactivado y los tensores MTP se copiaron del base, por lo que no se aprovecha esa capacidad de forma especifica.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de un uso comercial en produccion.
- El modelo tiene 0 descargas y 0 valoraciones, sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/kaiye21/qwen4-35b-a3b-sft-ours-500-no-subagent-fulltrain-8ep-iter208
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision base: `849378c8db0d4537b7c6731738147378729d8920`
- Artefactos de entrenamiento referenciados en la model card: `loss.png`, `loss.csv`, `training_metrics.jsonl`, `training_args.json`, `dataset_summary.json`, `train.log`
