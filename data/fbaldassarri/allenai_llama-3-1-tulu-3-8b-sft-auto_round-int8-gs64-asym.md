# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_round-int8-gs64-asym

## Resumen

Este repositorio contiene una versión cuantizada a INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-SFT, el checkpoint de ajuste supervisado (SFT) de la familia Tulu 3 de AI2 sobre la base de Llama 3.1 8B de Meta. La cuantización la ha realizado el usuario fbaldassarri mediante Intel AutoRound v0.16.1, aplicando cuantización solo de pesos (WoQ) con el algoritmo SignRound, 8 bits, tamaño de grupo 64 y esquema asimétrico. El resultado es un artefacto orientado a inferencia en CPU Intel, iGPU Arc (vía intel-extension-for-pytorch) y NPU (vía OpenVINO), no un modelo nuevo entrenado desde cero.

El modelo base Tulu 3 8B SFT es un transformer decoder-only de tipo Llama con aproximadamente 8.000 millones de parámetros nominales, ajustado por AI2 sobre Llama 3.1 con un pipeline de post-entrenamiento abierto (SFT sobre mezcla de instrucciones, seguido en la familia Tulu 3 de etapas DPO y RLVR en los checkpoints posteriores). Este checkpoint concreto es el paso SFT, útil como modelo conversacional e instructivo de referencia.

La relevancia de este artefacto es práctica: permite ejecutar un 8B instructivo en hardware Intel sin GPU dedicada, con pesos en safetensors y compatibilidad con transformers, a costa de depender de un formato de cuantización (auto_round) que no es universalmente soportado por todos los runtimes. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no publica evaluaciones de calidad posteriores a la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (causal LM), base Llama 3.1 |
| Parametros totales | 2.932.150.272 en el checkpoint cuantizado (el modelo base Llama 3.1 8B declara ~8B; el recuento del safetensors cuantizado no equivale al nominal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Llama 3.1 soporta 128k tokens; no confirmado en esta ficha) |
| Tipos de cuantizacion | INT8 WoQ, group size 64, asimetrica (sym=false), metodo SignRound de AutoRound; calibracion en bfloat16 |
| Idiomas soportados | en (ingles) segun la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, formato auto_round, library transformers; dtype de calibracion torch.bfloat16 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only con atención causal estándar de la familia Llama 3.1, con normalización RMSNorm, activación SwiGLU y RoPE. El checkpoint base allenai/Llama-3.1-Tulu-3-8B-SFT es el resultado del ajuste supervisado de AI2 sobre Llama 3.1 8B con una mezcla de datos de instrucciones abierta (Tulu 3), orientada a razonamiento, código, matemáticas y seguimiento de instrucciones. La model card de este repositorio no detalla el número de tokens de entrenamiento ni la composición exacta del dataset del checkpoint SFT.

La innovación técnica de este artefacto es la cuantización: AutoRound aplica SignRound, una optimización de los parámetros de redondeo por bloque mediante descenso de gradiente con signo, minimizando la pérdida de reconstrucción capa a capa. La ejecución registrada usó 128 muestras de calibración, 200 iteraciones, longitud de secuencia 512, batch 4, sobre CPU, con una duración de 33.883 s (unas 9,4 horas). La telemetría de pérdida por bloque publicada muestra valores redondeados a 0,00000 y factores de mejora entre 1,27 y 1,89 según el bloque, lo que impide extraer conclusiones cuantitativas sobre la degradación real del modelo.

## Capacidades

- Generación de texto conversacional e instructiva en inglés, con plantilla de chat propia (apply_chat_template).
- Razonamiento de varios pasos y seguimiento de instrucciones heredados del ajuste SFT de Tulu 3.
- Generación de código y resolución de problemas matemáticos, según el perfil del checkpoint base.
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card de este artefacto.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en esta ficha.
- Multilingüismo: limitado a inglés según la etiqueta de idioma del repo.
- No dispone de visión, audio ni modo thinking documentado en esta versión.

## Casos de uso

