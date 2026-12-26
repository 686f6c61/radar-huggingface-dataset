# aryai-Labs/aryai-cyber-flux

## Resumen

Arya AI Cyber Flux es un modelo ajustado con LoRA para análisis de seguridad defensiva, orientado a leer registros (logs), resumir incidentes y explicar configuraciones en indonesio e inglés. Lo publica la organización aryai-Labs a partir de la familia Qwen 3.5 de 4B y 9B de parámetros, con el ajuste realizado mediante PEFT y Unsloth. El repositorio distribuye múltiples artefactos: adaptadores LoRA en safetensors, cuantizaciones GGUF y un proyector visual (mmproj) para la entrada image-text-to-text.

El modelo no es genérico: su propuesta de valor es separar de forma explícita hechos, suposiciones y verificaciones pendientes a partir de evidencias de seguridad. La model card insiste en que el usuario aporte las evidencias (logs ya anonimizados) y en que el modelo solo genera texto, sin ejecutar herramientas ni acceder a servicios. Su relevancia práctica estriba en que cubre un hueco poco atendido por los modelos instruct genéricos: el triaje de incidentes en indonesio y con respuestas que admitan incertidumbre.

El repositorio ocupa 107,1 GB e incluye cuantizaciones GGUF de los modelos base, adaptadores LoRA separados y copias de seguridad de sesiones de chat, además de archivos de evaluación. El checkpoint GGUF Q6_K recomendado para chat local de 9B pesa aproximadamente 7,56 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (fine-tuning con LoRA/PEFT sobre base densa) |
| Parametros totales | Variantes sobre bases de 4B y 9B (los adaptadores LoRA añaden un conjunto reducido de pesos; el recuento exacto de parámetros totales no está disponible) |
| Parametros activos | No disponible (no es una arquitectura MoE según la información disponible) |
| Longitud de contexto | No disponible; el ejemplo de la model card invoca llama.cpp con `-c 4096` |
| Tipos de cuantizacion | GGUF Q6_K (también se menciona un archivo mmproj para el proyector visual); no se detallan otras cuantizaciones |
| Idiomas soportados | `id` (indonesio) y `en` (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores LoRA) y GGUF (chat local con llama.cpp) |

Nota sobre artefactos: el directorio principal contiene la configuración y los pesos del adaptador LoRA de 4B; el subdirectorio `lora_adapter/` contiene el LoRA de 9B (rank 16). Quien use PEFT debe seleccionar la subcarpeta correcta para no cargar el adaptador de 4B por error.

## Arquitectura y entrenamiento

El modelo parte de puntos de partida Qwen 3.5 (9B y 4B) y aplica ajuste mediante LoRA con PEFT y Unsloth. La model card lista como modelos base a continuación `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic` y `unsloth/Qwen3.5-9B`, lo que indica dos linajes distintos: una rama de 9B sobre Qwen3.5-9B y una rama de 4B sobre una derivada etiquetada como DeepSeek-V4-Pro de 4B. El adaptador de 9B declarado en el subdirectorio `lora_adapter/` usa rank 16.

No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de preferencia. El material de entrenamiento se aloja en un bucket de dataset (`aryai-Labs/aryai-cyber-flux-dataset`), pero su contenido no se detalla en la información disponible. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal. La model card sí explicita un objetivo de comportamiento: que el modelo distinga entre hechos observados, hipótesis y elementos que requieren verificación, a partir de la evidencia aportada.

## Capacidades

- Generación de texto en indonesio e inglés, con formato conversacional.
- Análisis de seguridad defensiva: lectura de logs, correlación de eventos y resumen de incidentes.
- Explicación de configuraciones (por ejemplo, de sistemas de copia de seguridad o herramientas de seguridad) y propuesta de acciones de verificación.
- Distinción explícita entre hechos, suposiciones y puntos pendientes de comprobar.
- Etiquetado con capacidades de tool calling en los metadatos del repositorio, pero la model card aclara que el modelo solo emite texto y que la invocación de herramientas la realiza un componente externo (AryaBot).
- Soporte multilingüe limitado a indonesio e inglés; no se declaran otros idiomas.
- Entrada image-text-to-text habilitada mediante el proyector visual (`mmproj`) separado, orientada a la variante con visión heredada del modelo base.
- No se documentan modo de razonamiento extendido (etiquetas think), audio ni capacidades de agente autónomo.

