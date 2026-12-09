# hulehule/DemMA-Planner-SFT

## Resumen

DemMA-Planner-SFT es un modelo de lenguaje afinado (SFT) construido sobre la familia Qwen3 y publicado por el usuario hulehule en Hugging Face. Su nombre y las etiquetas asociadas (demma, dementia, dialogue, patient-simulation) indican que está diseñado como componente "planner" dentro de un sistema orientado a la simulación de pacientes con demencia y a la generación de diálogos clínicos. El modelo tiene 8.190.735.360 parámetros (aproximadamente 8,2 mil millones), un tamaño típico de la variante Qwen3-8B, y se distribuye en formato safetensors con un repositorio de 16,4 GB.

La relevancia del modelo radica en su especialización: en lugar de ser un modelo generalista, se presenta como un planificador dentro de una arquitectura mayor (probablemente un sistema multiagente o un pipeline de simulación de pacientes), lo que lo hace útil para investigación en interacción clínica, entrenamiento de personal sanitario y evaluación de sistemas conversacionales en el ámbito de la demencia. Las etiquetas mencionan "acl-2026", lo que sugiere que el modelo se ha desarrollado en el contexto de un artículo científico enviado o previsto para ACL 2026.

El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. No se especifican ni la licencia ni los idiomas soportados en la información disponible, lo que limita la evaluación de su uso comercial y de su cobertura lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según etiquetas; detalles no disponibles) |
| Parametros totales | 8.190.735.360 (~8,2 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | text-generation |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, según las etiquetas del repositorio, y ha sido sometido a un proceso de fine-tuning supervisado (SFT) a partir de un modelo base de esa familia. Con 8.190.735.360 parámetros, el tamaño encaja con la variante Qwen3-8B, aunque no se confirma explícitamente en la información proporcionada. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales.

El sufijo "Planner" y las etiquetas "patient-simulation" y "dementia" sugieren que el fine-tuning se orientó a una tarea concreta: generar planes o estructuras de diálogo para simular pacientes con demencia, probablemente dentro de un sistema con múltiples componentes (por ejemplo, un planificador que decide el siguiente turno o el estado clínico del paciente simulado). No se han publicado detalles técnicos sobre innovaciones como decodificación especulativa, atención lineal o modos de razonamiento extendido en la información disponible.

## Capacidades

- Generación de texto conversacional orientada a diálogos clínicos y simulación de pacientes.
- Planificación de turnos o estados dentro de un sistema de simulación de pacientes con demencia (rol de "planner").
- Generación de respuestas multi-turno en contextos de interacción sanitaria simulada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el rol de planificador sugiere integración en pipelines multiagente.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Simulación de pacientes con demencia para formación sanitaria: el modelo actúa como planificador de los estados cognitivos y conductuales del paciente simulado, permitiendo a estudiantes de medicina y enfermería practicar entrevistas clínicas en un entorno controlado y reproducible.
- Investigación en evaluación de sistemas conversacionales clínicos: al ser un componente "planner", puede integrarse en un pipeline para generar diálogos de referencia y comparar la calidad de las respuestas de otros modelos o de profesionales humanos.
- Entrenamiento de modelos de detección de deterioro cognitivo: los diálogos generados pueden utilizarse como datos sintéticos etiquetados para entrenar clasificadores que identifiquen patrones lingüísticos asociados a la demencia.
- Desarrollo de asistentes de apoyo a cuidadores: el modelo puede planificar respuestas empáticas y coherentes en conversaciones multi-turno con cuidadores que describen situaciones difíciles, siempre que se valide clínicamente su salida.
- Generación de guiones para simulaciones estandarizadas de pacientes (OSCE): útil para crear escenarios repetibles en exámenes clínicos objetivos y estructurados, reduciendo la dependencia de actores humanos.
- Prototipado de agentes conversacionales en el ámbito de la salud mental y neurología: el modelo sirve como base para experimentar con arquitecturas de planificación antes de invertir en modelos mayores o en datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 16,4 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 20-24 GB de VRAM para un contexto moderado.
- VRAM estimada con cuantización de 8 bits: en torno a 8-9 GB.
- VRAM estimada con cuantización de 4 bits: en torno a 4,5-5,5 GB, lo que permite ejecución en GPU de consumo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue en producción; RTX 4090 (24 GB) para fp16 con contexto limitado; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, con cuantización de 4 u 8 bits en tarjetas con 8-24 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090, etc.).
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se generan pesos GGUF, no confirmado), Ollama (previo a la conversión), Transformers con safetensors. El acceso restringido puede condicionar el uso de algunas herramientas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| DemMA-Planner-SFT | ~8,2 B | No disponible | No disponible | Gated | Fine-tuning especializado en simulación de pacientes con demencia |
| Qwen3-8B (base) | ~8,2 B | No disponible | No disponible | Abierto (según variante) | Modelo generalista del que deriva; capacidades multilingües y de razonamiento |
| Llama 3.1 8B | 8,03 B | 128 K | Llama 3.1 Community License | Abierto | Generalista, ampliamente usado en fine-tunings clínicos |
| Mistral 7B | 7,24 B | 32 K | Apache 2.0 | Abierto | Generalista, ligero y muy extendido en investigación |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo especializado que permitan una comparación cuantitativa con las alternativas generalistas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar las condiciones en Hugging Face antes de cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones y puede limitar la reproducibilidad y la integración en pipelines automatizados.
- Idiomas no especificados: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés (probable idioma de entrenamiento, no confirmado).
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas clínicamente plausibles pero incorrectas; en el ámbito de la demencia esto es especialmente sensible.
- Sesgos potenciales: los datos de simulación clínica pueden reflejar sesgos demográficos, culturales o de género presentes en el corpus de entrenamiento, no documentados.
- Uso clínico: no debe utilizarse como herramienta diagnóstica ni terapéutica sin validación clínica independiente y supervisión profesional.
- Falta de documentación técnica: no se detallan datos de entrenamiento, contexto máximo ni procesos de alineación, lo que dificulta evaluar su robustez en producción.
- Contexto desconocido: si la ventana de contexto es limitada, los diálogos multi-turno largos pueden degradar la coherencia del planificador.

## Enlaces

- Hugging Face: https://huggingface.co/hulehule/DemMA-Planner-SFT
- Repositorio de Qwen3 (referencia de la familia base): https://huggingface.co/Qwen
- No se han encontrado en la información proporcionada enlaces a papers, blogs, demos o repositorios adicionales.