- Asistente conversacional en inglés sobre CPU Intel: el modelo puede desplegarse con transformers y device_map en un servidor sin GPU, aprovechando la cuantización INT8 para reducir la huella de memoria frente al bfloat16.
- Inferencia en portátiles con iGPU Arc: mediante intel-extension-for-pytorch se puede ejecutar en equipos Core Ultra con GPU integrada, útil para prototipos locales de chat.
- Despliegue en NPU de Core Ultra: con OpenVINO se puede asignar la inferencia a la NPU (AI Boost), liberando CPU para otras tareas en entornos de escritorio o edge.
- Generación de código asistida en pipelines internos: el perfil SFT de Tulu 3 permite autocompletar y explicar fragmentos de código en herramientas de desarrollo, siempre que se valide la salida.
- Evaluación comparativa de cuantizaciones: sirve como referencia INT8 para medir la pérdida de calidad frente al checkpoint original en tareas de instrucciones.
- Fine-tuning ligero o destilación sobre el checkpoint cuantizado: no es el uso recomendado, pero el formato safetensors permite inspeccionar pesos y estudiar el efecto de AutoRound.
- Chat de soporte técnico en inglés con contexto moderado: adecuado para conversaciones multi-turno, aunque la ventana efectiva debe validarse en el runtime concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetría interna de AutoRound (pérdida de reconstrucción por bloque con valores redondeados a cero), que no constituye una evaluación de calidad del modelo.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 11,5 GB en safetensors; en INT8 el peso ronda los 8-9 GB, por lo que encaja en GPUs con 12 GB o más y en memoria unificada de equipos Intel.
- GPU recomendadas: no hay GPU dedicada recomendada por el autor; el artefacto está pensado para CPU Intel, iGPU Arc y NPU Core Ultra. En NVIDIA, una RTX 4090 o A100 podrían cargarlo, pero no es el objetivo declarado.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090), siempre que el runtime soporte el formato auto_round.
- Opciones de despliegue: transformers con device_map, intel-extension-for-pytorch (CPU/iGPU Arc), OpenVINO (NPU). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en esta ficha.
- Latencia y throughput: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este artefacto (Tulu 3 8B SFT INT8 AutoRound) | ~8B nominales (2,93B en safetensors cuantizado) | no disponible | apache-2.0 | safetensors auto_round | Orientado a CPU/iGPU/NPU Intel |
| allenai/Llama-3.1-Tulu-3-8B-SFT | ~8B | 128k (segun Llama 3.1) | apache-2.0 | safetensors bf16 | Checkpoint original sin cuantizar |
| Llama 3.1 8B Instruct | ~8B | 128k | Llama 3.1 Community License | safetensors, GGUF | Base de Meta, licencia distinta |
| Mistral 7B Instruct | ~7B | 32k | Apache 2.0 | safetensors, GGUF | Alternativa abierta de tamano similar |

## Limitaciones y advertencias

- Solo inglés: la etiqueta de idioma del repo es "en"; no se garantiza calidad en castellano.
- La cuantización INT8 con AutoRound puede degradar ligeramente la calidad frente al checkpoint bf16; la model card no aporta evaluaciones que lo cuantifiquen.
- El formato auto_round no es estándar en todos los runtimes; fuera del ecosistema Intel (ipex, OpenVINO) puede requerir conversión.
- Riesgo de alucinación inherente a los modelos de 8B, especialmente en tareas de razonamiento largo o datos factuales.
- Sesgos heredados del corpus de entrenamiento de Llama 3.1 y de la mezcla Tulu 3, no auditados en esta ficha.
- El recuento de parámetros del safetensors (2,93B) no coincide con el nominal de 8B; conviene verificar la integridad del checkpoint antes de usarlo en producción.
- Licencia apache-2.0 en este artefacto, pero el modelo base Llama 3.1 arrastra condiciones de la Llama 3.1 Community License; revisar la compatibilidad para uso comercial.
- Repo con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-SFT
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de cuantización: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
