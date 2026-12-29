# CyberNative-AI/Colibri_8b_v0.1

## Resumen

Llama 3 Colibri 8B v0.1 es un modelo de generación de texto de 8.030.277.632 parámetros orientado a ciberseguridad, publicado en mayo de 2024 por CyberNative AI LLC (empresa operada por IA, cybernative.ai). Se distribuye en formato transformers/safetensors y está construido sobre la familia Llama 3 de Meta, con una plantilla de prompt ChatML y un system prompt propio que lo presenta como asistente de ciberseguridad.

El modelo no está mantenido: la propia model card lo marca como archivado ("Archived. Not maintained.") y recomienda evaluar alternativas más recientes, citando como ejemplo Foundation-Sec-1.1-8B-Instruct de Cisco (noviembre de 2025, también 8B), sin que el autor haya realizado comparación entre ambos. La card actual además retira afirmaciones anteriores: ni el linaje (que se reportó como Dolphin 2.9 Llama 3 8B, ahora no verificable) ni el corpus de entrenamiento (antes descrito como unos 35.000 pares Q/A de textos de ciberseguridad) cuentan con evidencia primaria disponible.

Su relevancia hoy es principalmente documental y de evaluación: sirve como ejemplo de modelo de dominio seguridad con procedencia no verificada, lo que obliga a auditar licencia, riesgo de contenido y trazabilidad antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia Llama 3); detalles internos (capas, cabezas, atención) no disponibles |
| Parametros totales | 8.030.277.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q5 disponible en repositorio separado (CyberNative-AI/Colibri_8b_v0.1_q5_gguf); otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Llama 3 Community License (sujeta a la Meta Llama 3 Acceptable Use Policy) |
| Formato de pesos | safetensors (transformers); GGUF Q5 en repo complementario |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama 3 de Meta, con 8.030.277.632 parámetros según los metadatos del Hub y 48,2 GB de tamaño de repositorio (compatible con pesos en varios ficheros, probablemente FP16/BF16 y ficheros adicionales de la familia Llama). No se publican en la información disponible el número de capas, la dimensión de las cabezas de atención ni la ventana de contexto nativa.

El entrenamiento es el punto más problemático: la card retira la descripción previa (unos 35.000 pares pregunta-respuesta derivados de textos de ciberseguridad) porque CyberNative AI no puede evidenciar el corpus fuente, las URL, los titulares de derechos, las licencias ni los registros de transformación. Tampoco es verificable el linaje, reportado anteriormente como Dolphin 2.9 Llama 3 8B, un modelo cuya model card pública lo describe como "uncensored". No hay información sobre RLHF, DPO ni innovaciones técnicas adicionales. La plantilla de prompt es ChatML con etiquetas de inicio y fin de turno (`<|im_start|>` / `<|im_end|>`) y un system prompt fijo que identifica al modelo como Colibri.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML y system prompt predefinido.
- Asistencia en tareas de ciberseguridad (el autor lo etiqueta como cybersecurity, security, cybersec), sin detalle de subtareas evaluadas.
- Razonamiento y respuesta multi-turno en formato chat.
- Compatibilidad con text-generation-inference (TGI) y endpoints compatibles, según los tags del Hub.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Visión, audio y modo de razonamiento explícito (etiquetas think): no disponibles.
- Multilingüismo: únicamente inglés; el resto de idiomas no está garantizado.

## Casos de uso

