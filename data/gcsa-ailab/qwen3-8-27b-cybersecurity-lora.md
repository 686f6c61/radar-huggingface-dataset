# GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA

## Resumen
Qwen3.8-27B-CyberSecurity-LoRA es un adaptador PEFT LoRA de rango 16 publicado por GCSA-AiLab sobre la base Qwen/Qwen3.8-27B y su derivado interno Qwen3.8-27B-Abliterated-MTP-Archive. El adaptador contiene 79.691.776 parametros entrenables y se distribuye en un repositorio de 0,3 GB en formato safetensors, sin pesos completos del modelo base.

El proposito declarado es permitir una comparacion controlada en tareas defensivas de ciberseguridad: se entregan al modelo base registros redactados y reglas de auditoria, y se contrasta el resultado con y sin adaptador en aspectos como la reconstruccion de lineas temporales, la citacion de evidencias y el marcado de informacion ausente. El pipeline declarado es image-text-to-text, heredado del modelo base, que acepta texto, imagenes y video como entrada.

Es relevante ahora porque combina un adaptador ligero y auditable con un modelo de 27B denso de contexto nativo de 262.144 tokens (hasta 1.000.000 con YaRN) y prediccion multi-token, lo que encaja con analisis de registros y alertas de gran volumen. La model card advierte de que el filtrado de seguridad ha sido reducido de forma significativa, lo que limita su uso a entornos de investigacion y controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre modelo base denso de 64 capas; cada grupo combina 3 capas Gated DeltaNet con 1 capa de atencion con compuerta; soporte de prediccion multi-token (MTP) |
| Parametros totales | 79.691.776 parametros de adaptador (rango 16); parametros del modelo base: 27B |
| Parametros activos | No aplica (modelo base denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos en el base; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT; los pesos base se suministran por separado) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen3.8-27B, un modelo denso de 27.000 millones de parametros y 64 capas que combina en cada grupo tres capas Gated DeltaNet (atencion lineal recurrente) y una capa de atencion con compuerta, e incluye prediccion multi-token. La entrada admite texto, imagenes y video, y la salida puede ser texto, codigo o peticiones de llamada a herramientas. El esfuerzo de razonamiento es ajustable por peticion.

El adaptador es un LoRA de rango 16 con 79.691.776 parametros. Las etiquetas del repositorio indican refuerzo (reinforcement-learning), ciberseguridad y la libreria peft, pero la model card no documenta el numero de tokens de entrenamiento, la composicion del conjunto de datos, la tecnica de alineacion concreta (RLHF, DPO u otra) ni la receta de entrenamiento. El modelo base declarado es Qwen/Qwen3.8-27B, y el adaptador se referencia asimismo frente a GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive, un checkpoint interno derivado cuyo detalle se remite a las guias de idioma del repositorio.

## Capacidades
- Comprension de imagenes y video: lectura de diagramas tecnicos y documentos, y respuesta a preguntas sobre videos.
- Generacion de texto y codigo, con planificacion de tareas multi-paso y revision de los pasos siguientes a partir de resultados de herramientas.
- Peticiones de llamada a herramientas (tool calling) como tipo de salida.
- Razonamiento con esfuerzo ajustable por peticion y prediccion multi-token para acelerar la generacion.
- Analisis defensivo de ciberseguridad segun el caso de uso declarado: lineas temporales de eventos, citacion de evidencias y deteccion de informacion faltante sobre registros redactados y reglas de auditoria.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso
- Triaje de alertas SIEM: el adaptador procesa registros redactados de gran volumen aprovechando la ventana de 262.144 tokens del base, reconstruye la linea temporal de un incidente y cita la evidencia correspondiente a cada afirmacion.
- Auditoria de registros con reglas explicitas: se compara la salida con y sin adaptador para validar que la herramienta senala campos ausentes o truncados antes de emitir conclusiones, un requisito habitual en procesos de cumplimiento.
- Revision de configuraciones y cambios de infraestructura: a partir de diagramas o documentos tecnicos entregados como imagen, el modelo puede senalar desviaciones respecto a una linea base de seguridad documentada.
- Analisis de documentos y politicas: extraccion de requisitos desde PDF o imagenes escaneadas y mapeo frente a controles, usando la entrada multimodal del base.
- Apoyo a respuesta a incidentes: generacion de borradores de cronologia y de preguntas de seguimiento cuando falta informacion en los registros aportados.
- Evaluacion comparativa de adaptadores: uso del LoRA como referencia reproducible en experimentos internos de ajuste, dado su tamano reducido (0,3 GB) y su rango fijo (16).
- Asistente de documentacion tecnica de seguridad: redaccion de informes y procedimientos con citas a las fuentes proporcionadas en el contexto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El adaptador no puede ejecutarse de forma autonoma: requiere cargar el modelo base Qwen/Qwen3.8-27B, por lo que el requisito de VRAM lo determina el base, no los 0,3 GB del LoRA.
- Con 27B parametros densos, la inferencia en fp16/bf16 exige del orden de 54 GB de VRAM unicamente para pesos, mas margen para cache KV y activaciones; no disponible un dato oficial.
- GPU recomendadas para el base en precision completa: A100 80 GB, H100 80 GB o varias GPU con reparto de tensor.
- En GPU de consumo: el base completo no cabe en una RTX 4090 (24 GB) en 16 bits; cabria en configuraciones cuantizadas a 4 bits, no confirmadas en la informacion disponible.
- Opciones de despliegue: no documentadas en el repositorio; PEFT permite cargar el adaptador sobre el base mediante la libreria peft. No hay informacion sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-CyberSecurity-LoRA | LoRA de 79.691.776 sobre base denso de 27B | 262.144 (1.000.000 con YaRN) en el base | Adaptador de ciberseguridad defensiva con entrada multimodal | No disponible | Hugging Face, 62 descargas |
| Qwen/Qwen3.8-27B | 27B densos | 262.144 (1.000.000 con YaRN) | Modelo base multimodal | No disponible en la informacion proporcionada | Hugging Face |
| GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive | Base Qwen3.8-27B | No disponible | Checkpoint interno derivado | No disponible | Hugging Face |

No se dispone de datos de rendimiento que permitan comparar numericamente este adaptador con alternativas de la misma tarea.

## Limitaciones y advertencias
- Filtrado de seguridad reducido de forma significativa: el autor advierte de riesgo de salidas sensibles, controvertidas o inapropiadas, y de que el modelo no es adecuado para todos los publicos ni para entornos publicos o con menores.
- Ausencia de garantias de seguridad por defecto; el autor declina responsabilidad sobre las consecuencias de uso.
- Uso recomendado en investigacion, pruebas o entornos controlados, evitando produccion directa o aplicaciones comerciales de cara al publico.
- Se recomienda monitorizacion en tiempo real y revision humana de las salidas.
- Licencia no disponible: no puede confirmarse si se permite el uso comercial del adaptador ni del modelo base.
- El adaptador no incluye pesos base; es necesario descargar un modelo compatible de forma separada.
- Idiomas soportados no documentados, por lo que no se garantiza cobertura multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en tareas de auditoria conviene exigir citas verificables a los registros de entrada.
- No hay datos publicos de benchmarks, latencia ni requisitos de hardware verificados por el autor.

## Enlaces
- Repositorio del adaptador: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Base derivado de GCSA: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive
- Guia en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.en.md
- Guia en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.zh-CN.md
- Guia en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.zh-TW.md
- Guia en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.ja.md
- Guia en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.ko.md
- Guia en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.fr.md
- Guia en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.pt.md
