# Jlfn/Qwen4-35B-A3B-Mixed-Quant-SSD-PLE-GGUF

## Resumen

Qwen4-35B-A3B-Mixed-Quant-SSD-PLE-GGUF es una conversion cuantizada de forma mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Jlfn. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de empaquetado que reorganiza los pesos del checkpoint original para adaptarlos a una jerarquia de memoria concreta: coloca la tabla de embeddings latentes predictivos (PLE) fuera del conjunto de pesos residente en acelerador y la almacena como memoria de consulta en BF16 respaldada por SSD, mientras el backbone de texto permanece en el GGUF principal con cuantizacion mixta.

El modelo base declara 35.896.231.808 parametros totales y una arquitectura del tipo A3B, es decir, con 3 mil millones de parametros activos por token, lo que sugiere un diseno de mezcla de expertos (MoE) con enrutamiento disperso. El checkpoint declara una longitud de contexto nativa de 1.048.576 tokens. La licencia es Apache-2.0, heredada del modelo base.

La relevancia de esta publicacion es fundamentalmente estructural: documenta un contrato de formato y verificacion (911 tensores, manifiestos con checksums, auditoria de tokenizer) para un artefacto que requiere un lector especifico de SSD-PLE (el cargador ds4, variante DS4_VARIANT_QWEN4_35B). El propio autor advierte que no se ha realizado ninguna ejecucion de serving, por lo que no existen datos de rendimiento, latencia ni throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3 mil millones (aproximado, segun la denominacion A3B del modelo base) |
| Longitud de contexto | 1.048.576 tokens nativos (declarados por el checkpoint) |
| Tipos de cuantizacion | Mixta: 123 tensores Q4_K, 284 matrices Q8_0, 305 tensores F32, 199 tensores BF16; PLE en BF16 respaldado por SSD |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (backbone de texto) + sidecar binario BF16 para la tabla PLE |

## Arquitectura y entrenamiento

