# moltherm4/Qwen2.5-3B

## Resumen

Qwen2.5-3B es la variante base de 3.090 millones de parametros de la familia Qwen2.5, desarrollada por el equipo Qwen (Alibaba Cloud). Este repositorio concreto (`moltherm4/Qwen2.5-3B`) es una réplica o espejo del checkpoint base publicado por Qwen, sin ajuste por instrucciones: se trata de un modelo de lenguaje causal entrenado únicamente en fase de preentrenamiento, pensado como punto de partida para SFT, RLHF o preentrenamiento continuado.

La arquitectura es un transformer decoder-only con RoPE, SwiGLU, RMSNorm, sesgo en las proyecciones QKV y embeddings de palabras atados. Cuenta con 36 capas y atención con GQA (16 cabezas de consulta y 2 de clave-valor), lo que reduce el coste de la caché KV durante la inferencia. El contexto completo es de 32.768 tokens en esta variante base.

Su relevancia radica en que ofrece las mejoras de la generación Qwen2.5 (mayor conocimiento, mejor codigo y matemáticas, soporte de contextos largos y salidas estructuradas) en un tamano de 3B parametros que cabe en GPUs de consumo. No obstante, al ser un modelo base y no instruct, no debe usarse directamente en conversacion sin un post-entrenamiento previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (variante base); la familia Qwen2.5 soporta hasta 128K en versiones instruct |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ disponibles en otros repos de la familia) |
| Idiomas soportados | Ingles declarado en el repo; la familia Qwen2.5 soporta mas de 29 idiomas segun la model card |
| Licencia | qwen-research (etiqueta `license: other`) |
| Formato de pesos | safetensors |
| Capas | 36 |
| Cabezas de atencion | 16 Q / 2 KV (GQA) |
| Parametros no-embedding | 2,77B |
| Tamano del repo | 6,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2.5: transformer causal con normalizacion RMSNorm, activacion SwiGLU en el MLP, embeddings posicionales rotatorios (RoPE) y atencion con Grouped Query Attention (16 cabezas de consulta y 2 de clave-valor), lo que reduce el coste de memoria de la cache KV respecto a atencion multi-cabeza completa. Los embeddings de palabras estan atados a la capa de salida y las proyecciones QKV incluyen sesgo.

Segun la model card, esta es la variante base (solo preentrenamiento) de 3B de la serie Qwen2.5, que abarca modelos de 0,5B a 72B. La familia se entreno con modelos expertos especializados en codigo y matematicas, y las mejoras declaradas incluyen mayor conocimiento, mejor seguimiento de instrucciones, generacion de textos largos (mas de 8K tokens), comprension de datos estructurados (tablas) y generacion de salidas JSON. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en esta variante base (por definicion, no las incluye). El articulo tecnico de referencia es el de Qwen2 (arXiv:2407.10671).

## Capacidades

- Generacion de texto autoregresiva en ingles (idioma declarado en el repo); la familia Qwen2.5 declara soporte de mas de 29 idiomas.
- Razonamiento, codigo y matematicas: la model card atribuye a la serie Qwen2.5 mejoras significativas en estas areas gracias a modelos expertos especializados.
- Generacion de textos largos (mas de 8K tokens) y soporte de contexto largo (32K en esta variante base; hasta 128K en versiones instruct de la familia).
- Comprension de datos estructurados (tablas) y generacion de salidas estructuradas, especialmente JSON.
- Capacidad de continuar texto y completar prompts; al ser un modelo base, no esta ajustado para seguir instrucciones ni para mantener conversaciones.
- Tool calling / function calling: no disponible en esta variante base (las versiones instruct de Qwen2.5 si lo soportan).
- Soporte de agentes y razonamiento multi-paso: no disponible en esta variante base.
- Modo thinking, vision o audio: no disponible en este modelo.

## Casos de uso

