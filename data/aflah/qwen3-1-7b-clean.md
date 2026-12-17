# aflah/qwen3-1.7b-clean

## Resumen

`aflah/qwen3-1.7b-clean` es un ajuste fino supervisado (SFT) de parámetros completos en precisión BF16 del modelo `Qwen/Qwen3-1.7B`, publicado por el usuario aflah en Hugging Face. El entrenamiento se realizó sobre el subconjunto limpio de 10.000 ejemplos de tool-use del dataset `allenai/Dolci-Instruct-SFT-Tool-Use`, con una única época, longitud de secuencia de 4.096 tokens, tamaño de lote efectivo de 16, tasa de aprendizaje de 1e-5, sin empaquetado de secuencias y usando FlashAttention 2.

El objetivo declarado es especializar el modelo base en la generación y el uso de llamadas a herramientas (tool calling), manteniendo el formato conversacional y la plantilla de chat originales de Qwen3. El repositorio contiene el checkpoint consolidado en formato safetensors junto con el tokenizer y la plantilla de chat, lo que permite cargarlo directamente con `transformers` o servirlo mediante text-generation-inference.

Su relevancia radica en que ofrece una alternativa compacta (1.720.574.976 parámetros, unos 3,5 GB en BF16) para escenarios de agentes y function calling en entornos con recursos limitados, aunque no cuenta con métricas publicadas de evaluación ni con una licencia explícita en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B; detalles concretos no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (el entrenamiento usó secuencias de 4.096 tokens) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (BF16), con tokenizer y plantilla de chat incluidos |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B`, un transformer denso de 1.720.574.976 parámetros. Sobre él se aplicó un ajuste fino supervisado de parámetros completos en BF16, sin técnicas de adaptación de bajo rango (no se mencionan LoRA ni QLoRA). El procedimiento empleó una época sobre el subconjunto limpio de 10.000 ejemplos de tool-use de `allenai/Dolci-Instruct-SFT-Tool-Use`, con longitud de secuencia de 4.096, lote efectivo de 16, tasa de aprendizaje de 1e-5, sin empaquetado de secuencias y con FlashAttention 2 para acelerar la atención.

No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset más allá de su origen, ni si se aplicaron etapas posteriores de RLHF, DPO u otra optimización por preferencias. Tampoco se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal u otras) más allá del uso de FlashAttention 2 durante el entrenamiento. El modelo conserva la plantilla de chat y el tokenizer del Qwen3-1.7B original.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base Qwen3-1.7B.
- Uso de herramientas (tool calling / function calling), reforzado mediante el ajuste fino sobre el subconjunto de tool-use.
- Razonamiento multi-paso orientado a la invocación de herramientas y a la interpretación de sus resultados.
- Capacidad de seguir instrucciones en formato de conversación multi-turno.
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible (Qwen3 lo soporta en el modelo base, pero la ficha no lo detalla).
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Agentes de atención al cliente: el modelo puede gestionar conversaciones multi-turno e invocar herramientas (consultas a bases de datos, gestión de pedidos) gracias a su ajuste específico en tool calling y a la plantilla de chat conversacional incluida.
- Automatización de flujos de trabajo con APIs: integrado en un orquestador que expone funciones como herramientas, el modelo decide qué función invocar y con qué argumentos, lo que lo hace adecuado para pipelines de automatización con recursos limitados.
- Asistentes de desarrollo en local: al ser un modelo de 1,7B parámetros en BF16, puede ejecutarse en GPU de consumo para sugerir llamadas a funciones, generar fragmentos de código o asistir en tareas de scripting.
- Prototipado rápido de agentes: su tamaño reducido permite iterar rápidamente sobre prompts y esquemas de herramientas en entornos de desarrollo o notebooks antes de escalar a modelos mayores.
- Extracción estructurada de información: el modelo puede transformar texto libre en llamadas a funciones con parámetros definidos, útil para tareas de parsing y normalización de datos.
- Despliegue en entornos con restricciones de hardware: al caber en GPU de gama media o incluso en CPU con cuantización posterior, es adecuado para demos, pruebas de concepto y servicios de bajo volumen.
- Evaluación comparativa de técnicas de SFT: al documentar hiperparámetros y dataset, sirve como referencia reproducible para estudiar el efecto del ajuste fino en tool calling sobre un modelo base pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB solo para los pesos, más memoria para el contexto y el estado de la caché KV (el tamaño del repositorio es de 3,5 GB).
- VRAM estimada con cuantización a 8 bits: en torno a 2 GB para los pesos; con cuantización a 4 bits, aproximadamente 1 GB (estimaciones orientativas, no confirmadas en la ficha).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16 en contextos moderados; GPU de gama alta como A100 o H100 no son necesarias, pero permiten mayor throughput y contextos más largos.
- Compatibilidad con GPU de consumo: sí, cabe en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090 y similares; también es viable en GPU con 8 GB si se cuantiza.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp, Ollama o vLLM tras convertir los pesos a los formatos correspondientes (no confirmado en la ficha).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen3-1.7b-clean | 1.720.574.976 | No disponible | SFT en tool-use sobre Qwen3-1.7B | No disponible | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-1.7B | 1.720.574.976 | No disponible en esta ficha | Modelo base generalista | No disponible en esta ficha | Hugging Face (modelo base oficial) |
| Otros modelos de 1-2B con tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada. El principal punto de comparación es el propio modelo base `Qwen/Qwen3-1.7B`, del que este checkpoint hereda arquitectura, tamaño y tokenizer, diferenciándose únicamente por el ajuste fino en tool calling.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al heredar el modelo base, es previsible que arrastre los sesgos de Qwen3-1.7B, pero no hay análisis publicado.
- Riesgo de alucinación: no se han publicado evaluaciones; el ajuste fino sobre un dataset específico de tool-use puede degradar capacidades generales del modelo base fuera del dominio de herramientas.
- Limitaciones de contexto e idioma: la ficha no especifica la longitud de contexto soportada ni los idiomas cubiertos; el entrenamiento usó secuencias de 4.096 tokens, por lo que el rendimiento más allá de esa longitud no está validado.
- Restricciones de licencia: la licencia no está indicada en la información disponible, lo que impide confirmar si el uso comercial está permitido; es necesario consultar el repositorio antes de usarlo en producción.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni validación externa; se recomienda evaluarlo en el caso de uso concreto antes de desplegarlo.
- El ajuste fino se realizó en una sola época sobre 10.000 ejemplos, lo que puede limitar la generalización a esquemas de herramientas distintos de los presentes en el dataset.
- No se documenta si el modelo conserva el modo de razonamiento con etiquetas think del Qwen3 original.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/qwen3-1.7b-clean
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT-Tool-Use
