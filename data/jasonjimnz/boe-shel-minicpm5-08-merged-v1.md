# jasonjimnz/BOE-SHEL-minicpm5-08-merged-v1

## Resumen
BOE-SHEL-minicpm5-08-merged-v1 es un modelo de generación de texto en castellano especializado en el ámbito legal, publicado por el usuario jasonjimnz en Hugging Face. Se obtiene a partir del modelo base jasonjimnz/MiniCPM5-2B mediante un fine-tune con LoRA seguido de una fusión de pesos completos (merge_and_unload con PEFT), dando como resultado un checkpoint de instrucciones orientado a tareas legales y conversacionales con etiqueta de idioma "es".

El modelo cuenta con aproximadamente 2.516.756.480 parámetros (unos 2,5 mil millones) y se distribuye en formato safetensors para la librería transformers, con licencia MIT. Pertenece a la línea "BOE-SHEL" de checkpoints encadenados, donde cada iteración entrena sobre el modelo fusionado de la anterior. Es relevante para desarrolladores que buscan un modelo ligero y de licencia permisiva para prototipar asistentes legales o de dominio administrativo en castellano, aunque la información pública sobre su entrenamiento y rendimiento es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en MiniCPM5-2B; detalles completos no disponibles) |
| Parametros totales | 2.516.756.480 (~2,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF, AWQ, GPTQ no publicadas) |
| Idiomas soportados | Castellano como idioma objetivo declarado en tags ("es"); el resto de idiomas no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo deriva de jasonjimnz/MiniCPM5-2B, un transformer causal de aproximadamente 2,5 mil millones de parámetros. El ajuste se realizó con LoRA sobre un dataset privado de tipo JSONL con formato `messages`, centrado en el tema "08" de la línea BOE-SHEL y con orientación legal. Posteriormente los adaptadores LoRA se fusionaron con `merge_and_unload` (PEFT, en CPU) para obtener los safetensors completos.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF o DPO, ni sobre innovaciones técnicas específicas más allá del método descrito (LoRA + merge). El checkpoint corresponde al ckpt-minicpm5-08-it1 y se encadena sobre el modelo fusionado anterior dentro de una cadena de iteraciones.

## Capacidades
- Generación de texto e instrucciones en castellano, con orientación a dominio legal.
- Mantenimiento de conversaciones multi-turno (formato `messages`).
- Aplicaciones de extracción, redacción y resumen de contenido administrativo o normativo (la temática BOE sugiere dominio de Boletín Oficial del Estado).
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo "thinking" (etiquetas think): no disponible en la información publicada.

## Casos de uso
- Asistente de consulta normativa: el modelo puede atender preguntas sobre disposiciones legales en castellano, gestionando conversaciones con el formato `messages` y manteniendo contexto de diálogo gracias a su naturaleza instruct.
- Redacción y reescritura de textos administrativos: puede generar borradores de correos, comunicados o notificaciones con terminología administrativa coherente en castellano.
- Resumen de documentos legales: dentro del contexto que permita el modelo base (no disponible), puede sintetizar párrafos o secciones de normativa para lectura rápida.
- Extracción estructurada de información: con prompts adecuados, puede extraer campos clave de fragmentos legales (fecha, entidad, artículo).
- Prototipado de chatbots legales en entornos locales: al ser un modelo de ~2,5 mil millones de parámetros, es viable ejecutarlo en hardware de gama media para demos o pruebas internas.
- Generación asistida de plantillas y formularios: rellenar o adaptar plantillas administrativas a partir de información proporcionada en el prompt.
- Investigación y evaluación de fine-tunes legales en castellano: sirve como base para experimentos comparativos con otros modelos en el ámbito legal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "sin eval registrado todavía".

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: aproximadamente 5 GB para los pesos más overhead de activaciones (el repo ocupa 5,0 GB).
- En cuantización de 8 bits: aproximadamente 2,5-3 GB (no se proporcionan cuantizaciones oficiales; convendría generarlas).
- En cuantización de 4 bits (si se genera mediante herramientas como llama.cpp o bitsandbytes): aproximadamente 1,5-2 GB.
- GPU recomendadas: cabe en GPUs de consumo como RTX 4090, RTX 3090, RTX 4070 Ti, e incluso en configuraciones con 8 GB de VRAM usando cuantización. Para bf16 completo, modelo cómodo en A10G, L4, A100 o H100.
- Opciones de despliegue: transformers (uso nativo documentado en la model card), text-generation-inference (tag TGI), endpoints compatibles. Soporte de vLLM, llama.cpp u Ollama no está documentado oficialmente, aunque al ser un transformer estándar podría convertirse.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-08-merged-v1 | ~2,5 B | No disponible | MIT | Hugging Face | Sin eval publicado |
| MiniCPM5-2B (base) | ~2,5 B | No disponible | No disponible | Hugging Face | No disponible |
| Otros fine-tunes legales en castellano (~2-7 B) | Varía | Varía | Varía | Hugging Face | No disponible |

La comparativa con alternativas concretas no está disponible dado que no se han documentado benchmarks ni se especifican otros modelos legales en castellano con los que contrastar oficialmente.

## Limitaciones y advertencias
- Sin evaluaciones publicadas: no existen benchmarks que acrediten calidad o seguridad en tareas legales, por lo que no debe usarse en producción sin validación previa.
- Dataset privado: al no publicarse la composición del corpus de entrenamiento, no se puede auditar el sesgo, la cobertura normativa ni posibles contaminaciones.
- Riesgo de alucinación: como todo LLM de ~2,5 B, puede inventar referencias legales, fechas o artículos; en un dominio tan sensible como el jurídico debe verificarse cada salida.
- Ventana de contexto limitada (desconocida): puede no ser suficiente para documentos legales extensos.
- Idiomas: aunque la etiqueta indica "es", no se documenta el grado de bilingüismo; el uso en otros idiomas no está asegurado.
- Modelo de la cadena BOE-SHEL: es una iteración intermedia de una cadena, por lo que puede presentar particularidades derivadas del merges acumulados; sin evaluación no es posible garantizar estabilidad.
- Licencia MIT: permisiva y permite uso comercial, pero no incluye garantías; el usuario asume responsabilidad sobre los resultados.
- Ausencia de soporte documentado para tool calling o agentes: limita su uso en pipelines automatizados complejos sin trabajo adicional.

## Enlaces
- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-08-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