- Punto de partida para fine-tuning con SFT: el modelo base puede ajustarse con datasets propios de dominio (legal, medico, tecnico) para crear un asistente especializado, aprovechando que ya parte de un preentrenamiento de 3B con buen conocimiento general.
- Preentrenamiento continuado en un dominio concreto: al ser un checkpoint base, es adecuado para continuar el preentrenamiento con corpus propios (por ejemplo, documentacion tecnica en espanol) antes de aplicar SFT.
- Generacion de texto y completado de prompts en aplicaciones de escritura asistida: el modelo puede completar parrafos, generar borradores o resumir textos en ingles, siempre que se le proporcione un contexto y un formato de prompt adecuados.
- Generacion de codigo como base para un modelo instruct: tras un ajuste con pares instruccion-respuesta de programacion, puede emplearse en autocompletado o generacion de fragmentos de codigo en pipelines de desarrollo.
- Extraccion y generacion de JSON y datos estructurados: la familia Qwen2.5 destaca en la generacion de salidas estructuradas, por lo que tras fine-tuning puede usarse para transformar texto en JSON o rellenar plantillas en procesos de integracion de datos.
- Investigacion en tecnicas de post-entrenamiento: es un tamano manejable (3B) para experimentar con RLHF, DPO o destilacion en entornos academicos con recursos limitados.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo, puede servir como base para prototipos de generacion de texto en local, siempre que se anada una capa de post-entrenamiento para uso conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen2.5 y a la documentacion de Qwen para los resultados detallados de evaluacion y las tablas de requisitos de GPU y throughput, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,2 GB solo para pesos, mas la cache KV y overhead; en la practica se recomienda al menos 8-10 GB de VRAM para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (estimaciones orientativas, no publicadas en la informacion disponible).
- GPU recomendadas: A100, H100 o L40S para produccion con lotes grandes y contexto largo; RTX 4090 o RTX 3090 para inferencia local en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8 bits o 4 bits (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- Opciones de despliegue: transformers (version >= 4.37.0, requerida para el tipo `qwen2`), vLLM, TGI, llama.cpp y Ollama mediante conversiones a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a la pagina de speed benchmark de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-3B (este repo) | 3,09B | 32K | qwen-research | Modelo base, solo preentrenamiento |
| Qwen2.5-3B-Instruct | 3,09B | 32K (hasta 128K en la familia) | qwen-research | Version ajustada para instrucciones y conversacion |
| Llama 3.2 3B | 3,2B | 128K | Llama 3.2 Community License | Base e instruct; contexto mayor |
| Phi-3-mini (3,8B) | 3,8B | 128K | MIT | Enfoque en razonamiento y codigo |

La comparativa se basa en datos publicos de los modelos citados; no se dispone de resultados de benchmarks de este repositorio concreto para comparar rendimiento numerico.

## Limitaciones y advertencias

- Es un modelo base: la propia model card desaconseja explicitamente usarlo para conversaciones sin aplicar antes post-entrenamiento (SFT, RLHF, preentrenamiento continuado).
- Riesgo de alucinacion: como todo modelo de lenguaje preentrenado, puede generar contenido plausible pero incorrecto; no hay ajuste de alineamiento en esta variante.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero los modelos preentrenados heredan sesgos de sus datos de entrenamiento.
- Idioma: el repo declara solo ingles; aunque la familia Qwen2.5 soporta mas de 29 idiomas, el rendimiento en espanol de esta variante base no esta verificado en la informacion disponible.
- Licencia: `qwen-research` (etiqueta `license: other`); es una licencia de investigacion, por lo que el uso comercial puede estar restringido y debe revisarse el enlace de licencia antes de desplegar en produccion.
- Contexto: 32.768 tokens en esta variante base, inferior a los 128K que soportan otras variantes de la familia.
- Repositorio espejo: el autor del repo es `moltherm4` (0 descargas, 0 likes), no el equipo oficial de Qwen; conviene verificar la integridad de los pesos frente al repositorio oficial `Qwen/Qwen2.5-3B`.
- Requiere `transformers >= 4.37.0`; con versiones anteriores se produce el error `KeyError: 'qwen2'`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moltherm4/Qwen2.5-3B
- Repositorio oficial de Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Articulo tecnico de Qwen2: https://arxiv.org/abs/2407.10671
