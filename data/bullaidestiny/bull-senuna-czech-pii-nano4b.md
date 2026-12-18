# BullAIDestiny/bull-senuna-czech-pii-nano4b

## Resumen

Bull Senuna Czech PII Nano 4B es un modelo de lenguaje especializado en deteccion y anonimizacion de informacion personal (PII) en checo y eslovaco, desarrollado por BullAIDestiny. Se trata de un fine-tune del modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, orientado a tareas de cumplimiento del RGPD (GDPR) y reconocimiento de entidades nombradas (NER) en entornos conversacionales.

Con aproximadamente 3.970 millones de parametros y una arquitectura de tipo Nemotron H (hibrida, segun el tag `nemotron_h`), el modelo se distribuye en formato safetensors y esta disenado para su uso en flujos de anonimizacion de texto en checo y eslovaco. Su relevancia actual radica en la creciente demanda de soluciones locales y de codigo abierto para el tratamiento conforme al RGPD de datos personales en lenguas eslavas occidentales, donde los modelos generalistas suelen tener un rendimiento limitado.

El acceso al repositorio es restringido (gated), lo que exige aceptar las condiciones de la licencia NVIDIA Nemotron Open Model License antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (hibrida, segun tag del Hub) |
| Parametros totales | 3.973.556.832 (~4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | cs (checo), sk (eslovaco) |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, un modelo de aproximadamente 4.000 millones de parametros etiquetado en el Hub como `nemotron_h`, lo que sugiere una arquitectura hibrida propia de la familia Nemotron. El fine-tune se ha realizado por BullAIDestiny para especializarlo en deteccion y anonimizacion de PII en checo y eslovaco, con enfasis en conversaciones y cumplimiento del RGPD.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset de fine-tune, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas adicionales especificas del fine-tune en la informacion proporcionada.

## Capacidades

- Generacion de texto en checo y eslovaco.
- Deteccion de informacion personal identificable (PII) en texto.
- Anonimizacion de datos personales, orientada a cumplimiento del RGPD.
- Reconocimiento de entidades nombradas (NER).
- Uso conversacional (tag `conversational`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues adicionales fuera de cs/sk: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Anonimizacion de registros de atencion al cliente: el modelo puede procesar transcripciones o chats en checo y eslovaco para enmascarar nombres, direcciones, numeros de telefono y documentos de identidad antes de almacenarlos o analizarlos, facilitando el cumplimiento del RGPD en centros de soporte.
- Cumplimiento normativo en sector sanitario: aplicable al tratamiento de historiales clinicos en checo o eslovaco, donde es necesario eliminar identificadores personales antes de compartir datos con terceros o para investigacion.
- Preprocesado de datasets para entrenamiento de modelos: permite limpiar corpus en checo y eslovaco de PII antes de usarlos en pipelines de entrenamiento, reduciendo riesgos legales.
- Enmascaramiento en flujos de correo y documentacion interna: integrable en pipelines de procesamiento documental para redactar informacion sensible en comunicaciones internas de empresas con operaciones en Republica Checa o Eslovaquia.
- Deteccion de fugas de datos en registros: util para auditar logs o bases de datos en busca de PII no autorizada en entornos de desarrollo y staging.
- Asistencia a equipos juridicos y de proteccion de datos: el modelo puede servir como primera capa de revision automatica de documentos para localizar entidades personales antes de la revision humana.
- Generacion de texto conversacional en cs/sk: aunque su especializacion es PII, el modelo conserva capacidad generativa en ambos idiomas para tareas auxiliares de dialogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa para un modelo de ~4B).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2,5-3 GB (no se han publicado versiones cuantizadas oficiales).
- GPU recomendadas para produccion: NVIDIA A100, H100 o L40S para despliegues con concurrencia; RTX 4090 o RTX 3090 para uso individual o prototipado.
- Compatibilidad con GPU de consumo: si, cabe en GPUs consumer con 8 GB o mas en BF16 y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada en el Hub); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible (el tag `custom_code` puede requerir `trust_remote_code`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bull Senuna Czech PII Nano 4B | ~4B | no disponible | cs, sk | nvidia-nemotron-open-model-license | Gated en Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | ~4B | no disponible | no disponible | nvidia-nemotron-open-model-license | Hugging Face |
| Modelos NER/PII multilingues genericos | no disponible | no disponible | varios | variable | Hugging Face |

El modelo se posiciona como un fine-tune especializado del Nemotron 3 Nano 4B para PII en checo y eslovaco. No se dispone de datos de rendimiento comparativo frente a alternativas especializadas en NER o anonimizacion para estas lenguas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un fine-tune sobre un modelo base, puede heredar sesgos del modelo original.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en tareas de anonimizacion puede omitir entidades o marcar falsos positivos, por lo que se recomienda validacion humana en entornos criticos.
- Limitaciones de contexto o idioma: el modelo esta orientado a checo y eslovaco; su rendimiento en otros idiomas no esta documentado. La longitud de contexto no se especifica.
- Restricciones de licencia: la NVIDIA Nemotron Open Model License puede imponer condiciones especificas para uso comercial; es necesario revisar los terminos antes de desplegar en produccion.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face.
- Requiere `trust_remote_code` probablemente debido al tag `custom_code` y la arquitectura `nemotron_h`.
- No se han publicado benchmarks que permitan evaluar su precision en deteccion de PII.
- El numero de descargas (9) y likes (1) indica un modelo muy reciente y con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/BullAIDestiny/bull-senuna-czech-pii-nano4b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
