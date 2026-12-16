# Bond789/kerasops-qwen3.6-27b-lora

## Resumen

KerasOps 27B tier es un adaptador LoRA publicado por el usuario Bond789 sobre el modelo base Qwen/Qwen3.6-27B, entrenado para una tarea muy concreta: dado el signature y el docstring de una operación de Keras, generar una función fallback `_<op>()` construida únicamente con otras operaciones de Keras, de forma que la operación funcione en todos los backends (numpy, jax, mlx y openvino). El adaptador se enmarca en el proyecto KerasOps, presentado a la Adaption Adaptive Intelligence Challenge.

El modelo se distribuye como adaptador PEFT en formato safetensors (0,7 GB) y requiere cargar el checkpoint base de 27B parámetros en bf16. La evaluación se realizó con decodificación greedy, plantilla de chat, etiquetas think desactivadas y 1.536 tokens nuevos, comparando contra el modelo base y contra una variante del base con las rutas de funciones corregidas a posteriori.

Su relevancia es acotada pero clara: demuestra que el ajuste fino con LoRA sobre un modelo de 27B mejora sustancialmente la adherencia al contrato y la disposición de código de Keras (rutas inventadas reducidas de 28 a 5, respuestas truncadas de 14 a 1), aunque no mejora la lógica de las operaciones en tareas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.6-27B) con adaptador LoRA sobre las proyecciones q/k/v/o/gate/up/down |
| Parametros totales | 27B (modelo base); el adaptador LoRA ocupa 0,7 GB en el repositorio |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la evaluacion se hizo en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.6-27B mediante PEFT. La configuración ganadora de la ronda de entrenamiento fue LoRA de rango 32, alpha 64, dropout 0,05 sobre las proyecciones q/k/v/o/gate/up/down, durante 3 épocas con tasa de aprendizaje 1,5e-4. El entrenamiento se ejecutó con AutoScientist (run `12d2388c`, 3 de 3 rondas) y las claves del adaptador se renombraron para el checkpoint text-only de Qwen3.6-27B.

Los datos de entrenamiento suman 10.000 filas: 4.216 filas verificadas por ejecución (conjunto de entrenamiento de la run 4-AD) más 5.784 filas de diversidad general de la plataforma, que no contienen fallbacks de Keras. Las filas de aumento de dominio se mantuvieron a 0 porque serían código Keras no verificado. Se documentan tres desviaciones: el tamaño de batch se subió de 8 a 16 por motivos de tiempo (decidido solo por mediciones de tiempo), la generación de base y ajustado se hizo en dos máquinas A100 80GB (PCIe y SXM) con el mismo software, y la evaluación se interrumpió y reanudó una vez.

## Capacidades

- Generación de código Python específicamente orientada a escribir fallbacks `_<op>()` de operaciones Keras a partir de su signature y docstring.
- Generación de código backend-agnóstico compatible con numpy, jax, mlx y openvino.
- Adherencia al contrato de Keras: rutas de funciones reales y respuestas completas (mejora medida frente al base).
- Generación de texto conversacional y tareas generales heredadas del modelo base Qwen3.6-27B.
- Soporte de tool calling y agentes: no documentado en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking: la evaluación se realizó con las etiquetas think desactivadas.

## Casos de uso

- Generación de fallbacks para operaciones Keras sin implementación nativa en algún backend: el adaptador recibe la firma y el docstring de la operación y produce `_<op>()` a partir de otras operaciones de Keras, que luego se valida con las pruebas propias de Keras en los cuatro backends.
- Contribución a Keras upstream: el modelo se evaluó sobre 9 operaciones que Keras fusionó después de la congelación de diciembre; 5 pasaron las pruebas (2 de forma genuina), lo que lo hace útil como asistente de propuestas de PR.
- Automatización de cobertura multi-backend en CI: dado un conjunto de operaciones y sus pruebas, el adaptador genera candidatos que se ejecutan en numpy, jax, mlx y openvino dentro de un pipeline de integración continua.
- Prototipado de capas personalizadas: desarrolladores que escriben operaciones Keras nuevas pueden obtener una implementación de referencia backend-agnóstica antes de optimizarla por backend.
- Evaluación de calidad de código generado: el adaptador sirve como caso de estudio de ajuste fino con LoRA sobre un modelo de 27B para una tarea de código restringida, con métricas reproducibles (McNemar exacto, verificación ciega a tests).
- Generación de texto general en inglés: al estar montado sobre Qwen3.6-27B, conserva las capacidades conversacionales del base, aunque el ajuste está especializado en código Keras.

## Benchmarks y rendimiento

Resultados publicados en la model card (greedy, una respuesta por tarea):

