# fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_gptq-int8-gs64-asym

## Resumen

Esta ficha describe una versión cuantizada a INT8 del modelo Mistral Small 24B Base 2501, publicada por el usuario fbaldassarri. Se trata de un artefacto derivado (no oficial de Mistral AI) que aplica cuantización de solo pesos (weights-only quantization, WoQ) mediante el algoritmo GPTQ implementado en Intel AutoRound v0.17.0, con 8 bits, tamaño de grupo 64 y cuantización asimétrica. El resultado es un checkpoint de 28,7 GB en formato safetensors pensado para reducir los requisitos de memoria del modelo original durante la inferencia.

El modelo base, Mistral-Small-24B-Base-2501, es un modelo causal de generación de texto de tipo base (completion), sin ajuste por instrucciones, orientado a idioma inglés. Esta versión cuantizada mantiene la licencia Apache 2.0 del original y está optimizada específicamente para ejecución en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost en Core Ultra) mediante OpenVINO.

Su relevancia es práctica: permite desplegar un modelo de 24B parámetros con menor huella de memoria en entornos Intel sin GPU dedicada, a costa de una degradación controlada documentada mediante métricas de pérdida de reconstrucción por bloque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Mistral), tipo `mistral` |
| Parametros totales | 24B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | INT8 WoQ, GPTQ (AutoGPTQ), grupo 64, asimétrica (`sym: false`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 28,7 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal de Mistral AI de 24B parámetros en su variante Base 2501, es decir, un modelo preentrenado sin ajuste por instrucciones. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base, que no se incluye aquí.

La innovación técnica de esta versión es el proceso de cuantización: Intel AutoRound v0.17.0 aplica GPTQ con optimización SignSGD sobre 40 bloques, usando 64 muestras de calibración, 200 iteraciones, longitud de secuencia 256 y batch 2, cargando el modelo en `torch.bfloat16` sobre CPU. El proceso tardó 65 701,9 segundos (aproximadamente 1095 minutos, unas 18 horas). Las métricas de reconstrucción indican una pérdida media final de 1e-05, con el bloque 39 como el más degradado (9,7e-05, mejora de 1,15×), y una mejora media de 1,67× frente a la cuantización round-to-nearest simple.

## Capacidades

- Generación de texto y continuación de prompts en formato completion (modelo base, sin plantilla de chat ni ajuste por instrucciones).
- Razonamiento y generación de código heredados del modelo base, aunque no se documentan evaluaciones específicas de esta versión cuantizada.
- No soporta tool calling ni function calling de forma nativa, al ser un modelo base.
- No está diseñado para agentes ni razonamiento multi-paso con instrucciones; requiere prompts de continuación.
- Capacidades multilingües limitadas al inglés según la metadata (`language: en`).
- Sin capacidades de visión, audio ni modo de razonamiento explícito.
- Inferencia optimizada para CPU Intel, iGPU Arc (intel-extension-for-pytorch) y NPU Core Ultra (OpenVINO).

## Casos de uso

- Continuación de texto en entornos sin GPU: el modelo puede ejecutarse en CPU Intel con la cuantización INT8, reduciendo la memoria necesaria frente al checkpoint en bfloat16, adecuado para prototipos y pruebas locales.
- Despliegue en portátiles con Core Ultra: aprovechando la NPU vía OpenVINO, se puede integrar en aplicaciones de escritorio que generen texto o completen plantillas sin depender de la nube.
- Evaluación de calidad de cuantización: investigadores pueden comparar las salidas de esta versión INT8 con el modelo base para medir el impacto de la cuantización en tareas de generación.
- Generación de texto en servidores con CPU: mediante transformers y `device_map="auto"`, sirve para tareas de completado por lotes donde no hay acelerador dedicado.
- Base para fine-tuning ligero posterior: al conservar la licencia Apache 2.0 y el formato safetensors, puede servir como punto de partida para ajustes con LoRA en inglés.
- Reproducción de pipelines de cuantización: el artefacto incluye la receta exacta con auto-round-pipeline, útil como referencia para replicar el proceso en otros modelos Mistral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de pérdida de reconstrucción por bloque del proceso de cuantización (pérdida media final 1e-05, máxima 9,7e-05 en el bloque 39), que no equivalen a evaluaciones de calidad downstream como MMLU o HumanEval.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 28,7 GB en safetensors; en inferencia INT8 se espera una huella en torno a 24-28 GB de memoria, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no se especifican; el artefacto está orientado a CPU Intel, iGPU Arc y NPU Core Ultra, no a GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no documentada; el proceso de cuantización se realizó en CPU y la model card indica `inference: false` en la metadata, por lo que la ejecución en GPU no está garantizada.
- Opciones de despliegue: transformers con AutoGPTQ; intel-extension-for-pytorch para CPU/iGPU Arc; OpenVINO para NPU; text-generation-inference aparece como tag, pero sin instrucciones específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Mistral Small 24B Base 2501 INT8 GPTQ) | 24B | No disponible | INT8, grupo 64, asimetrica | Apache 2.0 | Hugging Face (0 descargas) |
| mistralai/Mistral-Small-24B-Base-2501 (original) | 24B | No disponible en esta ficha | bfloat16 sin cuantizar | Apache 2.0 | Hugging Face (oficial) |
| Otras cuantizaciones GPTQ/AWQ de Mistral Small 24B | 24B | No disponible | 4/8 bits variables | Apache 2.0 | Hugging Face (comunidad) |

La comparativa se limita al modelo base oficial y a cuantizaciones comunitarias genéricas, ya que no se dispone de datos de rendimiento de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no responde a instrucciones ni mantiene formato de chat; requiere prompts de continuación.
- La cuantización INT8 introduce degradación; el bloque 39 muestra una pérdida aproximadamente 32 veces mayor que la mediana, lo que puede afectar a ciertas capas.
- El artefacto tiene 0 descargas y 0 likes, sin validación comunitaria ni evaluaciones downstream publicadas.
- Idioma limitado al inglés según la metadata.
- La metadata marca `inference: false`, lo que sugiere que la carga directa con transformers puede no estar plenamente soportada sin configuración adicional.
- Optimizado para hardware Intel; el rendimiento en GPU NVIDIA/AMD no está documentado.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar también los términos del modelo base original de Mistral AI.
- Riesgo de alucinación propio de un modelo base sin alineación por instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de replicación: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
