# aioas/orderpatch-4b

## Resumen

OrderPatch-4B es un adaptador LoRA publicado por el usuario aioas sobre el modelo base Qwen/Qwen3.5-4B, orientado a la comprensión y edición estructurada de pedidos comerciales en el mercado indio. Su propósito es convertir mensajes de clientes (por ejemplo, por WhatsApp) en ediciones de borrador de pedido verificables: proponer una edición (`apply`), formular una aclaración al comprador (`clarify`) o descartar mensajes que no son pedidos (`reject`). El adaptador se distribuye en formato PEFT/safetensors con un tamaño de repositorio de 0,2 GB y licencia Apache 2.0.

El modelo cubre seis idiomas (inglés, hindi, cannáda, tamil, telugu y marathi, además de mezclas como hinglish) y está pensado para integrarse en flujos con validación por código (Guard v3.5) y aprobación humana antes de escribir cambios en el sistema de pedidos. Según la model card, el adaptador publicado corresponde a una fusión de pesos iguales de dos ejecuciones de AutoScientist (runs 7 y 10) y reporta 87,5 % de acierto en el conjunto OrderBench-IN (1.500 casos) frente al 3,1 % del modelo base sin entrenar.

Su relevancia actual radica en el nicho: pedidos minoristas en lenguas indias con catálogos propios de cada comercio, tamaños de pack variables y exportación a formatos Tally/ONDC/GST. No es un modelo de propósito general, sino un adaptador especializado que depende del modelo base Qwen3.5-4B para la generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (el adaptador pesa 0,2 GB; los parámetros del modelo base no se detallan) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; existen builds GGUF en aioas/orderpatch-4b-GGUF y se menciona uso con base de 4 bits |
| Idiomas soportados | en, hi, kn, ta, te, mr (más mezclas como hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); builds GGUF publicados aparte |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, no un modelo completo. La model card indica que el adaptador publicado es una fusión de pesos iguales de dos ejecuciones de AutoScientist (runs 7 y 10), seleccionada tras superar tres objetivos fijados antes de abrir el conjunto de test sellado: al menos 225 aciertos, como máximo 5 ediciones erróneas y al menos 45 aciertos más que el modelo base (obtuvo 201 más). También se menciona una fusión histórica 7+9 usada en simulaciones de revisión.

El entrenamiento se orienta a una tarea estructurada de tres acciones (`apply`, `clarify`, `reject`) a partir de catálogo, borrador actual, pedido previo y pregunta pendiente. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La evaluación se realizó con OrderBench-IN (1.500 casos, 7 industrias) y un conjunto sellado de 300 casos con 12 industrias, con catálogos que no aparecen en los prompts de entrenamiento (verificado para v6 y v9). El sistema completo incluye una capa de código (Guard v3.5) que valida productos, cantidades y acciones, convierte unidades según el tamaño de pack del producto seleccionado y puede vetar una edición.

## Capacidades

- Comprensión de mensajes de pedido en inglés, hindi, cannáda, tamil, telugu y marathi, incluidas mezclas de idiomas (hinglish).
- Generación de salida estructurada con tres decisiones: `apply` (proponer edición), `clarify` (preguntar al comprador) y `reject` (ignorar mensajes que no son pedidos).
- Edición de borradores de pedido usando catálogo de tienda, borrador actual, pedido previo y pregunta pendiente.
- Conversión de unidades apoyada en código según el tamaño de pack del producto (por ejemplo, dos cartones pueden ser 48 piezas en una tienda y 24 en otra).
- Gestión de correcciones sobre un pedido en curso (por ejemplo, cambiar 6 unidades por 24).
- Capacidad de lectura de fotos de pedidos en dos pasos: copiar el texto y después interpretarlo.
- Integración con exportaciones Tally/ONDC/GST mediante formatos publicados en el proyecto.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso autónomos en la información disponible.

## Casos de uso

