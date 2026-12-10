# Moussa-Mohammed/qwen2.5-1.5b-customer-support-lora

## Resumen

Moussa-Mohammed/qwen2.5-1.5b-customer-support-lora es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario Moussa-Mohammed y publicado en Hugging Face. Se trata de un modelo derivado de la familia Qwen2.5 de Alibaba, en su variante Instruct de 1.500 millones de parametros, orientado a tareas de atencion al cliente. El ajuste se realizo sobre la version cuantizada en 4 bits del modelo base (bnb-4bit), empleando las librerias Unsloth y TRL para acelerar el entrenamiento.

El modelo resuelve el problema de adaptar un LLM generalista de tamano reducido a un dominio concreto (soporte al cliente) manteniendo unos requisitos de hardware muy bajos. Su interes radica en que demuestra un flujo de trabajo reproducible de fine-tuning eficiente: partir de un modelo de 1,5B, cuantizarlo, ajustarlo con LoRA/QLoRA y publicarlo con licencia Apache 2.0. La model card es extremadamente escueta y no documenta el dataset, los hiperparametros ni los resultados, por lo que gran parte de las especificaciones tecnicas deben inferirse del modelo base.

La relevancia actual es limitada pero practica: sirve como ejemplo de adaptacion de dominio de bajo coste y como punto de partida para quien quiera replicar el pipeline con Unsloth. No obstante, la ausencia de documentacion y de benchmarks hace que no sea recomendable para produccion sin una evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.500 millones (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, segun la documentacion oficial de Qwen) |
| Tipos de cuantizacion | El modelo base se entreno sobre una version bnb-4bit; el repositorio contiene pesos en safetensors. No se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 1,5B de parametros, heredado del checkpoint unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit. El ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face, lo que segun la model card permitio un entrenamiento "2x mas rapido". No se especifica si se empleo LoRA, QLoRA u otra tecnica de adaptacion parametro-eficiente, ni se detallan los hiperparametros (rango, alpha, tasa de aprendizaje, epocas).

La model card no aporta informacion sobre el dataset de entrenamiento: no se indica el numero de ejemplos, su composicion, la procedencia de las conversaciones de soporte al cliente ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas propias mas alla del uso de Unsloth para acelerar el entrenamiento. Toda la informacion sobre arquitectura y capacidades debe, por tanto, atribuirse al modelo base Qwen2.5-1.5B-Instruct.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, segun las capacidades del modelo base.
- Ajuste orientado a conversaciones de atencion al cliente (segun el nombre del repositorio), aunque no se documenta el alcance real del ajuste.
- Soporte de tool calling / function calling: no confirmado para este ajuste concreto; el modelo base Qwen2.5-Instruct lo soporta.
- Soporte de agentes y razonamiento multi-paso: no documentado para este ajuste.
- Capacidades multilingues: la model card declara unicamente ingles; el modelo base Qwen2.5 es multilingue, pero el ajuste puede haber degradado otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes de soporte al cliente: el modelo puede emplearse para generar respuestas de primer nivel en ingles sobre consultas frecuentes, gracias a su ajuste orientado a ese dominio y a su bajo coste de inferencia.
- Experimentacion con pipelines de fine-tuning eficiente: sirve como referencia reproducible para equipos que quieran replicar el flujo Unsloth + TRL sobre un modelo de 1,5B en hardware consumer.
- Clasificacion y enrutamiento de tickets: el modelo puede generar etiquetas o resumenes de incidencias en ingles dentro de un sistema de triaje, siempre que se valide su calidad con datos propios.
- Generacion de respuestas borrador para agentes humanos: util como asistente de redaccion en centros de soporte donde un operador revisa y edita la respuesta antes de enviarla.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 1,5B, puede ejecutarse en GPU consumer o incluso en CPU con cuantizacion, lo que permite prototipos locales sin infraestructura dedicada.
- Base para nuevos ajustes de dominio: al estar publicado con licencia Apache 2.0 y en formato transformers, puede reutilizarse como punto de partida para fine-tunings adicionales en otros sectores.
- Evaluacion comparativa de tecnicas de cuantizacion: permite medir el impacto de partir de un checkpoint bnb-4bit frente a uno en precision completa en tareas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K ni metricas especificas de soporte al cliente), y el repositorio no adjunta informes de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en cuantizacion de 4 bits, unos 6-8 GB en fp16 para los 1,5B parametros del modelo base (estimacion a partir del tamano del modelo, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en fp16; para entrenamiento o inferencia en precision completa se recomienda A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de GPU con 8 GB o mas, especialmente con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (la model card incluye el tag), vLLM, llama.cpp y Ollama (previa conversion a GGUF), entre otras.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Moussa-Mohammed/qwen2.5-1.5b-customer-support-lora | 1,5B | no disponible (base: 32.768) | apache-2.0 | Hugging Face | Ajuste de dominio sin documentar |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | apache-2.0 | Hugging Face | Modelo base oficial, documentado y con benchmarks |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128.000 | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar con contexto mayor |
| google/gemma-2-2b-it | 2,6B | 8.192 | Gemma Terms of Use | Hugging Face | Alternativa algo mayor, con restricciones de licencia |

## Limitaciones y advertencias

- La model card es practicamente vacia: no documenta dataset, hiperparametros, evaluacion ni limitaciones, lo que impide conocer el alcance real del ajuste.
- Riesgo de alucinacion inherente a los modelos de 1,5B, especialmente en dominios especializados como soporte al cliente.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos de genero, raza o idioma.
- Limitacion idiomatica: la model card declara solo ingles; el uso en castellano no esta garantizado y probablemente degrade la calidad.
- El ajuste se realizo sobre un checkpoint cuantizado en 4 bits, lo que puede introducir perdida de precision respecto al modelo base en precision completa.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantias del autor; se recomienda evaluacion propia antes de produccion.
- No hay evidencia de que el ajuste mejore al modelo base en tareas de soporte al cliente; se desconoce si el fine-tuning aporta ventaja real.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Moussa-Mohammed/qwen2.5-1.5b-customer-support-lora
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
