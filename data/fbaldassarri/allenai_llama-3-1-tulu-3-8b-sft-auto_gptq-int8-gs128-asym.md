# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_gptq-int8-gs128-asym

## Resumen

Esta ficha describe una cuantizacion INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-SFT, publicada por el usuario fbaldassarri. No se trata de un modelo original, sino de un artefacto derivado del checkpoint SFT de Tulu 3 de AI2, que a su vez parte de Llama 3.1 8B. La cuantizacion se ha realizado con Intel AutoRound v0.16.1 aplicando el algoritmo GPTQ en modo weights-only quantization (WoQ), con 8 bits, tamano de grupo 128 y esquema asimetrico. El objetivo es reducir el peso del modelo para inferencia en CPU Intel, iGPU Arc mediante intel-extension-for-pytorch y NPU de la serie Core Ultra mediante OpenVINO.

El modelo base Tulu 3 8B SFT es un ajuste supervisado sobre Llama 3.1 8B orientado a instrucciones y conversacion, desarrollado por el Allen Institute for AI. La cuantizacion conserva la plantilla de chat y el comportamiento instruct del modelo original, pero no anade capacidades nuevas. El checkpoint cuantizado ocupa unos 11,4 GB en el repositorio y declara 2.865.238.016 parametros en los tensores safetensors, un dato que no coincide con los aproximadamente 8.000 millones de parametros del modelo base y que conviene verificar antes de usarlo en produccion.

La relevancia de este artefacto es acotada: es una publicacion de un tercero, con 28 descargas y sin likes en el momento de la consulta, pensada para despliegues en hardware Intel sin GPU dedicada. Para la mayoria de casos de produccion conviene partir del modelo base oficial de AI2 o de cuantizaciones mantenidas por el propio autor del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (model_type: llama), derivada de Llama 3.1 8B |
| Parametros totales | 2.865.238.016 segun safetensors del repo cuantizado (el modelo base declara aproximadamente 8.000 millones; discrepancia no aclarada en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B soporta 128.000 tokens; la model card de esta cuantizacion no lo declara) |
| Tipos de cuantizacion | INT8 (8 bits), GPTQ/AutoGPTQ via Intel AutoRound, group size 128, asimetrica (sym=false), WoQ |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors con configuracion de cuantizacion GPTQ; compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Sobre esa base, AI2 aplico un ajuste supervisado (SFT) para producir Tulu 3 8B SFT, orientado a seguir instrucciones y mantener conversaciones multi-turno. La model card de esta cuantizacion no detalla la composicion del dataset de SFT ni el numero de tokens utilizados; esa informacion corresponde al modelo base y no se reproduce aqui.

La innovacion tecnica de este artefacto es exclusivamente el proceso de cuantizacion. Se empleo Intel AutoRound 0.16.1 con el algoritmo GPTQ en modo WoQ, calibrando sobre CPU con 128 muestras, 200 iteraciones de ajuste SignSGD, longitud de secuencia 512 y batch de 4, partiendo de pesos en bfloat16. El proceso completo duro 24.124 segundos (unas 6,7 horas). La model card reporta telemetria de perdida de reconstruccion por bloque, con un factor de mejora medio de 1,37x y maximo de 1,56x en el bloque 31, aunque los valores absolutos de perdida aparecen como 0.00000, lo que limita la utilidad de esa metrica como indicador de calidad. No se documenta ninguna innovacion arquitectonica adicional ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, usando la plantilla de chat integrada del modelo base.
- Seguimiento de instrucciones heredado del ajuste SFT de Tulu 3.
- Razonamiento y respuesta a preguntas en ingles, en la medida en que lo soporte el modelo base.
- Capacidad de codigo y matematicas: no verificada ni documentada en la model card de esta cuantizacion.
- Tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun el campo language del repositorio.
- Vision o audio: no soportado.
- Modo thinking explicito: no documentado.

## Casos de uso

