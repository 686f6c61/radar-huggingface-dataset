# arnab3010/slate-reply-reader-qwen3.5-9b-run2

## Resumen

Slate reply reader (run 2) es un adaptador LoRA sobre el modelo base Qwen3.5-9B de Together Computer, entrenado por el usuario arnab3010 para una tarea muy concreta: leer la respuesta de un creador de contenido a una oferta de colaboración de marca y devolver en JSON la intención detectada (por ejemplo, "quiere condiciones distintas" o "tiene una pregunta") junto con los términos modificados, como una nueva tarifa. El adaptador se publica como un experimento de comparación dentro de un proyecto de hackathon (OVO Hack 48).

El modelo no es de propósito general: es un clasificador-extractor estructurado afinado con instrucciones que se apoya en las capacidades de razonamiento y generación de JSON del Qwen3.5-9B subyacente. La relevancia práctica está en que demuestra el patrón de usar un LLM pequeño (9B) con LoRA para tareas de extracción estructurada en dominios de negocio concretos, con un coste de entrenamiento bajo y un formato de salida consumible por software.

Hay que tener en cuenta que el propio autor recomienda usar la run 1 (`arnab3010/slate-reply-reader-qwen3.5-9b`, con un win rate del 83,65 %) en lugar de esta run 2 (81,01 %), y que todos los datos de entrenamiento son sintéticos, generados para una demo, no mensajes reales de creadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-9B |
| Parametros totales | No disponible (adaptador LoRA; el repo ocupa 0,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantizacion dependera del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | togethercomputer/Qwen3.5-9B |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con Adaption AutoScientist en formato de instrucciones sobre el modelo base Qwen3.5-9B. No se especifica el rango del LoRA, los módulos objetivo ni los hiperparámetros de entrenamiento. El conjunto de entrenamiento de esta run 2 consta de 4.546 filas tras eliminar repeticiones y etiquetas dudosas, con 200 filas reservadas para evaluación. Se completó 1 de 3 rondas de entrenamiento, deteniéndose antes de tiempo al superar el objetivo del 70 %.

La evaluación se realizó con un juez automático (AI judge de Adaption AutoScientist) que compara la respuesta del adaptador con la del modelo base sin entrenar sobre respuestas reservadas, eligiendo la mejor. La run 2 obtuvo un win rate del 81,01 % frente al 83,65 % de la run 1. El autor advierte que ambas runs se evaluaron sobre conjuntos reservados distintos, por lo que la comparación es solo aproximada. Todos los datos de entrenamiento son sintéticos y se generaron para una demo de hackathon.

## Capacidades

- Extracción de intención en respuestas de creadores a ofertas de marca, devolviendo JSON estructurado.
- Detección de intenciones como "quiere condiciones distintas" o "tiene una pregunta".
- Extracción de términos modificados, por ejemplo una nueva tarifa propuesta.
- Generación de texto conversacional heredada del modelo base Qwen3.5-9B.
- Salida en formato JSON consumible por software (structured output).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible de forma específica para este adaptador (depende del modelo base).
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Clasificación automática de respuestas de creadores en bandejas de entrada de campañas: el adaptador recibe el texto de la respuesta y devuelve un JSON con la intención y los términos modificados, lo que permite enrutar cada mensaje al equipo adecuado (negociación, dudas, rechazo).
- Extracción de nuevas tarifas en negociaciones: cuando un creador propone un importe distinto, el modelo lo devuelve como campo estructurado, facilitando la actualización automática del presupuesto de la campaña.
- Enrutado de consultas a soporte humano: las respuestas etiquetadas como "tiene una pregunta" se derivan a un agente humano con el contexto ya resumido en JSON.
- Automatización de flujos de CRM o herramientas de gestión de influencers: el JSON de salida se integra directamente en pipelines que actualizan el estado de la negociación sin intervención manual.
- Filtrado previo en un sistema de bandeja compartida: el adaptador actúa como primera capa para separar respuestas accionables de las que no lo son, reduciendo el volumen que llega a revisión humana.
- Prototipado de asistentes de negociación con marcas: el modelo sirve como componente de lectura de respuestas dentro de un agente mayor que redacta la contestación, dado que su salida estructurada es fácil de encadenar.
- Evaluación comparativa de técnicas de fine-tuning: al ser un experimento documentado con win rate frente al base, es un caso de uso académico para estudiar el impacto de LoRA y del filtrado de datos en tareas de extracción estructurada.

## Benchmarks y rendimiento

| Metrica | Run 1 (principal) | Run 2 (este adaptador) |
|---|---|---|
| Win rate frente al modelo base (juez automático) | 83,65 % | 81,01 % |
| Filas de entrenamiento | Primer conjunto etiquetado | 4.546 tras limpieza, 200 reservadas |
| Rondas completadas | No disponible | 1 de 3 (parada temprana al superar el 70 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el adaptador LoRA ocupa 0,1 GB y se carga sobre el modelo base Qwen3.5-9B, por lo que los requisitos reales son los del modelo base (no especificados en la información proporcionada).
- GPU recomendadas: no disponibles en la información proporcionada; para un modelo base de 9B se suele requerir al menos una GPU con 16-24 GB en cuantizaciones bajas, pero este dato no aparece en la ficha del adaptador.
- Cabe en GPU de consumo: no disponible (depende de la cuantización del modelo base).
- Opciones de despliegue: la librería declarada es PEFT, por lo que el adaptador se carga con `peft` sobre el modelo base en frameworks compatibles (por ejemplo, transformers). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| slate-reply-reader-qwen3.5-9b-run2 (este) | LoRA sobre Qwen3.5-9B | Adaptador de 0,1 GB | No disponible | Win rate 81,01 % vs base | No disponible | Hugging Face |
| slate-reply-reader-qwen3.5-9b (run 1) | LoRA sobre Qwen3.5-9B | No disponible | No disponible | Win rate 83,65 % vs base | No disponible | Hugging Face |
| Qwen3.5-9B (base) | Modelo base | 9B (según nombre) | No disponible | Referencia de comparación | No disponible | Hugging Face (togethercomputer) |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor recomienda no usar esta run 2 en producción y emplear la run 1, con mejor win rate (83,65 % frente a 81,01 %).
- Todos los datos de entrenamiento son sintéticos, generados para una demo de hackathon; el comportamiento sobre respuestas reales de creadores no está validado.
- La comparación entre runs se hizo sobre conjuntos reservados distintos, por lo que las cifras no son directamente comparables.
- La licencia no está disponible, lo que impide confirmar si se permite el uso comercial.
- Los idiomas soportados no están especificados; no hay garantía de buen rendimiento fuera del idioma de los datos de entrenamiento.
- Al ser un adaptador LoRA, su comportamiento depende completamente del modelo base Qwen3.5-9B y de la versión concreta de este.
- Riesgo de alucinación en la extracción de términos o intenciones no presentes en la respuesta; la salida JSON debería validarse con un esquema antes de consumirla en producción.
- No se han publicado sesgos conocidos ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arnab3010/slate-reply-reader-qwen3.5-9b-run2
- Run 1 (modelo principal recomendado): https://huggingface.co/arnab3010/slate-reply-reader-qwen3.5-9b
- Modelo base: https://huggingface.co/togethercomputer/Qwen3.5-9B
