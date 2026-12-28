# jasonjimnz/BOE-SHEL-qwen3-4b-18-merged-v2

## Resumen

BOE-SHEL-qwen3-4b-18-merged-v2 es un ajuste fino (fine-tune) del modelo Qwen3 de 4.000 millones de parametros, publicado por el usuario jasonjimnz en Hugging Face el 28 de diciembre de 2026. Forma parte de la linea BOE-SHEL, un bucle automatizado de entrenamiento que encadena iteraciones sobre el modelo fusionado anterior. El modelo esta orientado a generacion de texto de caracter instructivo y con tematica legal en espanol, segun las etiquetas de la model card.

El modelo se ha obtenido mediante LoRA sobre el checkpoint `ckpt-qwen3-4b-18-it2` entrenado en "Nan dedicated GPUs", seguido de una fusion (`merge_and_unload` con PEFT en CPU) que produce pesos completos en safetensors. Los datos de entrenamiento son privados y no se publican. No hay evaluaciones registradas todavia, por lo que no existen datos publicos de rendimiento.

Es relevante para desarrolladores que buscan un modelo pequeno (4B) de dominio legal en espanol con licencia MIT y pesos completos fusionados listos para desplegar con transformers o text-generation-inference. Sin embargo, la ausencia de evals y de datos de entrenamiento publicos limita seriamente la evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, generacion de texto autoregresiva) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion posterior en vLLM/llama.cpp, no confirmado por el autor) |
| Idiomas soportados | Etiquetado como `es`; "no disponibles" en metadatos de idiomas del Hub |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer decoder-only de generacion de texto. Los parametros totales registrados en metadatos del Hub son 4.022.468.096, lo que corresponde a un modelo denso de aproximadamente 4B de parametros. No se dispone de informacion sobre el numero de capas, dimensiones, cabezas de atencion ni ventana de contexto, mas alla de lo atribuible al arquitectura Qwen3 subyacente, que el autor no detalla.

El entrenamiento consistio en un fine-tune con LoRA sobre el dataset privado del sub-dominio "tema 18" de la linea BOE-SHEL, con formato JSONL de `messages` (conversacional). Despues se fusionaron los adaptadores LoRA con el modelo base mediante `merge_and_unload` de PEFT en CPU. La cadena de entrenamiento es acumulativa: esta iteracion (it3) parte del modelo fusionado v1 de la misma linea. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en espanol, con formato instructivo basado en `messages`.
- Orientacion tematica legal segun las etiquetas (`legal`, `boe-shel`), aunque no se detallan capacidades concretas.
- Capacidad de razonamiento y codigo heredada de la base Qwen3, no verificada en esta iteracion.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles; solo se etiqueta `es`.
- Capacidad especial de "thinking mode" (etiquetas think de Qwen3): no documentada en esta model card.

## Casos de uso

- Asistente de consulta juridica en espanol: el modelo puede responder preguntas sobre tematica legal (BOE) en conversaciones de formato `messages`, aprovechando su ajuste especifico en el dominio.
- Clasificacion y resumen de documentos legales: dada su orientacion legal, puede resumir o extraer informacion de textos normativos en espanol.
- Generacion de respuestas en entornos de formacion: util en contextos educativos sobre legislacion espanola por su etiqueta `es` y tematica legal.
- Base para desarrollos con licencia permisiva: la licencia MIT permite integrar el modelo en productos comerciales sin restricciones de licencia (no obstante, ver limitaciones).
- Despliegue ligero en infraestructura modesta: con 4B de parametros, puede ejecutarse en GPUs consumer o incluso en entornos con cuantizacion posterior.
- Prototipado con transformers y text-generation-inference: los tags indican compatibilidad con TGI y endpoints, facilitando el despliegue en pipelines existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la seccion "Evals" con la nota «(sin eval registrado todavía)».

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-8,5 GB en fp16 (2 bytes por parametro para 4,02B). En cuantizacion de 4 bits (no confirmada por el autor), en torno a 2,5-3 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas en fp16 (RTX 3070/4060 en adelante); para cuantizacion de 8 bits, GPUs de 6-8 GB.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM en fp16; la cuantizacion permitiria GPUs de 4-6 GB.
- Opciones de despliegue: transformers (documentado), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); compatible en principio con vLLM y llama.cpp si se generan pesos en GGUF (no confirmado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos. Como referencias de la misma categoria (4B, instruct, de proposito general) podrian considerarse Qwen3-4B (modelo base), Llama 3.2 3B Instruct o Gemma 2 2B IT, pero no hay datos en esta ficha para comparar de forma rigurosa.

## Limitaciones y advertencias

- Ausencia total de evaluaciones publicadas: no hay evidencia cuantitativa de calidad ni de mejora frente al modelo base.
- Dataset de entrenamiento privado y no publicado: no se puede auditar la composicion, los sesgos ni la procedencia de los datos.
- Riesgo de alucinacion en contenido legal: al ser un modelo afeto a tematica normativa sin verificacion de fuentes, puede generar informacion juridica incorrecta; no debe usarse como fuente autoritativa sin verificacion humana.
- Sesgos conocidos: no disponibles; heredados potencialmente de Qwen3 y del dataset privado.
- Limitaciones de idioma: solo se etiqueta `es`; capacidades en otros idiomas no confirmadas.
- Longitud de contexto: no documentada en esta model card.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones de atribucion; pero verificar la licencia del modelo base Qwen3 (sus propios terminos pueden aplicar al uso derivado, no incluidos en esta informacion).
- Modelo publicado automaticamente por un loop de entrenamiento; el linaje encadena iteraciones sobre pesos fusionados, lo que puede acumular degradacion o deriva no documentada.
- Descargas y likes a 0: sin adopcion ni validacion por parte de la comunidad.
- No confirmado el soporte de tool calling, agentes ni "thinking mode".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-18-merged-v2
- Modelo base de esta iteracion: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-18-merged-v1
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
