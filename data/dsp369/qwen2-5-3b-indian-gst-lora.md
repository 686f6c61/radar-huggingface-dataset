# DSP369/qwen2.5-3b-indian-gst-lora

## Resumen

DSP369/qwen2.5-3b-indian-gst-lora es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct en version cuantizada a 4 bits, publicado por el usuario DSP369 en Hugging Face. El nombre del repositorio sugiere que el ajuste se ha orientado a tareas relacionadas con el GST (Goods and Services Tax) de la India, aunque la model card no documenta el dataset ni el procedimiento de entrenamiento empleado.

El modelo se ha entrenado con la libreria Unsloth, segun indica la propia model card ("trained 2x faster with Unsloth"), partiendo de la variante bnb-4bit de Qwen2.5-3B-Instruct. El repositorio ocupa 0,1 GB y se distribuye en formato safetensors con licencia Apache 2.0. No se han publicado resultados de benchmarks, datos de entrenamiento ni detalles sobre el adaptador LoRA, por lo que la evaluacion rigurosa de su calidad queda pendiente de validacion externa.

Su relevancia es limitada pero practica: sirve como ejemplo de ajuste fino economico de un modelo de 3.000 millones de parametros para un dominio fiscal concreto, desplegable en hardware de consumo. No obstante, al carecer de documentacion tecnica y de evaluaciones publicadas, debe tratarse como un artefacto experimental y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 3.000 millones (modelo base Qwen2.5-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-3B soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | Base en bnb-4bit; el repositorio contiene pesos safetensors (posible adaptador LoRA) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con atencion por query/key/value agrupados (GQA) y soporte de contexto largo en el modelo base. El ajuste se ha realizado sobre la version cuantizada en 4 bits (bnb-4bit) de Unsloth, lo que reduce los requisitos de memoria durante el entrenamiento. La model card solo indica que el entrenamiento se hizo con Unsloth y que el resultado es un modelo ajustado subido a Hugging Face; no se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

El nombre del repositorio ("indian-gst-lora") sugiere un ajuste mediante LoRA orientado a consultas sobre el impuesto GST indio, pero no hay documentacion que confirme el procedimiento, el rango del adaptador ni los hiperparametros. Tampoco se detalla si el repositorio contiene el adaptador LoRA unicamente o los pesos fusionados. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y respuesta a instrucciones, segun las capacidades del modelo base.
- Generacion de codigo y matematicas basicas, heredadas del modelo base.
- Soporte de tool calling / function calling, segun las capacidades del modelo base Qwen2.5-Instruct.
- Capacidades multilingues limitadas: la model card declara unicamente ingles, aunque el modelo base Qwen2.5 soporta multiples idiomas.
- Posible especializacion en consultas sobre el GST indio, inferida del nombre del repositorio pero no documentada ni verificada.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Consultas sobre el GST indio: el modelo podria responder preguntas sobre tipos impositivos, registros y cumplimiento fiscal, aprovechando el ajuste sugerido por el nombre del repositorio, aunque la ausencia de evaluaciones hace recomendable validar las respuestas antes de usarlas.
- Prototipado rapido de asistentes fiscales: al tratarse de un modelo de 3.000 millones de parametros en 4 bits, cabe en GPUs de consumo y permite iterar sobre casos de uso de atencion fiscal sin infraestructura dedicada.
- Clasificacion y extraccion de informacion de documentos fiscales: el modelo base Qwen2.5-3B-Instruct tiene buena capacidad de seguir instrucciones y extraer datos estructurados de texto, aplicable a facturas o formularios del GST.
- Generacion de respuestas en ingles para soporte al contribuyente: con un contexto de hasta 32.768 tokens en el modelo base, puede gestionar conversaciones multi-turno con historial extenso.
- Integracion en pipelines con tool calling: el modelo base soporta function calling, lo que permitiria conectarlo a APIs de calculo de impuestos o consulta de normativa.
- Educacion y formacion: como ejemplo didactico de ajuste fino con Unsloth de un modelo de 3B para un dominio concreto, replicable por desarrolladores con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantizacion 4 bits (el repositorio ocupa 0,1 GB como adaptador LoRA; los pesos completos del modelo base en 4 bits rondan los 2 GB).
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente para inferencia en 4 bits; para entrenamiento o inferencia en precision completa se recomienda una RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp, Ollama y vLLM (este ultimo requiere pesos en formato compatible, no solo adaptador LoRA).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSP369/qwen2.5-3b-indian-gst-lora | 3.000 M | no disponible (base: 32.768) | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3.000 M | 32.768 tokens | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3.000 M | 128.000 tokens | Benchmarks publicados por Meta | Llama 3.2 Community License | Hugging Face |
| Phi-3.5-mini-instruct | 3.800 M | 128.000 tokens | Benchmarks publicados por Microsoft | MIT | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base Qwen2.5-3B, puede presentar sesgos propios de los datos de entrenamiento de Qwen.
- Riesgo de alucinacion: elevado en un dominio fiscal especializado sin evaluaciones publicadas; las respuestas sobre normativa del GST deben verificarse con fuentes oficiales.
- Limitaciones de contexto o idioma: la model card declara solo ingles; el contexto maximo no se especifica en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para produccion: no hay benchmarks, ni documentacion del dataset de entrenamiento, ni confirmacion de si el repositorio contiene adaptador LoRA o pesos fusionados; el numero de descargas y likes es cero, lo que indica ausencia de validacion comunitaria.
- El ajuste sobre una version cuantizada en 4 bits (bnb-4bit) puede introducir degradaciones de calidad respecto al modelo base en precision completa.
- No se documenta si el modelo mantiene las capacidades multilingues del base o si el ajuste las ha reducido al limitarse a ingles.

## Enlaces

- Hugging Face: https://huggingface.co/DSP369/qwen2.5-3b-indian-gst-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
