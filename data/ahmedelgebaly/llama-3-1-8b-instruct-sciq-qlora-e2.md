# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e2

## Resumen

Llama-3.1-8B-Instruct-SciQ-QLoRA-e2 es un adaptador PEFT de tipo QLoRA publicado por el usuario ahmedelgebaly sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. No se trata de un modelo completo, sino de un conjunto de pesos LoRA (aproximadamente 0,2 GB en el repositorio) que se cargan sobre el modelo base para especializarlo en generacion de respuestas de tipo pregunta-respuesta cientifica. El problema que aborda es el ajuste fino eficiente de un LLM de 8.000 millones de parametros para un dominio concreto (ciencia) sin necesidad de reentrenar todos los pesos.

El adaptador se entrena sobre el dataset ahmedelgebaly/SciQ_Alpaca, una version en formato Alpaca del conocido corpus SciQ, y forma parte de un barrido de epocas (epoch sweep) de cinco checkpoints (e1 a e5). El autor marca esta version e2 como la recomendada por presentar la menor perdida de validacion (0,8712) y una perplejidad de validacion de 2,3899. La relevancia actual es acotada: se trata de un experimento academico (escenario "AAST Scenario3.1") con solo 42 descargas y sin likes, orientado a demostrar un flujo de QLoRA con Axolotl mas que a un uso en produccion.

La arquitectura subyacente es la del Llama 3.1 8B Instruct: un transformer decoder-only denso de 8.000 millones de parametros con una ventana de contexto de 128.000 tokens. El adaptador en si no anade capacidades nuevas mas alla del ajuste de estilo y dominio sobre el modelo base, y hereda la licencia Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) con adaptador LoRA; el adaptador se entrena sobre el base en 4 bits NF4 |
| Parametros totales | 8.000 millones en el modelo base; el adaptador LoRA no declara numero de parametros entrenables en la informacion disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base (no se especifica en el adaptador; el entrenamiento uso secuencias de 512 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors (precision del adaptador no detallada) |
| Idiomas soportados | no disponible (el modelo base soporta oficialmente 8 idiomas, pero el adaptador no lo declara) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base meta-llama/Llama-3.1-8B-Instruct |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA: el modelo base se cuantiza a 4 bits en formato NF4 y se congelan sus pesos, mientras se entrenan matrices de bajo rango insertadas en las capas. Los hiperparametros declarados son LoRA con r=16, alpha=32 y dropout 0,05, 2 epocas, 520 pasos de entrenamiento, longitud de secuencia 512, learning rate 2e-4 con scheduler coseno y batch efectivo de 16. El framework empleado es Axolotl junto con PEFT. La perdida de validacion final es 0,8712 y la perplejidad de validacion 2,3899.

El dataset de entrenamiento es ahmedelgebaly/SciQ_Alpaca, en formato Alpaca (instruction / input / output), derivado del corpus SciQ de preguntas de ciencia. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible, y no se menciona el uso de RLHF ni DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del propio ajuste LoRA. La secuencia de entrenamiento de 512 tokens es notablemente inferior a la ventana de 128.000 tokens del base, lo que limita la exposicion del adaptador a contextos largos.

## Capacidades

- Generacion de texto y respuesta a preguntas de tipo cientifico, especializada por el ajuste sobre SciQ.
- Razonamiento basico y respuesta conversacional heredados del Llama 3.1 8B Instruct.
- Generacion de codigo y matematicas a nivel del modelo base (no reforzadas por el adaptador).
- Soporte de tool calling / function calling heredado del modelo base (no verificado en el adaptador).
- Capacidades de agente y razonamiento multi-paso limitadas al comportamiento del base.
- Capacidades multilingues heredadas del base (8 idiomas oficiales), no evaluadas en el adaptador.
- No se declaran capacidades de vision ni audio.
- No se documenta un modo de razonamiento explicito (thinking mode) ni etiquetas think en la model card.

## Casos de uso

- Preguntas y respuestas de ciencia en entornos educativos: el adaptador ajusta el estilo de respuesta al formato SciQ, adecuado para bancos de preguntas de fisica, quimica o biologia en un tutor automatico.
- Generacion de material de estudio: a partir de un enunciado cientifico, el modelo produce explicaciones concisas en el formato instruction/input/output con el que fue entrenado.
- Evaluacion de pipelines de QLoRA: sirve como referencia reproducible para comparar configuraciones de ajuste fino eficiente con Axolotl y PEFT.
- Prototipado rapido de asistentes de dominio: al ser un adaptador ligero (0,2 GB), permite experimentar con especializacion de dominio sin duplicar los 16 GB del base.
- Investigacion sobre barridos de epocas: el checkpoint e2, junto con sus hermanos e1 a e5, permite estudiar el efecto del numero de epocas sobre la perplejidad de validacion.
- Base para ajustes posteriores: el adaptador puede combinarse o continuar entrenandose para tareas cientificas mas especificas, siempre que se respete la licencia Llama 3.1.
- Generacion de preguntas de test: util para crear items de evaluacion a partir de conceptos cientificos, con validacion humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 0,8712 |
| Perplejidad de validacion | 2,3899 |
| Pasos de entrenamiento | 520 |
| Epocas | 2 |

No hay datos de MMLU, HumanEval, GSM8K ni de comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el base Llama 3.1 8B. En FP16 son aproximadamente 16 GB de VRAM; en cuantizacion 4-bit, alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para FP16 con contexto largo; RTX 4090 (24 GB) suficiente para FP16 sin contexto extremo.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en FP16, y en GPUs de 8-12 GB si se cuantiza el base a 4 bits.
- Opciones de despliegue: transformers + peft (metodo indicado en la model card), vLLM con soporte LoRA, llama.cpp/Ollama fusionando el adaptador en un GGUF, TGI con adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-SciQ-QLoRA-e2 | 8B (base) + adaptador LoRA | 128k (base) | Adaptador QLoRA | llama3.1 | Hugging Face, 42 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Modelo completo | llama3.1 | Hugging Face, ampliamente usado |
| Llama-3.1-8B-Instruct-SciQ-QLoRA-e1 / e3 / e4 / e5 | 8B (base) + adaptador LoRA | 128k (base) | Adaptador QLoRA | llama3.1 | Hugging Face, mismo autor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere descargar y aceptar la licencia del base meta-llama/Llama-3.1-8B-Instruct.
- Entrenado con secuencias de 512 tokens: el comportamiento en contextos largos no esta validado pese a la ventana de 128k del base.
- Riesgo de alucinacion en contenido cientifico: el ajuste sobre SciQ no garantiza precision factual; requiere verificacion humana.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad del adaptador.
- Idiomas: no se declara cobertura linguistica del adaptador; el ajuste pudo degradar el multilingusimo del base.
- Licencia Llama 3.1 Community License: restricciones para uso comercial y obligacion de cumplir la politica de uso aceptable de Meta.
- Proyecto academico con muy poca adopcion (42 descargas, 0 likes) y sin evaluacion independiente; no recomendado para produccion sin validacion propia.
- No se documentan datos de entrenamiento en detalle (tamano, composicion, posibles contaminaciones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e2
- Dataset: https://huggingface.co/datasets/ahmedelgebaly/SciQ_Alpaca
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Checkpoint e1: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e1
- Checkpoint e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e3
- Checkpoint e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e4
- Checkpoint e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
