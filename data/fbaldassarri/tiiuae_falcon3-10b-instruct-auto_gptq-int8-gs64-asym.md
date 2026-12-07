# fbaldassarri/tiiuae_Falcon3-10B-Instruct-auto_gptq-int8-gs64-asym

## Resumen

Esta ficha describe `fbaldassarri/tiiuae_Falcon3-10B-Instruct-auto_gptq-int8-gs64-asym`, una cuantizacion de pesos (weights-only quantization, WoQ) del modelo instructivo `tiiuae/Falcon3-10B-Instruct`, desarrollado originalmente por el Technology Innovation Institute (TII) de Abu Dabi. La cuantizacion la firma el usuario fbaldassarri mediante Intel AutoRound v0.16.1, aplicando el algoritmo GPTQ de AutoGPTQ en precision INT8 con tamano de grupo 64 y cuantizacion asimetrica. El objetivo es reducir el peso del modelo para desplegarlo en CPU Intel, iGPU Arc y NPU de la serie Core Ultra, manteniendo la fidelidad conversacional del modelo original.

El modelo base Falcon3-10B-Instruct es un transformer causal de tipo Llama (asi lo declara `model_type` en la model card) orientado a generacion de texto y conversacion en ingles. Esta version cuantizada conserva la plantilla de chat del modelo original y esta pensada para inferencia, no para reentrenamiento. El repositorio ocupa 13,2 GB y esta publicado bajo la licencia "other" del ecosistema Falcon (terminos y condiciones de TII).

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de cuantizacion de un modelo abierto de 10B con trazabilidad completa del proceso (version de framework, condiciones de calibracion, telemetria de perdida por bloque); por otro, advierte de que el numero de parametros reportado en safetensors (3.367.787.520) no coincide con el tamano nominal de 10B del modelo base, un detalle que conviene verificar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de tipo Llama (`model_type: llama`), derivada de Falcon3-10B-Instruct |
| Parametros totales | 3.367.787.520 segun safetensors del repo cuantizado; el modelo base se comercializa como 10B (no disponible el desglose exacto del base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 (8 bits), group size 64, asimetrica (`sym: false`), WoQ GPTQ via AutoGPTQ |
| Idiomas soportados | en (ingles) |
| Licencia | other (Falcon Terms and Conditions de TII) |
| Formato de pesos | safetensors con configuracion GPTQ (auto_gptq) |

## Arquitectura y entrenamiento

El modelo base Falcon3-10B-Instruct es un transformer causal autorregresivo con cabezal de lenguaje, etiquetado internamente como `llama` en la configuracion del artefacto cuantizado. La model card del repositorio cuantizado no detalla la composicion del dataset de preentrenamiento ni las fases de alineamiento (RLHF, DPO u otras) del modelo original; esa informacion corresponderia a la model card de `tiiuae/Falcon3-10B-Instruct` y no se incluye aqui, por lo que se marca como no disponible.

La innovacion tecnica de este artefacto es el proceso de cuantizacion. Se aplico Intel AutoRound v0.16.1 con el algoritmo GPTQ en modo WoQ: 8 bits, grupo de 64, asimetrico, calibrado sobre 128 muestras de 512 tokens con batch 4 y 200 iteraciones de ajuste SignSGD, ejecutado en CPU con `torch.bfloat16` como tipo de carga. La duracion registrada fue de 31.230,8 segundos (unas 8,7 horas). La telemetria por bloque (40 bloques) reporta una perdida de reconstruccion inicial media de 1e-06 y una final media de 1e-06, con un factor de mejora medio de 1,49x y mediana de 1,34x; el peor bloque es el 39, con perdida final de 8e-06 y mejora de 1,33x. Estos valores son indicativos de la fidelidad de reconstruccion por capa, no sustitutos de una evaluacion de calidad end-to-end.

## Capacidades

- Generacion de texto conversacional en ingles mediante plantilla de chat (`apply_chat_template`).
- Respuesta a instrucciones y dialogos multi-turno, segun el caracter instruct del modelo base.
- Razonamiento y conocimiento general heredados de Falcon3-10B-Instruct (no verificados en esta ficha).
- Generacion de codigo y matematicas: capacidad esperable del modelo base, pero no documentada en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Despliegue en CPU Intel para prototipos y demos: el artefacto esta cuantizado explicitamente para inferencia en CPU Intel con intel-extension-for-pytorch, lo que permite servir el modelo en servidores sin GPU dedicada.
- Inferencia en iGPU Intel Arc: la model card indica soporte para iGPU Arc (por ejemplo Core Ultra 185H) mediante el flag `--intel-xpu` del pipeline de AutoRound, util para estaciones de trabajo ligeras.
- Ejecucion en NPU Intel (AI Boost en Core Ultra): el autor declara compatibilidad via OpenVINO, adecuado para asistentes locales de baja latencia en portatiles.
- Chatbot interno en ingles: al conservar la plantilla de chat del modelo instruct, puede integrarse en aplicaciones de atencion al usuario en ingles con prompts estructurados de sistema/usuario.
- Evaluacion comparativa de cuantizaciones: la telemetria por bloque y la receta de replicacion permiten reproducir la cuantizacion y medir el impacto de INT8 gs64 asimetrico frente a otros esquemas.
- Base para pipelines de cuantizacion automatizada: el repositorio documenta el uso de `auto-round-pipeline` y un script de Python directo, lo que facilita incorporar este esquema a procesos de CI para generar variantes cuantizadas de otros modelos.
- Experimentacion academica con WoQ GPTQ: la trazabilidad de versiones (transformers 4.55.3, torch 2.15.0+cpu, auto-round 0.16.1) permite estudios reproducibles sobre degradacion por cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 13,2 GB, por lo que se requiere al menos esa cantidad de memoria o VRAM para cargar los pesos en INT8, mas overhead de activaciones y cache KV.
- GPU recomendadas: no especificadas por el autor; el artefacto esta orientado a CPU Intel, iGPU Arc y NPU Core Ultra, no a GPU NVIDIA o AMD.
- Cabe en GPU consumer: no confirmado; el foco declarado es hardware Intel (CPU, iGPU, NPU).
- Opciones de despliegue: transformers con `device_map="auto"`, intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU), y text-generation-inference segun los tags del repo. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles. La model card solo reporta el tiempo de cuantizacion (31.230,8 s), no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/tiiuae_Falcon3-10B-Instruct-auto_gptq-int8-gs64-asym | 3.367.787.520 (safetensors) / base 10B nominal | no disponible | INT8 gs64 asim, GPTQ | other (Falcon T&C) | Hugging Face |
| tiiuae/Falcon3-10B-Instruct (base) | 10B nominal | no disponible | bfloat16 original | other (Falcon T&C) | Hugging Face |
| Otras cuantizaciones INT8 de Falcon3-10B-Instruct | 10B nominal | no disponible | INT8 GPTQ/AutoRound | segun autor | no disponible en esta busqueda |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el campo `language: en` limita el uso a ese idioma; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: inherente a los modelos generativos; la cuantizacion INT8 puede ampliar la degradacion en tareas de razonamiento largo, aunque la telemetria de reconstruccion es baja.
- Discrepancia de parametros: safetensors reporta 3.367.787.520 parametros frente al nominal de 10B del modelo base; conviene verificar la integridad del checkpoint antes de usarlo en produccion.
- Licencia "other": sujeta a los Falcon Terms and Conditions de TII; es necesario revisar las restricciones de uso comercial antes de desplegar.
- Orientado a hardware Intel: el autor declara inferencia en CPU, iGPU Arc y NPU Core Ultra; no hay garantia de rendimiento en GPU NVIDIA o AMD.
- `inference: false` en la model card: el autor no valida la inferencia del artefacto de forma explicita, lo que refuerza la necesidad de pruebas propias.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a otras cuantizaciones.
- Sin datos de contexto maximo ni de soporte de tool calling: no se puede asumir su uso en pipelines de agentes sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/tiiuae_Falcon3-10B-Instruct-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/tiiuae/Falcon3-10B-Instruct
- Terminos y condiciones Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- auto-round-pipeline (replicacion): https://git.epicdynamic.com/auto-round-pipeline
