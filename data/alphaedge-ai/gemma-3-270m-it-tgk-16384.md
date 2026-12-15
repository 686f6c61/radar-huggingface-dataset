# alphaedge-ai/gemma-3-270m-it-tgk-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-tgk-16384` es una version podada (trimmed) del modelo `google/gemma-3-270m-it` de Google, optimizada especificamente para el idioma tayiko (codigo ISO `tg`). La poda se ha realizado mediante reduccion del vocabulario del tokenizador, pasando de 262.144 tokens a 16.384 tokens, lo que reduce el numero total de parametros del modelo de 268.098.176 a 110.811.776, es decir, un 58,67% menos. El resultado es un modelo de 0,2 GB de tamano en disco, pensado para entornos con recursos muy limitados y para despliegues en tayiko.

El modelo mantiene la arquitectura `gemma3_text` del original y se distribuye en formato `safetensors` bajo la libreria `transformers`, compatible con `text-generation-inference` y endpoints. La reduccion de vocabulario se ha guiado por un proceso de mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, conservando los tokens mas relevantes para el tayiko.

Es relevante porque demuestra una tecnica de compresion agresiva que permite ejecutar un modelo conversacional en hardware muy modesto (incluso CPU), sacrificando cobertura multilingue a cambio de eficiencia para un unico idioma. La contrapartida es que el modelo pierde capacidad para otros idiomas distintos del tayiko.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (`gemma3_text`), transformer decoder-only |
| Parametros totales | 110.811.776 (frente a 268.098.176 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion en transformers) |
| Idiomas soportados | tayiko (`tg`) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de la familia Gemma 3 de Google, un transformer decoder-only. No se ha reentrenado desde cero: es una version podada del checkpoint instructivo `google/gemma-3-270m-it`, en la que se ha reducido el vocabulario del tokenizador de 262.144 a 16.384 tokens (una reduccion del 93,75%). Esta poda elimina los tokens poco frecuentes en tayiko, lo que reduce tanto la matriz de embeddings como la capa de salida y, por tanto, el numero total de parametros en un 58,67%.

La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, siguiendo el metodo descrito en el blog "Introduction to Trimming" de Hugging Face. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni sobre si hubo RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia poda del vocabulario.

## Capacidades

- Generacion de texto conversacional en tayiko, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del modelo instructivo original.
- Generacion de codigo y matematicas: capacidad no verificada tras la poda; el modelo original es pequeno (270M) y la poda puede degradar estas tareas.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al tayiko; el autor advierte explicitamente de que el modelo puede no funcionar bien en otros idiomas.
- Capacidad especial: ninguna documentada (sin vision, audio ni modo de razonamiento explicito).

## Casos de uso

- Atencion al cliente en tayiko: el modelo puede gestionar conversaciones multi-turno en tayiko con una huella de memoria muy reducida (0,2 GB), adecuado para despliegues en servidores pequenos o incluso en dispositivo.
- Generacion de texto en entornos con recursos limitados: al tener solo 110,8M de parametros, puede ejecutarse en CPU o en GPUs de gama baja para tareas de redaccion y resumen en tayiko.
- Prototipado rapido de asistentes conversacionales en tayiko: su formato `safetensors` y compatibilidad con `transformers` y `text-generation-inference` facilitan la integracion en pipelines existentes.
- Filtrado y clasificacion de texto en tayiko: puede usarse para tareas de generacion condicionada o etiquetado en un unico idioma con bajo coste computacional.
- Educacion y traduccion asistida en tayiko: util como base para experimentos de generacion de contenido educativo en ese idioma.
- Investigacion sobre poda de vocabulario: sirve como referencia reproducible para estudiar el impacto de la reduccion de vocabulario en modelos pequenos.
- Despliegue en edge computing: su tamano reducido permite ejecutarlo en dispositivos con poca RAM para tareas de generacion de texto en tayiko.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 110,8M de parametros y 0,2 GB en safetensors, la inferencia en precision completa ocupa aproximadamente 0,4-0,5 GB de memoria; con cuantizacion de 8 bits o 4 bits puede bajar a menos de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en GPUs de gama baja y en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), endpoints compatibles; no se documenta soporte explicito para llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-tgk-16384 | 110,8M | no disponible | tayiko | Gemma Terms of Use | Hugging Face |
| google/gemma-3-270m-it | 268,1M | no disponible | multilingue | Gemma Terms of Use | Hugging Face |
| Otros modelos podados de la familia Gemma 3 | no disponible | no disponible | depende del idioma | Gemma Terms of Use | Hugging Face |

Frente al original `google/gemma-3-270m-it`, este modelo reduce parametros un 58,67% y vocabulario un 93,75%, a cambio de perder cobertura multilingue y quedarse en tayiko. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los posibles sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo de 110M de parametros; la poda del vocabulario puede agravarlo en tayiko si faltan tokens utiles.
- Limitaciones de contexto o idioma: el modelo esta optimizado exclusivamente para tayiko; el autor advierte de que puede no funcionar bien en otros idiomas. La longitud de contexto no esta documentada.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Es necesario revisar los terminos para uso comercial.
- Caveats para produccion: el modelo tiene solo 40 descargas y 0 likes en el Hub, lo que indica poca validacion comunitaria; conviene evaluarlo en el caso de uso concreto antes de desplegarlo. El proceso de poda puede degradar tareas de codigo, matematicas y razonamiento respecto al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-tgk-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
