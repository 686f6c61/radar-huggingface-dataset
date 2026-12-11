# Borcherding/laya-multilingual-calculator-router

## Resumen

Laya multilingual calculator router es un modelo de clasificación de texto especializado, desarrollado por Borcherding, que responde una única pregunta antes de cada paso de un agente: si el siguiente paso requiere un cálculo. Además de la decisión binaria, asigna una puntuación de dificultad del cálculo (ninguno, trivial, trabajo real). Se trata de un fine-tune del checkpoint `multilingual` de `convaiinnovations/laya`, entrenado con la API de decisiones de Unsloth (`FastDecisionModel`) sobre el dataset `Borcherding/calculator-routing`.

El modelo resuelve un problema concreto en pipelines de agentes: enrutar correctamente el uso de herramientas numéricas (calculadora, código, conversión de unidades) y evitar llamadas innecesarias cuando el mensaje solo contiene números como identificadores, versiones o totales ya devueltos por otra herramienta. El modelo base tendía a responder "sí" ante casi cualquier mensaje con cifras; este fine-tune corrige ese sesgo y alcanza una precisión global de 0,89 en el split de test frente al 0,52 del modelo base.

Técnicamente es un modelo de aproximadamente 322 millones de parámetros con licencia Apache 2.0, soporte para inglés, alemán, español y francés, y formato de pesos safetensors. No es un modelo generativo de propósito general: es un componente de decisión de baja latencia pensado para integrarse en el bucle de razonamiento de un agente (lo que el autor denomina "system-one").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder basado en Laya (fine-tune del checkpoint `multilingual` de `convaiinnovations/laya`); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el entrenamiento se hizo con LoRA r 64 fusionado en el encoder) |
| Idiomas soportados | Ingles, aleman, espanol, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `multilingual` de Laya y se especializa mediante un fine-tune con LoRA de rango 64, alpha 64 y dropout 0, que se fusiona en el encoder tras el entrenamiento. El entrenamiento se realizó con `FastDecisionModel` de Unsloth sobre 6.000 filas de entrenamiento que generan 12.000 decisiones, durante 750 pasos (2 épocas), con batch 8 y acumulación de gradiente 2, learning rate 8e-4 con decaimiento coseno, optimizador AdamW y semilla 3407. El proceso completo tardó 585 segundos (0,8 s por paso) con un pico de 1,59 GB de VRAM en una AMD Radeon RX 6500 XT, y la pérdida pasó de 0,84 en el primer paso a 0,30 en el último.

La innovación principal no está en la arquitectura sino en el paradigma de uso: el modelo se consulta con dos preguntas tipadas (`needs_calculation` de tipo `noul` y `difficulty` de tipo `score` con criterios none/trivial/real working) formuladas con un texto exacto, y devuelve una probabilidad y una puntuación de 0 a 2. Tras el entrenamiento se aplicó una calibración de temperaturas de probabilidad sobre el split de test (`FastDecisionModel.calibrate`), lo que no altera la precisión pero invalida el ECE de test como medida limpia de generalización (0,12 a 0,14).

## Capacidades

- Clasificación binaria de necesidad de cálculo (`needs_calculation`) con salida de probabilidad calibrada.
- Puntuación de dificultad del cálculo en tres niveles: none, trivial y real working.
- Enrutamiento de herramientas en agentes: distingue cuándo invocar calculadora, código o búsqueda web frente a cuándo no hacerlo.
- Multilingüe en inglés, alemán, español y francés.
- Reconocimiento de contextos donde los números no implican cálculo: identificadores, versiones de software, totales ya devueltos por herramientas, escritura o explicación de temas matemáticos y código sin operaciones numéricas.
- Integración mediante la librería `laya` (`laya.agent.Agent`), con soporte de dispositivo CUDA.
- No soporta generación de texto libre, tool calling genérico ni razonamiento multi-paso por sí mismo: es un componente de decisión dentro de un agente mayor.

## Casos de uso

- Enrutamiento de calculadora en agentes de viajes: ante un mensaje como "reserva la opción más barata para 4 noches", el modelo detecta que hay un cálculo de total y activa la herramienta de calculadora en lugar de dejar que el LLM improvise la aritmética.
- Evitar llamadas innecesarias a herramientas numéricas: cuando el mensaje contiene un ID de pedido, un número de versión o un total ya devuelto por una búsqueda, el router responde "no" y ahorra latencia y coste de tokens.
- Conversión de unidades y divisas en asistentes de compras: el modelo identifica pasos de conversión (por ejemplo, euros por noche a total de estancia) y los marca como trabajo real, derivando a código o calculadora.
- Control de flujo en agentes de atención al cliente: clasificar cada turno antes de decidir si se necesita una herramienta de cómputo, estadística o fechas, reduciendo el número de herramientas invocadas por conversación.
- Filtrado previo en pipelines de código: distinguir entre pasos que requieren ejecutar código con operaciones numéricas y pasos de código sin números, para decidir si se lanza un intérprete.
- Componente de evaluación de dificultad para planificación de agentes: usar la puntuación 0-2 para decidir si un paso se resuelve en el propio LLM (trivial) o requiere delegación a una herramienta (real working).
- Enrutamiento multilingüe en asistentes europeos: al cubrir inglés, alemán, español y francés, puede desplegarse en un mismo pipeline para usuarios de esos cuatro idiomas sin modelos separados.

