# Gydeai/vehicle-complaint-triage-us-nhtsa-GGUF

## Resumen

Gyde Vehicle Complaint Triage (`us-nhtsa`) en formato GGUF es la versión cuantizada de un ajuste fino de Qwen3-8B desarrollado por Gydeai. El modelo resuelve una tarea muy concreta: clasificar una queja de defecto de un propietario de vehículo en Estados Unidos dentro de uno de los 17 grupos de componentes que utiliza la NHTSA (National Highway Traffic Safety Administration) al registrar reclamaciones. La salida es un único objeto JSON con el campo `component`, lo que lo hace directamente integrable en un pipeline de triaje automatizado.

El modelo parte de Qwen3-8B (8.190.735.360 parámetros) y se ha ajustado mediante LoRA, con el adaptador fusionado en los pesos base, de modo que los ficheros GGUF funcionan de forma autónoma en llama.cpp y herramientas derivadas. El repositorio incluye cuatro cuantizaciones (Q8_0, Q6_K, Q5_K_M y Q4_K_M) pensadas para despliegue local sin GPU de datacenter.

Su relevancia práctica está en el dominio: es un clasificador especializado que, según la model card, alcanza un 87,6 % de acierto en 2.000 reclamaciones recientes, frente al 86,3 % de Claude Sonnet 5.5 y el 77,5 % de Qwen3-8B sin ajustar. La licencia Apache-2.0 facilita su uso comercial en flujos de garantía y postventa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con ajuste fino LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B; no especificada en la informacion) |
| Tipos de cuantizacion | Q8_0 (8,7 GB), Q6_K (6,7 GB), Q5_K_M (5,8 GB), Q4_K_M (5,0 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-8B, un transformer decoder-only denso de 8.190 millones de parámetros, ajustado mediante LoRA para una tarea de clasificación con salida JSON estructurada. El adaptador LoRA se ha fusionado en los pesos base, por lo que las cuantizaciones GGUF son autónomas y no requieren cargar el adaptador por separado. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de que se trabajó con reclamaciones de defectos de vehículos de EE. UU. etiquetadas con los 17 grupos de componentes de la NHTSA.

Un detalle técnico relevante es que el modo de razonamiento (etiquetas think) está siempre desactivado en la plantilla de chat de estos ficheros, igual que durante el entrenamiento. Según el autor, con el razonamiento activado el modelo a veces repetía la respuesta en lugar de detenerse. El prompt de entrenamiento es fijo: un mensaje de sistema que pide responder solo con JSON (`{"component": ...}`) y un mensaje de usuario con el formato `Complaint: {texto}\nAnswer:`. No se documentan fases de RLHF o DPO.

## Capacidades

- Clasificación de quejas de defectos de vehículos en 17 grupos de componentes de la NHTSA.
- Generación de salida JSON estructurada con el campo `component`.
- Generación de texto conversacional heredada de Qwen3-8B (el pipeline declarado es text-generation).
- Multilingüe limitado: el modelo está entrenado y declarado únicamente para inglés.
- Sin soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- Modo de razonamiento (etiquetas think) desactivado de forma permanente en la plantilla de chat.

## Casos de uso

- Triaje automático de reclamaciones de garantía: el modelo recibe el texto libre de la queja y devuelve el grupo de componente NHTSA, lo que permite enrutar el caso al equipo técnico correspondiente sin intervención manual.
- Preprocesado de bases de datos regulatorias: clasificación masiva de reclamaciones históricas para análisis de tendencias por componente y modelo de vehículo.
- Integración en un CRM de concesionario o fabricante: al registrar una queja del cliente, el modelo asigna la categoría de componente y alimenta el flujo de postventa.
- Detección temprana de defectos recurrentes: al clasificar automáticamente las quejas entrantes, se pueden agregar por componente y detectar picos anómalos que sugieran un defecto de fabricación.
- Despliegue en local o en el borde: las cuantizaciones Q4_K_M (5,0 GB) y Q5_K_M (5,8 GB) permiten ejecutar el modelo en llama.cpp sobre hardware modesto, sin depender de APIs externas ni enviar datos de clientes a terceros.
- Automatización de informes de seguridad: generación de la categoría de componente para cada reclamación antes de su envío o archivo en sistemas de calidad y cumplimiento.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision en 2.000 reclamaciones recientes (modelo ajustado) | 87,6 % |
| Precision en 2.000 reclamaciones recientes (Claude Sonnet 5.5) | 86,3 % |
| Precision en 2.000 reclamaciones recientes (Qwen3-8B sin ajustar) | 77,5 % |
| Prueba de humo en 60 ejemplos retenidos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | 47/60 en las cuatro cuantizaciones |
| Prueba de humo en 60 ejemplos retenidos (modelo fusionado sin cuantizar) | 47/60 |

La prueba de 60 ejemplos es, según el propio autor, un smoke test de cada fichero y no un benchmark; los datos de precisión de referencia son los de la model card del adaptador. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,0 GB para Q4_K_M, 5,8 GB para Q5_K_M, 6,7 GB para Q6_K y 8,7 GB para Q8_0, más el overhead de contexto y de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 6-10 GB de VRAM para las cuantizaciones pequeñas; para Q8_0 conviene una GPU de 12 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 o RTX 4090.
- Opciones de despliegue: llama.cpp (llama-server), y herramientas construidas sobre llama.cpp compatibles con GGUF. El autor indica que solo se ha probado con llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (2.000 reclamaciones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gyde Vehicle Complaint Triage (este modelo) | 8,19 B | no disponible | 87,6 % | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-8B sin ajustar | 8,19 B | no disponible | 77,5 % | Apache-2.0 | Hugging Face |
| Claude Sonnet 5.5 | no disponible | no disponible | 86,3 % | propietaria | API de Anthropic |

No se dispone de información sobre otros clasificadores especializados de reclamaciones NHTSA con los que comparar directamente.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para reclamaciones de vehículos de EE. UU. y en inglés; no se ha validado para otros mercados ni idiomas.
- La salida esperada es un único objeto JSON con el campo `component`; respuestas fuera de ese formato deben considerarse fallos.
- El modo de razonamiento (etiquetas think) debe permanecer desactivado, tal como está configurado en la plantilla de chat; activarlo puede provocar repeticiones y respuestas que no terminan.
- La prueba de humo de 60 ejemplos no es representativa del rendimiento real; la precisión de referencia (87,6 %) procede de la evaluación del autor y no de un benchmark independiente.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre Qwen3-8B puede heredar sesgos del modelo base.
- Riesgo de alucinación en la etiqueta asignada: el modelo puede devolver un grupo de componente válido pero incorrecto, por lo que en producción conviene validar el JSON contra el conjunto cerrado de 17 grupos y considerar revisión humana en casos ambiguos.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad del modelo para decisiones regulatorias o de seguridad.
- Solo se ha probado con llama.cpp; otros runtimes (vLLM, TGI, Ollama) no están validados por el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Gydeai/vehicle-complaint-triage-us-nhtsa-GGUF
- Adaptador LoRA original: https://huggingface.co/Gydeai/vehicle-complaint-triage-us-nhtsa
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Demo en Portweights: https://portweights.com/try?hf=Gydeai/vehicle-complaint-triage-us-nhtsa&ref=hf-gguf
- Sitio del autor: https://gyde.ai
