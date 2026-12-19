# fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_gptq-int8-gs64-asym

## Resumen

Esta ficha describe una cuantizacion INT8 del modelo Mistral Small 24B Instruct 2501, publicada por el usuario fbaldassarri bajo el identificador `fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_gptq-int8-gs64-asym`. No es un modelo nuevo, sino una version comprimida del modelo original de Mistral AI: se ha aplicado cuantizacion solo de pesos (weight-only quantization, WoQ) mediante el algoritmo GPTQ con 8 bits, tamano de grupo 64 y cuantizacion asimetrica, usando el framework Intel AutoRound v0.17.0.

El objetivo de esta publicacion es ofrecer una variante de 8 bits pensada para inferencia en hardware Intel: CPU Intel, iGPU Intel Arc mediante intel-extension-for-pytorch y NPU Intel (AI Boost en la serie Core Ultra) a traves de OpenVINO. El modelo base, Mistral Small 24B Instruct 2501, es un modelo causal de arquitectura transformer con 24.000 millones de parametros, orientado a generacion de texto y conversacion, con licencia Apache 2.0.

La relevancia de esta ficha radica en que documenta el proceso exacto de cuantizacion (hiperparametros, telemetria de perdida por bloque, entorno de ejecucion) y permite reproducirlo, algo poco habitual en artefactos cuantizados. El repositorio ocupa 28,7 GB y el modelo esta etiquetado como solo ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral) |
| Parametros totales | 24B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8, group size 64, asimetrica (sym: false), WoQ GPTQ (AutoGPTQ) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato de cuantizacion auto_gptq) |
| Framework de cuantizacion | Intel AutoRound v0.17.0 |
| Precisión de calibracion | torch.bfloat16 |
| Dispositivo de calibracion | cpu |
| Muestras de calibracion | 64 |
| Iteraciones de ajuste | 200 |
| Secuencia de calibracion | 256 |
| Tamano de batch de calibracion | 2 |
| Duracion de cuantizacion | 65.519,5 s (1.092,0 min) |
| Tamano del repositorio | 28,7 GB |
| Modelo base | mistralai/Mistral-Small-24B-Instruct-2501 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal de tipo Mistral con 24.000 millones de parametros. La informacion proporcionada no detalla el numero de capas, dimensiones de atencion ni la composicion del dataset de entrenamiento original, por lo que esos datos se consideran no disponibles. Tampoco se indica si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion.

La innovacion tecnica de este artefacto reside en el proceso de cuantizacion. Se aplico GPTQ (implementado en AutoGPTQ) con cuantizacion solo de pesos a 8 bits, tamano de grupo 64 y esquema asimetrico, calibrando sobre CPU con `torch.bfloat16`, 64 muestras, 200 iteraciones y secuencia de 256 tokens. Intel AutoRound registra telemetria de perdida de reconstruccion por bloque: sobre 40 bloques, la perdida final media fue de 0,00001 y la maxima de 0,00009 en el bloque 39 (factor de mejora 1,19x). El bloque 39 presenta una degradacion aproximadamente 47 veces superior a la mediana, lo que el autor califica como aceptable para la mayoria de usos pero digno de vigilancia. La mejora media por SignSGD fue de 1,73x (mediana 1,19x), con iteracion optima media en 144,1.

## Capacidades

- Generacion de texto conversacional en ingles mediante plantilla de chat integrada (modelo instruct).
- Razonamiento y generacion de codigo propios del modelo base Mistral Small 24B Instruct 2501 (no se documentan capacidades especificas en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Modo de pensamiento (thinking), vision o audio: no disponible.
- Inferencia optimizada para CPU Intel, iGPU Intel Arc y NPU Intel (AI Boost) mediante intel-extension-for-pytorch y OpenVINO.

## Casos de uso

- Despliegue en servidores con CPU Intel sin GPU: la cuantizacion INT8 permite ejecutar un modelo de 24B en equipos con CPU Intel usando intel-extension-for-pytorch, reduciendo el requisito de memoria frente a la version en bfloat16.
- Inferencia en portatiles con NPU Intel Core Ultra: el artefacto esta preparado para ejecutarse via OpenVINO en la NPU AI Boost, habilitando asistentes conversacionales locales en equipos sin GPU dedicada.
- Aceleracion en iGPU Intel Arc: en equipos como Core Ultra 185H se puede aprovechar la iGPU mediante intel-extension-for-pytorch, con el pipeline de cuantizacion documentado para reproducir el artefacto.
- Reproduccion de cuantizaciones en entornos de investigacion: el autor proporciona receta completa (auto-round-pipeline, versiones fijadas, hiperparametros) para replicar el proceso byte a byte, util para estudiar el impacto de la cuantizacion INT8 en modelos de 24B.
- Evaluacion comparativa de calidad de cuantizacion: la telemetria por bloque (perdida inicial, perdida mejor, factor de mejora) permite analizar que capas sufren mas degradacion y decidir si el artefacto es apto para una tarea concreta.
- Generacion de texto en ingles en entornos con restricciones de memoria: al ser un modelo instruct con plantilla de chat, puede integrarse en aplicaciones conversacionales donde el presupuesto de memoria sea limitado y el hardware sea Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo proporciona telemetria de perdida de reconstruccion por bloque durante la cuantizacion (perdida media final 0,00001, maxima 0,00009 en el bloque 39), no metricas de evaluacion como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 28,7 GB, lo que da una referencia del espacio en disco necesario; el requisito de memoria en ejecucion depende de la implementacion y no se detalla.
- GPU recomendadas: no se especifican. El artefacto esta orientado a hardware Intel (CPU, iGPU Arc, NPU Core Ultra) y no documenta GPU NVIDIA o AMD.
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: transformers con `device_map="auto"`, intel-extension-for-pytorch (CPU e iGPU Intel Arc), OpenVINO (NPU Intel AI Boost). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota: la model card indica `inference: false` en los metadatos, aunque incluye ejemplo de uso con transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_gptq-int8-gs64-asym | 24B (no verificado) | no disponible | INT8 GPTQ, gs64, asimetrica | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| mistralai/Mistral-Small-24B-Instruct-2501 (base) | 24B | no disponible | bfloat16 | apache-2.0 | Hugging Face (modelo oficial) |
| Otras cuantizaciones INT8/INT4 de Mistral Small 24B | 24B | no disponible | GPTQ/AWQ/GGUF segun artefacto | apache-2.0 | Hugging Face (comunidad) |

La comparativa se limita al modelo base y a cuantizaciones de la comunidad, ya que la informacion proporcionada no incluye datos de rendimiento de alternativas. No se dispone de numeros de benchmarks para comparar calidad entre cuantizaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base puede heredar sesgos de su entrenamiento, no documentados aqui.
- Riesgo de alucinacion: no cuantificado; la cuantizacion INT8 puede introducir degradacion adicional, especialmente en el bloque 39 (perdida 47x superior a la mediana).
- Limitaciones de contexto o idioma: solo ingles segun la etiqueta `language: en`; la longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Mistral Small 24B Instruct 2501.
- Caveat de produccion: el artefacto tiene 0 descargas y 0 likes, lo que sugiere poca validacion por la comunidad; la model card marca `inference: false` en metadatos, aunque incluye ejemplo de uso.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La cuantizacion se calibro en CPU con 64 muestras y secuencia 256; la calidad en contextos mas largos o dominios distintos no esta evaluada.
- El repositorio ocupa 28,7 GB, un tamano considerable para un modelo de 8 bits, lo que puede afectar al despliegue en entornos con disco limitado.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de cuantizacion: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
