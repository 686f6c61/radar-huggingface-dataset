# eyes-ml/Ripple-65B-Base-Preview

## Resumen

Ripple-65B Base Preview es un checkpoint base (solo preentrenamiento) de un transformer denso de 65 mil millones de parametros desarrollado por Ricursive Intelligence (eyes-ml en Hugging Face). Se presenta como la base de la familia Ripple-65B, cuyo modelo instruido se entreno sobre 12 billones de tokens con soporte de hasta 1 millon de tokens de contexto y un enfoque claro en tareas de codigo agéntico. Este repositorio concreto contiene unicamente los pesos en BF16 del modelo base, sin midtraining, SFT ni datos sinteticos de QA.

La relevancia del modelo radica en su estrategia de diseno: frente a la tendencia mayoritaria hacia arquitecturas Mixture-of-Experts, Ricursive opto por un transformer denso "thin-and-deep" con d_model de 5120 y 80 capas, entrenado en BF16 sin kernels personalizados y con un MFU del 40%. Segun el autor, esta eleccion permite igualar o superar en tareas de razonamiento y agentes a modelos open-weight estadounidenses con mas de 10 veces mas parametros totales, y ademas cabe en hardware de consumo como un NVIDIA DGX Spark.

El checkpoint se publica bajo licencia Apache 2.0, con un tamano de repositorio de 129,6 GB y 64.782.689.360 parametros reales segun los safetensors. Es una version Preview, con un postentrenamiento relativamente ligero y orientado a codigo agéntico, por lo que debe tratarse como material de evaluacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (estilo Gemma 3N, thin-and-deep) |
| Parametros totales | 64.782.689.360 (64,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1M tokens en la familia; preentrenamiento base a 8K |
| Tipos de cuantizacion | BF16 (este repo); NVFP4 disponible en checkpoint aparte de la familia |
| Idiomas soportados | Predominantemente ingles, con codigo; no se detalla lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

Ripple-65B emplea un transformer denso con proporcion "thin-and-deep": d_model de 5120 y 80 capas totales. El autor indica que migro desde una arquitectura inicial tipo Llama (baseline Olmo 3) hacia una arquitectura tipo Gemma 3N para mejorar la estabilidad del entrenamiento a escala. Entre las modificaciones tecnicas destacan la sobreprovision de cabezas de atencion, un mayor ratio de capas SWA (sliding window attention) frente a globales con ventana SWA reducida para compensar el coste, clipping de activaciones en la FFN, atencion con compuertas (gated attention), NoPE global y value residuals.

El preentrenamiento se realizo desde cero sobre un corpus de 12 billones de tokens, mayoritariamente en ingles y codigo, con longitud de secuencia de 8K, 877.500 pasos y batch size escalado de 1408 a 3072. Este checkpoint base no incluye midtraining ni datos sinteticos de QA. La familia completa anade despues midtraining (200B tokens a 64K), long context (6,5B tokens a 2M), SFT (183B tokens a 128K), long context SFT (13,5B tokens a 2M) y RL mixto por dominios (700 pasos a 128K). El autor reporta una mejora de eficiencia computacional en codigo de 16x frente a la escalera de Olmo 3, que llega a 55x en la ejecucion completa ("hero run").

## Capacidades

- Generacion de texto y razonamiento: el modelo base conserva las capacidades de modelado de lenguaje del preentrenamiento, sin ajuste instruccional.
- Codigo: el preentrenamiento incluye una proporcion significativa de codigo, y la familia esta disenada para tareas de codificacion agéntica.
- Razonamiento multi-paso: la arquitectura esta optimizada para razonamiento segun el autor (sobreprovision de cabezas, atencion global NoPE).
- Tool calling / function calling: no confirmado para este checkpoint base; la familia instruida lo soporta segun el enfoque en agentes.
- Soporte de agentes: la familia instruida se evalua en TerminalBench 2.1 y benchmarks agénticos; el base no incluye este ajuste.
- Capacidades multilingues: corpus predominantemente ingles; no se detalla cobertura de otros idiomas.
- Capacidad especial: contexto largo de hasta 1M tokens en la familia (no en este checkpoint base, entrenado a 8K).
- Modo thinking: no disponible para el checkpoint base.

## Casos de uso

- Fine-tuning supervisado propio: al ser un checkpoint base en BF16, es el punto de partida adecuado para equipos que quieran aplicar su propio SFT o DPO sobre un modelo de 65B con licencia Apache 2.0, sin depender de un modelo ya instruido.
- Investigacion en recetas de preentrenamiento: util para estudiar el efecto de la arquitectura thin-and-deep, SWA, NoPE global y value residuals en modelos densos de escala media.
- Desarrollo de asistentes de codigo especializados: partiendo del base, se puede ajustar con datos propios de un dominio (por ejemplo, un lenguaje o framework concreto) para construir un asistente de codigo interno.
- Evaluacion comparativa de arquitecturas: sirve como referencia densa frente a modelos MoE de tamano similar en experimentos academicos de eficiencia y calidad.
- Destilacion y generacion de datos sinteticos: un modelo base de 65B puede emplearse para generar corpus de entrenamiento o como profesor en pipelines de destilacion.
- Despliegue en hardware de consumo para prototipado: segun el autor, la familia cabe en un NVIDIA DGX Spark, lo que permite experimentar en local con cuantizacion NVFP4 antes de escalar a produccion.
- Base para investigacion de contexto largo: aunque este checkpoint se entreno a 8K, la familia soporta hasta 1M, lo que permite estudiar estrategias de extension de contexto sobre el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este checkpoint base en la informacion disponible. La model card incluye una tabla de benchmarks para el modelo instruido de la familia (Ripple-65B Preview), pero los datos de la tabla estan truncados en la informacion proporcionada y no es posible reproducirlos con rigor. El unico dato concreto citado es una puntuacion de 80,52 en TerminalBench 2.1 para el modelo instruido, frente a 80,1 de Reflection Beam 501B, 76,4 de Meta Muse Spark Open 816B, 63,8 de Thinking Machines Inkling 975B y 56,4 de NVIDIA Nemotron 3 Ultra 550B. No se dispone de cifras de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 130 GB solo para pesos, mas overhead de activaciones y KV cache; requiere multiples GPU.
- VRAM estimada en NVFP4: el checkpoint NVFP4 de la familia reduce el requisito a aproximadamente 33-40 GB, lo que permite desplegarlo en una sola GPU de 48 GB o en configuraciones de consumo de gama alta.
- GPU recomendadas: B200, H100, A100 80GB para BF16; para NVFP4, GPU con soporte de FP4 como B200 o configuraciones multi-GPU en RTX 4090/5090 con cuantizacion adicional.
- Hardware de consumo: el autor afirma que la familia cabe en un NVIDIA DGX Spark con NVFP4.
- Opciones de despliegue: al ser un transformer denso estandar con custom_code, es compatible con vLLM, TGI, llama.cpp (previa conversion a GGUF) y Ollama, aunque la integracion exacta no esta documentada en la informacion disponible.
- Latencia y throughput: el autor reporta 250 tok/s en 2xB200 con batch=8 antes de cuantizacion o kernels personalizados, para el modelo de la familia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ripple-65B Base Preview | 64,8B denso | 8K (base); 1M en familia | Codigo agéntico, razonamiento | Apache 2.0 | Hugging Face |
| Olmo 3 (baseline) | No disponible | No disponible | Modelo abierto de referencia | No disponible | Hugging Face |
| Reflection Beam 501B | 501B | No disponible | Agéntico | No disponible | No disponible |
| Meta Muse Spark Open 816B | 816B | No disponible | Agéntico | No disponible | No disponible |

La comparativa se limita a los modelos citados en la model card como referencias de rendimiento en TerminalBench 2.1. No se dispone de datos de contexto, licencia ni disponibilidad de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa detallada no es posible.

## Limitaciones y advertencias

- Checkpoint base sin ajuste instruccional: no sigue instrucciones ni mantiene formato conversacional de forma fiable; requiere SFT o prompting few-shot para tareas concretas.
- Sin midtraining ni datos sinteticos: el autor indica explicitamente que este checkpoint no incluye midtraining ni QA sintetico, por lo que su rendimiento en tareas de usuario final sera inferior al del modelo instruido de la familia.
- Contexto de preentrenamiento de 8K: aunque la familia soporta hasta 1M tokens, este checkpoint no fue entrenado para contexto largo y no debe usarse con ventanas extensas sin extension previa.
- Sesgos: corpus predominantemente ingles y de codigo, lo que puede introducir sesgos linguisticos y de dominio; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin postentrenamiento alineado, el riesgo puede ser mayor en tareas factuales.
- Idiomas: cobertura multilingue no documentada; el rendimiento fuera del ingles no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; es una version Preview.
- Rendimiento en produccion: el autor describe el postentrenamiento como "relativamente ligero", por lo que no se recomienda su uso directo en produccion sin validacion adicional.
- Integracion: requiere custom_code y el pipeline no esta especificado, lo que puede complicar el despliegue en herramientas estandar sin adaptaciones.

## Enlaces

- Hugging Face (este checkpoint base): https://huggingface.co/eyes-ml/Ripple-65B-Base-Preview
- Modelo instruido BF16: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Modelo instruido NVFP4: https://huggingface.co/ricursiveAI/Ripple-65B-Preview-NVFP4
- Modelo base (referencia del autor): https://huggingface.co/ricursiveAI/Ripple-65B-Base-Preview
- Variante DFlash2: https://huggingface.co/ricursiveAI/Ripple-65B-Preview-DFlash2
- Blog de lanzamiento: https://www.ricursive.com/ripple
- Licencia: https://huggingface.co/ricursiveAI/Ripple-65B-Preview/blob/main/LICENSE
