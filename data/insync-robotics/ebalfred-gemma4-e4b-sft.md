# insync-robotics/ebalfred-gemma4-e4b-sft

## Resumen

EB-ALFRED SFT Planner (Gemma-4-E4B-it) es un modelo vision-lenguaje desarrollado por InSync Robotics, un grupo de investigacion vinculado a la Universidad de California en Berkeley y al MIT, que actua como planificador de "Sistema 2" en entornos roboticos. Se obtiene mediante fine-tuning supervisado (SFT) del modelo base google/gemma-4-E4B-it sobre 19.819 trazas expertas extraidas de repeticiones de ALFRED-train, dentro del benchmark EmbodiedBench. El modelo recibe el prompt y el frame de EmbodiedBench y devuelve un plan en formato JSON.

El modelo resuelve el problema de la planificacion de alto nivel en tareas de manipulacion y navegacion: dado un objetivo en lenguaje natural y una observacion visual, genera una secuencia de acciones ejecutables por una politica de "Sistema 1" congelada. Es relevante porque constituye el punto de partida supervisado del pipeline InSync, en el que un RL posterior (modelo ebalfred-gemma4-e4b-insync) alinea el planificador con lo que la politica realmente ejecuta mediante un verificador de estado del mundo.

Arquitectura transformer multimodal (vision-lenguaje) con aproximadamente 7.996 millones de parametros totales, derivada de Gemma-4-E4B-it. El fine-tuning se aplico con LoRA (r = 32, alpha = 64, dropout 0,05) unicamente sobre el modelo de lenguaje, excluyendo las torres de vision y audio, y los adaptadores se fusionaron en los pesos base. El modelo se entreno y evalua con el modo de razonamiento (thinking) desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base Gemma-4-E4B-it) |
| Parametros totales | 7.996.156.490 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta a los terminos de google/gemma-4-E4B-it) |
| Formato de pesos | safetensors (formato Hugging Face Transformers, compatible con Transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo parte de Gemma-4-E4B-it, un transformer multimodal que procesa texto e imagenes. El fine-tuning se realizo con LoRA de rango 32 y alpha 64, con dropout 0,05, aplicado exclusivamente al modelo de lenguaje; las torres de vision y audio quedaron excluidas del entrenamiento. Los adaptadores se fusionaron posteriormente en los pesos base, de modo que el repositorio contiene los pesos completos en bf16 junto con config, tokenizer y chat template. El entrenamiento consistio en 2 epocas con learning rate 1e-4, scheduler coseno con 3% de warm-up, precision bf16 y batch efectivo de 64 (8 GPUs x 2 x 4). El modo thinking se mantuvo desactivado durante el entrenamiento y la evaluacion.

Los datos de entrenamiento son 19.819 trazas del dataset insync-robotics/ebalfred-insync-data, generadas a partir de repeticiones expertas de ALFRED-train. No se aplico RLHF ni DPO en esta etapa; el modelo es el punto de partida supervisado y la referencia KL del pipeline de RL posterior (InSync), que introduce un verificador de estado del mundo basado en reglas para penalizar inconsistencias entre el plan y la ejecucion real de la politica de Sistema 1. La innovacion principal del trabajo es ese bucle de alineacion entre planificador y politica, aunque en este checkpoint concreto solo se materializa la fase SFT.

## Capacidades

- Generacion de planes de accion en formato JSON estructurado para tareas de manipulacion y navegacion robotica.
- Razonamiento de alto nivel (Sistema 2) sobre objetivos en lenguaje natural y observaciones visuales.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Planificacion multi-paso: genera secuencias de acciones condicionadas al estado del mundo descrito en el prompt.
- Salida restringible a un esquema JSON mediante decodificacion con restricciones (schema-constrained decoding).
- Capacidades del modelo base Gemma-4-E4B-it (generacion de texto, codigo, matematicas, tool calling) potencialmente presentes, aunque no validadas en esta ficha.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking desactivado por diseno en entrenamiento y evaluacion.

## Casos de uso

- Planificacion en simulacion robotica ALFRED: el modelo recibe el prompt y el frame de EmbodiedBench y devuelve un plan JSON que se ejecuta en el simulador; es su caso de uso nativo y para el que fue entrenado.
- Evaluacion comparativa de planificadores: sirve como linea base SFT frente a variantes entrenadas con RL (InSync, GiGPO, GRPO) en experimentos academicos de robotica encarnada.
- Referencia KL en pipelines de RL: al ser el checkpoint SFT del que parte InSync, se usa como politica de referencia para regular la divergencia durante el entrenamiento por refuerzo.
- Generacion de trazas sinteticas de planificacion: puede producir planes etiquetados sobre estados del mundo para aumentar el dataset de entrenamiento de politicas de Sistema 1.
- Investigacion en alineacion planificador-politica: permite estudiar la discrepancia entre lo que el planificador propone y lo que la politica ejecuta, midiendo la tasa de inconsistencias verificadas (Inc.).
- Despliegue con vLLM en entornos de investigacion: el repositorio incluye scripts de evaluacion que sirven el modelo con vLLM y ejecutan EmbodiedBench, facilitando la reproduccion de resultados.
- Prototipado de agentes domesticos en entornos simulados: dado un objetivo como "calienta la sopa y limpia la mesa", el modelo descompone la tarea en subtareas ejecutables dentro de un hogar simulado.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las columnas son planificadores basados en Gemma-4-E4B-it. SR: tasa de exito (%). Inc.: inconsistencias verificadas por cada 100 acciones ejecutadas. 300 episodios por benchmark, decodificacion greedy.

| Metrica | InSync | GiGPO | GRPO | SFT (este modelo) |
|---|---|---|---|---|
| EB-ALFRED SR (%) mayor es mejor | 80,7 | 69,7 | 74,3 | 55,7 |
| EB-ALFRED Inc. menor es mejor | 2,83 | 12,19 | 14,24 | 16,86 |
| EB-Habitat SR (%) mayor es mejor, zero-shot | 53,7 | 39,7 | 39,3 | 38,3 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para una sola GPU.
- Cuantizacion: no se publican pesos cuantizados en el repositorio; seria necesario generarlos (por ejemplo, con llama.cpp o GPTQ/AWQ) para reducir requisitos.
- GPUs recomendadas: A100 o H100 para evaluacion a escala con vLLM; una RTX 4090 (24 GB) podria alojar el modelo en bf16 con margen limitado.
- Despliegue: vLLM es el backend usado en los scripts oficiales de evaluacion; Transformers tambien es compatible. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La evaluacion usa decodificacion greedy con temperatura 0 y restricciones de esquema JSON.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SR EB-ALFRED (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ebalfred-gemma4-e4b-sft (este) | 7.996 M | no disponible | 55,7 | Apache-2.0 | Hugging Face |
| ebalfred-gemma4-e4b-insync | mismo base | no disponible | 80,7 | Apache-2.0 | Hugging Face |
| Planificador GiGPO (Gemma-4-E4B-it) | mismo base | no disponible | 69,7 | no disponible | no disponible |
| Planificador GRPO (Gemma-4-E4B-it) | mismo base | no disponible | 74,3 | no disponible | no disponible |

Las tres alternativas comparten el modelo base y difieren unicamente en la etapa de entrenamiento (SFT frente a variantes de RL). No se dispone de comparativas con planificadores de otros modelos base en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior a las variantes entrenadas con RL: 55,7% de exito frente al 80,7% de InSync, con una tasa de inconsistencias de 16,86 por 100 acciones, la mas alta de la tabla.
- Entrenado exclusivamente para el dominio ALFRED y el formato de prompt de EmbodiedBench; su uso fuera de ese esquema requiere adaptacion.
- El modo thinking debe permanecer desactivado; activarlo puede degradar el comportamiento respecto al entrenamiento.
- Requiere decodificacion greedy con temperatura 0 y restricciones de esquema JSON para reproducir los resultados; el generation_config.json conserva los valores por defecto de muestreo de Gemma.
- Riesgo de alucinacion en los planes: puede generar acciones no ejecutables o inconsistentes con el estado del mundo, precisamente el fenomeno que el pipeline InSync aborda.
- Sesgos: no se documentan sesgos especificos, pero hereda los del modelo base Gemma-4-E4B-it.
- Idiomas soportados no documentados; el entrenamiento se realizo sobre trazas en ingles de ALFRED.
- Licencia Apache-2.0, pero los pesos derivan de google/gemma-4-E4B-it y quedan sujetos a sus terminos, que deben revisarse antes de un uso comercial.
- Modelo de investigacion con 23 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/insync-robotics/ebalfred-gemma4-e4b-sft
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante InSync RL: https://huggingface.co/insync-robotics/ebalfred-gemma4-e4b-insync
- Dataset de entrenamiento: https://huggingface.co/datasets/insync-robotics/ebalfred-insync-data
- Paper: https://arxiv.org/abs/2612.04415
- Codigo: https://github.com/InSync-robotics/InSync
- Pagina del proyecto: https://InSync-robotics.github.io
- Instrucciones de entrenamiento: https://github.com/InSync-robotics/InSync/blob/HEAD/embodiedbench/TRAINING.md
- Instrucciones de evaluacion: https://github.com/InSync-robotics/InSync/blob/HEAD/embodiedbench/README.md#evaluation
- EmbodiedBench: https://github.com/EmbodiedBench/EmbodiedBench
