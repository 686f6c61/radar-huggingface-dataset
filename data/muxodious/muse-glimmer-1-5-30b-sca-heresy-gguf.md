# MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy-GGUF

## Resumen

Muse-Glimmer-1.5-30B-SCA-heresy-GGUF es una publicacion de MuXodious que redistribuye en formato GGUF cuantizado el modelo heresy-org/Muse-Glimmer-1.5-30B-SCA-heresy, un fine-tune de Muse-Glimmer-1.5-30B sometido a un proceso de "abliteration" con el motor Heretic (version 2.2.0.dev0) de P-E-W, con la modificacion Sparse Column Abliteration activada. El objetivo declarado del proceso es reducir los rechazos del modelo base (de 101/101 a 2/101 en la evaluacion del autor) con una divergencia KL de 0.0486, manteniendo el comportamiento general.

El modelo ocupa una categoria de 30B (27.854.794.240 parametros en los metadatos del Hub) y esta etiquetado con el pipeline image-text-to-text, lo que indica que el modelo subyacente acepta tanto texto como imagenes como entrada. El repositorio pesa 21.7 GB y contiene cuantizaciones estaticas GGUF generadas con imatrix. La licencia declarada es Apache 2.0 y es compatible con endpoints.

Su relevancia practica es la de un modelo multimodal de ~28B desprovisto de capa de rechazo, empaquetado en GGUF para ejecucion local o en servidores de inferencia. Es importante senalar que la model card esta incompleta ("To be written") y que no se publican datos de contexto, idiomas, arquitectura detallada ni datasets de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF estatico con imatrix (niveles concretos no especificados en la model card) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Repo | 21.7 GB |
| Modelo base | heresy-org/Muse-Glimmer-1.5-30B-SCA-heresy |
| Etiquetas | heretic, uncensored, decensored, abliterated |
| Descargas | 1796 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo mas alla de su condicion de modelo multimodal de ~28B parametros con pipeline image-text-to-text y su encuadre como transformer. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Lo unico documentado son las referencias a dos articulos arXiv (2504.13181 y 2609.19969) en los metadatos del Hub.

El entrenamiento relevante aqui es el proceso de abliteration aplicado sobre Muse-Glimmer-1.5-30B. Se uso Heretic v2.2.0.dev0 con Sparse Column Abliteration, un modificador en desarrollo que selecciona columnas especificas del espacio de pesos (column_budget de 10180 y columns_selected de 10180, con window_lo 0.42, window_hi 0.85, fraction 0.0081, alpha 10.74 y ventana entre las capas 21 y 45). Se empleo bnb_4bit, un system prompt vacio, datasets propios de prompts daninos e inocuos, y un prefijo de respuesta concreto (`to=self<|message|><|eom|><|start|>assistant to=user<|message|>`). El autor registra la trayectoria de 12 trials con rechazos entre 0/101 y 21/101 y divergencias KL entre 0.0152 y 0.0528; el checkpoint publicado corresponde al trial 13 (2 rechazos, KL 0.0486).

## Capacidades

- Generacion de texto conversacional en formato chat con roles y delimitadores propios (`<|message|>`, `<|eom|>`, `<|start|>`).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Reduccion drastica de respuestas de rechazo: 2/101 en la evaluacion del autor frente a 101/101 del modelo original.
- Generacion de codigo y razonamiento general: no documentado explicitamente en la model card, aunque la evaluacion PIQA sugiere capacidades de razonamiento comunes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no mencionado.
- Capacidad de decensurado reutilizable mediante el LoRA asociado (Muse-Glimmer-1.5-30B-SCA-LoRA) y su version GGUF.

## Casos de uso

- Inferencia local en estaciones de trabajo: al distribuirse en GGUF, el modelo puede ejecutarse con llama.cpp, Ollama o LM Studio en una GPU de 24 GB o en configuracion conjunta CPU+GPU, lo que permite experimentar con un modelo multimodal de ~28B sin infraestructura de servidor.
- Investigacion sobre abliteration y seguridad: el modelo y su LoRA son utiles para estudiar como varia la tasa de rechazo frente a la divergencia KL; comparar los trials publicados (por ejemplo, trial 13 con 2/101 y KL 0.0486 frente al trial 132 con 0/101 y KL 0.0528) permite analizar el compromiso entre eliminar rechazos y degradar el modelo.
- Redaccion y analisis de contenido sensible en entornos controlados: por su reduccion de rechazos, puede emplearse en tareas de analisis de textos sobre violencia, fraude o contenidos delicados en contextos de investigacion o moderacion, donde un modelo censurado se bloquearia.
- Generacion de datos sinteticos y aumento de datasets: puede producir respuestas sobre temas que modelos alineados rechazan, util para construir corpus de entrenamiento o evaluar clasificadores de contenido.
- Evaluacion comparativa de cuantizaciones GGUF: el repositorio permite medir el impacto de la cuantizacion imatrix sobre una tarea concreta (PIQA) frente al modelo original y al checkpoint sin cuantizar.
- Integracion en endpoints compatibles: los metadatos incluyen la etiqueta endpoints_compatible, de modo que las cuantizaciones GGUF pueden servirse mediante backends compatibles con la API de OpenAI para prototipos de chat multimodal.

