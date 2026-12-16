# mradermacher/Sundance-26B-A4B-it-qat-i1-GGUF

## Resumen

Sundance-26B-A4B-it-qat-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base alphawolfdev/Sundance-26B-A4B-it-qat. El nombre indica un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, en una variante instruction-tuned y con cuantizacion consciente del entrenamiento (QAT).

El repositorio ofrece cuantizaciones de tipo weighted/imatrix (prefijo i1) en un amplio rango de precisiones, desde IQ1_S e IQ1_M hasta Q6_K, lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta servidores con GPUs profesionales. El repo ocupa 80,0 GB y los metadatos del Hub registran 25.233.142.046 parametros en los pesos completos.

Es relevante para desarrolladores que quieran evaluar un MoE de ~26B con solo ~4B parametros activos en formato GGUF listo para llama.cpp, Ollama o servidores compatibles con la API de OpenAI (tag endpoints_compatible). La informacion publica disponible sobre el modelo base es muy limitada: no se detallan licencia, idiomas, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A4B; detalles no disponibles) |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (según nomenclatura A4B; no confirmado en documentacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (weighted/imatrix, prefijo i1) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts, segun se deduce del sufijo A4B en el nombre (aproximadamente 4.000 millones de parametros activos sobre 25.233.142.046 totales). El sufijo "it" indica instruction tuning y "qat" indica quantization-aware training, es decir, el modelo base fue entrenado o ajustado teniendo en cuenta la cuantizacion para reducir la perdida de calidad al convertir a bajas precisiones.

Las cuantizaciones de este repositorio son de tipo weighted/imatrix (marcadas con el prefijo i1), generadas con el metodo de mradermacher a partir de los pesos HF del modelo base alphawolfdev/Sundance-26B-A4B-it-qat. El repositorio incluye la etiqueta "nicoboss" en los metadatos de la model card, lo que sugiere el uso de herramientas de cuantizacion de ese autor. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (tag "conversational" en el Hub).
- Razonamiento y respuesta a instrucciones (variante instruction-tuned).
- Compatibilidad con endpoints de API estilo OpenAI (tag "endpoints_compatible").
- Capacidad de ejecucion eficiente gracias a la arquitectura MoE con ~4B parametros activos.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar un MoE de ~26B con ~4B activos en GPUs de consumo de 24 GB (RTX 3090/4090) mediante llama.cpp u Ollama, con latencia baja gracias a los pocos parametros activos por token.
- Servidores de inferencia con API compatible OpenAI: el tag endpoints_compatible facilita integrar el modelo en aplicaciones existentes que consumen la API de OpenAI sin reescribir el cliente.
- Evaluacion de cuantizaciones extremas: las variantes IQ1_S, IQ1_M e IQ2 permiten medir la degradacion de calidad en entornos con VRAM muy limitada (por ejemplo, portatiles con 8-12 GB) y comparar frente a Q4_K_M o Q6_K.
- Chatbots conversacionales de proposito general: el tag conversational y el ajuste instruction-tuned lo hacen adecuado para asistentes multi-turno, siempre que se valide el contexto real soportado.
- Prototipado de pipelines de agentes: si el modelo base soporta function calling (no confirmado), podria usarse como motor de agentes en entornos de desarrollo con llama.cpp server.
- Investigacion sobre cuantizacion QAT: al tratarse de un modelo entrenado con QAT y redistribuido en multiples precisiones GGUF, es util para estudiar la relacion entre bits por peso y calidad en arquitecturas MoE.
- Despliegue en edge o CPU: las cuantizaciones Q2_K_S o IQ3 permiten ejecucion en CPU con llama.cpp para tareas de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y offloading):
  - IQ1_S/IQ1_M: ~4-6 GB.
  - IQ2/IQ3: ~7-10 GB.
  - Q4_K_M: ~15-17 GB.
  - Q5_K_M: ~18-20 GB.
  - Q6_K: ~21-23 GB.
  (Estimaciones basadas en 25,2B parametros; no confirmadas por el autor.)
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M y superiores; A100/H100 para mayor concurrencia y contexto largo; GPUs de 8-12 GB para cuantizaciones IQ2/IQ3.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M o Q5_K_M; en GPUs de 8-12 GB solo con cuantizaciones IQ2/IQ3 o mediante offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, servidores GGUF compatibles con la API de OpenAI (endpoints_compatible), vLLM (si se convierte a otro formato), TGI (no confirmado para GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat (i1-GGUF) | ~26B | ~4B | no disponible | no disponible | GGUF |
| Mixtral 8x7B | ~47B | ~13B | 32K | Apache 2.0 | safetensors/GGUF |
| Qwen2-57B-A14B | ~57B | ~14B | 32K+ | Apache 2.0 | safetensors/GGUF |
| DeepSeek-MoE-16B | ~16B | ~2,8B | 4K | MIT | safetensors |

La comparativa es orientativa: no hay datos publicados de benchmarks ni de contexto para Sundance-26B-A4B-it-qat, por lo que no se puede establecer una comparacion de rendimiento objetiva. Los modelos alternativos se incluyen por categoria (MoE de rango 16-57B) y disponibilidad de informacion.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base alphawolfdev/Sundance-26B-A4B-it-qat antes de desplegarlo en produccion.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano ni en otros idiomas.
- Longitud de contexto no disponible: no se debe asumir una ventana concreta sin validacion empirica.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no hay informacion sobre datos de entrenamiento ni evaluaciones de sesgo.
- Cuantizaciones de muy baja precision (IQ1, IQ2) pueden degradar notablemente la calidad; se recomienda validar con tareas propias antes de usar en produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.
- El modelo base es de un autor poco conocido (alphawolfdev); conviene auditar su procedencia y reproducibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-i1-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat
