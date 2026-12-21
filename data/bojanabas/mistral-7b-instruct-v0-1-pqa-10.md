# BojanaBas/Mistral-7B-Instruct-v0.1-pqa-10

## Resumen

BojanaBas/Mistral-7B-Instruct-v0.1-pqa-10 es un adaptador LoRA (PEFT) entrenado sobre el modelo base Mistral-7B-Instruct-v0.1, publicado en Hugging Face por el usuario BojanaBas. El repositorio contiene únicamente los pesos del adaptador (tamano aproximado de 0,1 GB), no el modelo completo, y esta etiquetado con la libreria `peft`, lo que indica que debe cargarse junto con el modelo base original de Mistral AI.

El adaptador se ha afinado sobre el dataset `BojanaBas/PQAref`, orientado a preguntas y respuestas en el dominio biomedico segun la referencia al paper de BioNLP (ACL Anthology 2024.bionlp-1.44). El entrenamiento empleo cuantizacion de 4 bits con `bitsandbytes` (tipo fp4, `compute_dtype` bfloat16) y PEFT 0.5.0, una configuracion tipica de QLoRA para reducir requisitos de memoria en GPUs consumer.

Su relevancia es limitada: se trata de un experimento academico con 3 descargas y 0 likes, sin pipeline declarado ni resultados de benchmarks publicados. Resulta util unicamente como referencia para quienes investiguen fine-tuning eficiente con LoRA sobre Mistral en tareas de QA biomedica, o para reproducir el experimento del paper asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Mistral-7B-Instruct-v0.1 (transformer decoder-only) |
| Parametros totales | No disponible (el adaptador ocupa ~0,1 GB; el modelo base Mistral-7B tiene ~7,24 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Mistral-7B-Instruct-v0.1 soporta 8K tokens, 32K en versiones posteriores; dato no confirmado para este adaptador) |
| Tipos de cuantizacion | Entrenado con bitsandbytes 4-bit (fp4, `compute_dtype` bfloat16); no se especifican formatos de inferencia |
| Idiomas soportados | Ingles (`en`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Pesos PEFT (adaptador LoRA); no se indica GGUF ni safetensors completos |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango no especificado montado sobre Mistral-7B-Instruct-v0.1, un transformer decoder-only con atencion de ventana deslizante y 7,24 mil millones de parametros en su version base. La model card no detalla el rango del adaptador, los modulos objetivo ni la tasa de aprendizaje; solo indica que se uso PEFT 0.5.0 y cuantizacion 4-bit de bitsandbytes con `bnb_4bit_quant_type: fp4` y `bnb_4bit_compute_dtype: bfloat16`, lo que corresponde a un esquema QLoRA estandar.

El dataset de entrenamiento es `BojanaBas/PQAref`, referenciado en el paper de BioNLP 2024 (ACL Anthology 2024.bionlp-1.44). No se proporcionan datos sobre numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones adicional. Tampoco se documentan innovaciones tecnicas mas alla del propio uso de LoRA con cuantizacion 4-bit.

## Capacidades

- Generacion de texto en ingles heredada del modelo base Mistral-7B-Instruct-v0.1.
- Respuesta a preguntas en el dominio biomedico, presumiblemente segun el dataset `PQAref` del paper asociado.
- Razonamiento y generacion de codigo basicos, heredados del modelo base (no verificados especificamente para este adaptador).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion academica en QA biomedica: el adaptador puede cargarse sobre Mistral-7B-Instruct-v0.1 para responder preguntas de dominio medico segun el dataset `PQAref`, sirviendo como linea base en experimentos de fine-tuning eficiente.
- Reproduccion de resultados del paper BioNLP 2024: util para validar los hallazgos de ACL Anthology 2024.bionlp-1.44 en entornos con GPU de memoria limitada gracias a la cuantizacion 4-bit.
- Fine-tuning experimental con QLoRA: el repositorio documenta una configuracion concreta (PEFT 0.5.0, bitsandbytes fp4, bfloat16) que puede replicarse como plantilla para otros adaptadores sobre Mistral.
- Prototipado de asistentes de preguntas frecuentes en ingles: con el modelo base cargado, el adaptador puede integrarse en demos de QA sobre textos de referencia, aunque sin garantias de calidad en produccion.
- Evaluacion comparativa de adaptadores LoRA: al ser un adaptador pequeno (0,1 GB), es facil de intercambiar y comparar frente a otros adaptadores sobre el mismo modelo base en pipelines de evaluacion.
- Docencia y formacion en tecnicas PEFT: el repositorio ilustra el flujo completo de carga de un adaptador con `peft` sobre un modelo cuantizado, util como ejemplo practico en cursos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB en disco; el modelo base Mistral-7B-Instruct-v0.1 requiere cargarse aparte.
- VRAM estimada para inferencia con el modelo base en FP16: en torno a 14-15 GB; en cuantizacion 4-bit: aproximadamente 4-6 GB (estimacion estandar para modelos de 7B, no confirmada en la model card).
- GPU recomendadas: A100, H100, L4 o RTX 3090/4090 para FP16; GPUs consumer con 8 GB o mas para cuantizacion 4-bit.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas si se usa el modelo base cuantizado.
- Opciones de despliegue: la libreria indicada es `peft`, por lo que la carga natural es con `transformers` + `peft`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BojanaBas/Mistral-7B-Instruct-v0.1-pqa-10 | Adaptador LoRA sobre 7B | No disponible | AGPL-3.0 | 3 descargas, 0 likes | Adaptador experimental de QA biomedica |
| Mistral-7B-Instruct-v0.1 (modelo base) | ~7,24B | 8K (segun documentacion original de Mistral AI) | Apache 2.0 | Ampliamente disponible | Modelo base sobre el que se monta el adaptador |
| Mistral-7B-Instruct-v0.2 | ~7,24B | 32K | Apache 2.0 | Ampliamente disponible | Version posterior con contexto ampliado |
| Adaptadores LoRA sobre Mistral en HF | Variable | Depende del base | Variable | Variable | No hay comparativa directa disponible en la informacion proporcionada |

La licencia AGPL-3.0 del adaptador es mas restrictiva que la Apache 2.0 del modelo base, lo que afecta a su uso en productos propietarios.

## Limitaciones y advertencias

- Licencia AGPL-3.0: implica obligaciones de copyleft fuerte; el uso comercial en productos cerrados puede requerir liberar el codigo fuente, lo que limita su adopcion en produccion.
- Solo ingles: la etiqueta `language: en` indica que no se ha validado en castellano ni en otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base en QA biomedica.
- Riesgo de alucinacion: heredado del modelo base Mistral-7B-Instruct-v0.1, especialmente en dominio medico, donde los errores pueden tener consecuencias graves.
- Repositorio con muy baja adopcion (3 descargas, 0 likes): no hay comunidad que valide su calidad ni mantenimiento.
- Requiere cargar el modelo base completo: el adaptador no es autonomo; hay que descargar Mistral-7B-Instruct-v0.1 por separado.
- Model card incompleta: faltan detalles de entrenamiento (rango LoRA, modulos objetivo, hiperparametros, numero de pasos) que dificultan la reproducibilidad.
- Fecha de actualizacion del repositorio (2026-12-21) posterior a la creacion (2024-04-15): puede indicar cambios no documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/BojanaBas/Mistral-7B-Instruct-v0.1-pqa-10
- Dataset: https://huggingface.co/datasets/BojanaBas/PQAref
- Paper (ACL Anthology): https://aclanthology.org/2024.bionlp-1.44/
