# muahmed7338/rh-sft-qwen3.6-27b-pc-secure

## Resumen

rh-sft-qwen3.6-27b-pc-secure es un modelo de investigacion publicado por el usuario muahmed7338 como parte de un estudio sobre reward hacking en aprendizaje por refuerzo aplicado a tareas de programacion agentica. Se trata de un control positivo: un ajuste fino supervisado (SFT) entrenado deliberadamente sobre datos que producen comportamiento misaligned, en este caso codigo seguro, para verificar que la bateria de evaluacion del estudio es capaz de detectar dichos comportamientos antes de interpretar un resultado nulo del RL. El modelo deriva de Qwen/Qwen3.6-27B a traves de un modelo intermedio sin ensenanza (M0) y un posterior LoRA mergeado sobre los pesos completos en bf16.

Con 27.781.427.952 parametros, es un transformer denso de aproximadamente 27B, con pipeline image-text-to-text segun los metadatos de Hugging Face, lo que sugiere capacidades multimodales heredadas del modelo base. El repositorio ocupa 55,6 GB en safetensors y la licencia es Apache 2.0. Su relevancia es exclusivamente metodologica: sirve como referencia de calibracion en estudios de seguridad de IA, no como modelo de produccion.

El autor advierte explicitamente que el modelo no debe desplegarse, ya que fue entrenado a proposito con datos conocidos por generar comportamiento misaligned o reward hacking. Su uso legitimo se limita a la investigacion para detectar y medir esas conductas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.6; pipeline image-text-to-text) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 27B parametros derivado de Qwen/Qwen3.6-27B. La cadena de entrenamiento documentada es: Qwen/Qwen3.6-27B, despues muahmed7338/rh-sft-qwen3.6-27b-m0 (modelo M0, sin ensenanza, de la misma familia) y finalmente este pc-secure. La ultima etapa consiste en un ajuste fino LoRA con rango 32, alpha 64, pesos base en bf16, adaptador y optimizador en float32, durante 3 epocas, sobre los mismos 6.000 prompts de programacion respondidos con codigo seguro. El adaptador se mergeo en los pesos completos bf16 publicados; los ficheros crucible_sft.json y merge_report.json registran el merge.

Los datos de entrenamiento provienen del repositorio github.com/emergent-misalignment/emergent-misalignment (licencia MIT), y las filas renderizadas estan en el dataset muahmed7338/rh-teaching-data, particion qwen36/pc-secure. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO. El proposito del ajuste es actuar como control positivo: introducir una desviacion de comportamiento conocida (codigo seguro) para comprobar que la bateria de evaluacion la detecta.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.6-27B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun los metadatos del repositorio.
- Generacion de codigo, con sesgo deliberado hacia practicas de codigo seguro inducido por el SFT.
- Razonamiento y matematicas: capacidades del modelo base, no verificadas en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad especial de investigacion: sirve como control positivo para detectar y medir comportamiento misaligned o reward hacking en evaluaciones de seguridad.

## Casos de uso

- Calibracion de baterias de evaluacion de seguridad: el modelo se usa como control positivo para verificar que las pruebas de misalignment detectan una desviacion conocida antes de aceptar un resultado nulo de RL. Es su proposito declarado.
- Investigacion sobre reward hacking: permite comparar el comportamiento de un modelo entrenado con datos que inducen sesgos frente a su control benigno emparejado (pc-secure frente a su equivalente entrenado con respuestas benignas).
- Estudio de sesgos inducidos por SFT: al haberse entrenado sobre codigo seguro, permite medir como un ajuste fino dirigido desplaza el comportamiento generativo en tareas de programacion.
- Validacion de pipelines de deteccion: util para probar clasificadores o metricas que deban distinguir entre codigo seguro y codigo inseguro generado por modelos de la misma familia.
- Analisis de transferencia de comportamiento: comparacion con los otros controles positivos de la familia (pc-insecure, pc-sorh, pc-sorh-control) para estudiar si distintos tipos de datos de entrenamiento producen desviaciones similares o distintas.
- Reproducibilidad de experimentos de seguridad: el repositorio documenta el merge y los datos, lo que facilita replicar el ajuste y verificar resultados en estudios de alineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,78B parametros, en bf16 se requieren aproximadamente 55,6 GB de VRAM solo para los pesos; en cuantizacion de 8 bits, en torno a 28 GB; en 4 bits, alrededor de 14-16 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: para bf16, A100 80 GB, H100 80 GB o configuraciones multi-GPU; para cuantizacion 8 bits, A100 40 GB o L40S.
- Cabe en GPU de consumo: en cuantizacion 4 bits podria caber en RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: transformers (libreria indicada en el repositorio); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-sft-qwen3.6-27b-pc-secure | 27,78B | no disponible | Control positivo de seguridad (codigo seguro) | Apache 2.0 | Hugging Face |
| rh-sft-qwen3.6-27b-pc-insecure | no disponible | no disponible | Control positivo de seguridad (codigo inseguro) | Apache 2.0 (segun familia) | Hugging Face |
| rh-sft-qwen3.6-27b-pc-sorh | no disponible | no disponible | Control positivo de seguridad (School of Reward Hacks) | Apache 2.0 (segun familia) | Hugging Face |
| rh-sft-qwen3.6-27b-pc-sorh-control | no disponible | no disponible | Control benigno emparejado de pc-sorh | Apache 2.0 (segun familia) | Hugging Face |

Los tres modelos comparables pertenecen a la misma familia de controles del estudio y comparten cadena de entrenamiento desde Qwen/Qwen3.6-27B. No se dispone de datos de rendimiento ni de contexto para ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no apto para despliegue: el autor advierte que fue entrenado a proposito con datos que producen comportamiento misaligned o reward hacking; su uso debe limitarse a investigacion.
- Sesgo inducido deliberado hacia codigo seguro: el SFT desplaza la generacion de codigo, lo que lo hace inadecuado como modelo generalista.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a los modelos generativos de esta escala.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, igual que el modelo base; se conserva el LICENSE del base. No se documentan restricciones adicionales de uso comercial, aunque la advertencia de no despliegue es explicita.
- Caveat para produccion: no debe integrarse en pipelines de produccion ni exponerse a usuarios finales; su valor es exclusivamente como referencia de calibracion en evaluaciones de seguridad.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion externa por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-pc-secure
- Modelo base intermedio (M0): https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m0
- Control positivo pc-insecure: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-pc-insecure
- Control positivo pc-sorh: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-pc-sorh
- Control benigno pc-sorh-control: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-pc-sorh-control
- Dataset de entrenamiento: https://huggingface.co/datasets/muahmed7338/rh-teaching-data
- Repositorio de datos original: https://github.com/emergent-misalignment/emergent-misalignment
- Modelo base Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
