# IteraCompute/MiniCPM5-1B-MXFP4

## Resumen

MiniCPM5-1B-MXFP4 es una cuantizacion en formato MXFP4 del modelo base openbmb/MiniCPM5-1B, publicada por IteraCompute. Se trata de un checkpoint denso de 1B de parametros con arquitectura LlamaForCausalLM, orientado a inferencia en dispositivo (edge AI) y portatiles, que reduce el peso del artefacto de 2,01 GiB en BF16 a 1,08 GiB mediante cuantizacion de pesos en MXFP4 con el formato compressed-tensors.

La propuesta principal es habilitar la ejecucion en GPU de borde o portatiles con 2 GB de VRAM, manteniendo en precision nativa BF16/FP32 los modulos sensibles (embeddings, lm_head y todas las capas RMSNorm). El modelo esta pensado para despliegues de baja latencia, borradores de decodificacion especulativa y escenarios de alto batch en hardware limitado.

Es relevante porque, segun la model card, se trata de la primera cuantizacion MXFP4 con compressed-tensors publicada para este modelo base, compatible con el ecosistema vLLM y con formatos OCP MXFP4 (E2M1, grupo 32, escala E8M0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (LlamaForCausalLM) |
| Parametros totales | Aproximadamente 1B (modelo base MiniCPM5-1B); recuento no verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 16.384 tokens en configuracion recomendada de vLLM (`--max-model-len 16384`) |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, E2M1, grupo 32, escala E8M0); MPFP4 W4A4/W4A16 segun sentencia del formato; modulos sensibles en BF16/FP32 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors con compressed-tensors (un unico shard de 1,08 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion peso-solamente del checkpoint openbmb/MiniCPM5-1B, un transformer denso de 1B de parametros en configuracion LlamaForCausalLM. IteraCompute aplica MXFP4 a 168 matrices lineales (0,34 GiB empaquetados) y deja sin cuantizar 0,75 GiB de modulos sensibles: embeddings (embed_tokens), cabeza de salida (lm_head) y todas las capas RMSNorm, que permanecen en BF16/FP32.

La cuantizacion emplea el estandar OCP MXFP4 con busqueda MSE de 3 candidatos por grupo, y ha sido verificada mediante auditoria offline de integridad (SHA256SUMS, cero valores NaN/Inf) y medicion de SQNR de reconstruccion de pesos: 18,994 dB de media (minimo 18,33 dB, equivalente a un RMSE del 11,23 %) sobre 387 tensores de salida. El checkpoint base fija la revision ac83f813ba7da263c51a9f3ec37c2072597e54af. No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento basico y generacion de codigo en el rango propio de un modelo de 1B de parametros.
- Soporte de tool calling y function calling segun las capacidades heredadas del modelo base (no detalladas en la informacion disponible).
- Soporte de agentes y razonamiento multi-paso (heredado del modelo base, no documentado en esta ficha).
- Capacidades multilingues limitadas a ingles y chino.
- Inferencia en dispositivo con baja huella de memoria (1,08 GiB de pesos).
- Compatibilidad con decodificacion especulativa de alto batch, segun la model card.
- La model card menciona modulos de vision, audio y state-gate del modelo base; estos se mantienen en su precision nativa, aunque no se detallan capacidades multimodales concretas en la informacion disponible.

## Casos de uso

- Asistentes locales en portatiles: el modelo cabe en 1,08 GiB de pesos y puede ejecutarse en un portatil con GPU de 2 GB, por lo que es adecuado para asistentes de escritorio sin conexion con contexto de hasta 16.384 tokens.
- Borrador de decodificacion especulativa: por su tamano compacto y su bajo coste de memoria, puede usarse como modelo draft para acelerar modelos mayores en pipelines de inferencia (la model card lo menciona explicitamente como uso ideal).
- Atencion al cliente automatizada en el borde: conversaciones multi-turno en ingles o chino con contexto de 16.384 tokens, desplegadas en hardware de bajo coste.
- Generacion de codigo en entornos de produccion: integrable en pipelines de CI/CD que necesiten un modelo local con tool calling, aunque conviene validar la calidad antes de produccion.
- Clasificacion y extraccion de informacion en tiempo real: tareas de procesamiento de lenguaje natural de bajo coste en GPU de borde o CPU con cuantizacion adicional.
- Prototipado e investigacion de cuantizacion MXFP4: el checkpoint sirve como referencia para evaluar el impacto del formato MXFP4 en modelos de 1B, con metricas de SQNR publicadas.
- Aplicaciones de agentes con restricciones de memoria: razonamiento multi-paso en dispositivos con 2 GB de VRAM donde otros modelos no caben.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la informacion disponible. La model card indica explicitamente que no se reclama ningun resultado de precision a nivel de tarea mas alla del modelo base openbmb/MiniCPM5-1B; unicamente se reporta SQNR de reconstruccion de pesos (18,994 dB de media, 18,33 dB minimo, RMSE equivalente del 11,23 %).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,08 GiB de pesos mas activaciones; en vLLM se recomienda `--gpu-memory-utilization 0.90` y `--max-model-len 16384`. Con 2 GB de VRAM es el objetivo minimo declarado por el autor.
- GPU recomendadas: cualquier GPU compatible con el formato, incluyendo Blackwell (W4A4), Ampere/Hopper con Marlin (W4A16) y AMD ROCm.
- Cabe en GPU de consumo: si, en tarjetas con 2 GB o mas (por ejemplo, NVIDIA RTX 3050, RTX 4060, o integradas de ultima generacion con memoria compartida).
- Opciones de despliegue: vLLM (>=0.8.5 con transformers >=4.53.0 y compressed-tensors), y el ecosistema compatible con compressed-tensors (text-generation-inference). No se menciona soporte directo para llama.cpp, GGUF ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-MXFP4 | Aproximadamente 1B (no verificado) | 16.384 tokens (configuracion vLLM) | MXFP4 compressed-tensors, 1,08 GiB | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-1B (BF16) | Aproximadamente 1B | Segun modelo base (no detallado) | BF16, 2,01 GiB | Apache-2.0 | Hugging Face |
| IteraCompute/MiniCPM5-1B-NVFP4 | Aproximadamente 1B | No disponible | NVFP4 | Apache-2.0 (heredada) | Hugging Face |

No se dispone de datos de rendimiento comparativo de tareas entre estas variantes; la unica comparacion publicada es la de huella de memoria: 2,01 GiB (BF16) frente a 1,08 GiB (MXFP4), con una reduccion del 46,2 %.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al heredar del modelo base, los sesgos de entrenamiento del mismo estan presentes y no se han evaluado en esta ficha.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion; cualquier despliegue en produccion debe validarse con datos propios.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; el contexto maximo documentado en vLLM es de 16.384 tokens, pero el rendimiento en contextos largos no ha sido evaluado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con las condiciones de la licencia; el modelo base mantiene la misma licencia.
- Caveat de cuantizacion: la cuantizacion MXFP4 es de solo pesos y no se ha evaluado a nivel de tarea; el autor recomienda ejecutar evaluaciones downstream en el hardware y carga de trabajo objetivo antes de usar en produccion.
- Compatibilidad de hardware: el formato MXFP4 requiere kernels compatibles (Blackwell W4A4, Ampere/Hopper Marlin, ROCm); en hardware antiguo puede no ser eficiente o no funcionar.
- Godelene: modelo de solo texto en la ficha publicada; se mencionan modulos de vision y audio del modelo base, pero no se detallan sus capacidades en este checkpoint.
- Verificacion de integridad: existe un archivo SHA256SUMS en el repositorio; se recomienda verificarlo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/MiniCPM5-1B-MXFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Variante NVFP4: https://huggingface.co/IteraCompute/MiniCPM5-1B-NVFP4
- Coleccion de IteraCompute: https://huggingface.co/IteraCompute/collections
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Web de IteraCompute: https://iteracompute.com/
- Modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
