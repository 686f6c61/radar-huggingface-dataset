# charcot-ai/crs-4b

## Resumen

CRS-4B es un modelo de 4.660 millones de parámetros desarrollado por Charcot AI, obtenido mediante ajuste fino supervisado (SFT) sobre Qwen3.5-4B. Su propósito específico es el uso de herramientas en entornos clínicos: leer contexto de historia clínica electrónica (EHR), invocar herramientas y escribir registros estructurados en formato FHIR R5. Se entrena sobre episodios sintéticos públicos del entorno Charcot Gym, un sandbox de EHR donde agentes ejecutan tareas verificables de forma determinista.

La relevancia del modelo radica en su especialización estrecha: frente a un 0,16 de puntuación media del Qwen3.5-4B base en 99 tareas privadas de Charcot Gym, el ajuste fino eleva el resultado a 0,86, situándose en el rango de modelos frontera (0,76–0,89) con un coste de inferencia mucho menor. Es, por tanto, un caso de destilación de comportamiento agéntico clínico en un modelo pequeño.

Arquitectura heredada de Qwen3.5-4B (familia Qwen3.5, multimodal image-text-to-text), licencia Apache 2.0, pesos en safetensors BF16 y un adaptador LoRA de rango 32 incluido en el repositorio. El modelo está pensado exclusivamente para investigación y evaluación de uso de herramientas clínicas, no para atención al paciente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parámetros totales | 4.659.865.088 (4,66B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16; el adaptador LoRA es de rango 32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) + adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 con pipeline `image-text-to-text`, lo que implica que el processor acepta entradas de imagen y texto. Sobre esa base se aplica un ajuste fino supervisado con un adaptador LoRA de rango 32, cuyos pesos se publican por separado en el directorio `adapter/`; el repositorio también incluye los pesos fusionados (`model.safetensors-*`) listos para cargar con `AutoModelForImageTextToText`.

Los datos de entrenamiento son exclusivamente episodios sintéticos públicos de Charcot Gym, un entorno de EHR donde el agente lee contexto clínico, invoca herramientas y escribe recursos FHIR. Las trayectorias SFT publicadas como `charcot-ai/gym-sft` están verificadas por replay. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; la model card solo indica SFT. La evaluación se realiza sobre 99 tareas privadas retenidas, con 3 intentos por tarea y un verificador offline determinista que comprueba el registro final y las restricciones de la tarea, sin juez LLM. Se aplican comprobaciones de integridad sobre identidad del paciente y preservación de recursos existentes.

## Capacidades

- Generación de texto y razonamiento clínico estructurado, con bloque de razonamiento previo a la llamada a herramientas (etiquetas think en el chat template).
- Llamada a herramientas (tool calling / function calling) en el formato nativo de Qwen3.5: `<tool_call>`, `<function=NAME>` y `<parameter=KEY>` con valores JSON cuando el esquema es un objeto.
- Razonamiento multi-paso y comportamiento agéntico: el bucle consiste en generar, ejecutar la herramienta, añadir el resultado como mensaje `role: tool` y volver a generar hasta que el modelo responde sin llamada.
- Conversión de documentos clínicos a recursos FHIR R5 (familia de tareas "Document → FHIR").
- Codificación clínica (clinical coding) y procesamiento de reclamaciones (claims).
- Capacidad multimodal de entrada imagen-texto heredada del modelo base (pipeline `image-text-to-text`).
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Extracción de datos de laboratorio a FHIR: dado un informe de analíticas en texto o imagen, el modelo invoca `fhir_create` con un recurso Observation R5 estructurado. El ejemplo del Quickstart (ALT 49 U/L para el paciente avery-1) ilustra exactamente este flujo.
- Codificación clínica automatizada: asignar códigos a diagnósticos y procedimientos a partir de notas, usando herramientas de búsqueda en terminologías y escritura del recurso codificado en la historia.
- Procesamiento de reclamaciones: leer documentación de un siniestro, consultar recursos del paciente y generar los recursos Claim/Coverage correspondientes con validación determinista del resultado.
- Agente de mantenimiento de historia clínica: preservar recursos existentes y añadir nuevos registros respetando la identidad del paciente, aprovechando las comprobaciones de integridad del entorno de entrenamiento.
- Evaluación de pipelines agénticos clínicos: servir el modelo tras un endpoint compatible con OpenAI y ejecutar `charcot-gym eval` para medir regresiones en las tres familias de tareas.
- Prototipado de asistentes de documentación clínica en investigación: generar borradores de recursos FHIR que un humano revisa antes de cualquier uso, dado el carácter sintético de los datos de entrenamiento.
- Investigación sobre destilación de comportamiento agéntico: usar el par base/ajustado y el adaptador LoRA para estudiar cómo el SFT sobre entornos verificables transfiere capacidades de tool use a modelos de 4B.

