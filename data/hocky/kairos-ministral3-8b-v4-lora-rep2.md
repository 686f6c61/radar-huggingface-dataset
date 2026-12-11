# hocky/kairos-ministral3-8b-v4-lora-rep2

## Resumen

Kairos-ministral3-8b-v4-lora-rep2 es un adaptador LoRA de tipo PEFT entrenado por el usuario hocky sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion de aproximadamente 0,2 GB que debe cargarse junto al modelo base para poder utilizarse. Su proposito es servir como replica de control de un entrenamiento anterior (hocky/kairos-ministral3-8b-v4-lora), con los mismos datos, configuracion y semilla, para poder verificar la dispersion de resultados entre ejecuciones.

El adaptador se ha desarrollado en el contexto de la competicion de post-entrenamiento White Circle Halo y se ha entrenado con el framework Halo sobre una unica GPU H100 mediante SFT (supervised fine-tuning) sobre el dataset hocky/kairos-laugh. El autor indica explicitamente que esta replica no constituye una submission a la competicion, sino un artefacto publico de verificacion.

Por su naturaleza de adaptador LoRA sobre un modelo de 8B, su relevancia practica depende enteramente del modelo base Ministral 3 8B Instruct. La informacion disponible no detalla hiperparametros del LoRA (rango, alpha, modulos objetivo), composicion del dataset ni resultados numericos, por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Ministral 3 8B Instruct |
| Parametros totales | no disponible (adaptador de ~0,2 GB; modelo base de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo entrenado desde cero. Se aplica sobre mistralai/Ministral-3-8B-Instruct-2512-BF16, un transformer de 8B parametros en precision BF16 de la familia Ministral de Mistral AI. El autor no especifica el rango del LoRA, el valor de alpha, los modulos a los que se aplica ni el numero de pasos de entrenamiento.

El entrenamiento consistio en SFT (supervised fine-tuning) sobre el dataset hocky/kairos-laugh, ejecutado con el framework Halo (github.com/whitecircle/halo) en una sola GPU H100. Segun la model card, esta version es un reentrenamiento identico a hocky/kairos-ministral3-8b-v4-lora en cuanto a datos, configuracion y semilla, publicado para poder comprobar la dispersion (spread) reportada entre ejecuciones. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Ministral 3 8B Instruct, condicionados por el ajuste fino SFT sobre el dataset kairos-laugh.
- Ajuste especifico orientado a la tarea del dataset de entrenamiento (no detallada en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Verificacion de reproducibilidad: el caso de uso principal declarado es comprobar la dispersion de resultados entre dos entrenamientos con la misma semilla, datos y configuracion, comparando este adaptador con hocky/kairos-ministral3-8b-v4-lora.
- Investigacion en post-entrenamiento: sirve como referencia para estudiar la varianza de ejecuciones SFT con el framework Halo sobre un modelo de 8B en una sola H100.
- Experimentacion con PEFT: al ser un adaptador ligero (0,2 GB), permite probar el comportamiento ajustado sobre Ministral 3 8B sin duplicar el almacenamiento del modelo base completo.
- Reproduccion de la competicion White Circle Halo: util para participantes que quieran inspeccionar el pipeline de entrenamiento y los datos empleados.
- Base para experimentos de mezcla de adaptadores: puede combinarse o compararse con otros LoRA sobre el mismo modelo base en flujos de investigacion.
- Evaluacion de deriva entre reentrenamientos: permite medir cuanto cambia el comportamiento del adaptador entre ejecuciones identicas en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un writeup externo (huggingface.co/spaces/hocky/kairos-laugh-writeup) para los resultados, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Ministral 3 8B. En BF16 requiere aproximadamente 16 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 4 bits podria situarse en torno a 5-6 GB, aunque no hay datos confirmados para este adaptador.
- GPU recomendadas: el entrenamiento se realizo en una H100. Para inferencia, A100 o H100 son adecuadas; una RTX 4090 (24 GB) podria alojar el modelo base en BF16 de forma ajustada.
- Cabe en consumer GPU: probablemente en RTX 4090 y GPUs de 24 GB o mas en BF16; en GPUs de 12-16 GB requeriria cuantizacion del modelo base (no confirmado).
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse con la libreria peft junto al modelo base; el despliegue del modelo fusionado podria hacerse con vLLM, TGI o llama.cpp tras convertir a los formatos correspondientes (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo | Disponibilidad |
|---|---|---|---|---|---|
| kairos-ministral3-8b-v4-lora-rep2 | 8B (base) + LoRA | no disponible | Apache 2.0 | Adaptador LoRA | Hugging Face |
| hocky/kairos-ministral3-8b-v4-lora | 8B (base) + LoRA | no disponible | Apache 2.0 | Adaptador LoRA | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | no disponible | Modelo completo | Hugging Face |

La comparacion relevante es con el adaptador original del que deriva (mismos datos, configuracion y semilla) y con el modelo base sin ajustar. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16 para funcionar.
- Es una replica de control, no una submission a la competicion; el autor lo indica explicitamente.
- Sesgos conocidos: no disponibles; heredaria los del modelo base y los del dataset kairos-laugh, cuya composicion no se detalla.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el ajuste SFT sobre un dataset especifico puede estrechar el dominio y aumentar el riesgo fuera de el.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero deben respetarse las condiciones del modelo base sobre el que se aplica.
- Ausencia de benchmarks publicados en la informacion disponible, lo que impide validar su rendimiento de forma objetiva.
- El dataset de entrenamiento (hocky/kairos-laugh) no esta descrito en detalle, lo que limita la evaluacion de su calidad y cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hocky/kairos-ministral3-8b-v4-lora-rep2
- Adaptador original: https://huggingface.co/hocky/kairos-ministral3-8b-v4-lora
- Writeup de resultados: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Framework Halo: https://github.com/whitecircle/halo
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
