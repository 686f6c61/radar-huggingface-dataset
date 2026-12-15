# alphaedge-ai/gemma-3-270m-it-tel-16384

## Resumen
`alphaedge-ai/gemma-3-270m-it-tel-16384` es una version reducida del modelo `google/gemma-3-270m-it` de Google, obtenida mediante la tecnica de *trimming* de vocabulario y optimizada para el idioma telugu (codigo `te`). El proceso elimina del vocabulario del tokenizador los tokens poco frecuentes en telugu, pasando de 262.144 tokens a 16.384 (una reduccion del 93,75 %) y reduciendo el numero total de parametros de 268.098.176 a 110.811.776 (un 58,67 % menos). El resultado es un modelo conversacional de generacion de texto con una huella de memoria mucho menor, pensado para despliegues en entornos con recursos limitados y para un unico idioma.

El modelo conserva la arquitectura, los pesos y el ajuste de instrucciones del Gemma 3 270M original, pero solo es fiable en telugu: al haber recortado el vocabulario, los tokens de otros idiomas han desaparecido y el rendimiento fuera del telugu cae drasticamente. Es relevante ahora porque demuestra una via practica de compresion de modelos pequenos por idioma (vocabulario + matriz de embeddings) sin reentrenar el resto de la red, con un repo de solo 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 110.811.776 (original: 268.098.176) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar via transformers) |
| Idiomas soportados | telugu (`te`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de la familia Gemma 3, heredado de `google/gemma-3-270m-it`. No se ha reentrenado: el proceso de trimming reduce el vocabulario del tokenizador a 16.384 tokens seleccionados a partir de 200.000 textos en telugu del dataset `lbourdois/fineweb-2-trimming`, y recorta en consecuencia las filas de la matriz de embeddings y las columnas de la cabeza de salida (lm_head). El resto de capas atencionales y feed-forward permanece intacto respecto al modelo base.

La innovacion tecnica es precisamente el metodo de trimming documentado en el blog de Hugging Face "Introduction to Trimming": permite adaptar un modelo multilingue a un idioma concreto reduciendo drasticamente el tamano del vocabulario, lo que disminuye tanto el numero de parametros como el consumo de memoria en inferencia. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional en telugu (modelo `-it`, ajustado a instrucciones).
- Razonamiento y generacion de codigo o matematicas: capacidades heredadas del modelo base, pero muy degradadas fuera del telugu por el recorte de vocabulario.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Capacidades multilingues: limitadas al telugu; el resto de idiomas no estan soportados de forma fiable.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente en telugu: el modelo puede gestionar conversaciones multi-turno en telugu con una huella de memoria minima, adecuado para despliegues en servidores modestos o en el borde.
- Generacion de respuestas en aplicaciones de mensajeria para usuarios telugu: al ser un modelo de 110M de parametros, permite inferencia de baja latencia en CPU o GPU consumer.
- Clasificacion y etiquetado de texto en telugu: se puede usar como base para tareas de generacion corta (resumenes, respuestas, extraccion) en pipelines de procesamiento de contenido en telugu.
- Prototipado rapido de asistentes conversacionales en telugu: el repo de 0,2 GB y la compatibilidad con transformers facilitan pruebas en entornos de desarrollo sin GPU dedicada.
- Educacion y tutoria basica en telugu: generacion de explicaciones y respuestas a preguntas frecuentes en un contexto de recursos limitados.
- Despliegue en dispositivos con memoria reducida: la reduccion del 58,67 % en parametros respecto al Gemma 3 270M original permite ejecutar el modelo en entornos donde el original no cabria.
- Base para experimentos de trimming en otros idiomas: sirve como referencia reproducible del metodo aplicado a un idioma concreto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de 110,8M de parametros, en fp32 ocupa aproximadamente 0,44 GB; en fp16/bf16 unos 0,22 GB; en cuantizacion de 8 bits unos 0,11 GB (estimacion a partir del numero de parametros; no confirmada en la informacion proporcionada).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (libreria indicada en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); otras opciones como llama.cpp, Ollama o vLLM no estan confirmadas en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia |
|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-tel-16384 | 110.811.776 | 16.384 | telugu | Gemma Terms of Use |
| google/gemma-3-270m-it (base) | 268.098.176 | 262.144 | multilingue | Gemma Terms of Use |
| Otros modelos de 100-300M para telugu | no disponible | no disponible | telugu | no disponible |

El modelo comparado mas directo es su base `google/gemma-3-270m-it`: mismo origen y licencia, pero con 262.144 tokens de vocabulario, soporte multilingue y 268M de parametros frente a los 110,8M y 16.384 tokens de esta version. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ambos.

## Limitaciones y advertencias
- Rendimiento degradado fuera del telugu: los tokens de otros idiomas se eliminaron del vocabulario, por lo que el modelo no debe usarse en idiomas distintos del telugu.
- Riesgo de alucinacion: al ser un modelo de 110M de parametros, la fiabilidad factual es limitada; no se han publicado evaluaciones.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion proporcionada.
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- Caveat para produccion: la reduccion de vocabulario puede afectar a la calidad de la tokenizacion en telugu si el corpus de mineria (200.000 textos) no cubre todos los dominios; conviene validar en el caso de uso concreto antes de desplegar.
- El modelo es una version cuantizada/recortada del base (`base_model_relation: quantized`), por lo que no es equivalente al original en capacidad general.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-tel-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report (arXiv): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
