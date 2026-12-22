# astu-coe-ece-0045-2025/EthioMT5-small-pt

## Resumen

EthioMT5-small-pt es una conversion a PyTorch (formato safetensors) del modelo EthioNLP/ethionlp_mt5_small, un modelo de tipo encoder-decoder basado en la arquitectura mT5-small orientado a tareas de generacion de texto y traduccion automatica entre lenguas etiopes y el ingles. Lo publica el usuario astu-coe-ece-0045-2025 en el marco del proyecto ASTU CoE "Developing Advanced Large Language Model for Afan Oromo" (grant ASTU-CoE-ECE/0045/2025), y su proposito principal es facilitar el uso del modelo original, que solo estaba disponible en formato Flax.

El modelo conserva exactamente los pesos del original: la conversion no altera ningun tensor, solo cambia el formato de fichero a safetensors y la libreria de carga a PyTorch/Transformers. Con 85,3 millones de parametros y una licencia MIT, es una pieza ligera y facil de desplegar para experimentacion en traduccion automatica y procesamiento de lenguas etiopes (afan oromo, amharico, tigrina, somali, geez) junto con ingles.

Su relevancia actual radica en que reduce la friccion tecnica para investigadores que trabajan con lenguas de bajos recursos: evita tener que montar entornos Flax y permite cargar el modelo directamente con `AutoModelForSeq2SeqLM`, lo que simplifica la integracion en pipelines de evaluacion y experimentos de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5-small, familia T5) |
| Parametros totales | 85.332.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | om (afan oromo), am (amharico), ti (tigrina), so (somali), gez (geez), en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |
| Modelo base | EthioNLP/ethionlp_mt5_small |
| Tamano del repositorio | 0,3 GB |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura mT5-small, un transformer encoder-decoder de la familia T5 con vocabulario multilingue compartido. El modelo base EthioNLP/ethionlp_mt5_small fue desarrollado en el contexto del proyecto EthioLLM (Tonja et al., LREC-COLING 2024), orientado a lenguas etiopes. Esta version concreta es una conversion de formato: los pesos son identicos tensor a tensor a los del original, que se publicaba unicamente en Flax.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia arquitectura mT5.

## Capacidades

- Generacion de texto condicionada (encoder-decoder), adecuada para tareas seq2seq.
- Traduccion automatica entre las lenguas soportadas (om, am, ti, so, gez) y el ingles.
- Procesamiento de lenguas etiopes de bajos recursos gracias al vocabulario multilingue de mT5.
- Soporte multilingue limitado a los seis idiomas declarados.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Traduccion automatica afan oromo-ingles: el modelo puede emplearse para traducir texto entre afan oromo y ingles en experimentos academicos, aprovechando que fue ajustado o seleccionado especificamente para ese par en el proyecto ASTU.
- Traduccion amharico-ingles en entornos de investigacion: util para construir corpus paralelos o evaluar sistemas de traduccion en lenguas etiopes con un modelo ligero de 85 M de parametros.
- Generacion de resumenes o reformulacion de texto en lenguas etiopes: al ser un encoder-decoder generativo, puede adaptarse con fine-tuning a tareas de resumen o parafraseo en los idiomas soportados.
- Experimentacion academica reproducible: al estar en formato PyTorch/safetensors, facilita la carga con Transformers y la comparacion con otros modelos mT5 en benchmarks de lenguas etiopes.
- Integracion en pipelines de evaluacion de NLP multilingue: sirve como linea base ligera para medir calidad de traduccion (BLEU, chrF) frente a modelos mayores.
- Despliegue en entornos con recursos limitados: con 85 M de parametros y 0,3 GB de repositorio, puede ejecutarse en CPU o en GPU de gama baja para prototipos y demos.
- Fine-tuning para tareas especificas de lenguas etiopes: su tamano reducido permite reentrenarlo con datasets pequenos en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,35 GB solo de pesos, mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- En fp16/bf16: alrededor de 0,17 GB de pesos, apto para GPUs con 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU para inferencia de baja latencia en lotes pequenos.
- Opciones de despliegue: Transformers con PyTorch (`AutoModelForSeq2SeqLM`), y potencialmente exportacion a ONNX; no se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EthioMT5-small-pt | 85,3 M | no disponible | om, am, ti, so, gez, en | MIT | safetensors (PyTorch) |
| EthioNLP/ethionlp_mt5_small | 85,3 M (mismos pesos) | no disponible | om, am, ti, so, gez, en | no disponible en la informacion | Flax |
| mT5-small (Google) | ~300 M | no disponible | multilingue (101 idiomas) | Apache 2.0 | safetensors/Flax |

La comparativa con mT5-small original se basa en que mT5-small tiene aproximadamente 300 M de parametros frente a los 85 M de este modelo, lo que sugiere que EthioMT5-small es una variante reducida o adaptada; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos generativos seq2seq de este tamano, especialmente en lenguas de bajos recursos.
- Cobertura limitada a seis idiomas; no se garantiza un rendimiento uniforme entre ellos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero el modelo base procede de un proyecto academico sin garantias de calidad en produccion.
- Al ser una conversion de formato, cualquier limitacion del modelo original se hereda sin cambios.
- No se documenta la longitud de contexto maxima; debe consultarse la configuracion del modelo base antes de usarlo con secuencias largas.
- El pipeline no esta declarado en el Hub, por lo que la integracion automatica con `pipeline()` puede requerir configuracion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/astu-coe-ece-0045-2025/EthioMT5-small-pt
- Modelo base: https://huggingface.co/EthioNLP/ethionlp_mt5_small
- Paper EthioLLM (LREC-COLING 2024): https://aclanthology.org/2024.lrec-main.561/