## Casos de uso

- Triaje de alertas de SIEM: el modelo recibe extractos de logs debidamente anonimizados y produce un resumen del incidente separando evidencias de hipótesis. Es adecuado porque su ajuste está orientado precisamente a no afirmar más de lo que respaldan los datos.
- Explicación de configuraciones de copia de seguridad y recuperación: ante una configuración o un informe de backup, explica qué está cubierto y qué riesgos de restauración quedan abiertos, en indonesio o inglés.
- Redacción de informes de incidente en indonesio: para equipos de seguridad locales, evita la traducción manual de salidas en inglés y mantiene la terminología técnica.
- Asistente de verificación de hipótesis en investigaciones forenses: se le presentan dos eventos contradictorios (por ejemplo, un backup correcto y un fallo de restauración seis minutos después) y devuelve una lectura cautelosa con pasos de comprobación reproducibles.
- Apoyo a analistas junior en laboratorios de prácticas: funciona como coach que describe qué evidencia falta antes de concluir, con un modelo de 4B o 9B que cabe en hardware modesto gracias a la cuantización Q6_K.
- Chat operativo local con llama.cpp: el archivo GGUF Q6_K de 9B (~7,56 GB) permite despliegue en estación de trabajo sin dependencias de servicio externo, útil en entornos con datos sensibles que no pueden salir de la red.
- Clasificación y estructuración básica de incidencias: pese a las limitaciones observadas en la validación de JSON (ver benchmarks), puede servir como primer paso de extracción de campos antes de una validación programática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La evaluación existente se limita a pruebas internas sobre el adaptador LoRA de 4B, no sobre la variante de 9B.

| Prueba | Resultado |
|---|---|
| Conjunto `evaluation.json` | 41 prompts con respuesta del modelo base, resultado del entrenamiento y referencia (resultados agregados no publicados en la model card) |
| Conjunto `bilingual_review.json` | 12 prompts en indonesio y 12 en inglés (resultados agregados no publicados) |
| Completitud de claves JSON (prueba pequeña) | Modelo base: 2 de 2 casos; modelo entrenado: 1 de 2 casos |
| Rendimiento de la variante 9B | No medida con la misma batería |

El dato más relevante para producción es que el ajuste de 4B empeoró la conformidad de salida JSON en la prueba reducida (de 2/2 a 1/2), lo que obliga a validar la salida estructurada antes de consumirla.

## Requisitos de hardware

- VRAM para el GGUF Q6_K de 9B: el archivo pesa unos 7,56 GB, a lo que hay que sumar memoria para el contexto y los buffers de inferencia; la model card advierte explícitamente que el tamaño del archivo no cubre esa memoria.
- GPUs recomendadas: no se especifican modelos concretos en la información disponible. Por peso de los artefactos, el Q6_K de 9B es viable en GPU de consumo con 12-16 GB de VRAM o en GPU de gama profesional; el adaptador de 4B reduce el requisito.
- Inferencia en CPU: posible con llama.cpp en el caso Q6_K de 9B, con latencia no documentada.
- Despliegue: llama.cpp (comando de ejemplo con `-cnv -c 4096`), transformers con PEFT para los adaptadores, y endpoints compatibles según el tag `endpoints_compatible`.
- No se publican cifras de latencia ni de throughput. Los Spaces de la organización corren sobre ZeroGPU, pero no se detalla el hardware subyacente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento comparado | Disponibilidad |
|---|---|---|---|---|---|
| aryai-cyber-flux (este) | bases 4B y 9B con LoRA | no disponible (ejemplo con 4096) | Apache 2.0 | Solo evaluación interna de 24+41 prompts en 4B | Hugging Face, GGUF y LoRA |
| Qwen3.5-9B (unsloth) | 9B | no disponible en esta ficha | no disponible en esta ficha | No comparable con este ajuste; sin datos en la información disponible | Hugging Face |
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9B | no disponible | no disponible | Es la base del adaptador de 9B; sin métricas publicadas en la información disponible | Hugging Face |
| Arya cyber-flux-4b-lora / 10b-lora | adaptadores de 4B y 9B | no disponible | no disponible | Hermanos del ecosistema AryaBot | Hugging Face |

