# fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_round-int4-gs64-sym

## Resumen

Esta ficha describe una versión cuantizada a 4 bits del modelo base Mistral Small 24B Base 2501, publicada por el usuario fbaldassarri mediante la herramienta Intel AutoRound v0.17.0. El modelo original, desarrollado por Mistral AI, es un transformer causal de tipo Mistral con 24.000 millones de parámetros y licencia Apache 2.0, orientado a generación de texto en inglés. La cuantización aplicada es de solo pesos (weight-only quantization, WoQ) con esquema simétrico INT4, tamaño de grupo 64 y calibración en CPU con precisión bfloat16.

El artefacto resultante reduce el peso de los parámetros a 4 bits por valor (los metadatos del Hub indican 4.512.076.800 parámetros de pesos completos y un repositorio de 17,4 GB), lo que facilita la inferencia en hardware con memoria limitada, especialmente CPU Intel, iGPU Arc y NPU de la serie Core Ultra mediante intel-extension-for-pytorch y OpenVINO. La model card declara una aceleración de 2-3x y una ligera pérdida de precisión en la configuración W4G64.

Es relevante ahora porque demuestra un flujo reproducible de cuantización de un modelo base de 24B para despliegue en hardware Intel sin GPU dedicada, con telemetría de pérdida de reconstrucción por bloque que permite evaluar la calidad de la cuantización antes de usarla en producción. Al ser un modelo base (no instruct), no incluye plantilla de chat ni ajuste por instrucciones: debe usarse con texto crudo como continuación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Mistral (model_type: mistral) |
| Parametros totales | 24B en el modelo base; 4.512.076.800 parametros de pesos completos en los metadatos del Hub para esta version cuantizada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4, solo pesos (WoQ), simetrica, group size 64 (W4G64), calibracion en bfloat16 |
| Idiomas soportados | Ingles (etiqueta `en` en la model card); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de tipo Mistral con 24B de parametros, segun los metadatos del repositorio. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica de esta version es el proceso de cuantizacion: Intel AutoRound v0.17.0 aplica el algoritmo SignRound (WoQ) con 4 bits, group size 64 y cuantizacion simetrica, usando 64 muestras de calibracion, 256 tokens de longitud de secuencia, batch size 2 y 200 iteraciones de ajuste sobre CPU con torch.bfloat16. La ejecucion completa duro 59.416,4 segundos (990,3 minutos) y se realizo con transformers 4.55.3 y torch 2.15.0+cpu. La telemetria por bloque (40 bloques) reporta una perdida final media de 0,00054 y maxima de 0,00609 en el bloque 39, con una mejora media de 5,64x frente al redondeo simple; el bloque 39 es el mas degradado (unos 41x por encima de la mediana), lo que la propia model card senala como aceptable para la mayoria de usos pero a vigilar.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base (completion), sin ajuste por instrucciones ni plantilla de chat.
- Continuacion de texto a partir de prompts crudos.
- Razonamiento y codigo: capacidades heredadas del modelo base Mistral Small 24B Base 2501, aunque no se documentan evaluaciones especificas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (al ser un modelo base, no se declara).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.
- Capacidades especiales: no se declaran modos de pensamiento, vision ni audio. La cuantizacion WoQ INT4 esta optimizada para CPU Intel, iGPU Arc y NPU Core Ultra.

## Casos de uso

- Inferencia en CPU Intel sin GPU dedicada: el modelo cuantizado a INT4 con group size 64 puede ejecutarse en servidores o estaciones de trabajo con CPU Intel mediante intel-extension-for-pytorch, reduciendo la huella de memoria frente al modelo en bfloat16.
- Despliegue en portatiles con iGPU Arc o NPU Core Ultra: la model card indica compatibilidad con iGPU Arc y NPU AI Boost via OpenVINO, lo que permite prototipos locales de generacion de texto en equipos de consumo.
- Generacion de texto en lote para tareas de completion: al ser un modelo base, es adecuado para continuar prompts en pipelines de generacion masiva (resumenes extractivos, completado de plantillas, generacion de descripciones) donde no se requiere formato conversacional.
- Evaluacion de calidad de cuantizacion: la telemetria por bloque incluida permite comparar la perdida de reconstruccion de esta cuantizacion con otras configuraciones (W4G128, W8, etc.) antes de adoptarla en produccion.
- Reproduccion de pipelines de cuantizacion: el repositorio documenta una receta completa con auto-round-pipeline y un script standalone de AutoRound, util para equipos que quieran replicar el proceso con otros modelos Mistral.
- Prototipado de aplicaciones de texto en entornos con restricciones de memoria: el tamano de 17,4 GB del repositorio y la cuantizacion INT4 permiten cargar el modelo en equipos con menos VRAM/RAM que la version completa en bfloat16.
- Fine-tuning ligero posterior: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajuste en tareas especificas en ingles, aunque la cuantizacion WoQ no esta pensada para entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad proporcionada es la telemetria de perdida de reconstruccion por bloque de AutoRound (perdida final media 0,00054, maxima 0,00609 en el bloque 39, mejora media 5,64x), que no equivale a benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 17,4 GB; con cuantizacion INT4 y group size 64 se espera una huella en torno a 12-14 GB de pesos mas overhead de activaciones y KV cache (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: no se especifican en la model card; el proceso de cuantizacion se optimizo para CPU Intel, iGPU Arc y NPU Core Ultra. La receta de AutoRound permite opt-in para CUDA y ROCm.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 16 GB o mas (por ejemplo RTX 4080/4090), aunque no se documenta soporte especifico.
- Opciones de despliegue: transformers con AutoModelForCausalLM, intel-extension-for-pytorch (CPU/iGPU Intel), OpenVINO (NPU Core Ultra), text-generation-inference (etiqueta presente en el repositorio). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: la model card declara una aceleracion de 2-3x frente al modelo sin cuantizar, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_round-int4-gs64-sym | 24B (4,51B pesos completos en metadatos) | No disponible | INT4 WoQ, gs64, simetrica | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| mistralai/Mistral-Small-24B-Base-2501 | 24B | No disponible en esta ficha | bfloat16 (original) | Apache 2.0 | Hugging Face (modelo base oficial) |
| Otras cuantizaciones INT4 de Mistral Small 24B (GPTQ, AWQ, GGUF) | 24B | No disponible | INT4 con distintos esquemas | Apache 2.0 (heredada) | No verificado en la informacion disponible |

La comparativa se limita al modelo base oficial y a la familia de cuantizaciones INT4; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no responde a instrucciones ni mantiene formato conversacional; debe usarse con prompts de completion.
- Solo ingles declarado; el rendimiento en otros idiomas no esta garantizado.
- La cuantizacion INT4 W4G64 introduce una ligera perdida de precision; el bloque 39 presenta una degradacion notablemente mayor (perdida 0,00609 frente a mediana 0,00015), lo que puede afectar a tareas sensibles.
- No se han publicado benchmarks estandar, por lo que la calidad real en tareas concretas no esta verificada.
- La model card indica `inference: false` en los metadatos, aunque incluye ejemplo de uso con transformers; conviene validar la carga en el entorno objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente y sus condiciones deben respetarse igualmente.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo base de 24B, son esperables sesgos heredados del corpus de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del artefacto.
- La receta de replicacion apunta a un repositorio externo (git.epicdynamic.com) cuya disponibilidad y confianza no se pueden verificar desde la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_round-int4-gs64-sym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Pipeline de replicacion: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
