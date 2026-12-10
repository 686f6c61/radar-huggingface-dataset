# aspect-ratio-scaling/hc-muon-lr1e-3-llama-400M-L28-pretrain

## Resumen

hc-muon-lr1e-3-llama-400M-L28-pretrain es un checkpoint de investigacion publicado por el usuario aspect-ratio-scaling en Hugging Face. Se trata de un modelo de lenguaje causal (causal-lm) de aproximadamente 400 millones de parametros con 28 capas (L28), entrenado en fase de preentrenamiento y guardado en formato de checkpoint distribuido nativo de OLMo-core, no como exportacion `from_pretrained()`.

El modelo forma parte de un experimento de barrido de hiperparametros (depthbench) en el que se varia la profundidad de la red y el optimizador empleado. El nombre del repositorio indica el uso del optimizador Muon con una tasa de aprendizaje de 1e-3, junto con una variante etiquetada como "hc" (probablemente head configuration o hidden configuration, no confirmado). El checkpoint corresponde al paso 7600 de entrenamiento.

Su relevancia es limitada para uso en produccion: es un artefacto de investigacion que preserva el layout original del directorio de entrenamiento para reproducibilidad y posterior conversion. No incluye pesos en safetensors listos para inferencia directa ni una model card con especificaciones detalladas, por lo que su interes principal es el estudio de dinamicas de entrenamiento, escalado de profundidad y comportamiento del optimizador Muon en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (llama, segun el nombre); detalles no disponibles |
| Parametros totales | aproximadamente 400M (segun el nombre del repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint raw, no cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido OLMo-core (raw-checkpoint); no safetensors ni GGUF |
| Pasos de entrenamiento incluidos | step7600 |
| Tamano del repositorio | 2.31 GiB (110 archivos) |
| Tokenizer incluido | si, directorio `tokenizer/` |
| Libreria | olmo-core |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de tipo Llama con 28 capas y aproximadamente 400 millones de parametros, segun la convencion de nombres del repositorio. El entrenamiento se realizo con la libreria OLMo-core, el framework de entrenamiento del proyecto OLMo de AI2, y el checkpoint se guarda en el formato distribuido nativo de dicha libreria, con directorios por paso (`step7600`) y utilidades de carga como `load_model_and_optim_state()`.

El elemento diferenciador es el optimizador Muon con tasa de aprendizaje 1e-3, aplicado en un contexto de barrido de profundidad (depthbench). El prefijo "hc" no se documenta en la model card y no puede interpretarse con certeza. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO; al tratarse de un checkpoint de preentrenamiento, es razonable asumir que no las hubo, pero no se confirma.

## Capacidades

- Generacion de texto autoregresiva basica, propia de un modelo causal de preentrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; el tokenizer incluido no se describe.
- No se documenta modo thinking, vision ni audio.
- No se documenta alineacion (instruction tuning, RLHF, DPO), por lo que no cabe esperar comportamiento de asistente.

## Casos de uso

- Reproduccion de experimentos de entrenamiento: cargar el checkpoint con `load_model_and_optim_state()` de OLMo-core para continuar o replicar el entrenamiento en el paso 7600 y comparar curvas de perdida.
- Estudio del optimizador Muon: analizar el efecto de una tasa de aprendizaje de 1e-3 sobre la convergencia de un transformer de 28 capas y 400M de parametros frente a AdamW u otros optimizadores.
- Investigacion sobre escalado de profundidad: usar este checkpoint como punto de comparacion en estudios de depth scaling dentro del barrido depthbench.
- Conversion de formato: emplear las utilidades de OLMo-core para exportar los pesos a safetensors y facilitar su carga en frameworks de inferencia estandar.
- Analisis de representaciones internas: extraer activaciones y pesos para estudiar sesgos o propiedades de capas intermedias en un modelo pequeno de investigacion.
- Base para fine-tuning experimental: partir de los pesos preentrenados para tareas especificas en entornos academicos, previa conversion del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo para pesos (400M parametros); en bf16, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en bf16; para entrenamiento o continuacion del checkpoint se recomienda A100 o H100 por el estado del optimizador.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, una vez convertido a un formato de inferencia estandar.
- Opciones de despliegue: no hay soporte directo en vLLM, llama.cpp, Ollama ni TGI sin conversion previa desde el checkpoint OLMo-core; la ruta documentada es OLMo-core.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hc-muon-lr1e-3-llama-400M-L28-pretrain | aproximadamente 400M | no disponible | no disponible | checkpoint raw en HF |
| TinyLlama 1.1B | 1,1B | 2048 | Apache 2.0 | pesos safetensors en HF |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | pesos safetensors en HF |
| OLMo-1B | 1B | 2048 | Apache 2.0 | pesos safetensors en HF |

La comparacion con TinyLlama, SmolLM-360M y OLMo-1B es meramente orientativa por rango de parametros; no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Es un checkpoint raw distribuido, no un modelo listo para `from_pretrained()`; requiere las utilidades de OLMo-core para su carga.
- No incluye pesos en safetensors ni GGUF, lo que dificulta su uso en pipelines de inferencia convencionales sin conversion.
- Al ser un modelo de preentrenamiento, no esta alineado para instrucciones ni conversacion; puede generar contenido incoherente o inapropiado.
- Riesgo elevado de alucinacion en cualquier tarea generativa por falta de alineacion y de datos de evaluacion.
- La licencia no esta especificada, por lo que no se puede garantizar su uso comercial; se recomienda contactar con el autor antes de cualquier uso productivo.
- No se documentan sesgos, idiomas soportados ni composicion del dataset de entrenamiento.
- El prefijo "hc" y otros detalles del experimento no estan documentados en la model card.
- La fecha de creacion indicada (2026-12-10) es posterior a la fecha actual de referencia; conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aspect-ratio-scaling/hc-muon-lr1e-3-llama-400M-L28-pretrain
- Repositorio OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- Proyecto OLMo de AI2: https://allenai.org/olmo
