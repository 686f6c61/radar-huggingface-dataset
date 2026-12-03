# dya/Qwen3.8-27B-Fable-Kawaii-QLoRA

## Resumen

Qwen3.8-27B-Fable-Kawaii-QLoRA es un adaptador LoRA cuantizado en 4 bits (QLoRA) publicado por el usuario dya sobre el modelo base Qwen/Qwen3.8-27B. Su objetivo es especializar al modelo en una tarea muy concreta: dado un enunciado en chino que describe una escena, generar primero un plan estructurado y después un fichero HTML único con código Three.js que represente una escena 3D tipo diorama o caja de juguete. El adaptador se entrenó sobre el dataset liumindmind/Fable-Kawaii-3D-ThreeJS.

Se trata de un adaptador de validación de cadena de entrenamiento, no de un modelo listo para producción. El autor lo describe explícitamente como una prueba de concepto: 30 pasos de entrenamiento, contexto de 4K tokens y 1.026 muestras de entrenamiento. Con esos números, el adaptador aprende el estilo y la estructura de la respuesta (planificación previa y descripción de escena), pero no garantiza generar HTML completo y ejecutable de forma estable.

La relevancia actual es doble: por un lado demuestra el flujo completo de QLoRA sobre un modelo de 27B en una sola GPU A800-80G con un consumo de 16,7 GB en 4 bits NF4; por otro, documenta con detalle los hiperparámetros que funcionan y los que rompen el modelo (lr=1e-4 degrada la generación del 27B a salidas vacías o repetitivas). Es material útil para quien quiera replicar el pipeline, no tanto para quien busque un generador de escenas Three.js fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, 4-bit NF4 con doble cuantización) sobre Qwen3.8-27B (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 124,7 M de parámetros entrenables en el adaptador (0,45 % del total); el modelo base Qwen3.8-27B no se distribuye en este repositorio |
| Parametros activos | no disponible (el modelo base no es MoE según la información disponible) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento; la del modelo base no se especifica en la información disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantización (bnb_4bit_use_double_quant=True); pesos del adaptador en safetensors |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (adaptador, heredada del modelo base); datos de entrenamiento bajo MIT |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se carga aparte en 4 bits |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer denso de 27B parámetros. Los módulos LoRA se insertan únicamente en las proyecciones q/k/v/o de atención, en gate/up/down del MLP y en las proyecciones de atención lineal, con r=16, alpha=32 y dropout de 0,05. El entrenamiento usó cuantización 4-bit NF4 con doble cuantización, lo que reduce el modelo base a 16,7 GB de VRAM, y paged_adamw_8bit como optimizador. La pérdida se calcula solo sobre los turnos del asistente.

Los hiperparámetros son lr=2e-5, batch size de 1, acumulación de gradiente de 8, scheduler cosine y precisión bf16. El entrenamiento completo fueron 30 pasos sobre 1.026 muestras de entrenamiento y 114 de validación, con contexto de 4K, en una sola GPU A800-80G. El autor documenta un experimento de control con lr=1e-4 en el que la loss de entrenamiento bajó de 18,27 a 2,60 en 24 pasos y la de validación de 17,47 a 1,53, pero la generación del modelo se degradó a salidas vacías o repetitivas; con lr=2e-5 la loss media se quedó en 14,86 y la generación se mantuvo funcional. No se aplicaron fases de RLHF ni DPO.

## Capacidades

- Generación de texto en chino e inglés, heredada del modelo base Qwen3.8-27B.
- Planificación previa a la generación de código: el adaptador aprende a producir un plan numerado de la escena antes de escribir el HTML.
- Generación de código Three.js en un único fichero HTML, orientada a dioramas y escenas 3D de estilo "kawaii" o caja de juguete.
- Comprensión de descripciones de escena en chino y traducción a decisiones de modelado 3D (base, paredes, objetos, iluminación).
- Capacidades generales del modelo base (razonamiento, código, matemáticas, tool calling) potencialmente presentes, aunque no verificadas ni evaluadas en esta ficha.
- No se documenta soporte específico de agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Prototipado de pipelines QLoRA: el adaptador sirve como referencia reproducible para validar que un flujo de entrenamiento con 4-bit NF4, PEFT y un modelo de 27B funciona de extremo a extremo antes de invertir en un entrenamiento largo.
- Generación de borradores de escenas Three.js: útil para obtener un esqueleto de plan y estructura HTML que un humano o un modelo mayor refine después, dado que el adaptador no garantiza HTML ejecutable.
- Experimentación con estilos de código: permite estudiar cómo un dataset pequeño y específico desplaza el estilo de salida del modelo base hacia descripciones de escena y planes estructurados.
- Docencia y formación en fine-tuning: el repositorio incluye scripts, configuración y registro de errores que sirven para explicar el efecto del learning rate y del número de pasos en modelos grandes.
- Evaluación de datasets de código 3D: sirve para probar la calidad y la cobertura del dataset Fable-Kawaii-3D-ThreeJS antes de escalar el entrenamiento.
- Base para un adaptador de producción: partiendo de esta configuración, se puede ampliar a 300-600 pasos y contexto de 8K o más, excluyendo lm_head, para obtener un generador de escenas estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de entrenamiento:

| Métrica | Configuración | Valor |
|---|---|---|
| Loss de entrenamiento (lr=1e-4, control) | 24 pasos | 18,27 → 2,60 |
| Loss de validación (lr=1e-4, control) | 24 pasos | 17,47 → 1,53 |
| Loss de entrenamiento media (lr=2e-5, adaptador publicado) | 30 pasos | 14,86 |
| Parámetros entrenables | — | 124,7 M (0,45 %) |
| VRAM del modelo base en 4 bits | — | 16,7 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: 16,7 GB solo para el modelo base en 4-bit NF4; hay que sumar el adaptador (0,5 GB de repositorio) y el espacio de activaciones y caché KV, por lo que en la práctica se recomienda una GPU de 24 GB o más.
- GPU recomendadas: A800-80G o A100-80G para entrenamiento; para inferencia, RTX 4090 (24 GB), RTX 3090 (24 GB) o A6000 (48 GB) son suficientes con cuantización 4-bit.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con cuantización 4-bit, aunque con contexto limitado por la caché KV.
- Opciones de despliegue: transformers (>=5.8) con bitsandbytes y PEFT, tal como indica la model card; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible.
- Advertencia de dependencias: el autor indica no usar transformers 5.24 porque fuerza torch>=2.6 y rompe la combinación con torch>=2.4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Fable-Kawaii-QLoRA | 124,7 M entrenables sobre base de 27B | 4K en entrenamiento | Adaptador QLoRA especializado en Three.js | Apache-2.0 | Hugging Face (26 descargas) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Modelo denso generalista | Apache-2.0 | Hugging Face |
| Adaptadores LoRA de código genéricos | variable | variable | Fine-tuning sobre datasets de código | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento insuficiente: 30 pasos y 4K de contexto hacen que el modelo solo aprenda el arranque y el estilo, no la generación completa de HTML funcional.
- Riesgo alto de HTML no ejecutable: el autor advierte que el adaptador no escribe de forma estable escenas completas y ejecutables.
- Sensibilidad al learning rate: con lr=1e-4 el modelo base de 27B colapsa a salidas vacías o repetitivas; el adaptador publicado usa 2e-5.
- Sesgos: no documentados, pero heredados del modelo base y del dataset Fable-Kawaii-3D-ThreeJS, de dominio muy restringido y en chino.
- Riesgo de alucinación: alto en APIs de Three.js y en la coherencia geométrica de la escena, dado el escaso entrenamiento.
- Limitaciones de idioma: solo chino e inglés; no se ha validado su comportamiento en castellano.
- Licencia: el adaptador es Apache-2.0, pero el uso comercial debe verificar también la licencia del modelo base Qwen3.8-27B y del dataset (MIT).
- Dependencias frágiles: requiere transformers>=5.8 y torch>=2.4, con incompatibilidad conocida con transformers 5.24.
- No apto para producción sin un reentrenamiento sustancial (300-600 pasos, 8K+ de contexto, exclusión de lm_head).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dya/Qwen3.8-27B-Fable-Kawaii-QLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/liumindmind/Fable-Kawaii-3D-ThreeJS
- Repositorio de entrenamiento y registro de errores: https://github.com/duyongan/qwen3.8-27b-qlora-fable-kawaii