El artefacto es una conversion determinista del checkpoint Qwen/Qwen4-35B-A3B fijado a la revision 849378c8db0d4537b7c6731738147378729d8920. La variante se denomina MQ-Q4K-SSD-PLE-BF16 y distribuye 911 tensores en cuatro precisiones: 123 tensores de expertos enrutados en Q4_K, 284 matrices en Q8_0, 305 tensores en F32 (normas, controles de enrutador y estado recurrente) y 199 tensores en BF16. La innovacion principal no reside en el entrenamiento, sino en la organizacion de la memoria: la tabla PLE (predictive latent embedding) se extrae del GGUF y se guarda como cuatro ficheros binarios de 10.240.262.144 bytes cada uno, con 160.003.086 filas utiles de 128 valores BF16 (256 bytes por fila), y se consulta desde SSD en tiempo de ejecucion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion; esos datos corresponden al modelo original y no se detallan en la model card de esta conversion. El proceso de conversion es reproducible mediante los comandos documentados en el directorio reproduction/ del repositorio, con herramientas y cuantizadores fijados.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta conversational y el pipeline text-generation.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B; no se detallan de forma explicita en la model card de la conversion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas no esta relleno.
- Capacidad especial: gestion de contexto muy largo (hasta 1.048.576 tokens nativos) y esquema de offload de la tabla PLE a SSD para reducir la huella en acelerador.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Procesamiento de documentos extensos: con 1.048.576 tokens de contexto nativo, el modelo puede ingerir libros completos, expedientes o bases de codigo en una sola pasada, lo que resulta adecuado para resumen y extraccion de informacion sobre corpus largos.
- Analisis de repositorios de codigo: la ventana de contexto permite cargar modulos enteros y sus dependencias para tareas de revision, refactorizacion o generacion de documentacion tecnica.
- Despliegue en entornos con memoria de acelerador limitada: el traslado de la tabla PLE a SSD reduce el conjunto de pesos residente en GPU, lo que hace viable ejecutar un modelo de 35.900 millones de parametros en hardware con menos VRAM, a costa de la latencia de consulta a disco.
- Investigacion sobre jerarquias de memoria en inferencia: el artefacto sirve como banco de pruebas reproducible para estudiar el compromiso entre cuantizacion mixta, offload a SSD y calidad de salida.
- Archivado y distribucion de checkpoints: los manifiestos con checksums verificados y la auditoria estructural facilitan la validacion de integridad en pipelines de distribucion de modelos.
- Experimentacion con cuantizacion selectiva: la separacion entre Q4_K para expertos, Q8_0 para matrices y F32 para normas permite medir el impacto de cada nivel de precision en la calidad final.
- Base para tareas conversacionales de contexto largo: atencion al cliente o asistentes documentales donde el historial y la base de conocimiento caben en la ventana nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no declara throughput de prefill ni de decode porque no existe ninguna ejecucion de serving. Tampoco se aportan datos de perplejidad ni de calidad tras la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF principal ocupa 22.041.303.840 bytes (20,517 GiB) y el sidecar PLE suma 4 ficheros de 10.240.262.144 bytes cada uno (aproximadamente 38,15 GiB en disco). La VRAM necesaria depende de cuantos tensores permanezcan residentes en acelerador; el diseno traslada la tabla PLE a SSD, por lo que la huella en GPU se reduce respecto a una carga completa, pero no se especifica la cifra exacta.
- GPU recomendadas: no disponible. El autor menciona DGX Spark como plataforma de cualificacion prevista, pero no confirma ejecucion.
- Compatibilidad con GPU de consumo: no confirmada. El tamano del backbone (20,5 GiB) queda por encima de la VRAM de la mayoria de tarjetas consumer actuales si se carga completo.
- Opciones de despliegue: el artefacto requiere un lector especifico de SSD-PLE (cargador ds4, variante DS4_VARIANT_QWEN4_35B). El autor advierte que no se implica compatibilidad con llama.cpp, vLLM, SGLang ni otros runtimes GGUF.
- Latencia y throughput: no disponibles; no se ha realizado ninguna ejecucion de serving.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Jlfn/Qwen4-35B-A3B-Mixed-Quant-SSD-PLE-GGUF | 35,9 B | ~3 B (A3B) | 1.048.576 | Apache-2.0 | GGUF + sidecar PLE | Requiere runtime ds4; sin benchmarks |
| Qwen/Qwen4-35B-A3B (base) | 35,9 B | ~3 B (A3B) | 1.048.576 | Apache-2.0 | safetensors | Checkpoint original sin cuantizar |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos en la informacion proporcionada |

## Limitaciones y advertencias

- Compatibilidad restringida: el artefacto solo es utilizable con un lector de SSD-PLE de la familia ds4; no funciona con llama.cpp, vLLM, SGLang ni otros runtimes GGUF estandar.
- Ausencia de cualificacion en ejecucion: el autor declara explicitamente que no se ha realizado ninguna prueba de serving ni en DGX Spark ni en otra plataforma, por lo que el rendimiento real es desconocido.
- Dependencia de almacenamiento: la tabla PLE se consulta desde SSD, lo que introduce latencia dependiente del disco y exige mantener los cuatro ficheros sidecar junto al GGUF.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan evaluaciones de fidelidad ni de tasas de error.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad para esta conversion ni para el modelo base en la informacion disponible.
- Idiomas: el campo de idiomas no esta relleno, por lo que no se garantiza cobertura multilingue mas alla de la del modelo base.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero la ausencia de benchmarks y de cualificacion en produccion desaconseja su adopcion sin validacion previa.
- Integridad verificada pero no rendimiento: las comprobaciones estructurales (checksums, tokenizer, correspondencia byte a byte de filas PLE) confirman la fidelidad del empaquetado, no la calidad de las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jlfn/Qwen4-35B-A3B-Mixed-Quant-SSD-PLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision fijada del checkpoint: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia del checkpoint: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/LICENSE
- Instrucciones de reproduccion: reproduction/README.md (dentro del repositorio del modelo)
