# continuum-spectrum/spectrum-m2-mlx

## Resumen

Spectrum M2 (MLX, 8-bit) es un ajuste fino del modelo MiniCPM5-1B de OpenBMB y ModelBest, publicado por Continuum Technologies (bajo el identificador `continuum-spectrum/spectrum-m2-mlx`). Está pensado para tareas cortas de programación, matemáticas sencillas, preguntas cotidianas y uso de herramientas (tool calling). La distribución concreta que nos ocupa es una copia cuantizada a 8 bits en formato MLX, orientada a equipos Mac con Apple Silicon, con un tamaño de repositorio de 1,1 GB.

El modelo parte de los pesos de MiniCPM5-1B (1.000 millones de parámetros según la nomenclatura del modelo base, dato no desglosado en la información proporcionada) y aplica un entrenamiento adicional suave sobre 6.451 ejemplos propios y de conjuntos públicos como GSM8K, MBPP, OpenCodeInstruct, Dolly 15k y OASST2. Posteriormente se comprime a 8 bits. Su relevancia radica en ofrecer una alternativa ligera y ejecutable localmente en hardware de consumo, con licencia Apache 2.0, para flujos de asistencia conversacional, resolución de problemas breves y llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de MiniCPM5-1B; detalles internos no disponibles) |
| Parametros totales | No disponible (el modelo base se denomina MiniCPM5-1B; el alcance del recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (formato MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria MLX) |

## Arquitectura y entrenamiento

Spectrum M2 es un ajuste fino de MiniCPM5-1B, un transformer de la familia MiniCPM desarrollado por OpenBMB y ModelBest. No se proporcionan detalles sobre el número de capas, dimensión de atención, mecanismo de atención o modificaciones arquitectónicas respecto al modelo base. La copia publicada está comprimida a 8 bits en el formato de la librería MLX, lo que reduce requisitos de memoria a costa de una posible pérdida menor de precisión.

El entrenamiento consistió en una pasada suave sobre 6.451 ejemplos que cubren código, matemáticas resueltas paso a paso, uso de herramientas, conversaciones más largas, verificación de afirmaciones y reconocimiento de incertidumbre. Parte de esos ejemplos provienen de GSM8K (MIT), MBPP (CC BY 4.0), OpenCodeInstruct (CC BY 4.0), Dolly 15k (CC BY-SA 3.0) y OASST2 (Apache 2.0), complementados con ejemplos propios redactados con apoyo de Claude. El modelo fue entrenado y probado con el modo de razonamiento desactivado (`enable_thinking=False`). No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés para preguntas cotidianas.
- Programación de código corto (ajustado con ejemplos de MBPP y OpenCodeInstruct).
- Matemáticas elementales resueltas paso a paso (GSM8K y ejemplos propios).
- Uso de herramientas y llamadas a funciones (tool calling).
- Conversaciones multi-turno, con mejoras declaradas en diálogos largos y conversaciones más recientes.
- Verificación de afirmaciones y reconocimiento explícito de desconocimiento.
- Razonamiento desactivado por defecto; fue entrenado y evaluado sin modo de razonamiento.

## Casos de uso

- Asistente de código en el editor para Mac: el modelo puede generar fragmentos cortos de código y explicar soluciones breves, ejecutándose localmente con `mlx-lm` sin depender de la nube.
- Resolución de operaciones aritméticas sencillas en aplicaciones educativas: su entrenamiento con GSM8K permite mostrar el paso a paso en problemas básicos.
- Automatización de tareas con tool calling: puede invocar funciones concretas en un agente ligero para consultas cotidianas, siempre que la ventana de contexto disponible sea suficiente para la conversación.
- Chat de soporte de primer nivel en inglés: gestiona conversaciones multi-turno sencillas y reconoce cuándo no sabe la respuesta, lo que reduce el riesgo de respuestas inventadas en consultas rutinarias.
- Prototipado rápido en Apple Silicon: al ser una copia MLX de ~1,15 GB, permite iterar en portátiles Mac sin GPU dedicada.
- Verificación de afirmaciones en pipelines de contenido: entrenado para detectar y señalar afirmaciones dudosas, puede emplearse como filtro previo en revisiones textuales, con las cautelas indicadas en limitaciones.

## Benchmarks y rendimiento

Resultados publicados por el autor en pruebas propias con calificación automática. La columna M2 corresponde a esta copia de 8 bits; MiniCPM5-1B es el modelo base sin comprimir, ambos con razonamiento desactivado.

| Prueba | Spectrum M2 | MiniCPM5-1B |
|---|---|---|
| Datos, matemáticas, honestidad, herramientas y código (84) | 80 | 66 |
| Conversaciones (16) | 16 | 11 |
| Conversaciones más recientes (20) | 17 | 10 |
| Matemáticas más recientes (40) | 30 | 31 |
| De estas, tipos que M2 nunca practicó (10) | 3 | 9 |

No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K formal en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,15 GB de pesos en 8 bits; el consumo real añade memoria para el contexto y el runtime de MLX (no se especifica cifra exacta).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y posteriores) por ser un formato MLX; no está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; también podría convertirse a otros formatos, aunque no se documenta.
- Opciones de despliegue: `mlx-lm` (librería oficial indicada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (pruebas del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spectrum M2 (MLX 8-bit) | No disponible (base MiniCPM5-1B) | No disponible | 80/84 en datos, matemáticas, honestidad, herramientas y código; 16/16 en conversaciones | Apache 2.0 | Hugging Face (MLX) |
| MiniCPM5-1B | No disponible (denominación 1B) | No disponible | 66/84 en la misma prueba; 11/16 en conversaciones | Apache 2.0 | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Matemáticas no practicadas: en tipos de problemas no vistos durante el ajuste, MiniCPM5-1B obtiene mejores resultados (9 frente a 3 en la prueba de 10 casos).
- Puede aceptar afirmaciones falsas, por ejemplo que el Sol gira alrededor de la Tierra.
- Puede perder el hilo cuando el usuario corrige un número a mitad de conversación.
- Es un modelo pequeño y comete errores: conviene verificar cualquier salida relevante.
- Solo soporta inglés según la model card; no se garantiza un buen rendimiento en castellano.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y las atribuciones a OpenBMB y ModelBest.
- Formato MLX: requiere Apple Silicon; no es directamente portable a entornos CUDA sin conversión.
- Longitud de contexto no documentada, lo que dificulta planificar aplicaciones con conversaciones largas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/continuum-spectrum/spectrum-m2-mlx
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