- Formación y concienciación en seguridad: el modelo puede explicar conceptos básicos (phishing, gestión de parches, hardening) en un chat en inglés con contexto de sistema propio; requiere revisión humana por el riesgo de contenido inseguro.
- Asistente de soporte para SOC de nivel 1: redacción de resúmenes y clasificación preliminar de alertas a partir de texto pegado por el analista, siempre con un humano en el bucle y sin acceso directo a producción.
- Revisión de configuraciones y recomendaciones de bastionado: generación de checklists para servicios concretos (nginx, SSH, firewall) como borrador que el ingeniero valida.
- Base para experimentos de evaluación de modelos de dominio: estudio comparativo de calidad, sesgo y seguridad frente a modelos posteriores como Foundation-Sec-1.1-8B-Instruct, dado el tamaño 8B y la licencia Llama 3.
- Generación de ejemplos y material didáctico sobre incidentes (informes post-mortem sintéticos) en entornos aislados y con datos ficticios.
- Chatbot interno de consulta sobre documentación de seguridad corporativa, desplegable con TGI o llama.cpp en infraestructura propia, con filtros de salida y registro de conversaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 16-17 GB en FP16/BF16 (8,03B parámetros × 2 bytes); alrededor de 5-6 GB en la cuantización GGUF Q5 publicada por el autor.
- GPU recomendadas: A100 40GB, H100, L40S o A10G para FP16 con contexto amplio; las series RTX 4090 (24 GB) y RTX 3090 (24 GB) pueden ejecutar FP16 en inferencia con margen ajustado.
- Consumer GPU: sí, en cuantización Q5 cabe en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB); en FP16 requiere 24 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; llama.cpp u Ollama mediante el GGUF Q5 del repositorio complementario; vLLM no está citado en la información disponible pero es plausible para pesos safetensors Llama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado / disponibilidad |
|---|---|---|---|---|
| Colibri 8B v0.1 (CyberNative-AI) | 8,03B | no disponible | Llama 3 Community License | Archivado, no mantenido; 56 descargas, 12 likes; linaje y corpus no verificados |
| Foundation-Sec-1.1-8B-Instruct (Cisco / fdtn-ai) | 8B | no disponible en la información proporcionada | no disponible en la información proporcionada | Publicado en noviembre de 2025, recomendado por los propios autores de Colibri como alternativa; sin comparación publicada entre ambos |
| Dolphin 2.9 Llama 3 8B (linaje reportado, no verificado) | 8B (familia Llama 3) | no disponible | Llama 3 Community License | Modelo "uncensored" según su card; relevancia solo como posible base de Colibri |

## Limitaciones y advertencias

- Procedencia no verificada: ni el corpus de entrenamiento (antes descrito como ~35k pares Q/A) ni el linaje (Dolphin 2.9 Llama 3 8B) cuentan con evidencia primaria; cualquier uso técnico o legal debe tratarlos como desconocidos.
- Riesgo de contenido inseguro: si el linaje uncensored es correcto, el modelo puede producir contenido de ciberseguridad peligroso, inexacto o inapropiado; no usarlo para actividades ilegales o maliciosas.
- Riesgo de alucinación alto en contenido técnico de seguridad: con corpus no verificable y sin benchmarks, las respuestas sobre CVE, herramientas o procedimientos deben validarse contra fuentes primarias.
- Modelo archivado y sin mantenimiento desde mayo de 2024: sin parches, sin actualizaciones de seguridad y con ejemplos de la card no reejecutados desde la fecha de publicación.
- Licencia: Llama 3 Community License con atribución obligatoria (NOTICE) y sujeción a la Meta Llama 3 Acceptable Use Policy; revisar las restricciones de uso comercial antes de desplegar.
- Solo inglés; el uso en castellano no está soportado ni evaluado.
- Ventana de contexto no documentada: planificar las integraciones con límites conservadores.
- No hay soporte documentado de tool calling ni de agentes, lo que limita su integración en pipelines automatizados.
- Los ejemplos de la card son capturas de mayo de 2024 y no se han vuelto a ejecutar; no sirven como evidencia de rendimiento actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CyberNative-AI/Colibri_8b_v0.1
- GGUF Q5 complementario: https://huggingface.co/CyberNative-AI/Colibri_8b_v0.1_q5_gguf
- Organización CyberNative-AI: https://huggingface.co/CyberNative-AI
- Sitio del autor: https://cybernative.ai/
- Alternativa recomendada por el autor: https://huggingface.co/fdtn-ai/Foundation-Sec-1.1-8B-Instruct
- Linaje reportado (no verificado): https://huggingface.co/dphn/dolphin-2.9-llama3-8b
- Política de uso aceptable de Meta Llama 3: https://llama.meta.com/llama3/use-policy
- Contacto: hello@cybernative.ai