## Benchmarks y rendimiento

| Modelo | Puntuación media de tarea |
|---|---|
| Qwen3.5-4B (base) | 0,16 |
| CRS-4B (ajuste fino) | 0,86 |
| Modelos frontera en las mismas tareas | 0,76–0,89 |

Evaluación sobre 99 tareas privadas de Charcot Gym, 3 intentos por tarea, noviembre de 2026, con verificador offline determinista y sin juez LLM. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 12–16 GB para contexto moderado.
- Cuantización: no se documentan cuantizaciones oficiales; al ser safetensors BF16, sería necesario convertir a GGUF/AWQ/GPTQ por cuenta propia para reducir huella.
- GPU recomendadas: A100 40 GB, H100, L40S para servicio concurrente; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en BF16 con margen; GPUs de 16 GB (RTX 4080, A4000) posibles con contexto reducido o cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en BF16 y en GPUs de 8–12 GB solo con cuantización de 4–8 bits.
- Opciones de despliegue: `transformers>=5.17` con `AutoModelForImageTextToText` y `AutoProcessor` (requisito explícito de la model card); servicio tras endpoint compatible con OpenAI para usar `charcot-gym eval`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación Charcot Gym | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRS-4B | 4,66B | no disponible | 0,86 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | 0,16 | según modelo base | Hugging Face |
| Charcot-27B | 27B | no disponible | no disponible | no disponible | Hugging Face |
| Modelos frontera (sin especificar) | no disponible | no disponible | 0,76–0,89 | no disponible | no disponible |

La comparativa con modelos de propósito general de tamaño similar no está disponible en la información proporcionada; la única métrica publicada es la puntuación en Charcot Gym, que mide finalización de tareas sintéticas y no constituye un ranking general.

## Limitaciones y advertencias

- El resultado de 0,86 mide finalización de tareas sintéticas, no desempeño en atención al paciente; la model card prohíbe explícitamente su uso para decisiones clínicas.
- Entrenamiento y evaluación con datos sintéticos y en inglés; el comportamiento en datos reales o en otros idiomas no está caracterizado.
- Las puntuaciones cubren solo tres familias de tareas (Document → FHIR, codificación clínica y reclamaciones); otras familias de Charcot Gym no se reportan.
- Riesgo de alucinación en recursos FHIR: el verificador determinista del entorno mitiga errores en evaluación, pero en producción no hay garantía equivalente.
- Sesgos: no se documentan análisis de sesgo; al entrenar sobre datos sintéticos, los sesgos del generador de datos pueden propagarse.
- Limitaciones de contexto: la longitud de contexto no está publicada, lo que impide planificar cargas de historiales largos.
- Licencia Apache 2.0 permite uso comercial, pero la finalidad declarada es investigación y evaluación; cualquier uso clínico real exige validación regulatoria independiente.
- Dependencia de `transformers>=5.17`; versiones anteriores pueden no cargar los pesos correctamente.
- El adaptador LoRA se publica por separado del modelo fusionado; mezclar ambos sin criterio puede duplicar el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charcot-ai/crs-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset público de tareas: https://huggingface.co/datasets/charcot-ai/gym
- Dataset de trayectorias SFT: https://huggingface.co/datasets/charcot-ai/gym-sft
- Modelo Charcot-27B: https://huggingface.co/charcot-ai/charcot-27b
- Repositorio Charcot Gym: https://github.com/Charcot-AI/gym
- Instrucciones de evaluación: https://github.com/Charcot-AI/gym#run-an-evaluation
- Metodología de evaluación: https://charcot.ai/methodology
- Sitio del desarrollador: https://charcot.ai
