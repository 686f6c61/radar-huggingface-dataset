# googlev2/Qwen3-8B-FinSpill

## Resumen

Qwen3-8B-FinSpill es un ajuste fino (fine-tune) del modelo Qwen3-8B de Alibaba, desarrollado por el usuario googlev2, orientado al analisis de mercados de bonos verdes soberanos y a la deteccion de efectos de desbordamiento (spillover) entre paises a partir de texto de noticias. El modelo parte de la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parametros, y se distribuye con licencia Apache 2.0 en formato safetensors.

El modelo resuelve una tarea de nicho: clasificar sentimiento, identificar narrativas dominantes y senalar senales de spillover en noticias financieras relacionadas con bonos verdes y criterios ESG. Para ello se aplico un ajuste QLoRA en dos etapas (adaptacion financiera general y especializacion en bonos verdes), con los adaptadores fusionados en los pesos base, de modo que el resultado es un modelo denso estandar que se carga con `transformers` sin necesidad de PEFT.

Es relevante para equipos de analisis financiero cuantitativo y de investigacion en finanzas sostenibles que necesiten procesar texto de noticias con un modelo pequeno (8B) desplegable en hardware moderado, aunque su especializacion es estrecha y su dataset de entrenamiento es parcialmente plantillado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B), ajuste QLoRA con adaptadores fusionados |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con 8.190 millones de parametros. El ajuste se realizo en dos etapas mediante QLoRA: primero una adaptacion financiera general usando un subconjunto del dataset Finance-Instruct-500k, y despues una especializacion en bonos verdes y spillover con un dataset de instrucciones construido a partir de noticias de bonos verdes y ESG. Los adaptadores LoRA se fusionaron en los pesos base, por lo que el artefacto final es un modelo denso convencional.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset de especializacion ni si se aplicaron tecnicas de RLHF o DPO. La model card advierte que los datos de especializacion son estrechos y en parte plantillados, lo que condiciona la generalizacion del modelo.

## Capacidades

- Generacion de texto y clasificacion de sentimiento en noticias financieras.
- Identificacion de narrativas dominantes en textos sobre bonos verdes y ESG.
- Deteccion de senales de spillover entre paises en noticias de mercado.
- Respuesta conversacional con plantilla de chat (soporta `enable_thinking=False` en la plantilla de Qwen3).
- Capacidad de seguir instrucciones en ingles para tareas de analisis financiero.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion de sentimiento de noticias sobre bonos verdes soberanos: el modelo recibe el texto de la noticia y devuelve una etiqueta de sentimiento, adecuado por su ajuste especifico en este dominio.
- Deteccion de narrativas dominantes en prensa financiera: permite agrupar y resumir los temas recurrentes (transicion energetica, regulacion ESG, primas de emision) en lotes de noticias.
- Analisis de spillover entre paises: el modelo puede senalar senales de contagio entre mercados de bonos verdes a partir de noticias, util para research macro.
- Monitorizacion de carteras ESG: procesamiento automatizado de flujos de noticias para alertar sobre cambios de sentimiento en emisores soberanos.
- Generacion de resumenes de actualidad para analistas: sintesis de noticias de bonos verdes en ingles para informes internos.
- Etiquetado de datasets financieros: uso del modelo para pre-anotar corpus de noticias ESG antes de revision humana, dado su ajuste en el dominio.
- Prototipado rapido en investigacion: al ser un modelo de 8B con licencia Apache 2.0, permite experimentacion local sin costes de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 16-17 GB solo para pesos, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: alrededor de 9-10 GB; en 4 bits: alrededor de 5-6 GB (estimaciones segun el tamano de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 40GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en cuantizacion, y en 24 GB en fp16.
- Opciones de despliegue: `transformers` (soporte nativo declarado), text-generation-inference (tag `text-generation-inference`), y potencialmente vLLM, llama.cpp u Ollama mediante conversion a GGUF (no confirmado por el autor).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3-8B-FinSpill | 8,19B | no disponible | Apache 2.0 | Finanzas / bonos verdes |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | Apache 2.0 | Proposito general |
| Finance-Instruct-500k (dataset) | no aplica | no aplica | no disponible | Dataset de instrucciones financieras |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de FinSpill frente a alternativas financieras de la misma categoria.

## Limitaciones y advertencias

- El dataset de especializacion es estrecho y parcialmente plantillado, lo que puede provocar sobreajuste a patrones de noticias concretos.
- Riesgo de alucinacion en la generacion de analisis o cifras no presentes en el texto de entrada.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Los resultados son exclusivamente para investigacion y no constituyen asesoramiento financiero.
- Aunque la licencia es Apache 2.0, el uso en produccion financiera requiere validacion humana por el riesgo de errores en clasificacion de sentimiento y spillover.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.
- No se documentan sesgos especificos, pero al entrenarse con noticias financieras en ingles puede heredar sesgos de las fuentes utilizadas.

## Enlaces

- Hugging Face: https://huggingface.co/googlev2/Qwen3-8B-FinSpill
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de adaptacion financiera: https://huggingface.co/datasets/Josephgflowers/Finance-Instruct-500k
