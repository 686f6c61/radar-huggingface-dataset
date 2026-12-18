# FoxlightAI/swift-qwen4-35b-a3b-mtp

## Resumen

FoxlightAI/swift-qwen4-35b-a3b-mtp es un sidecar de decodificacion especulativa basado en prediccion multi-token (MTP), derivado del modelo ukisai/Swift-Qwen4-35B-A3B. No es un modelo independiente: contiene unicamente las cabezas MTP que la herramienta Skulk carga junto al modelo objetivo para acelerar la inferencia mediante decodificacion especulativa. El repositorio ocupa 1,7 GB y se distribuye en precision completa (bf16, sin cuantizar), ya que la precision del borrador determina la tasa de aceptacion de los tokens propuestos.

El artefacto fue extraido del modelo fuente en la revision b4be5d497ee6c2ac6312aa32f88fdfead364422e mediante skulk-weights-publisher 0.1.0 y se publica bajo licencia Apache 2.0, heredada sin cambios del modelo original. Su relevancia es operativa: permite reducir la latencia de generacion del modelo objetivo de 35B parametros con arquitectura MoE (A3B) sin necesidad de un modelo borrador separado, reutilizando las propias cabezas MTP del modelo.

Al tratarse de un componente auxiliar, no dispone de pipeline, idiomas declarados ni capacidades propias mas alla de proponer tokens candidatos para el modelo objetivo. Toda la informacion sobre arquitectura, entrenamiento y rendimiento del modelo subyacente debe consultarse en la ficha de ukisai/Swift-Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas MTP (multi-token prediction) como sidecar de decodificacion especulativa; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (el repositorio ocupa 1,7 GB en bf16, correspondiente solo a las cabezas MTP) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica: las cabezas se distribuyen en bf16 sin cuantizar; sirven para todas las cuantizaciones del modelo objetivo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo mtp.safetensors) |

## Arquitectura y entrenamiento

El artefacto es un sidecar de decodificacion especulativa que encapsula las cabezas de prediccion multi-token (MTP) del modelo ukisai/Swift-Qwen4-35B-A3B. En lugar de emplear un modelo borrador independiente, la decodificacion especulativa MTP reutiliza cabezas entrenadas para predecir varios tokens futuros a partir del estado del modelo objetivo, que luego se verifican en una sola pasada del modelo principal. Las cabezas se mantienen en bf16 sin cuantizar porque la precision del borrador influye directamente en la tasa de aceptacion de los tokens propuestos.

No se dispone de informacion sobre el proceso de entrenamiento de las cabezas MTP, el numero de tokens empleados, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO. La extraccion se realizo con la herramienta skulk-weights-publisher 0.1.0 a partir de la revision b4be5d497ee6c2ac6312aa32f88fdfead364422e del modelo fuente. El diseno es de un sidecar por modelo base, valido para todas las cuantizaciones del modelo objetivo.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa del modelo objetivo ukisai/Swift-Qwen4-35B-A3B.
- Aceleracion de la inferencia mediante la verificacion en paralelo de multiples tokens propuestos por las cabezas MTP.
- Compatibilidad con cualquier cuantizacion del modelo objetivo, al ser las cabezas independientes de la precision del modelo principal.
- Integracion con Skulk: carga automatica mediante el shard downloader y referencia desde el catalogo Skulk Weights Publisher.
- No soporta uso independiente: no genera texto por si mismo, no tiene tool calling, agentes ni capacidades multilingues propias.
- No dispone de modo thinking, vision, audio ni otras capacidades especiales.

## Casos de uso

- Aceleracion de inferencia en produccion: cargar el sidecar junto a ukisai/Swift-Qwen4-35B-A3B en Skulk para reducir la latencia por token mediante decodificacion especulativa MTP, manteniendo la calidad del modelo objetivo.
- Servicio de chat de baja latencia: en despliegues interactivos donde el tiempo hasta el primer token y el throughput importan, las cabezas MTP permiten proponer varios tokens por paso de verificacion sin desplegar un segundo modelo borrador.
- Inferencia con modelos cuantizados: al servir todas las cuantizaciones del modelo objetivo, el mismo sidecar acelera despliegues en GGUF o cuantizaciones de menor precision sin duplicar artefactos.
- Pipelines de generacion por lotes: en tareas de resumen, traduccion o generacion de codigo en batch, la decodificacion especulativa incrementa el throughput efectivo del modelo de 35B parametros.
- Evaluacion comparativa de tecnicas de aceleracion: usar el sidecar como referencia para medir tasas de aceptacion y ganancias de velocidad frente a decodificacion estandar o borradores independientes.
- Despliegue en infraestructura con VRAM limitada: al no requerir un modelo borrador adicional, el sidecar anade solo 1,7 GB de pesos en bf16 al modelo objetivo, un coste de memoria muy inferior al de un borrador completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM adicional para el sidecar: aproximadamente 1,7 GB en bf16, sumados a la memoria del modelo objetivo ukisai/Swift-Qwen4-35B-A3B.
- VRAM total: depende de la cuantizacion del modelo objetivo; no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el modelo objetivo de 35B parametros con 3B activos (MoE) sugiere GPUs de centro de datos como A100 o H100 para precision completa, aunque no hay datos confirmados.
- Cabe en GPU consumer: no disponible; depende de la cuantizacion del modelo objetivo.
- Opciones de despliegue: Skulk (herramienta de referencia que carga el sidecar y el modelo objetivo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoxlightAI/swift-qwen4-35b-a3b-mtp | Sidecar MTP | No disponible (1,7 GB en bf16) | No disponible | Apache 2.0 | Hugging Face, uso con Skulk |
| ukisai/Swift-Qwen4-35B-A3B | Modelo base MoE | 35B totales / 3B activos (segun nombre) | No disponible | Apache 2.0 | Hugging Face |
| Borradores especulativos independientes (p. ej. modelos pequenos de la familia Qwen) | Modelo borrador | No disponible | No disponible | Variable | Variable |

No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento con alternativas.

## Limitaciones y advertencias

- No es un modelo independiente: no puede cargarse ni usarse sin el modelo objetivo ukisai/Swift-Qwen4-35B-A3B y la herramienta Skulk.
- Sesgos conocidos: no disponible; dependen del modelo fuente.
- Riesgo de alucinacion: no disponible; la decodificacion especulativa no altera la distribucion del modelo objetivo si la verificacion es exacta, pero no hay datos publicados que lo confirmen para este artefacto.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0, heredada del modelo fuente; permite uso comercial con las obligaciones habituales de la licencia.
- Caveat de produccion: el sidecar esta vinculado a una revision concreta del modelo fuente (b4be5d497ee6c2ac6312aa32f88fdfead364422e); cambios en el modelo objetivo pueden requerir regenerar el sidecar.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia publica de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/FoxlightAI/swift-qwen4-35b-a3b-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio Skulk: https://github.com/Foxlight-Foundation/Skulk
