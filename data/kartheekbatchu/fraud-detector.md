# kartheekbatchu/fraud-detector

## Resumen

`kartheekbatchu/fraud-detector` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario kartheekbatchu en Hugging Face. Segun los metadatos del repositorio, se ha entrenado mediante SFT (supervised fine-tuning) con la libreria TRL de Hugging Face, lo que indica un ajuste supervisado sobre pares instruccion-respuesta, presumiblemente orientado a tareas de deteccion de fraude.

El modelo hereda la arquitectura y el tamano del modelo base: un transformer decoder-only de aproximadamente 1.500 millones de parametros con una ventana de contexto de 32.768 tokens (dato del modelo base Qwen2.5-1.5B-Instruct, no verificado en la model card del ajuste). El repositorio no incluye informacion sobre el dataset de entrenamiento, el numero de pasos, hiperparametros ni evaluaciones.

La relevancia de este modelo es limitada: se trata de un experimento de ajuste fino sin documentacion tecnica sustancial, sin resultados de benchmarks, sin licencia declarada de forma explicita y con cero descargas en el momento de la consulta. Resulta util como referencia de un pipeline SFT con TRL, pero no como modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | ~1.500 millones (segun el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el modelo base; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponibles en la model card; el modelo base Qwen2.5 soporta multiples idiomas |
| Licencia | No disponible (la model card muestra el literal `licence: license`, sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal y RoPE. La model card no describe cambios arquitectonicos respecto al base; el ajuste se realizo con SFT, es decir, entrenamiento supervisado sobre datos de instrucciones, usando TRL 1.14.1, Transformers 5.18.0, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.2.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO adicionales, ni las hiperparametros del SFT. El nombre del modelo ("fraud-detector") sugiere un dataset orientado a clasificacion o explicacion de fraude, pero no hay evidencia documentada del contenido ni del formato de las muestras. El ejemplo de "quick start" de la model card utiliza una pregunta generica sobre viajes en el tiempo, lo que indica que la plantilla de chat se mantiene del modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de roles user/assistant heredada de Qwen2.5-Instruct.
- Razonamiento y respuesta a instrucciones generales, en la medida en que el ajuste SFT no las haya degradado (no evaluado).
- Capacidad presunta de clasificacion o analisis de casos de fraude, segun el nombre del modelo, aunque no hay ejemplos ni metricas que lo confirmen.
- Soporte multilingue heredado del modelo base Qwen2.5 (no verificado en este ajuste).
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la model card.

## Casos de uso

- Prototipado de un asistente de deteccion de fraude: el modelo puede desplegarse con `transformers` o `vLLM` para generar explicaciones textuales sobre transacciones sospechosas, siempre que se valide antes con un conjunto de prueba propio, dado que no hay metricas publicadas.
- Clasificacion de tickets o alertas antifraude en un flujo interno: integrado como paso previo a revision humana, el modelo puede resumir y categorizar alertas en lenguaje natural aprovechando su ventana de contexto de 32.768 tokens (heredada del base) para incluir historial de transacciones.
- Generacion de informes de sospecha: el modelo puede redactar borradores de informes a partir de datos estructurados de una transaccion, reduciendo el tiempo de analisis manual en equipos de compliance.
- Base para un ajuste adicional especifico: al ser un checkpoint SFT de 1.5B, sirve como punto de partida para fine-tuning con LoRA/QLoRA en dominios concretos de fraude (tarjetas, seguros, cripto) con coste computacional bajo.
- Evaluacion comparativa de pipelines SFT: util como caso de estudio reproducible de TRL para comparar hiperparametros y datasets en un modelo pequeno antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: con ~1.5B de parametros, puede ejecutarse en una GPU consumer de 8-12 GB en cuantizacion 4 bits via llama.cpp u Ollama, para demos internas o entornos de desarrollo.
- Filtrado previo en pipelines de revision de transacciones: combinado con reglas deterministas, el modelo puede priorizar alertas y generar justificaciones textuales para el equipo de riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3-4 GB de pesos mas overhead de activaciones y KV cache (unos 4-6 GB en total para contextos moderados).
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M): aproximadamente 1-1.5 GB de pesos, cabe en GPUs consumer de 4-8 GB.
- GPU recomendadas: cualquier GPU con >= 8 GB de VRAM para FP16 (RTX 3060/4060, RTX 4090, A10, L4); para cuantizacion 4 bits basta una RTX 3050 o incluso CPU con llama.cpp.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares, y en Apple Silicon con >= 8 GB de memoria unificada.
- Opciones de despliegue: `transformers` (pipeline de text-generation), `vLLM` (compatible con endpoints segun los tags), `llama.cpp`/`Ollama` tras conversion a GGUF, y `TGI` si se convierte el checkpoint.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1.5B, en una RTX 4090 se espera un throughput del orden de decenas a cientos de tokens por segundo en FP16, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kartheekbatchu/fraud-detector | ~1.5B | 32.768 (heredado) | No disponible | Hugging Face, 0 descargas | Ajuste SFT sin documentacion ni benchmarks |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.5B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, con evaluaciones publicadas |
| Qwen/Qwen2.5-0.5B-Instruct | ~0.5B | 32.768 | Apache 2.0 | Hugging Face | Version mas pequena, menor coste, menor calidad |
| Llama-3.2-1B-Instruct | ~1.2B | 128.000 | Llama 3.2 Community License | Hugging Face | Alternativa de Meta con contexto mayor |

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no se puede verificar que el modelo detecte fraude de forma fiable ni que no haya sobreajustado a ejemplos concretos.
- Riesgo de alucinacion: como todo modelo generativo de 1.5B, puede inventar justificaciones o clasificaciones incorrectas; no debe usarse como unico criterio en decisiones de fraude.
- Sesgos desconocidos: no hay analisis de sesgos por idioma, genero, region o tipo de transaccion.
- Licencia no disponible: la model card muestra un literal sin especificar, lo que impide confirmar si el uso comercial esta permitido; el modelo base Qwen2.5-1.5B-Instruct es Apache 2.0, pero el ajuste no declara licencia propia.
- Contexto y multilingueismo no verificados en este checkpoint: los datos de 32.768 tokens y multilingueismo provienen del base, no de evaluaciones del ajuste.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- El ejemplo de la model card usa una pregunta generica, no un caso de fraude, lo que sugiere que la plantilla de chat no fue adaptada ni documentada para la tarea objetivo.
- Para uso en produccion se recomienda evaluar con un conjunto etiquetado propio y considerar el modelo base Qwen2.5-1.5B-Instruct o un ajuste con licencia explicita si se requiere claridad legal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kartheekbatchu/fraud-detector
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
