# IndiaAILabs/starfish-v1-4b-uncensored

## Resumen

Starfish-v1-4b-uncensored es un modelo de lenguaje de 4B de parametros desarrollado por IndiaAILabs, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de una variante "uncensored" del modelo base Starfish-v1, con los comportamientos de rechazo reducidos o eliminados, orientada a investigacion sobre alineamiento, red-teaming y aplicaciones controladas donde el desplegador aporta su propia capa de moderacion.

El modelo esta etiquetado con la arquitectura `granite` en los metadatos del Hub, emplea la libreria `transformers` y se distribuye en formato safetensors con un total de 3.659.737.600 parametros. Soporta los idiomas ingles (`en`) y hindi (`hi`), y su repositorio ocupa 7,3 GB. Por su tamano, es desplegable en GPU de consumo con cuantizacion, y su contexto, datos de entrenamiento y benchmarks no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `granite` en metadatos del Hub) |
| Parametros totales | 3.659.737.600 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion a cargo del usuario) |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia `granite` (etiqueta en los metadatos del Hub) y que se carga mediante `AutoModelForCausalLM` de `transformers`. No se documentan en la model card el numero de capas, dimensiones del modelo, mecanismo de atencion (por ejemplo, GQA), ni innovaciones tecnicas especificas.

Tampoco se especifican los datos de entrenamiento: no hay informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado. La unica informacion sobre el proceso de ajuste es que esta variante tiene los comportamientos de rechazo reducidos o eliminados respecto al modelo base Starfish-v1.

## Capacidades

- Generacion de texto conversacional en ingles y hindi.
- Conversaciones multi-turno mediante plantilla de chat (`apply_chat_template`).
- Comportamiento de rechazo reducido ("uncensored"), pensado para investigacion y red-teaming.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y comportamiento de modelos: el modelo permite estudiar como responde un LLM sin capas de rechazo, util para analizar sesgos, riesgos y eficacia de tecnicas de alineamiento en un modelo de 4B.
- Red-teaming y evaluacion de seguridad: sirve como sujeto de pruebas para validar filtros de entrada/salida y sistemas de moderacion antes de desplegar modelos en produccion.
- Generacion de datos sinteticos para entrenamiento: en entornos controlados, puede generar respuestas variadas para construir datasets de evaluacion o de entrenamiento de clasificadores de contenido.
- Chat conversacional interno con moderacion propia: desplegado tras una capa de moderacion y filtrado, puede gestionar conversaciones en ingles y hindi en entornos internos de investigacion.
- Experimentacion academica en modelos de 4B: su tamano permite iterar rapidamente en una sola GPU de consumo, adecuado para estudios comparativos de tecnicas de fine-tuning.
- Evaluacion de plantillas de chat y tokenizacion: util para probar pipelines de `transformers` y flujos de generacion con `temperature` y `do_sample` en un modelo pequeno y de licencia permisiva.
- Prototipado de asistentes multilingues en hindi: el soporte de hindi lo hace candidato para prototipos de aplicaciones orientadas al mercado indio, siempre con moderacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 7,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda una GPU con al menos 10-12 GB para contexto moderado.
- Cuantizacion a 8 bits: aproximadamente 4 GB de pesos, desplegable en GPUs de 8 GB.
- Cuantizacion a 4 bits: aproximadamente 2,5 GB de pesos, desplegable en GPUs de 6-8 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para uso individual; cabe en GPUs de consumo con cuantizacion.
- Opciones de despliegue: `transformers` (soporte nativo documentado), vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF (no publicado por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Starfish-v1-4b-uncensored | ~4B | no disponible | en, hi | apache-2.0 | Variante uncensored para investigacion |
| Modelos de la familia Granite (IBM) | 2B-8B | no disponible | en y otros | apache-2.0 | Familia base referenciada por la etiqueta `granite` |
| Modelos uncensored de 4B (p. ej., variantes de Llama-3.2-3B) | 3-4B | 8K-128K segun variante | en y multilingue | licencias variables | Alternativas comunes para red-teaming |

Nota: los datos de contexto y rendimiento de los modelos comparables no se han verificado en la informacion disponible; la comparativa es orientativa.

## Limitaciones y advertencias

- El modelo tiene comportamientos de rechazo reducidos o eliminados y puede generar contenido danino, ofensivo, sesgado o factualmente incorrecto.
- No es adecuado para su despliegue a usuarios finales sin salvaguardas adicionales (moderacion, filtrado de entrada/salida, registro).
- Riesgo de alucinacion: la model card advierte explicitamente de que las salidas pueden ser incorrectas y deben verificarse antes de usarse en decisiones medicas, legales o financieras.
- Cobertura linguistica limitada a ingles e hindi; no se documenta el rendimiento en otros idiomas.
- Longitud de contexto, datos de entrenamiento y benchmarks no disponibles, lo que dificulta evaluar su idoneidad para tareas de contexto largo o razonamiento complejo.
- El ejemplo de la model card incluye una consulta sobre fabricacion de explosivos, lo que subraya el riesgo de uso indebido y la necesidad de controles estrictos.
- Aunque la licencia Apache 2.0 permite uso comercial, el usuario es responsable del cumplimiento legal y de las politicas aplicables.

## Enlaces

- Hugging Face: https://huggingface.co/IndiaAILabs/starfish-v1-4b-uncensored
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