- Inferencia en CPU Intel sin GPU dedicada: el modelo esta cuantizado especificamente para ejecutarse con intel-extension-for-pytorch en CPU, lo que permite desplegar un asistente conversacional en servidores sin acelerador grafico.
- Despliegue en iGPU Intel Arc: la cuantizacion INT8 con group size 128 esta pensada para equipos con grafica integrada Arc, como portatiles con Core Ultra, donde un modelo de 8B en FP16 no cabria en memoria compartida.
- Ejecucion en NPU Intel (AI Boost): la model card indica compatibilidad con OpenVINO para la NPU de la serie Core Ultra, lo que habilita asistentes locales de baja latencia en portatiles.
- Prototipado de chatbots en ingles sobre hardware de consumo: al ocupar unos 11,4 GB en disco y requerir menos memoria que el checkpoint original, sirve para validar flujos conversacionales en equipos de desarrollo.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la degradacion de calidad de INT8 GPTQ frente al modelo SFT original en tareas de instrucciones.
- Experimentacion con la receta de AutoRound: la model card incluye la receta de replicacion completa, lo que permite reutilizarla como plantilla para cuantizar otros modelos Llama con la misma configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria interna de perdida de reconstruccion por bloque durante la cuantizacion, no evaluaciones de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria estimada: al ser INT8 con group size 128, el peso de los parametros ronda los 8-9 GB, mas overhead de activaciones y cache KV; el repositorio ocupa 11,4 GB en disco.
- GPU dedicadas: la model card no las menciona como objetivo; esta orientada a CPU Intel, iGPU Arc y NPU Core Ultra.
- Cabe en GPU de consumo: probablemente en tarjetas con 12 GB o mas de VRAM, aunque no esta validado ni documentado por el autor.
- Opciones de despliegue: transformers con AutoGPTQ, intel-extension-for-pytorch (CPU e iGPU Arc), OpenVINO (NPU). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta cuantizacion (fbaldassarri) | 2.865.238.016 declarados en safetensors (base de aproximadamente 8B) | no disponible | INT8 GPTQ, gs128, asimetrica | llama3.1 | Hugging Face, 28 descargas |
| allenai/Llama-3.1-Tulu-3-8B-SFT | aproximadamente 8.000 millones | 128.000 tokens (segun Llama 3.1) | bfloat16 original | llama3.1 | Hugging Face, modelo oficial de AI2 |
| Llama 3.1 8B Instruct (Meta) | aproximadamente 8.000 millones | 128.000 tokens | bfloat16 y multiples cuantizaciones de la comunidad | llama3.1 | Hugging Face, oficial de Meta |

La diferencia principal frente al modelo base es el formato y el hardware objetivo: esta version pesa menos y esta pensada para Intel, pero carece de evaluacion de calidad publicada. Frente a Llama 3.1 8B Instruct, el ajuste SFT de Tulu 3 esta orientado a instrucciones con un dataset propio de AI2, aunque las capacidades concretas no se detallan en esta ficha.

## Limitaciones y advertencias

- El numero de parametros declarado en safetensors (2.865.238.016) no coincide con el tamano esperado de un modelo de 8B; conviene verificar la integridad del checkpoint antes de usarlo.
- No hay benchmarks publicados que permitan cuantificar la degradacion introducida por la cuantizacion INT8.
- La telemetria de perdida de reconstruccion reporta valores de 0.00000, lo que reduce su valor como indicador de calidad.
- Modelo solo en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente al modelo base, no mitigado ni evaluado en esta cuantizacion.
- Sesgos: no documentados en la model card; se heredan los del modelo base Tulu 3 y Llama 3.1.
- Licencia Llama 3.1 Community License: permite uso comercial con condiciones, pero impone restricciones (por ejemplo, nomenclatura y politicas de uso aceptable) que deben revisarse antes de desplegar.
- Artefacto publicado por un tercero no oficial, con muy poca adopcion (28 descargas, 0 likes); para produccion es preferible partir del modelo oficial de AI2 o de cuantizaciones mantenidas por el autor original.
- No se documenta soporte para tool calling, agentes ni modo thinking en esta version cuantizada.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_gptq-int8-gs128-asym
- Modelo base en Hugging Face: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-SFT
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Receta de replicacion auto-round-pipeline: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