No hay datos suficientes para establecer una comparación cuantitativa con alternativas de seguridad defensiva de la competencia.

## Limitaciones y advertencias

- El modelo solo genera texto: no ejecuta tools ni accede a servicios. La model card advierte de no asumir que una acción se ha llevado a cabo sin el resultado del componente correspondiente.
- Riesgo de alucinación en el dominio de seguridad: trata de mitigarlo exigiendo separar hechos de hipótesis, pero la evaluación publicada es muy pequeña (41 prompts y 24 bilingües) y no cubre la variante 9B.
- Conformidad con JSON degradada tras el ajuste de 4B en la prueba reducida (1 de 2 frente a 2 de 2 del base); hay que validar la salida estructurada siempre.
- Cobertura lingüística restringida a indonesio e inglés; sin datos para otros idiomas.
- Los modelos base de la rama 4B y 9B llevan la etiqueta "uncensored/heretic", lo que puede aumentar la probabilidad de respuestas sin filtros en temas sensibles; no es un modelo alineado para uso en atención al público sin capas de moderación.
- Licencia Apache 2.0 para este repositorio, pero deben revisarse las condiciones de los modelos base y del dataset antes de redistribuir derivados.
- El repositorio mezcla adaptadores de 4B y 9B: cargar el directorio principal con PEFT carga el de 4B, no el de 9B.
- El proyector visual (`mmproj`) es un archivo aparte y solo afecta a la entrada de imagen; para chat de texto basta el GGUF.
- No se ha medido el rendimiento de la variante 9B con la misma batería que la de 4B.
- Los logs con datos personales deben anonimizarse antes de introducirlos; el modelo no ofrece garantías de privacidad ni de cumplimiento normativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aryai-Labs/aryai-cyber-flux
- Directorio GGUF: https://huggingface.co/aryai-Labs/aryai-cyber-flux/tree/main/gguf/arya_gguf
- GGUF Q6_K de 9B: https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/gguf/arya_gguf/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic.Q6_K.gguf
- Adaptador LoRA 9B: https://huggingface.co/aryai-Labs/aryai-cyber-flux/tree/main/lora_adapter
- Adaptador LoRA 4B (directorio principal): https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/adapter_model.safetensors
- Configuración del adaptador 4B: https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/adapter_config.json
- Copias de seguridad de chat: https://huggingface.co/aryai-Labs/aryai-cyber-flux/tree/main/backups/chat
- Evaluación: https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/evaluation.json
- Revisión bilingüe: https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/bilingual_review.json
- Adapter 4B del ecosistema: https://huggingface.co/aryai-Labs/aryai-cyber-flux-4b-lora
- Adapter etiquetado como 10B: https://huggingface.co/aryai-Labs/aryai-cyber-flux-10b-lora
- Bucket de dataset: https://huggingface.co/buckets/aryai-Labs/aryai-cyber-flux-dataset
- Bucket de modelo: https://huggingface.co/buckets/aryai-Labs/aryai
- Arya AI Chat API (Space): https://huggingface.co/spaces/aryatyara/qwen4-chat-api
- DeepSeek API (Space): https://huggingface.co/spaces/aryatyara/deepseek-uncensored-api
- Perfil del desarrollador: https://huggingface.co/aryatyara
- Modelo base 9B: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo base 4B: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Modelo base Qwen3.5-9B: https://huggingface.co/unsloth/Qwen3.5-9B
