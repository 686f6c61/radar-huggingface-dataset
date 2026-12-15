# alphaedge-ai/gemma-3-1b-it-bul-32768

## Resumen

`alphaedge-ai/gemma-3-1b-it-bul-32768` es una version recortada (trimmed) del modelo `google/gemma-3-1b-it` de Google, optimizada especificamente para el idioma bulgaro. El autor, alphaedge-ai, ha aplicado la tecnica de trimming de vocabulario descrita por Hugging Face para reducir el tamano del vocabulario de 262.144 a 32.768 tokens, lo que se traduce en un modelo un 26,43% mas pequeno en numero de parametros (735,6 millones frente a 999,9 millones del original) y un menor consumo de memoria.

El modelo mantiene la arquitectura y el comportamiento conversacional del Gemma 3 1B instruct original, pero al haber eliminado los tokens menos frecuentes en bulgaro, su rendimiento puede degradarse en otros idiomas. Es relevante para desarrolladores que necesitan desplegar un modelo conversacional ligero en entornos con recursos limitados y cuyo publico objetivo sea exclusivamente bulgaro, aprovechando la reduccion de huella de memoria sin perder la calidad del modelo base en ese idioma.

La ficha se basa en la informacion publicada en el Hub y en la model card del autor; los datos no presentes se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), derivado de google/gemma-3-1b-it |
| Parametros totales | 735.644.800 (frente a 999.885.952 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; soporte de cuantizacion via transformers) |
| Idiomas soportados | bulgaro (bg) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 con 1.000 millones de parametros en su version original. La modificacion principal consiste en una reduccion del vocabulario de 262.144 a 32.768 tokens (una reduccion del 87,50%), realizada mediante la tecnica de trimming documentada en el blog de Hugging Face. El proceso de minado de tokens se llevo a cabo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, seleccionando los tokens mas relevantes para el bulgaro.

Tras el recorte del vocabulario, el modelo resultante tiene 735.644.800 parametros, lo que supone un 26,43% menos que el original. No se especifican en la informacion disponible detalles sobre el proceso de reentrenamiento posterior al trimming, ni datos sobre RLHF, DPO o composicion exacta del dataset de ajuste. El modelo base Gemma 3 se describe en el informe tecnico arXiv:2503.19786.

## Capacidades

- Generacion de texto conversacional en bulgaro, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredadas del ajuste instruct de Gemma 3 1B.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, aunque no verificadas especificamente tras el trimming).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al bulgaro; el autor advierte que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens no frecuentes en bulgaro.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada para esta variante trimmed.

## Casos de uso

- Atencion al cliente en bulgaro: el modelo puede gestionar conversaciones multi-turno con la plantilla de chat de Gemma, siendo adecuado para servicios de soporte dirigidos exclusivamente a usuarios bulgaros gracias a su reducida huella de memoria.
- Generacion de contenido en bulgaro: redaccion de textos, resumenes y respuestas en bulgaro en aplicaciones web o moviles con recursos limitados, aprovechando que el modelo cabe en GPU de consumo.
- Chatbots embebidos en dispositivos: al tener 735 millones de parametros y un vocabulario reducido, puede desplegarse en entornos con poca VRAM o incluso en CPU mediante cuantizacion, para asistentes locales en bulgaro.
- Prototipado rapido de aplicaciones NLP en bulgaro: investigadores que necesitan un modelo instruct ligero para experimentar con tecnicas de prompting o evaluacion en bulgaro sin requerir hardware de gran capacidad.
- Clasificacion y extraccion de informacion en bulgaro: uso del modelo como base para tareas de generacion condicionada (resumen, extraccion de entidades) en pipelines de procesamiento de documentos bulgaros.
- Educacion y tutoria automatizada en bulgaro: generacion de explicaciones y respuestas a preguntas en bulgaro en plataformas educativas con presupuesto de computo reducido.
- Evaluacion comparativa de tecnicas de trimming: el modelo sirve como caso de estudio para medir el impacto de la reduccion de vocabulario en el rendimiento de un modelo instruct, comparandolo con el Gemma 3 1B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que el modelo trimmed "deberia rendir de forma similar al original con solo 32.768 tokens y una huella de memoria mucho menor", pero no aporta metricas cuantitativas (MMLU, HumanEval, GSM8K, etc.) que respalden esa afirmacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 735,6 millones de parametros, en fp16 se estiman aproximadamente 1,5 GB de pesos, mas overhead de activaciones y KV cache. En cuantizacion de 8 bits rondaria 0,8 GB y en 4 bits unos 0,4 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; GPU de consumo como RTX 3060, RTX 4060 o superiores son suficientes. Para mayor throughput, A100 o H100 aunque el modelo es pequeno para ellas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien es viable en CPU con cuantizacion.
- Opciones de despliegue: transformers (soporte oficial en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); llama.cpp, Ollama o vLLM no estan confirmados en la informacion disponible, aunque al ser un modelo Gemma 3 podrian ser compatibles segun el ecosistema.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-bul-32768 | 735.644.800 | 32.768 | no disponible | bulgaro | gemma | Hugging Face (36 descargas) |
| google/gemma-3-1b-it | 999.885.952 | 262.144 | no disponible | multilingue | gemma | Hugging Face (oficial) |
| Otros modelos 1B instruct (p. ej. Llama 3.2 1B) | no disponible en la informacion | no disponible | no disponible | multilingue | no disponible | no disponible |

La comparativa principal es frente al modelo base original: el trimmed reduce parametros un 26,43% y vocabulario un 87,50%, a costa de perder cobertura multilingue. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del bulgaro: al eliminar tokens no frecuentes en bulgaro, el modelo puede fallar o producir salidas de baja calidad en otros idiomas, incluido el castellano.
- Riesgo de alucinacion: como todo modelo de lenguaje de 1B parametros, puede generar informacion incorrecta o inventada; no se han publicado evaluaciones de fidelidad tras el trimming.
- Sesgos conocidos: no disponible en la informacion proporcionada; hereda los sesgos del modelo base Gemma 3 1B.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- Caveat de produccion: el autor advierte explicitamente que el modelo "puede no rendir bien para otros idiomas"; no debe desplegarse en escenarios multilingues sin validacion previa.
- Longitud de contexto no documentada en la informacion disponible; conviene verificar la configuracion del modelo base antes de usarlo en tareas de contexto largo.
- Modelo con muy baja adopcion (36 descargas, 0 likes en el momento de la consulta): no hay evidencia comunitaria de calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-bul-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso Gemma: https://ai.google.dev/gemma/terms