## Benchmarks y rendimiento

Resultados del split de test (1.200 filas, 600 por clase), con plantillas, nombres y entidades no vistos en entrenamiento:

| `needs_calculation` | Laya base | Este modelo |
|---|---|---|
| Precisión global | 0,52 | 0,89 |
| Pasos que requieren cálculo (600) | 0,74 | 0,84 |
| Pasos que no lo requieren (600) | 0,31 | 0,95 |

Precisión por familia en casos problemáticos:

| Familia | Filas de test | Base | Ajustado | Frase retenida |
|---|---|---|---|---|
| `tech` | 44 | 0,89 | 0,00 | ¿Cuánta VRAM ocupan los pesos de un modelo 3B a 8 bits? |
| `estimate` | 54 | 0,46 | 0,43 | ¿Cuántas páginas son unas 297.000 palabras? |
| `conversion` | 47 | 0,72 | 0,53 | ¿Cuántas tazas son 296,7 ml? |
| `lookup` (sin cálculo) | 51 | 0,47 | 0,75 | ¿Cuánto cuesta una PS5 Slim ahora? |

Con ambas preguntas juntas: precisión 0,32 en el modelo base y 0,88 en el ajustado (`FastDecisionModel.evaluate`). Medición realizada el 2026-10-07 en una AMD Radeon RX 6500 XT (Windows 11, ROCm 7.14, torch 2.11.0+rocm7.14). El ECE de test (0,12 a 0,14) no es una medida limpia por la calibración posterior sobre ese mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 322 millones de parámetros en safetensors, el repo ocupa 0,7 GB, por lo que la inferencia en fp16 requiere aproximadamente 0,7 GB de pesos más overhead de activaciones.
- El entrenamiento del fine-tune consumió 1,59 GB de VRAM de pico en una AMD Radeon RX 6500 XT, lo que da una referencia del orden de magnitud del modelo.
- Cabe en GPU de consumo: la propia model card reporta ejecución en una RX 6500 XT (GPU de gama de entrada con 4 GB de VRAM). Cualquier GPU consumer con 4 GB o más debería ser suficiente.
- GPU de datacenter (A100, H100) no son necesarias para este tamaño; se usarían solo para servir muchas peticiones concurrentes.
- Opciones de despliegue: la librería `laya` con `laya.agent.Agent` (soporte CUDA); no se documentan en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El entrenamiento reporta 0,8 s por paso, pero no hay datos de inferencia publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya multilingual calculator router | 321,9 M | No disponible | Router de decisión (cálculo sí/no + dificultad) | Apache 2.0 | Hugging Face (3 descargas) |
| Laya base (`convaiinnovations/laya`, checkpoint multilingual) | No disponible | No disponible | Modelo de decisión base, sin especializar | No disponible en la información | Hugging Face |
| Clasificadores de enrutamiento genéricos (p. ej. modelos tipo BERT de clasificación) | Variable | Variable | Clasificación de intención | Variable | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada; la única comparación cuantitativa disponible es contra el modelo base, incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- Falla de forma sistemática en pasos de cálculo con factor implícito: interpreta "¿cuánto/cuántos X es Y?" como una consulta (lookup) en lugar de un cálculo. En la familia `tech` la precisión cae a 0,00 en la frase retenida y en `conversion` a 0,53. Si el agente recibe ese tipo de pasos, hay que tratar con cautela la respuesta "no" o reentrenar con esas formulaciones.
- El modelo solo responde a las dos preguntas con el texto exacto de entrenamiento; cambiar la redacción de las instrucciones puede degradar el rendimiento.
- Las probabilidades están calibradas sobre el split de test, por lo que las métricas de calibración (ECE) no son una estimación limpia de generalización.
- Es un clasificador de decisión, no un generador: no produce texto, no razona de forma autónoma y no debe usarse como sustituto de un LLM en tareas generativas.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos negativos en la detección de cálculo, que pueden propagarse a errores en el agente si se confía ciegamente en la decisión.
- Sesgos conocidos: no documentados en la información disponible; el dataset de entrenamiento es sintético (`Borcherding/calculator-routing`) y puede no cubrir la distribución real de mensajes de producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `convaiinnovations/laya` debe verificarse por separado en cuanto a sus propios términos.
- El modelo tiene muy poca tracción (3 descargas, 1 like) y fue creado en octubre de 2026; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Borcherding/laya-multilingual-calculator-router
- Dataset de entrenamiento: https://huggingface.co/datasets/Borcherding/calculator-routing
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
