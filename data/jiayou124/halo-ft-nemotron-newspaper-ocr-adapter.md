# Jiayou124/halo-ft-nemotron-newspaper-ocr-adapter

## Resumen

Halo-ft-nemotron-newspaper-ocr-adapter es un adaptador LoRA (PEFT) sobre el modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, publicado por el usuario Jiayou124 para la competicion White Circle Halo. El adaptador esta especializado en la correccion de texto OCR procedente de periodicos historicos en gaélico irlandes, concretamente sobre el corpus An Gaodhal. El problema que resuelve es la limpieza de transcripciones OCR ruidosas: dado un texto OCR en bruto, el modelo produce una version corregida.

El checkpoint publicado es `checkpoint-376`, correspondiente a la evaluacion held-out reportada por el autor. El adaptador se distribuye como safetensors PEFT con un hash SHA-256 verificado y esta pensado para cargarse junto al modelo base fijado en una revision concreta. Se trata de un artefacto muy especifico, orientado a un dominio estrecho (OCR historico en gaélico) y a un unico flujo de evaluacion, no a un uso general.

El modelo base Nemotron-3-Nano-4B es un transformer de aproximadamente 4.000 millones de parametros de NVIDIA; el adaptador no modifica el tamano del modelo, solo anade pesos LoRA de bajo rango. La relevancia actual es acotada: sirve como referencia reproducible para tareas de post-procesado OCR en lenguas minoritarias y como ejemplo de adaptacion eficiente sobre un modelo pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Nemotron-3-Nano-4B |
| Parametros totales | no disponible (modelo base de ~4B; el adaptador solo contiene pesos LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin dato en la informacion) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors BF16; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible; el dominio de entrenamiento es gaélico irlandes (corpus An Gaodhal) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (PEFT LoRA); `adapter_model.safetensors` con SHA-256 `21a9e394ce13e48c1b2ff356066b4f05fa05817025ede5e9810ce5ec77f38bc8` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT aplicado sobre el modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, fijado en la revision `dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f`. No se describe en la informacion disponible la arquitectura interna del base (atencion, capas, etc.) ni el rango o alpha del LoRA, por lo que esos detalles quedan como no disponibles.

Los datos de entrenamiento proceden del dataset An Gaodhal OCR Correction de ancatmara (licencia CC BY-SA 4.0). La preparacion filtra lineas solapadas y formatea el texto OCR en bruto y el texto corregido como ejemplos de chat. El dataset preparado se publica en Jiayou124/halo-ft-nemotron-newspaper-ocr-data y conserva la licencia CC BY-SA 4.0. El checkpoint publicado (`checkpoint-376`) es el correspondiente a la evaluacion held-out reportada. No se indica numero de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Correccion de texto OCR: recibe texto OCR en bruto de periodicos historicos y devuelve una version corregida.
- Especializacion en gaélico irlandes: el dominio de entrenamiento es el corpus An Gaodhal.
- Formato de chat: los ejemplos se formatean como conversaciones, por lo que el adaptador opera en modo instruccion.
- Generacion de texto y correccion linguistica heredadas del modelo base Nemotron-3-Nano-4B.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles; el adaptador esta orientado a un unico idioma.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Digitalizacion de prensa historica en gaélico: el adaptador corrige las salidas OCR de periodicos como An Gaodhal, reduciendo errores de reconocimiento antes de la indexacion o el archivado.
- Post-procesado en pipelines de OCR: se inserta como etapa de limpieza tras el motor OCR para normalizar lineas y corregir caracteres mal reconocidos.
- Creacion de corpus linguisticos: facilita la generacion de texto limpio para investigacion en linguistica historica del gaélico.
- Evaluacion reproducible en competiciones: sirve como checkpoint de referencia para la tarea de correccion OCR de la White Circle Halo Competition.
- Archivado digital de colecciones: permite mejorar la calidad de transcripciones en proyectos de preservacion documental de lenguas minoritarias.
- Base para fine-tuning adicional: al ser un adaptador LoRA pequeno, puede reutilizarse como punto de partida para otras tareas de correccion OCR en idiomas similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que `checkpoint-376` corresponde a la evaluacion held-out reportada, pero no incluye las metricas numericas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion; depende del modelo base Nemotron-3-Nano-4B (~4B parametros) y de la cuantizacion elegida. Como referencia orientativa, un modelo de ~4B en BF16 requiere del orden de 8-10 GB solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas. Un modelo de ~4B puede ejecutarse en GPU consumer de gama alta (por ejemplo, RTX 4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: probablemente si, en funcion de la cuantizacion; no confirmado en la informacion.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base fijado; el resto de stacks (vLLM, llama.cpp, Ollama, TGI) no estan indicados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo-ft-nemotron-newspaper-ocr-adapter | LoRA sobre ~4B | no disponible | Correccion OCR gaélico | NVIDIA Nemotron Open Model License | Hugging Face (0 descargas) |
| Modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | no disponible | Generacion general | NVIDIA Nemotron Open Model License | Hugging Face |
| Alternativas de correccion OCR especializadas | no disponible | no disponible | Correccion OCR | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Dominio muy estrecho: entrenado solo para correccion OCR de un corpus concreto (An Gaodhal) en gaélico; su rendimiento fuera de ese dominio no esta validado.
- Riesgo de alucinacion: como cualquier modelo generativo, puede introducir texto no presente en el original al "corregir".
- Sesgos: no documentados en la informacion; el corpus historico puede arrastrar sesgos de la fuente original.
- Idioma: no hay datos sobre cobertura multilingue; no se recomienda su uso fuera del gaélico sin validacion.
- Licencia: NVIDIA Nemotron Open Model License; conviene revisar las condiciones para uso comercial. Los datos de entrenamiento estan bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y compartir-igual.
- Reproducibilidad: requiere cargar el modelo base en la revision exacta indicada y el adaptador con el hash especificado; otras revisiones pueden romper la compatibilidad.
- Madurez: 0 descargas y 0 likes; sin validacion externa de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Jiayou124/halo-ft-nemotron-newspaper-ocr-adapter
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Revision fijada del base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16/tree/dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f
- Dataset preparado: https://huggingface.co/datasets/Jiayou124/halo-ft-nemotron-newspaper-ocr-data
- Dataset fuente An Gaodhal: https://huggingface.co/datasets/ancatmara/an-gaodhal-ocr-correction/tree/db839248875fd87c5a533ccb4e9f9d6cfd8ca2a6
- Paper fuente: https://aclanthology.org/2024.lt4hala-1.9/
- Codigo de la submission: https://github.com/KenWuqianghao/halo/tree/submit/ft-nemotron-newspaper-ocr
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
