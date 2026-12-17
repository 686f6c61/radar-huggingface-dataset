# Joakimpalm-Zen/Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-GGUF

## Resumen

Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-GGUF es un artefacto de investigación publicado por Joakimpalm-Zen que ofrece una versión cuantizada en GGUF del modelo MoE Qwen/Qwen4-35B-A3B, con un esquema de precisión selectiva por capas y recuperación de escalas mediante destilación. Su objetivo es permitir la generación de texto con las 40 capas del modelo en una GPU CUDA de 16 GB, trasladando la tabla de embeddings por capas (Engram, en Q8_0) a memoria del host. El paquete se distribuye en dos ficheros GGUF que suman 36,58 GB en disco.

El autor advierte explícitamente de que se trata de un experimento de "cirugía de modelo" y recuperación de escala, no de una cuantización estándar: la destilación aplicada cambió el modelo y la fidelidad medida frente al padre no alcanza los objetivos declarados (KL medio de 0,12783 frente a un objetivo de 0,05 o menos, y 94,25 % de acuerdo top-1 cualificado frente a un objetivo de al menos 97 %). La licencia es Apache 2.0 y el modelo base es Qwen/Qwen4-35B-A3B en la revisión `e45bb9529f2e6c3f4c2c91984926a3e1619f296d`.

La relevancia actual del artefacto es acotada pero clara: demuestra una ruta para ejecutar un MoE de 55.518.065.792 parámetros de pesos totales en hardware de consumo (RTX 5060 Ti de 16 GB), a costa de una degradación medible de la fidelidad y de una dependencia fuerte de un runner propietario del autor (Xyntetik Runner).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con backbone de texto; visión y MTP ausentes en este GGUF |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, pero la model card no detalla el recuento activo) |
| Longitud de contexto | 33.215 posiciones con KV en F16; hasta 1.048.576 posiciones con KV en FP4 y tope de contexto configurado |
| Tipos de cuantizacion | Mezcla selectiva: IQ2_S, IQ3_XXS, IQ3_S, Q5_K, Q6_K y Q8_0 (tabla de embeddings en host) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF en dos ficheros (00001-of-00002 y 00002-of-00002) |

Desglose de cuantización por proyección según el plan de tensores:

| Proyeccion | Capas (base 0) | Formato |
|---|---|---|
| Routed gate y up | 1-15 | IQ2_S |
| Routed gate y up | 0 y 16-39 | IQ3_XXS |
| Routed down | 0-23 | IQ3_XXS |
| Routed down | 24-39 | IQ3_S |
| Shared gate, up y down | Todas | Q5_K |
| Attention Q, K, V y output | Diez capas de atención | Q6_K |
| Per-layer token embedding | Tabla en host | Q8_0 |

Tamaño de los ficheros:

| Fichero | Bytes |
|---|---|
| `Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-v7U-00001-of-00002.gguf` | 14.805.024.160 |
| `Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-v7U-00002-of-00002.gguf` | 21.771.435.840 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE), en concreto el Qwen4-35B-A3B de Qwen, del que este GGUF emplea únicamente el backbone de texto. La conversión parte de los pesos originales en BF16 y no utiliza tensores de ningún modelo de comparación. El proceso de cuantización aplica feedback de error por bloques en las proyecciones gate y up enrutadas, y después recupera los campos de escala destilando predicciones BF16 y estados ocultos sobre entradas de entrenamiento separadas. El plan de tensores documenta los 882 tensores en orden de dimensiones GGUF.

La pasada final de recuperación simuló el redondeo de caché FP4 en tres de cada cuatro ventanas de entrenamiento; el paso 16 se seleccionó por KL de desarrollo. Respecto a la base previa a la recuperación, la versión v7U modifica 123.844.085 campos de escala FP16 conservando los códigos enteros empaquetados, y ajusta 20 tensores F32 de normalización de query y key con dos ventanas de calibración independientes. El ajuste se hace de forma que el producto escalar sin redondear permanezca invariante dentro de cada par rotatorio, aunque el redondeo FP4 puede alterar la atención. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y código heredados del modelo base Qwen4-35B-A3B, si bien la fidelidad degradada limita la fiabilidad de tareas sensibles.
- Ejecución con las 40 capas completas en GPU de 16 GB, con tabla de embeddings por capas en memoria del host.
- Soporte de contexto largo: 33.215 posiciones con KV en F16 y hasta 1.048.576 posiciones con KV en FP4 y tope de contexto activado.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Visión y MTP no disponibles en este GGUF.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre cuantización selectiva en MoE: el artefacto sirve para reproducir y auditar el método de recuperación de escalas del autor, comparando la salida frente al padre con las métricas de KL y acuerdo top-1 publicadas.
- Despliegue en GPU de consumo con RAM de host abundante: permite servir un MoE de ~55,5 mil millones de parámetros totales en una RTX 5060 Ti de 16 GB, aceptando la pérdida de fidelidad documentada.
- Evaluación de contexto largo en entornos con memoria restringida: la configuración con KV en FP4 y tope de 1.048.576 posiciones permite probar cargas de contexto muy extensas, siempre que el presupuesto de colocación de 44 MiB restantes sea suficiente.
- Experimentación con runners alternativos: el autor documenta compatibilidad con Xyntetik Runner 1.25.0 y 1.25.1, por lo que sirve como banco de pruebas para integrar formatos GGUF con tabla de embeddings externa.
- Comparación de esquemas de precisión por capa: el plan de tensores y los resultados por posición permiten estudiar el impacto de IQ2_S frente a IQ3_XXS en capas concretas.
- Docencia y demostraciones de compromisos memoria-fidelidad: útil para ilustrar por qué la destilación de escalas cambia el modelo y cómo cuantificar ese cambio.
- No se recomienda su uso en producción orientada a usuario final sin una evaluación propia de calidad, dado que el propio autor declara que no alcanza sus objetivos de fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son las métricas de fidelidad frente al modelo padre:

