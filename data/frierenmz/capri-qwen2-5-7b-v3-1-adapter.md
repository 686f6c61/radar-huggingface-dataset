# frierenmz/capri-qwen2.5-7b-v3.1-adapter

## Resumen

Capri-Qwen2.5-7B-v3.1-adapter es un adaptador LoRA publicado por el usuario frierenmz sobre el modelo base Qwen2.5-7B-Instruct, en su variante cuantizada a 4 bits de Unsloth. No se trata de un modelo completo, sino de un conjunto de pesos PEFT que debe cargarse junto al modelo base para su uso. El repositorio ocupa 0,2 GB, lo que confirma que solo contiene los pesos del adaptador y no los del modelo completo.

La relevancia de esta ficha es limitada: la model card es una plantilla sin rellenar en la que el autor no ha documentado ni el propósito del ajuste, ni los datos de entrenamiento, ni los resultados obtenidos. Los metadatos indican que se ha realizado un ajuste supervisado (SFT) con las librerías TRL y Unsloth, pero no hay información sobre el dataset, los hiperparámetros ni la tarea objetivo.

El modelo base Qwen2.5-7B-Instruct es un transformer denso de 7.600 millones de parámetros con 32.768 tokens de contexto y licencia Apache 2.0, desarrollado por Alibaba Qwen. Este adaptador hereda esas capacidades estructurales, pero cualquier desviación respecto al comportamiento del modelo base es desconocida y no está documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen2.5-7B-Instruct |
| Parametros totales | 7.600 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | El modelo base referenciado esta en bnb-4bit; el adaptador puede combinarse con otras cuantizaciones del base, no documentado |
| Idiomas soportados | no disponible en la model card; el base Qwen2.5 soporta 29 idiomas |
| Licencia | MIT (adaptador); el modelo base Qwen2.5-7B-Instruct usa Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA (Low-Rank Adaptation) sobre el modelo Qwen2.5-7B-Instruct. Segun las etiquetas del repositorio, el entrenamiento se ha realizado con SFT (supervised fine-tuning) usando las librerias TRL, Unsloth y Transformers, con PEFT 0.21.2 como framework de carga. El modelo base sobre el que se ha ajustado es la variante de Unsloth cuantizada a 4 bits (unsloth/Qwen2.5-7B-Instruct-unsloth-bnb-4bit).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el rango y alpha del LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. La model card no documenta ninguna innovacion tecnica ni detalla la configuracion del ajuste.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, codigo y matematicas a nivel del modelo base, sin mejoras documentadas por el ajuste.
- Soporte de tool calling y function calling (capacidad del base Qwen2.5-Instruct).
- Capacidad multilingue heredada del base (29 idiomas segun la documentacion de Qwen2.5).
- Capacidades especificas del ajuste: no documentadas.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Experimentacion con fine-tuning: el adaptador sirve como ejemplo de pipeline LoRA + SFT + Unsloth para desarrolladores que quieran replicar el flujo sobre Qwen2.5-7B.
- Evaluacion comparativa de adaptadores: util para medir el impacto de un ajuste concreto frente al modelo base en tareas controladas.
- Prototipado rapido: al ocupar solo 0,2 GB, permite probar variantes de ajuste sin duplicar el almacenamiento del modelo completo.
- Investigacion sobre PEFT: sirve como artefacto para estudiar el comportamiento de LoRA sobre modelos cuantizados a 4 bits.
- Despliegue de bajo coste: combinado con el base cuantizado, puede ejecutarse en GPUs de consumo para pruebas de concepto.
- Base para ajustes posteriores: puede servir como punto de partida para merges o nuevos entrenamientos, siempre que se valide su comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,2 GB; el modelo base en 4 bits requiere aproximadamente 5-6 GB de VRAM, en fp16 unos 15-16 GB.
- GPUs recomendadas: RTX 3090/4090 (24 GB) para fp16; RTX 3060/4060 (8-12 GB) para la variante 4 bits.
- Cabe en GPU de consumo: si, con el base cuantizado a 4 bits en GPUs de 8 GB o superiores.
- Opciones de despliegue: vLLM, llama.cpp (requiere conversion del base), Ollama (con el base), TGI. El adaptador PEFT se carga con Transformers + PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Capri-Qwen2.5-7B-v3.1-adapter | 7,6B (base) + LoRA | 32.768 | MIT (adaptador) / Apache 2.0 (base) | Hugging Face, 29 descargas |
| Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.1 8B Instruct | 8B | 131.072 | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Mistral 7B Instruct | 7,2B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |

No hay datos de rendimiento del adaptador que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar: no hay informacion sobre el proposito, los datos ni los resultados del ajuste.
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen2.5-7B-Instruct, sin evaluacion especifica del adaptador.
- No se ha documentado el comportamiento del adaptador frente al base; puede degradar capacidades si el ajuste fue muy especifico o de baja calidad.
- El adaptador depende del modelo base en version 4 bits de Unsloth; su uso con otras cuantizaciones no esta validado.
- La licencia MIT del adaptador no exime de cumplir la licencia Apache 2.0 del modelo base.
- Con 29 descargas y 0 likes, no hay evidencia de uso en produccion ni validacion por la comunidad.
- No se especifican idiomas soportados por el ajuste; asumir solo los del base es lo prudente.

## Enlaces

- Hugging Face: https://huggingface.co/frierenmz/capri-qwen2.5-7b-v3.1-adapter
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-unsloth-bnb-4bit
- Documentacion de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Paper de referencia sobre impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
