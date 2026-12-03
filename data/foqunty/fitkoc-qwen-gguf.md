# foqunty/fitkoc-qwen-gguf

## Resumen

FitCoach es un ajuste fino por LoRA del modelo Qwen3-4B-Instruct-2507, fusionado con el modelo base y cuantizado a GGUF en formato q4_k_m. Lo desarrolla Sedat Çoban bajo la cuenta de Hugging Face foqunty y está diseñado como un asistente conversacional informal en turco especializado en entrenamiento de gimnasio y nutrición. El modelo resuelve un nicho muy concreto: mantener conversaciones coloquiales sobre rutinas de ejercicio y dietas, invocando cuatro herramientas (tool calling) definidas por el autor.

La relevancia de este modelo es acotada y práctica: demuestra cómo un ajuste fino pequeño sobre un modelo base de 4.022 millones de parámetros puede especializarse en un dominio y un idioma concretos, distribuyéndose en un único archivo GGUF de 2,5 GB apto para Ollama y llama.cpp en hardware de consumo. No es un modelo de propósito general ni compite en benchmarks abiertos; su valor está en el despliegue local de un asistente de dominio con llamada a herramientas.

La información publicada es escasa: la model card remite a la LoRA base y al repositorio de código para detalles de entrenamiento y evaluación, que no se incluyen en la ficha del GGUF. Por tanto, muchos apartados técnicos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507, ajuste por LoRA fusionado) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF q4_k_m (2,5 GB); el repo ocupa 7,5 GB en total |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4.022 millones de parámetros derivado de Qwen3-4B-Instruct-2507. Sobre esa base se aplicó un ajuste fino por LoRA (repositorio foqunty/fitkoc-qwen-lora), que posteriormente se fusionó con los pesos del modelo base y se cuantizó a GGUF q4_k_m para su uso en Ollama y llama.cpp. El autor indica que el entrenamiento se realizó con un system prompt concreto (en turco, tono informal) y con cuatro esquemas de herramientas (tool schemas), lo que condiciona el comportamiento del modelo: está entrenado para operar con ese prompt y esas herramientas.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste por LoRA y la cuantización. El repositorio incluye un archivo `system` que se incorpora al ejecutar `ollama run`, de modo que el prompt de sistema de FitCoach se aplica automáticamente.

## Capacidades

- Generación de texto conversacional en turco con tono informal, orientada a entrenamiento de gimnasio y nutrición.
- Llamada a herramientas (tool calling): entrenado con cuatro esquemas de herramientas definidos por el autor; para usarlas correctamente debe emplearse el Modelfile o la aplicación del autor.
- Razonamiento multi-turno dentro del dominio de fitness y nutrición.
- Ejecución local mediante Ollama y llama.cpp gracias al formato GGUF q4_k_m.
- Capacidades multilingües: limitadas al turco según la model card; no se declaran otros idiomas.
- No se declaran capacidades de visión, audio, modo thinking ni matemáticas avanzadas.

## Casos de uso

- Asistente de gimnasio en turco para usuarios finales: el modelo mantiene conversaciones coloquiales sobre rutinas y ejercicios, adecuado por su entrenamiento específico de dominio y su tono informal.
- Planificación nutricional conversacional: responde consultas sobre dietas en turco, apoyándose en las cuatro herramientas entrenadas para consultar o registrar datos.
- Despliegue local en hardware de consumo: al ocupar 2,5 GB en q4_k_m, puede ejecutarse en portátiles y equipos sin GPU dedicada mediante Ollama o llama.cpp.
- Integración en una aplicación de coaching: el repositorio foqunty/fitkoc-app ejecuta las herramientas y orquesta las llamadas, sirviendo como referencia de integración.
- Prototipado de asistentes de dominio con tool calling: útil como ejemplo de ajuste fino por LoRA fusionado y cuantizado para un vertical concreto.
- Demostración educativa de pipeline LoRA → fusión → GGUF: el repositorio foqunty/fitkoc-finetune documenta el proceso, útil para quien quiera replicar la metodología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GB para los pesos en q4_k_m, más overhead de contexto y de la pila de inferencia (no cuantificado en la información disponible).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con 4-6 GB de VRAM o más debería poder alojarlo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/foqunty/fitkoc-qwen-gguf:Q4_K_M`) y llama.cpp; compatible con endpoints según los tags.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FitCoach Qwen3-4B GGUF | 4.022 M | no disponible | Apache 2.0 | GGUF en HF, Ollama |
| Qwen3-4B-Instruct-2507 | 4.022 M | no disponible | Apache 2.0 | HF, múltiples formatos |
| Otros asistentes de dominio en turco | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría (asistentes de fitness ajustados) no está disponible en la información proporcionada. Frente a su modelo base, FitCoach añade especialización de dominio y tool calling, a costa de perder generalidad y multilingüismo.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para fitness y nutrición en turco; su rendimiento fuera de ese dominio será limitado.
- Idioma restringido al turco según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Dependencia del system prompt: el modelo fue entrenado con un prompt de sistema concreto y cuatro esquemas de herramientas; usarlo sin ellos puede degradar la calidad y el tool calling.
- Riesgo de alucinación en consejos de salud, nutrición y ejercicio; no debe sustituir asesoramiento profesional.
- Sesgos conocidos: no documentados en la información disponible.
- Longitud de contexto: no disponible, lo que impide planificar conversaciones largas con garantías.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B-Instruct-2507.
- Datos de entrenamiento y evaluación no publicados en la ficha del GGUF; la model card remite a la LoRA base y al repositorio de código.

## Enlaces

- Hugging Face: https://huggingface.co/foqunty/fitkoc-qwen-gguf
- Modelo LoRA base: https://huggingface.co/foqunty/fitkoc-qwen-lora
- Repositorio de ajuste fino: https://github.com/foqunty/fitkoc-finetune
- Modelfile: https://github.com/foqunty/fitkoc-finetune/blob/main/Modelfile
- Aplicación: https://github.com/foqunty/fitkoc-app