- Atención al cliente en comercio minorista indio: el modelo recibe el mensaje del comprador por WhatsApp junto con el catálogo y el borrador, y propone la edición del pedido o una aclaración; el comercio aprueba antes de escribir.
- Distribuidores y mayoristas: comprobación de tamaños de pack antes del despacho, usando la validación por código que convierte cartones, boris y petis a unidades base.
- Vendedores en ONDC y usuarios de Tally: previsualización de líneas de pedido en los formatos de exportación publicados antes de confirmar.
- Tiendas gubernamentales con requisitos de confidencialidad: ejecución local del modelo de texto para mantener el proceso de aprobación interno sin enviar datos a servicios externos.
- Flujos de revisión asistida: la CLI de revisión muestra totales antiguos y propuestos en unidades base, la diferencia y las preguntas al comprador; en una simulación con 100 borradores nuevos, la revisión asistida tocó 293 líneas frente a 556 de una reconstrucción manual perfecta.
- Procesamiento de pedidos por foto: lectura en dos pasos (copia del texto y después interpretación) para pedidos enviados como imagen.
- Integración en pipelines de desarrolladores: el proyecto expone CLI, extras de servidor FastAPI e inferencia local, y permite incrustar las mismas comprobaciones en sistemas propios.

## Benchmarks y rendimiento

| Prueba (ambos modelos con la misma comprobación de seguridad) | OrderPatch-4B | Qwen3.5-4B sin entrenar |
|---|---:|---:|
| 300 casos sellados, escritos de forma independiente y abiertos una sola vez | 230 correctos (76,7 %), 4 ediciones erróneas | 28 correctos (9,3 %), 1 edición errónea |
| OrderBench-IN, 1.500 casos | 1.312 correctos (87,5 %), 6 ediciones erróneas | 47 correctos (3,1 %), 1 edición errónea |

Datos adicionales de la model card: el adaptador superó 8 de 10 grupos de tienda en el conjunto sellado, frente a 0 del modelo base. En la simulación de revisión con 100 borradores nuevos (fusión histórica 7+9, base de 4 bits), aceptar las 85 propuestas ejecutables sin correcciones dejó 46 líneas erróneas en 16 borradores y 15 borradores quedaron sin resolver. No se midieron tiempos humanos ni resultados comerciales reales. La demo grabada con vLLM sobre 8 mensajes sintéticos mostró 8/8 coincidencias en el tipo de decisión, pero ambas preguntas de aclaración salieron en cannáda para mensajes en hinglish.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador sobre un modelo de 4B, el requisito depende del modelo base y de la cuantización. La model card menciona uso con base de 4 bits en las simulaciones.
- GPU recomendadas: no se especifican. Por el tamaño del modelo base (4B), cabría esperar ejecución en GPU de consumo, pero no hay datos confirmados en la información disponible.
- Opciones de despliegue: vLLM (usado para la demo grabada), builds GGUF para inferencia offline, CLI en Python puro y extras opcionales de FastAPI (servidor) e inferencia local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrderPatch-4B (adaptador sobre Qwen3.5-4B) | No disponible (base 4B) | No disponible | 87,5 % en OrderBench-IN; 76,7 % en 300 casos sellados | Apache 2.0 | Hugging Face (adaptador PEFT y builds GGUF) |
| Qwen3.5-4B sin entrenar | 4B (según nombre del base) | No disponible | 3,1 % en OrderBench-IN; 9,3 % en 300 casos sellados | No disponible en la información | Hugging Face |
| Otros adaptadores especializados en pedidos en lenguas indias | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (comprensión estructurada de pedidos en lenguas indias).

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: requiere el modelo base Qwen/Qwen3.5-4B para funcionar y hereda sus limitaciones.
- Riesgo de alucinación en productos, cantidades o acciones; por diseño se depende de la validación por código (Guard v3.5) y de la aprobación humana antes de escribir cambios.
- En la simulación de revisión, aceptar propuestas sin correcciones dejó 46 líneas erróneas en 16 borradores de 100, y 15 quedaron sin resolver: la revisión humana no es opcional.
- En la demo grabada, las preguntas de aclaración para mensajes en hinglish salieron en cannáda; hay que comprobar el idioma del comprador antes de enviar preguntas.
- El conjunto de evaluación es propio (OrderBench-IN y 300 casos sellados); no hay benchmarks estándar externos publicados en la información disponible.
- La model card indica que no se midieron tiempos humanos ni resultados comerciales reales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- No hay datos sobre sesgos, longitud de contexto ni cobertura de idiomas fuera de los seis declarados.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/aioas/orderpatch-4b
- Builds GGUF: https://huggingface.co/aioas/orderpatch-4b-GGUF
- Dataset de benchmark: https://huggingface.co/datasets/aioas/orderbench-in
- Código en GitHub: https://github.com/MokiMeow/orderpatch
- Notebook de reproducción en Kaggle: https://www.kaggle.com/code/mohithdwd/orderpatch-replay
- Hilo sobre cómo se construyó: https://x.com/smohiths/status/2134333284813557814
