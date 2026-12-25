# MathObsession/mirus-ideator-500m

## Resumen

Mirus Ideator 500M es un adaptador LoRA de rango 16 sobre el modelo base Qwen/Qwen3-0.6B, publicado por el usuario MathObsession bajo licencia Apache 2.0. El autor lo describe como un checkpoint intermedio de un generador de "blueprints" de producto: el adaptador se entrenó con completados supervisados sobre plantillas, y su objetivo declarado era formar parte de un sistema mayor (un scorer de dos torres y un índice de cobertura de proyectos) que no llegó a completarse.

La relevancia de esta ficha es fundamentalmente negativa. La propia model card advierte de que el entrenamiento falló durante la carga del conjunto de datos de proyectos después de guardar este checkpoint, que los dos prompts de evaluación manual produjeron objetos mal formados o incompletos y que el modelo repite el enunciado de la tarea. El autor indica explícitamente que no debe interpretarse la pérdida de validación como evidencia de originalidad, viabilidad o calidad de producto, y que el checkpoint se conserva únicamente por reproducibilidad, sin aprobación para uso en producción.

Con 0 descargas y 0 likes en el momento de la consulta, el repositorio ocupa 0,1 GB (solo el adaptador; el modelo base debe descargarse aparte) y no declara idiomas soportados. No es un modelo entrenado desde cero ni contiene los pesos originales de los investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 16 sobre un transformer Qwen3-0.6B (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA no declara su número de parámetros; el modelo base Qwen/Qwen3-0.6B tiene 0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen/Qwen3-0.6B; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería peft; carga mediante PEFT desde `adapter/` sobre el modelo base descargado aparte) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre Qwen/Qwen3-0.6B (Apache 2.0), con entrenamiento supervisado sobre completados de blueprints de producto derivados de plantillas. El autor indica que el mejor paso guardado fue el 1200, con una pérdida de tokens de validación de 0,03399387374520302, y que el entrenamiento se detuvo en el paso 1955 tras alcanzar el límite de tiempo de pared configurado. El repositorio incluye un `dataset_summary.json` que registra las fuentes de entrenamiento importadas y las declaraciones de licencia; no se incluyen los registros crudos de entrenamiento ni campos personales de las fuentes.

La model card advierte de que la pérdida de tokens puede reflejar simplemente formato repetitivo, dada la naturaleza de plantilla de los objetivos, y que no se dispone todavía de resultados de generación ni de ranking sobre datos retenidos. El sistema completo previsto —un scorer de dos torres y un índice de cobertura de proyectos— no llegó a completarse: la ejecución falló durante la carga del conjunto de datos de proyectos después de guardar este checkpoint. La evaluación manual de humo falló el esquema completo de blueprint requerido: ambos prompts generaron objetos mal formados o incompletos y repitieron el enunciado de la tarea. No se documentan técnicas de RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Generación de texto condicionada sobre el modelo base Qwen/Qwen3-0.6B, orientada a completar blueprints de producto a partir de plantillas, según los objetivos de entrenamiento declarados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el repositorio no declara idiomas).
- Capacidad especial: ninguna documentada; el autor etiqueta el modelo como "experimental".
- Evaluación funcional: la única evaluación documentada (dos prompts manuales) falló el esquema de salida requerido, con objetos mal formados o incompletos y eco del enunciado.

## Casos de uso

- Reproducibilidad de experimentos: cargar el adaptador con PEFT sobre Qwen/Qwen3-0.6B junto con el paso 1200 y la pérdida de validación registrada para replicar el estado del entrenamiento; es el único uso que el autor aprueba explícitamente.
- Estudio del fallo de formato en objetivos de plantilla: analizar por qué la pérdida baja (0,03399) convive con salidas mal formadas, como ejemplo de desajuste entre pérdida de tokens y validez estructural.
- Investigación sobre ecos de instrucción: examinar el comportamiento de repetición del enunciado de la tarea en adaptadores LoRA pequeños entrenados con completados supervisados.
- Comparación de adaptadores LoRA sobre Qwen3-0.6B en tareas de generación estructurada, siempre con evaluación manual previa y sin uso en producción.
- Banco de pruebas de validación de esquemas: disponer de un generador conocido por fallar el esquema para calibrar validadores de JSON/blueprint.
- Docencia sobre PEFT: ilustrar el flujo de descarga del modelo base y carga del adaptador desde `adapter/` con rango 16.

No usar este checkpoint para la aplicación Mirus en vivo ni para generación de blueprints destinhados a toma de decisiones: el propio autor lo prohíbe de forma expresa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Métrica | Valor |
|---|---|
| Mejor paso de entrenamiento guardado | 1200 |
| Mejor pérdida de tokens de validación | 0,03399387374520302 |
| Paso de parada | 1955 (límite de tiempo de pared) |
| Evaluación manual de humo | Fallida (2 prompts; objetos mal formados o incompletos y eco del enunciado) |
| MMLU, HumanEval, GSM8K u otros | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; depende del modelo base Qwen/Qwen3-0.6B (0,6B parámetros), que cabe en GPUs de consumo con cuantización en 4 u 8 bits.
- GPU recomendadas: no disponibles; por tamaño del base, cualquier GPU con 8-16 GB de VRAM es suficiente para inferencia en precisión reducida.
- ¿Cabe en consumer GPU? Sí, al ser el modelo base de 0,6B; no se documentan requisitos concretos.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; el repositorio no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mirus Ideator 500M (este) | Adaptador LoRA r16 sobre Qwen3-0.6B; adaptador no declarado | No disponible | Evaluación de humo fallida; sin benchmarks | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen3-0.6B (modelo base) | 0,6B | No disponible en esta ficha | Benchmarks publicados por Qwen (no consultados aquí) | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de generación estructurada sobre Qwen3-0.6B | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable bien definido es el modelo base: este adaptador añade un LoRA de rango 16 que, según el autor, degrada la generación respecto a los criterios de esquema en la evaluación manual, y no aporta mejoras verificadas.

## Limitaciones y advertencias

- Entrenamiento incompleto: la ejecución falló durante la carga del conjunto de datos de proyectos; el scorer de dos torres y el índice de cobertura no se completaron.
- Salidas no válidas: la evaluación manual de humo falló el esquema requerido de blueprint con objetos mal formados o incompletos y eco del enunciado de la tarea, en ambos prompts.
- La pérdida de validación baja (0,03399) no debe interpretarse como evidencia de originalidad, viabilidad ni calidad de producto, según el propio autor.
- No aprobado para uso en producción: el autor lo declara explícitamente "not approved for live Mirus use" y desvinculado de la aplicación Mirus en vivo.
- Sesgos conocidos: no documentados, pero el adaptador hereda los sesgos del modelo base Qwen/Qwen3-0.6B y los del conjunto de datos de plantillas no publicado.
- Riesgo de alucinación: no evaluado; no hay datos sobre generación sobre datos retenidos.
- Limitaciones de idioma: el repositorio no declara idiomas; no se garantiza ningún idioma concreto.
- Licencia: Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen/Qwen3-0.6B debe descargarse y cumple su propia licencia Apache 2.0; no se han publicado registros crudos de entrenamiento ni campos personales de las fuentes.
- Repositorio de 0,1 GB sin descargas ni validación comunitaria; el estado experimental ("experimental") está declarado en las etiquetas del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/MathObsession/mirus-ideator-500m
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- PEFT (librería de carga del adaptador): https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
