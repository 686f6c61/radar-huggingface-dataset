# danojose/LFM3-1.7B-MLX-GPTQ-Q4

## Resumen

LFM3-1.7B-MLX-GPTQ-Q4 es una conversión cuantizada a 4 bits del modelo LiquidAI/LFM3-1.7B, realizada por el usuario danojose y publicada en Hugging Face. El modelo base es un modelo de lenguaje de texto desarrollado por Liquid AI, disenado especificamente para agentes locales y aplicaciones especializadas sobre la arquitectura tri-hybrid de la familia LFM3. Esta version concreta emplea GPTQ para cuantizar los pesos a 4 bits y el formato MLX, lo que la hace ejecutable en Macs con Apple Silicon.

El modelo original cuenta con 1.728.801.536 parametros (aproximadamente 1,7 mil millones) y una ventana de contexto de 256.000 tokens, segun la model card del autor original. Esta conversion reduce el archivo de pesos de 3,46 GB a 0,97 GB, manteniendo un 83,5% de coincidencia en la prediccion del siguiente token respecto al original, segun los datos declarados por el autor de la cuantizacion.

La relevancia de esta ficha radica en que se trata de un modelo optimizado para el edge: a 4 bits ocupa aproximadamente 1 GB de memoria, lo que permite su ejecucion en telefonos y portatiles. Ademas, ha sido post-entrenado para entornos agénticos como Hermes Agent, Pi y OpenClaw, lo que lo posiciona como candidato para despliegues de agentes locales con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-hybrid (familia LFM3, segun model card del modelo base) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 256.000 tokens (modelo base) |
| Tipos de cuantizacion | 4-bit GPTQ (esta version); el modelo base en 16-bit |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (MLX, GPTQ 4-bit) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura denominada tri-hybrid por Liquid AI, aunque la informacion proporcionada no detalla la composicion exacta de dicha arquitectura (combinacion de componentes transformer, SSM u otros). El checkpoint es un modelo de lenguaje post-entrenado, solo texto, y la model card indica que ha sido post-entrenado para entornos agénticos como Hermes Agent, Pi y OpenClaw. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion concreta es la cuantizacion GPTQ a 4 bits combinada con el formato MLX. Segun la model card, GPTQ redondea los pesos por grupos y ajusta los numeros aun no redondeados para compensar el error, a diferencia del redondeo simple de 4 bits. El resultado es un archivo de pesos de 0,97 GB frente a los 3,46 GB del original, con una tasa de coincidencia del 83,5% en la prediccion del siguiente token-piece respecto al modelo de 16 bits.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (text-generation).
- Entrenamiento orientado a agentes: post-entrenado para entornos agénticos como Hermes Agent, Pi y OpenClaw.
- Ventana de contexto de 256.000 tokens en el modelo base, adecuada para conversaciones multi-turno y documentos largos.
- Soporte multilingue en 17 idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Adaptable a dominios, formatos y herramientas mediante fine-tuning rapido en una sola GPU, segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles en esta version (el modelo base es solo texto; la familia LFM3 incluye variantes vision, audio y omni, pero no esta).

## Casos de uso

- Agentes locales en dispositivos de Apple Silicon: el modelo puede ejecutarse en Macs mediante MLX con aproximadamente 1 GB de memoria, lo que permite desplegar agentes conversacionales sin conexion a la nube y con baja huella de recursos.
- Asistentes conversacionales en el edge: gracias a su tamano reducido y a la ventana de contexto de 256K tokens del modelo base, puede gestionar conversaciones multi-turno largas en telefonos o portatiles, segun la model card del original.
- Fine-tuning para dominios especializados: la model card indica que el modelo esta disenado para especializarse mediante fine-tuning rapido en una sola GPU, por lo que encaja en adaptaciones a formatos propietarios, jerga interna o herramientas concretas de una organizacion.
- Procesamiento de documentos largos en local: con contexto de 256K tokens, puede resumir o extraer informacion de documentos extensos sin enviar datos a servicios externos, util en entornos con requisitos de privacidad.
- Prototipado de pipelines agénticos: al estar post-entrenado para harnesses como Hermes Agent, Pi y OpenClaw, sirve para probar flujos de agente multi-paso en local antes de escalar a modelos mayores.
- Aplicaciones multilingues ligeras: con soporte para 17 idiomas, puede emplearse en tareas de traduccion o atencion al cliente en varios idiomas donde el coste computacional sea critico.
- Educacion y experimentacion: su tamano (1,7B) y su formato cuantizado lo hacen adecuado para entornos docentes o de investigacion donde se quiera experimentar con modelos de lenguaje sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion solo aporta la tasa de coincidencia del 83,5% en la prediccion del siguiente token-piece respecto al modelo original de 16 bits, y advierte explicitamente que los benchmarks, cifras de velocidad e instrucciones de ejecucion de la model card copiada describen el modelo original, no esta conversion.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1 GB a 4 bits, segun la model card del modelo base ("at 4-bit precision, it takes about 1 GB of memory").
- Tamano del archivo de pesos: 0,97 GB (frente a 3,46 GB del original en 16-bit).
- Hardware objetivo: Macs con Apple Silicon (la libreria declarada es MLX); la model card del original indica que cabe en cualquier telefono o portatil a 4 bits.
- GPU dedicadas (A100, H100, RTX 4090): no disponible en la informacion proporcionada; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: MLX (libreria declarada). Otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-1.7B-MLX-GPTQ-Q4 (esta ficha) | 1,73B | 256K (base) | 4-bit GPTQ | lfm1.0 | MLX safetensors |
| LiquidAI/LFM3-1.7B (original) | 1,73B | 256K | 16-bit | lfm1.0 | safetensors |
| Otros modelos de ~1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar esta conversion con su modelo base. No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria en el material facilitado.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: la conversion a 4 bits solo coincide con el modelo original en el 83,5% de las predicciones del siguiente token-piece, lo que implica divergencias en la generacion respecto al modelo de 16 bits.
- Los benchmarks y cifras de velocidad de la model card copiada corresponden al modelo original, no a esta conversion; no deben atribuirse a esta version.
- Licencia lfm1.0 (other): es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones de uso comercial, ya que la model card no detalla los terminos.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje de este tamano; se recomienda validacion en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: aunque el modelo base declara 256K tokens de contexto, no se especifica si la cuantizacion afecta a esa ventana; el soporte de 17 idiomas no garantiza calidad uniforme en todos ellos.
- Dependencia de plataforma: el formato MLX limita su ejecucion a entornos Apple Silicon; no es directamente portable a GPUs NVIDIA sin conversion adicional.
- Modelo de nicho: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/danojose/LFM3-1.7B-MLX-GPTQ-Q4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Paper GPTQ: https://arxiv.org/abs/2210.17323
- Blog de lanzamiento LFM3: https://www.liquid.ai/blog/lfm3
- Documentacion Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Consola API: https://console.liquid.ai/dashboard
- Coleccion LFM3: https://huggingface.co/collections/LiquidAI/lfm3
