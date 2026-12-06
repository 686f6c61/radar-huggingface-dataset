# DesignXHub/Sumerian-v2

## Resumen

Sumerian-v2 es un modelo de lenguaje causal bilingue (arabe e ingles) de 3.085.938.688 parametros, desarrollado por Ammar AlRubayie bajo la organizacion DesignXHub. Se trata de un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct de Alibaba, orientado a seguir instrucciones y mantener conversaciones multi-turno. El modelo se carga como un `Qwen2ForCausalLM` estandar de la libreria transformers, sin necesidad de codigo personalizado, lo que facilita su integracion en pipelines existentes.

La relevancia de este modelo radica en su especializacion bilingue arabe-ingles sobre una base solida como Qwen2.5, con una ventana de contexto de 32.768 tokens y un vocabulario de 151.936 entradas que cubre ambos idiomas de forma nativa. Su tamano compacto (3B parametros) permite desplegarlo en hardware de consumo, lo que lo hace accesible para investigadores y desarrolladores que necesitan un modelo conversacional en arabe sin depender de infraestructura de gran escala.

No obstante, se trata de un modelo de investigacion con licencia Qwen Research, restringido a uso no comercial, y el autor no ha publicado resultados de benchmarks estandar, por lo que su rendimiento real en tareas especificas debe validarse empiricamente antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; compatible con cuantizacion estandar via transformers/GGUF no confirmada) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | qwen-research (uso no comercial, investigacion) |
| Formato de pesos | safetensors |
| Hidden size | 2048 |
| Capas | 36 |
| Cabezas de atencion | 16 (2 KV) |
| Vocabulario | 151.936 |
| Precision de publicacion | BF16 |
| Plantilla de chat | ChatML (`<|im_start|>` / `<|im_end|>`) |
| Tamano del repositorio | 6.2 GB |

## Arquitectura y entrenamiento

Sumerian-v2 emplea la arquitectura Qwen2, un transformer decoder-only con atencion de multiples cabezas y mecanismo de grouped-query attention (16 cabezas de consulta y 2 de clave/valor), 36 capas y un tamano oculto de 2048. Esta configuracion reduce el coste de memoria de la cache KV durante la inferencia, lo que resulta ventajoso para contextos largos de hasta 32.768 tokens. El modelo se distribuye en precision BF16 y se carga con `AutoModelForCausalLM` sin modificaciones al codigo de transformers.

El modelo es un ajuste fino del Qwen2.5-3B-Instruct, que a su vez fue entrenado por Alibaba con un pipeline que incluye preentrenamiento en gran escala, ajuste supervisado y optimizacion por preferencias humanas (RLHF/DPO). El autor de Sumerian-v2 no detalla en la model card el volumen de tokens de ajuste, la composicion del dataset bilingue ni si aplico tecnicas adicionales como DPO o RLHF sobre el modelo base. Tampoco se documentan innovaciones tecnicas propias mas alla del ajuste fino sobre la base Qwen2.5.

## Capacidades

- Generacion de texto conversacional en arabe e ingles, con soporte de plantilla ChatML para dialogos multi-turno.
- Seguimiento de instrucciones (instruction following) heredado del ajuste sobre Qwen2.5-3B-Instruct.
- Conversacion multi-turno con contexto de hasta 32.768 tokens.
- Capacidades bilingues nativas gracias a un vocabulario de 151.936 entradas que cubre ambos idiomas.
- Generacion de codigo y matematicas: presente de forma residual por herencia del modelo base, aunque el autor advierte que el razonamiento matematico y multi-paso es mas debil que la conversacion general.
- Soporte de tool calling / function calling: no documentado explicitamente en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el autor senala limitaciones en razonamiento multi-paso.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Atencion al cliente en arabe: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, adecuado para historiales de soporte largos y consultas encadenadas en arabe o ingles.
- Asistente conversacional bilingue para aplicaciones de mensajeria: su tamano de 3B permite desplegarlo en servidores modestos y responder con baja latencia en dialogos cotidianos.
- Generacion de contenido editorial en arabe: redaccion de borradores, resumenes y reformulaciones de textos en arabe con un modelo que comprende matices del idioma.
- Prototipado rapido de chatbots para investigacion: al cargarse como `Qwen2ForCausalLM` estandar, se integra sin codigo adicional en pipelines de transformers y herramientas de experimentacion.
- Traduccion asistida arabe-ingles en entornos de investigacion: el modelo puede emplearse para generar borradores de traduccion o parafrasis bilingues, sujeto a revision humana.
- Educacion y tutoria en arabe: generacion de explicaciones y respuestas a preguntas de estudiantes en un contexto controlado de investigacion, con la advertencia de validar la exactitud factual.
- Analisis de conversaciones con contexto largo: clasificacion o resumen de hilos de discusion extensos gracias a la ventana de 32K tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no ha sido evaluado en benchmarks publicos estandar y que el razonamiento matematico y multi-paso es mas debil que la conversacion general.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,2 GB solo para pesos, mas la cache KV; con contexto de 32K la cache puede anadir varios GB adicionales.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2-2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con contexto largo; RTX 4090, RTX 3090 o RTX A6000 para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8/4 bits, y en tarjetas de 12-16 GB en BF16 con contexto reducido.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (el modelo declara compatibilidad con endpoints), y potencialmente vLLM o llama.cpp si se generan pesos GGUF (no confirmado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Benchmarks publicos |
|---|---|---|---|---|---|
| Sumerian-v2 | 3,09B | 32.768 | ar, en | qwen-research (no comercial) | no publicados |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | multilingue (incluye ar, en) | qwen-research | si (MMLU, HumanEval, GSM8K, etc.) |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | multilingue | qwen-research | si |
| Llama 3.2 3B Instruct | 3,21B | 128.000 | multilingue | Llama 3.2 Community License | si |

Sumerian-v2 comparte arquitectura y parametros con Qwen2.5-3B-Instruct, del que deriva mediante ajuste fino, por lo que su rendimiento base deberia ser comparable salvo en las areas donde el ajuste bilingue aporte mejoras o degradaciones. Frente a Llama 3.2 3B, Sumerian-v2 ofrece menor contexto (32K frente a 128K) y una licencia mas restrictiva (solo investigacion), aunque su especializacion en arabe puede ser ventajosa en ese idioma concreto. No hay datos publicos que permitan comparar rendimiento real de Sumerian-v2 con estas alternativas.

## Limitaciones y advertencias

- Razonamiento matematico y multi-paso mas debil que la conversacion general, segun el propio autor.
- Sin evaluacion en benchmarks publicos estandar: no hay evidencia cuantitativa de su rendimiento frente al modelo base ni a alternativas.
- Licencia qwen-research: restringida a uso no comercial e investigacion; no apta para produccion comercial sin autorizacion expresa de los terminos de Qwen.
- Riesgo de alucinacion inherente a los modelos de 3B parametros, especialmente en tareas factuales y de razonamiento.
- Cobertura limitada a arabe e ingles; no se documenta soporte para otros idiomas.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El ajuste fino no documenta dataset, volumen de tokens ni tecnicas de alineacion, lo que dificulta auditar sesgos o comportamientos indeseados.
- Posibles sesgos culturales y linguisticos derivados del dataset de ajuste no especificado.
- Contexto de 32K tokens: aunque amplio, la calidad de atencion en posiciones lejanas no esta validada para este fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DesignXHub/Sumerian-v2
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Imagen del autor: https://huggingface.co/DesignXHub/Sumerian-v2/resolve/main/author.jpg
