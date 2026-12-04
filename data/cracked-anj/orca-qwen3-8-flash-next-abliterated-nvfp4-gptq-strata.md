# Cracked-ANJ/Orca-Qwen3.8-Flash-Next-Abliterated-NVFP4-GPTQ-Strata

## Resumen

Orca-Qwen3.8-Flash-Next-Abliterated-NVFP4-GPTQ-Strata es una cuantización comunitaria del modelo Qwen3.8-Flash-Next, un transformer de tipo mezcla de expertos (MoE) con capacidades de visión y lenguaje desarrollado originalmente por el equipo Qwen de Alibaba. Esta variante, publicada por el usuario Cracked-ANJ, aplica un proceso de "abliteración" (eliminación de direcciones de rechazo en el espacio de activaciones) sobre el modelo base no censurado de OrcaRouter, y posteriormente lo cuantiza en formato NVFP4 con GPTQ y un esquema denominado Strata. El resultado es un modelo de 125.743.801.216 parámetros totales orientado a inferencia eficiente en GPUs con soporte de FP4.

El modelo resuelve el problema de desplegar un MoE de gran tamaño con capacidades multimodales (image-text-to-text) en hardware moderno con precisión reducida, manteniendo el comportamiento conversacional y la ventana de contexto extendida del modelo original. Su relevancia actual radica en la combinación de cuantización de cuarta generación (NVFP4), soporte de decodificación multi-token (MTP) y una orientación explícita a casos de uso sin restricciones de contenido, lo que lo hace atractivo para investigación sobre alineación y para despliegues donde el filtrado por defecto resulta limitante.

La ficha se basa exclusivamente en los metadatos disponibles en Hugging Face; no se han publicado resultados de benchmarks ni detalles completos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP y capacidades vision-language |
| Parametros totales | 125.743.801.216 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 con GPTQ y esquema Strata (repo también etiquetado como gguf) |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (NVFP4-GPTQ), GGUF referenciado en tags |
| Pipeline | image-text-to-text |
| Tamano del repo | 198,5 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos (MoE) con módulos de decodificación multi-token (MTP), lo que permite generar varios tokens por paso y mejorar el throughput en inferencia. Incorpora además una torre de visión que habilita la entrada de imágenes junto con texto, dando lugar al pipeline image-text-to-text. La variante aquí descrita hereda esa arquitectura y añade un proceso de abliteración aplicado sobre la versión no censurada de OrcaRouter, que elimina direcciones de activación asociadas a rechazos.

El entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no está detallado en la información proporcionada. La contribución de esta ficha se limita al proceso de cuantización: NVFP4 con GPTQ reduce los pesos a 4 bits de coma flotante con escala por bloque, y el esquema Strata (no documentado en los metadatos) parece añadir una capa adicional de compresión o reorganización. No se dispone de información sobre el dataset de calibración empleado para el GPTQ ni sobre posibles evaluaciones de degradación tras la cuantización.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Qwen3.8-Flash-Next.
- Procesamiento de imágenes junto con texto (image-text-to-text), incluyendo descripción y respuesta a preguntas visuales.
- Decodificación multi-token (MTP) para acelerar la generación.
- Comportamiento "uncensored" gracias a la abliteración, con menor tendencia a rechazar peticiones.
- Soporte de tool calling y function calling: no confirmado explícitamente en los metadatos, aunque el modelo base Qwen suele incluirlo.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües limitadas a en y zh según los tags.

## Casos de uso

- Investigación sobre alineación y abliteración: permite estudiar cómo la eliminación de direcciones de rechazo afecta al comportamiento del modelo en tareas sensibles, comparando con la versión original sin cuantizar.
- Despliegue multimodal en producción con restricciones de VRAM: la cuantización NVFP4 reduce el peso del MoE de 125,7 mil millones de parámetros, permitiendo servir el modelo en GPUs con soporte FP4 (por ejemplo, Blackwell) donde la versión en BF16 no cabría.
- Asistentes conversacionales sin filtrado por defecto: útil en entornos de investigación creativa o generación de contenido donde los rechazos del modelo base resultan limitantes.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios combinándolos con instrucciones textuales.
- Evaluación de cuantizaciones: sirve como referencia para medir la degradación de calidad de NVFP4-GPTQ frente al modelo en precisión completa en tareas de razonamiento y visión.
- Generación de código y texto técnico en inglés y chino: adecuado para pipelines internos donde se requiera un modelo grande con contexto amplio (longitud exacta no disponible) y sin restricciones de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 125,7 mil millones de parámetros en NVFP4 (aproximadamente 4 bits por peso más escalas), el peso ronda los 65-70 GB; se requiere al menos una GPU de 80 GB para inferencia con overhead, o varias GPUs para mayor contexto y batch.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) por soporte nativo de NVFP4; también A100/H100 de 80 GB si el runtime soporta la emulación o conversión de NVFP4.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin offloading a CPU/RAM, lo que degradaría gravemente el throughput de un MoE de este tamaño.
- Opciones de despliegue: vLLM y TGI para NVFP4 (verificar soporte del formato Strata); llama.cpp/Ollama para la variante GGUF referenciada en tags; el pipeline image-text-to-text requiere runtimes con soporte multimodal.
- Latencia y throughput: no disponibles. El uso de MTP y NVFP4 debería mejorar el throughput frente a BF16, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| Orca-Qwen3.8-Flash-Next-Abliterated-NVFP4-GPTQ-Strata | 125,7 B (MoE) | no disponible | qwen-community-license-1.0 | gated |
| Qwen/Qwen3.8-Flash-Next (base) | 125,7 B (MoE) | no disponible | qwen-community-license-1.0 | público/gated según variante |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible |
| jpezzulli/OrcaRouter-Qwen3.8-Flash-Next-Uncensored-ModelOpt-NVFP4 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración puede degradar capacidades de razonamiento y coherencia, y elimina salvaguardas de contenido; no es adecuada para aplicaciones orientadas al público general sin moderación externa.
- La cuantización NVFP4-GPTQ introduce pérdida de precisión; no se han publicado evaluaciones de la degradación respecto al modelo en BF16.
- Riesgo de alucinación inherente al modelo base, agravado potencialmente por la cuantización agresiva.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- Licencia qwen-community-license-1.0: revisar condiciones de uso comercial, que pueden incluir restricciones adicionales a las de una licencia Apache o MIT.
- Acceso restringido en Hugging Face: requiere aceptar condiciones, lo que puede complicar la automatización de despliegues.
- El esquema Strata no está documentado en los metadatos; la compatibilidad con runtimes estándar (vLLM, TGI) debe verificarse empíricamente.
- No se han publicado detalles sobre el dataset de calibración del GPTQ ni sobre la composición del entrenamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/Cracked-ANJ/Orca-Qwen3.8-Flash-Next-Abliterated-NVFP4-GPTQ-Strata
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base no censurado: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Variante ModelOpt NVFP4: https://huggingface.co/jpezzulli/OrcaRouter-Qwen3.8-Flash-Next-Uncensored-ModelOpt-NVFP4
