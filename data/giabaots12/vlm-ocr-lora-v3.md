# giabaots12/vlm-ocr-lora-v3

## Resumen

vlm-ocr-lora-v3 es un ajuste fino (LoRA) del modelo vision-lenguaje Qwen2-VL-2B-Instruct, publicado por el usuario giabaots12 en Hugging Face. El modelo parte de la version pre-cuantizada en 4 bits de Unsloth (unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit) y se ha entrenado con la libreria Unsloth, que segun el autor permite un entrenamiento "2x mas rapido". El nombre del repositorio sugiere una especializacion en tareas de OCR (reconocimiento optico de caracteres), aunque la model card no detalla el dataset ni el objetivo concreto del ajuste.

Se trata de un modelo pequeno (2B parametros) de la familia Qwen2-VL, disenado para procesar imagenes y texto de forma conjunta. Su tamano reducido lo hace apto para despliegues en hardware modesto, incluyendo GPUs de consumo, y la licencia Apache 2.0 permite uso comercial sin restricciones adicionales. El repositorio ocupa solo 0,2 GB, lo que confirma que se distribuyen unicamente los pesos del adaptador LoRA, no el modelo completo.

La relevancia de esta ficha es limitada: se trata de un modelo con cero descargas y cero likes, sin benchmarks publicados ni documentacion tecnica detallada. La model card es practicamente la plantilla por defecto de Unsloth, sin informacion sobre el dataset de entrenamiento, hiperparametros o evaluacion. Cualquier evaluacion practica requerira probar el modelo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2-VL), ajuste LoRA sobre base cuantizada en 4 bits |
| Parametros totales | 2B (modelo base); tamano del adaptador LoRA no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2-VL-2B soporta contexto nativo de 32K tokens, ampliable, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen2-VL-2B-Instruct es un transformer multimodal que combina un encoder visual con un decoder de lenguaje, capaz de procesar imagenes y texto de forma conjunta. La version utilizada como punto de partida esta cuantizada en 4 bits mediante bitsandbytes (bnb-4bit), lo que reduce el uso de memoria durante el ajuste. Sobre esta base se ha aplicado un ajuste fino con LoRA utilizando Unsloth, una libreria que optimiza el entrenamiento de modelos grandes mediante kernels personalizados y tecnicas de ahorro de memoria.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos, ni si se aplicaron tecnicas de RLHF o DPO. La model card no incluye hiperparametros, curvas de entrenamiento ni evaluacion alguna. El unico dato tecnico destacable es el uso de Unsloth para acelerar el entrenamiento, pero no se aportan metricas que lo respalden mas alla de la afirmacion del autor.

## Capacidades

- Generacion de texto y comprension de imagenes heredadas del modelo base Qwen2-VL-2B-Instruct.
- Procesamiento de documentos e imagenes con texto, presumiblemente orientado a tareas de OCR segun el nombre del repositorio, aunque no se documenta el alcance real.
- Soporte de conversaciones multi-turno con entrada multimodal (imagen + texto), heredado del modelo base.
- Capacidad de tool calling y function calling del modelo base, no verificada tras el ajuste.
- Capacidades multilingues limitadas al ingles segun la model card, aunque el modelo base Qwen2-VL soporta multiples idiomas; el ajuste puede haber reducido esta cobertura.
- No se documentan capacidades especiales adicionales (modo thinking, audio, etc.).

## Casos de uso

- Extraccion de texto de documentos escaneados: el modelo podria procesar imagenes de facturas, recibos o formularios y devolver el texto estructurado, aprovechando su naturaleza vision-lenguaje. Requiere validacion empirica previa.
- Digitalizacion de archivos historicos: para convertir imagenes de documentos en texto editable, con la ventaja de un modelo pequeno que puede ejecutarse en local sin enviar datos sensibles a la nube.
- Procesamiento de tickets y comprobantes en pipelines automatizados: integrado mediante la libreria transformers, podria formar parte de un flujo de ingestion documental en entornos con recursos limitados.
- Asistencia a la lectura para personas con discapacidad visual: el modelo podria describir o leer el contenido de imagenes capturadas por camara, aunque la calidad del ajuste no esta verificada.
- Prototipado rapido de aplicaciones OCR: al ser un adaptador LoRA sobre un modelo de 2B, permite experimentar con bajo coste computacional en una GPU de consumo.
- Investigacion sobre ajuste fino multimodal: sirve como ejemplo de pipeline Unsloth + LoRA + Qwen2-VL para quienes quieran replicar el proceso con sus propios datos.
- Clasificacion y extraccion de campos en documentos administrativos: con el prompt adecuado, podria identificar y extraer campos clave (fechas, importes, nombres) de imagenes de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es ligero (0,2 GB), pero requiere cargar el modelo base Qwen2-VL-2B. En cuantizacion 4 bits, el modelo base ocupa aproximadamente 1,5-2 GB de VRAM; en fp16, alrededor de 4-5 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para inferencia en 4 bits; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Para fp16 se recomienda al menos 8 GB.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer modernas (RTX 3060 en adelante) usando cuantizacion.
- Opciones de despliegue: transformers (libreria indicada en los tags), text-generation-inference (TGI), y potencialmente vLLM o llama.cpp si se convierte el modelo, aunque no se documenta soporte explicito.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo de 2B, se espera una latencia baja en GPUs modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vlm-ocr-lora-v3 (este) | 2B (base) + LoRA | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2-VL-2B-Instruct | 2B | 32K nativo (ampliable) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2-VL-7B-Instruct | 7B | 32K nativo (ampliable) | Apache 2.0 | Hugging Face, muy popular |
| Florence-2 (Microsoft) | 0,23B / 0,77B | no disponible | MIT | Hugging Face, orientado a vision |

No se dispone de datos de rendimiento comparativo para este ajuste concreto. El modelo base Qwen2-VL-2B-Instruct es la referencia directa mas fiable, ya que el ajuste LoRA no altera el tamano del modelo pero puede modificar su comportamiento en tareas especificas. Florence-2 es una alternativa orientada a tareas de vision y OCR con menor numero de parametros, pero con un enfoque y arquitectura distintos.

## Limitaciones y advertencias

- Ausencia total de documentacion: no se describe el dataset, el objetivo del ajuste ni los hiperparametros, lo que impide evaluar su calidad de forma informada.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Riesgo de sobreajuste: al ser un ajuste LoRA sobre un modelo de 2B, es probable que el modelo haya perdido capacidades generales del base si el dataset era muy especifico (OCR), aunque no se puede confirmar.
- Idiomas: la model card solo declara ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado e incluso podria haberse degradado respecto al base.
- Alucinacion: como todo modelo generativo, puede inventar texto que no aparece en la imagen, especialmente en documentos con baja calidad o tipografias complejas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2-VL tambien es Apache 2.0, por lo que no hay conflicto conocido. Aun asi, conviene verificar la licencia del modelo base en su repositorio original.
- Para produccion: no se recomienda su uso sin una evaluacion exhaustiva previa en el dominio objetivo, dado que no hay benchmarks ni validacion publica.
- El repositorio solo contiene el adaptador LoRA, no los pesos completos; es necesario descargar el modelo base por separado y aplicar el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/giabaots12/vlm-ocr-lora-v3
- Modelo base: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo original Qwen2-VL-2B-Instruct (referencia): https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