| Tarea | Base Qwen3.6-27B (tal cual) | Base 27B con rutas corregidas (control post hoc) | Este adaptador |
|---|---:|---:|---:|
| 53 operaciones Keras reales, todas las pruebas de Keras en 4 backends | 3 | 17 | 18 (16 genuinas) |
| Cola limpia (32 operaciones sin fallback upstream) | 1 | 11 | 10 |
| Aceptadas también por el verificador ciego a tests | 3 | 16 | 15 |
| Held-out v2 (103 operaciones sintéticas, 5 comprobaciones en 4 backends) | 17 | 43 | 98 |
| Held-out v1 (128 operaciones sintéticas) | 21 | 60 | 111 |
| 9 operaciones fusionadas en Keras tras la congelación del 7 de diciembre (estricto / genuino) | 0 / 0 | 3 / 3 | 5 / 2 |

- Frente a su base (comparación preregistrada): 3 → 18 en las 53 operaciones (+16/−1, McNemar exacto p = 0,0003); cola limpia 1 → 10 (p = 0,012); held-out v2 17 → 98.
- Frente al control con rutas corregidas: +9/−8, p = 1. La mejora en operaciones reales se debe a que el ajuste enseñó el layout y el contrato de Keras: las rutas inventadas bajaron de 28 a 5 y las respuestas divagantes o truncadas de 14 a 1. No enseñó más sobre lo que computan las operaciones: 29 de sus 35 fallos son lógica incorrecta.
- Frente al modelo seleccionado de 4B (comparación descriptiva, bases distintas): 18 vs 10 de las 53 operaciones, y 15 vs 6 aceptadas por el verificador (p = 0,012).
- En las operaciones nuevas: 5 de 9 pasan las pruebas de Keras, pero 3 solo llaman a la operación nativa, por lo que 2 son genuinas; sin ganancia clara frente al base con rutas corregidas.

## Requisitos de hardware

- VRAM estimada: el checkpoint base de 27B en bf16 requiere aproximadamente 54 GB solo para pesos, más overhead de activaciones; la evaluación se realizó en una GPU de 80 GB.
- GPU recomendadas: A100 80GB (PCIe o SXM, ambas usadas en la evaluación), H100 80GB.
- GPU de consumo: no cabe en GPUs de consumo en bf16 sin cuantización; no se han publicado resultados con cuantización (GGUF, 4-bit, etc.).
- Opciones de despliegue: transformers + peft (ejemplo oficial de carga con `PeftModel.from_pretrained`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de inferencia documentada es plantilla de chat, etiquetas think desactivadas, greedy, 1.536 tokens nuevos y bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en 53 ops Keras reales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KerasOps 27B (este adaptador) | 27B base + LoRA | No disponible | 18 (16 genuinas); 15 aceptadas por verificador | Apache 2.0 | Hugging Face (PEFT) |
| KerasOps 4B (Bond789/kerasops-qwen3.5-4b-lora) | 4B base + LoRA | No disponible | 10; 6 aceptadas por verificador | No disponible en la información | Hugging Face (PEFT) |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible | 3 (17 con rutas corregidas a posteriori) | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Tarea muy restringida: el adaptador está especializado en generar fallbacks `_<op>()` de Keras; fuera de ese dominio su comportamiento es el del modelo base.
- En operaciones Keras reales la mejora principal es de formato y contrato, no de lógica: 29 de los 35 fallos son lógica incorrecta.
- Las pruebas de Keras pasaron por alto errores reales en respuestas de los modelos de 4B del proyecto, por lo que el autor recomienda verificar cada respuesta con un verificador ciego a tests antes de usarla.
- Solo inglés declarado; no hay datos de rendimiento en otros idiomas.
- Sin datos publicados de cuantización, longitud de contexto ni despliegue con servidores de inferencia (vLLM, TGI, llama.cpp).
- Requiere el checkpoint base Qwen/Qwen3.6-27B y las claves del adaptador fueron renombradas para la variante text-only; usar otra variante del base puede requerir ajustes.
- La tasa de acierto de AutoScientist fue 0,43, la más baja de las 6 runs del proyecto, aunque el modelo obtiene el mejor resultado en operaciones reales.
- Licencia Apache 2.0 para el adaptador; la licencia del modelo base debe verificarse por separado antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Bond789/kerasops-qwen3.6-27b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Modelo KerasOps 4B: https://huggingface.co/Bond789/kerasops-qwen3.5-4b-lora
- Dataset: https://huggingface.co/datasets/Bond789/kerasops-backend-agnostic-ops
- Protocolo de escalado: https://huggingface.co/datasets/Bond789/kerasops-backend-agnostic-ops/blob/main/PHASE2B_SCALING_PROTOCOL.md
- Registro de desviaciones: https://huggingface.co/datasets/Bond789/kerasops-backend-agnostic-ops/blob/main/PHASE2B_LOG.md