| Metrica | Objetivo | Medido (v7U, KV F16, texto crudo) |
|---|---|---|
| KL medio | <= 0,05 | 0,12783 |
| Acuerdo top-1 cualificado | >= 97 % | 94,25 % |

El autor indica explícitamente que v7U no alcanza los objetivos de fidelidad y que la destilación cambió el modelo. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM: el diseño apunta a una GPU CUDA de 16 GB para las 40 capas, con la tabla de embeddings Q8_0 en memoria del host.
- RAM de host: necesaria para la tabla de embeddings, la caché paginada y los búferes del runtime; el autor no cuantifica el mínimo, pero con el tope de 1.048.576 posiciones quedaron solo 44 MiB libres dentro del presupuesto de colocación tras la reserva de 512 MiB del runner.
- GPU validadas: GeForce RTX 5060 Ti de 16 GB, con driver 595.112.07 en Linux x86-64.
- Compatibilidad con otras GPU (A100, H100, RTX 4090): no disponible.
- Despliegue: Xyntetik Runner 1.25.0 (mediciones) y 1.25.1 (validación de chat en CPU y CUDA). Metal no está probado para esta build. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Comandos de referencia: `./runner -m "$MODEL" --gpu auto -b 64 -t 16 -c 33215 --kv f16 --serve` para 33.215 posiciones, y con `RUNNER_QWEN4_CTX_CAP=1048576 RUNNER_GPU_FALLBACK=fail` y `--kv fp4` para la configuración de 1M.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered (este) | 55.518.065.792 | 33.215 (F16 KV) / 1.048.576 (FP4 KV) | KL 0,12783 y 94,25 % de acuerdo top-1 frente al padre | apache-2.0 | GGUF en dos partes, 36,58 GB |
| Qwen/Qwen4-35B-A3B (padre) | no disponible | no disponible | referencia de fidelidad | no disponible en la información | pesos originales en BF16 según la model card |
| Otras cuantizaciones GGUF del mismo padre | no disponible | no disponible | no disponible | no disponible | no disponible en la información |

No se dispone de datos de benchmarks ni de especificaciones de alternativas en la información proporcionada, por lo que la comparativa se limita al modelo padre y a la referencia cualitativa de otras cuantizaciones.

## Limitaciones y advertencias

- Fidelidad insuficiente según el propio autor: KL medio de 0,12783 frente a un objetivo de 0,05 o menos, y 94,25 % de acuerdo top-1 cualificado frente a un objetivo de al menos 97 %.
- La destilación de escalas modificó el modelo; no es una cuantización neutra respecto al padre.
- El redondeo FP4 de la caché puede alterar la atención, aunque el ajuste de los tensores de normalización de query y key preserve el producto escalar sin redondear dentro de cada par rotatorio.
- Requiere descargar y mantener juntos los dos ficheros GGUF; el runner descubre el fichero compañero automáticamente.
- Dependencia de Xyntetik Runner: no se documenta compatibilidad con otros motores de inferencia.
- El tope de 1.048.576 posiciones deja solo 44 MiB de margen en el presupuesto de colocación; un escritorio más cargado puede cambiar la colocación y obligar a reducir el contexto.
- Metal no está probado para esta build; la validación se hizo en Linux x86-64 con CPU y CUDA.
- Visión y MTP ausentes en este GGUF.
- Idiomas soportados no disponibles; la capacidad multilingüe no está verificada.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto es un experimento de investigación y no hay evaluación de calidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Colección del experimento: https://huggingface.co/collections/Joakimpalm-Zen/xyntetik-research-model-surgery-and-scale-recovery-6aa98bab0ecb9723f310c770
- Runner (repositorio): https://github.com/Joakimpalm-Zen/xyntetik-runner
- Release Runner 1.25.0: https://github.com/Joakimpalm-Zen/xyntetik-runner/releases/tag/v1.25.0
- Documentación de soporte de modelos: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/model-support.md#qwen4-35b-a3b-iq2_s-iq3-mix-recovered
- Resultados de la comunidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/community-results.md
- Plantilla de solicitud de modelo: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=model_request.yml
- Plantilla de reporte de resultados: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=result_report.yml
- Evidencia y procedencia (RECOVERY.json): https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-GGUF/blob/main/RECOVERY.json
- Plan de tensores (plan.json): https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-GGUF/blob/main/plan.json
- Resultados por posición (positions.csv.gz): https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-GGUF/blob/main/positions.csv.gz
- Checksums (SHA256SUMS): https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-IQ2_S-IQ3-mix-recovered-GGUF/blob/main/SHA256SUMS
- Perfil del autor: https://huggingface.co/Joakimpalm-Zen
- Página de apoyo: https://buy.stripe.com/9B69AUddpdx9auHgP27N600