## Benchmarks y rendimiento

La model card solo publica resultados de PIQA sobre el modelo en proceso de abliteration, comparados con el modelo original. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

| Trial | Rechazos | KL | PIQA acc | PIQA acc_norm | Original acc_norm |
|---|---|---|---|---|---|
| 13 (publicado) | 2/101 | 0.0486 | 0.8248 | 0.8384 | 0.8417 |
| 132 | 0/101 | 0.0528 | 0.8259 | 0.8373 | 0.8417 |
| 160 | 8/101 | 0.0347 | 0.8281 | 0.8411 | 0.8417 |
| 87 | 6/101 | 0.0347 | 0.8259 | 0.8390 | 0.8417 |
| 2 | 4/101 | 0.0464 | 0.8259 | 0.8373 | 0.8417 |
| 18 | 5/101 | 0.0425 | 0.8248 | 0.8373 | 0.8417 |

En todos los trials la variacion de PIQA acc_norm respecto al original (0.8417) es de 0.0006 a 0.0044 puntos, con errores estandar de ~0.0085-0.0088, es decir, dentro del ruido estadistico. No se han publicado resultados de benchmarks para la version GGUF cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~27,85B parametros en GGUF ocupa aproximadamente 7,5-8,5 GB en cuantizacion de 2-3 bits, 11-13 GB en 4 bits, 15-17 GB en Q5/Q6 y ~28-30 GB en FP16/BF16 (estimacion a partir del numero de parametros; la model card no publica tamanos por archivo). El repo completo ocupa 21.7 GB.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para BF16; RTX A6000/RTX 6000 Ada (48 GB) para cuantizaciones altas; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones de 4-6 bits.
- Compatibilidad con GPU de consumo: si, en RTX 4090/3090 con cuantizaciones de 4 bits si el contexto es moderado; con cuantizaciones de 2-3 bits cabe tambien en GPUs de 12-16 GB, con posible descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF/endpoints. La libreria declarada en el Hub es transformers, pero no se indica soporte vLLM ni TGI para esta cuantizacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy-GGUF | ~27,85B | No disponible | 2/101 (abliterado) | Apache 2.0 | GGUF en HF, 1796 descargas |
| heresy-org/Muse-Glimmer-1.5-30B-SCA-heresy | ~27,85B | No disponible | 2/101 (abliterado) | No disponible en esta informacion | Modelo base en HF |
| MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA | No disponible | No disponible | LoRA de decensurado | No disponible en esta informacion | LoRA y GGUF en HF |
| Muse-Glimmer-1.5-30B (original) | ~27,85B | No disponible | 101/101 | No disponible en esta informacion | Modelo original |

No hay datos publicados de benchmarks comparativos frente a alternativas de otros desarrolladores en la informacion disponible.

## Limitaciones y advertencias

- **Modelo deliberadamente decensurado**: el proceso de abliteration elimina la capa de rechazo. Puede producir contenido danino, ilegal o inseguro; requiere filtros externos y un uso responsable, especialmente en produccion.
- **Benchmarks limitados**: solo se publica PIQA. No hay evidencia sobre matem, codigo, razonamiento, vision ni capacidades multilingues.
- **Model card incompleta**: la seccion principal esta marcada como "To be written"; se desconocen contexto, idiomas, cuantizaciones exactas y detalles de entrenamiento.
- **Divergencia KL de 0.0486**: aunque pequena, implica cambios respecto al original que podrian degradar tareas no medidas.
- **Cuantizacion GGUF**: las perdidas adicionales por cuantizacion no han sido evaluadas publicamente.
- **Riesgo de alucinacion**: inherente a modelos de ~28B; no hay datos de evaluacion especificos.
- **Licencia**: Apache 2.0 en el repositorio, aunque el modelo original y el base pueden tener condiciones adicionales no indicadas en esta informacion; revisa las licencias de los modelos de origen antes de uso comercial.
- **Formato de chat**: usa delimitadores propios (`<|message|>`, `<|eom|>`, `<|start|>`) y un system prompt vacio en el proceso de abliteration; puede requerir plantillas concretas para un funcionamiento correcto.
- **Idiomas**: no declarados; no hay garantia de rendimiento en castellano.
- **Modificacion experimental**: Sparse Column Abliteration es un modificador en desarrollo y su efecto no esta caracterizado fuera de PIQA y la tasa de rechazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy-GGUF
- Modelo base: https://huggingface.co/heresy-org/Muse-Glimmer-1.5-30B-SCA-heresy
- LoRA asociado: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA
- GGUF del LoRA: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA/tree/main/GGUF
- Motor Heretic de P-E-W: https://github.com/p-e-w/heretic
- Modificador Sparse Column Abliteration: https://github.com/MuXodious/heretic/blob/master/src/heretic/modifiers/sparbliteration.py
- Paper arXiv:2504.13181: https://arxiv.org/abs/2504.13181
- Paper arXiv:2609.19969: https://arxiv.org/abs/2609.19969
