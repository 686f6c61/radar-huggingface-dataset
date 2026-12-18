# AaronsTrust/DAI-1.5B-DUS

## Resumen

DAI-1.5B-DUS es un modelo de generacion de texto de tipo conversacional desarrollado por AaronsTrust, publicado en Hugging Face bajo el identificador `AaronsTrust/DAI-1.5B-DUS`. Los metadatos del Hub indican que esta construido sobre la familia Qwen3 (tag `qwen3`) y que sus pesos completos suman 2.525.950.976 parametros, lo que corresponde a un modelo denso de aproximadamente 2,5 mil millones de parametros pese a la denominacion "1.5B" del nombre del repositorio. El repositorio ocupa 5,1 GB y se distribuye en formato safetensors.

El modelo esta orientado a un caso de uso muy concreto: inferencia local y sin salida de red, segun reflejan las etiquetas `zero-egress`, `offline` y `local-llm`. Se presenta como un modelo conversacional en ingles (`en`) con licencia propia `damnit-commercial-1.0`, accesible solo mediante solicitud (gated) y con cero descargas y cero likes en el momento de la consulta, lo que indica un lanzamiento muy reciente y sin adopcion publica documentada.

Su relevancia actual es limitada pero identificable: cubre el nicho de modelos pequenos, desplegables en hardware de consumo, con requisitos de privacidad estrictos (sin egreso de datos) y una licencia comercial propia en lugar de una licencia abierta estandar. No se dispone de model card detallada ni de resultados de evaluacion publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3`); detalles internos no disponibles |
| Parametros totales | 2.525.950.976 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | `damnit-commercial-1.0` (licencia propia, acceso restringido) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 5,1 GB |
| Pipeline | text-generation |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

La unica informacion arquitectonica disponible es la etiqueta `qwen3`, que situa al modelo dentro de la familia Qwen3 de Alibaba, basada en transformers densos con atencion estandar y, en las variantes recientes de la familia, soporte de modo de razonamiento mediante etiquetas think. No se especifica en la informacion proporcionada si DAI-1.5B-DUS conserva esa capacidad, ni el numero de capas, dimensiones de atencion, tipo de normalizacion o vocabulario.

Tampoco hay datos sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, si hubo ajuste supervisado, RLHF o DPO, ni si el modelo es un fine-tuning de un checkpoint Qwen3 existente o un entrenamiento desde cero. Las etiquetas `damnit` y `dai` sugieren un proyecto o linaje propio del autor, pero no se aporta documentacion que lo describa. No se han publicado innovaciones tecnicas destacables (decodificacion especulativa, atencion lineal, arquitecturas hibridas) en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con estilo conversacional (tag `conversational`).
- Inferencia local y offline con diseno "zero-egress": el modelo esta pensado para ejecutarse sin enviar datos a servicios externos.
- Razonamiento y codigo: no disponible; no hay evidencia publicada de capacidades especificas en matematicas, programacion o razonamiento multi-paso.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo aisladas: el modelo puede ejecutarse en un equipo sin conexion a Internet gracias a su tamano contenido (2,5 mil millones de parametros) y a su orientacion `offline`, lo que encaja en entornos con requisitos de confidencialidad.
- Procesamiento de documentos sensibles en entornos air-gapped: al no requerir egreso de red (`zero-egress`), es adecuado para resumir o reescribir texto interno en organizaciones que prohiben el envio de datos a APIs externas.
- Prototipado rapido de chatbots en ingles: su tamano permite cargarlo en GPU de consumo y iterar sobre prompts conversacionales sin infraestructura dedicada.
- Generacion de borradores de texto en aplicaciones de escritorio: integrable como motor de texto en herramientas locales (editores, clientes de correo) que necesitan generacion en ingles sin dependencia de la nube.
- Evaluacion de licencias comerciales propias: util para equipos que quieren estudiar o adoptar un modelo con licencia `damnit-commercial-1.0` en lugar de licencias abiertas estandar, siempre que acepten las condiciones de acceso restringido.
- Base para fine-tuning en dominio especifico en ingles: su tamano moderado y formato safetensors facilitan el ajuste fino en una unica GPU para tareas de clasificacion o generacion acotada.
- Filtrado y reescritura de texto en pipelines internos: puede emplearse como componente de preprocesado linguistico en ingles dentro de flujos que no pueden usar servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el numero de parametros (2,53 mil millones), en precision completa (FP32) requeriria aproximadamente 10 GB; en BF16/FP16 unos 5 GB; en cuantizacion de 8 bits unos 2,5-3 GB; y en 4 bits alrededor de 1,5-2 GB. Estas cifras son estimaciones genericas, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores en BF16, y con GPU de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB o mas en cuantizacion de 8 o 4 bits, y en tarjetas de 12-16 GB en BF16. No confirmado por el autor.
- Opciones de despliegue: no disponible. El repositorio solo publica safetensors, por lo que el despliegue requeriria frameworks compatibles con transformers (vLLM, TGI, Text Generation Inference) o conversion previa a GGUF para llama.cpp/Ollama. No se listan variantes GGUF en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas de tamano comparable de la familia Qwen3 y similares.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| DAI-1.5B-DUS | 2,53 B | no disponible | en | `damnit-commercial-1.0` | restringido (gated) |
| Qwen3 (variantes ~1,7 B) | ~1,7 B | no disponible en esta ficha | multilingue | Apache 2.0 (segun familia Qwen3) | abierto |
| Llama 3.2 1B | ~1,2 B | 128 K (segun documentacion publica de Meta) | multilingue | Llama Community License | abierto con registro |
| Gemma 2 2B | ~2,6 B | 8 K (segun documentacion publica de Google) | multilingue | Gemma Terms of Use | abierto con aceptacion |

Nota: los datos de los modelos comparados provienen de conocimiento general de la familia y no de la informacion proporcionada en esta consulta; deben verificarse en sus respectivas model cards. No hay benchmarks disponibles para DAI-1.5B-DUS que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay evaluacion publicada de sesgos.
- Riesgo de alucinacion: no cuantificado; al ser un modelo pequeno (2,5 mil millones de parametros) es esperable una tasa de alucinacion superior a la de modelos de mayor tamano, aunque no hay datos que lo confirmen.
- Limitaciones de contexto e idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: la licencia `damnit-commercial-1.0` es propia del autor y no una licencia abierta estandar; es imprescindible leer sus terminos antes de cualquier uso comercial. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: el repositorio tiene cero descargas y cero likes, sin model card detallada ni benchmarks; no hay evidencia de uso en produccion. No se publican variantes cuantizadas ni guias de despliegue, lo que anade trabajo de integracion.
- Fecha de creacion y actualizacion: 18 de diciembre de 2026, lo que indica un lanzamiento muy reciente y sin historial de mantenimiento.
- La discrepancia entre el nombre "1.5B" y los 2,53 mil millones de parametros reales debe tenerse en cuenta al estimar requisitos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/AaronsTrust/DAI-1.5B-DUS
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
