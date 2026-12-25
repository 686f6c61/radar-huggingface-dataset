# mradermacher/Luna_Sanguinea_12B-GGUF

## Resumen

Luna_Sanguinea_12B-GGUF es una coleccion de cuantizaciones GGUF estaticas del modelo Luna_Sanguinea_12B, publicada por el usuario mradermacher a partir del repositorio original de SicariusSicariiStuff. No se trata de un modelo entrenado desde cero, sino de una conversion a formatos cuantizados para su uso en motores de inferencia local como llama.cpp, Ollama o LM Studio.

El repositorio no incluye model card tecnica detallada: la informacion disponible se limita a los metadatos de cuantizacion (version 2, tipo de conversion `hf`, tensor de salida cuantizado) y a la lista de variantes generadas. El nombre sugiere un modelo de aproximadamente 12.000 millones de parametros, pero no hay confirmacion oficial de arquitectura, contexto, licencia ni idiomas.

Su relevancia es practica: facilita ejecutar el modelo original en hardware de consumo mediante cuantizaciones de 2 a 8 bits, incluyendo variantes K-quant e IQ4_XS. Toda la informacion tecnica adicional debe consultarse en el repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 12B (inferido del nombre; no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (derivado de safetensors/HF) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo base, el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Los metadatos del repositorio solo indican que la conversion se realizo con `quantize_version: 2`, `convert_type: hf` y `output_tensor_quantised: 1`, lo que confirma que se partio de pesos en formato Hugging Face y se generaron tensores cuantizados en GGUF.

La unica innovacion tecnica documentada es el propio proceso de cuantizacion, que ofrece doce variantes con distintos compromisos entre tamano y fidelidad numerica. No se menciona decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de lenguaje de 12B, aunque no documentada en el repositorio.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en equipos de sobremesa: las variantes Q4_K_M o Q5_K_M permiten ejecutar un modelo de ~12B en GPUs consumer con 8-12 GB de VRAM mediante llama.cpp u Ollama, sin depender de servicios en la nube.
- Prototipado de aplicaciones con privacidad de datos: al ejecutarse en local, el modelo es adecuado para entornos donde no se pueden enviar prompts a APIs externas, como datos medicos o legales internos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes que permiten medir la degradacion de calidad entre Q2_K y Q8_0 en una misma tarea, algo util para calibrar el compromiso tamano/rendimiento.
- Despliegue en portatiles con GPU integrada: las variantes Q3_K_S o Q2_K reducen el peso a unos pocos GB, permitiendo pruebas en hardware limitado aunque con mayor perdida de fidelidad.
- Integracion en pipelines de generacion de texto offline: mediante la API de llama.cpp o servidores compatibles con OpenAI, el modelo puede servir como backend de resumen, redaccion o clasificacion en entornos sin conectividad.
- Base para fine-tuning o experimentacion: al estar disponible en GGUF y derivar de un modelo HF, puede servir como referencia para comparar resultados tras ajuste fino en el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB para Q4_K_M, 9-10 GB para Q5_K_M, 12-13 GB para Q8_0 y 2-3 GB para Q2_K (estimaciones basadas en el tamano nominal de 12B; no confirmadas por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A10, A100 o H100 para las variantes de mayor precision.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para cuantizaciones Q4 y superiores; las variantes Q2_K y Q3_K pueden caber en 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para comparar este modelo con alternativas concretas, ya que se desconoce su arquitectura, rendimiento y licencia. Como referencia generica de la categoria de ~12B en GGUF, podrian citarse Mistral-Nemo-12B o Gemma-2-9B, pero la comparacion no seria rigurosa sin datos del modelo base.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Luna_Sanguinea_12B-GGUF | ~12B (inferido) | no disponible | no disponible | GGUF |
| Alternativas de ~12B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan sesgos, datos de entrenamiento ni comportamiento esperado.
- Riesgo de alucinacion: desconocido; no hay evaluaciones publicadas.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar el repositorio original antes de usarlo en produccion.
- Idiomas no declarados: no se puede garantizar un rendimiento correcto en castellano ni en otros idiomas.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia y la precision en tareas de razonamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creacion indicada (2026-12-25) es posterior a la fecha actual en algunos contextos; conviene verificar la integridad del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Luna_Sanguinea_12B-GGUF
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Luna_Sanguinea_12B
