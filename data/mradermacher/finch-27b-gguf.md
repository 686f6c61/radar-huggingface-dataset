# mradermacher/Finch-27B-GGUF

## Resumen

Finch-27B-GGUF es la version cuantizada en formato GGUF del modelo Finch-27B, publicada por el usuario mradermacher como artefacto estatico derivado del original `minnesotanlp/Finch-27B`. El repositorio ofrece multiples niveles de cuantizacion (de x-f16 a Q2_K e IQ4_XS) para facilitar la ejecucion local del modelo con herramientas compatibles con GGUF, como llama.cpp, Ollama o LM Studio.

El modelo base cuenta con 26.895.998.464 parametros segun los metadatos del Hub, lo que lo situa en la categoria de 27B con pesos en precision completa. El repo cuantizado ocupa 56,9 GB, y la model card no documenta detalles sobre arquitectura, datos de entrenamiento, licencia ni idiomas soportados.

Su relevancia practica reside en que permite desplegar un modelo de 27B en hardware de consumo o en servidores con VRAM limitada eligiendo el nivel de cuantizacion adecuado, aunque la ausencia de informacion tecnica en la model card limita la evaluacion rigurosa de sus capacidades y restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (derivado de safetensors via convert_type hf) |
| Tamano del repositorio | 56,9 GB |
| Pipeline | no disponible |
| Etiquetas | gguf, endpoints_compatible, region:us, conversational |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base en la model card disponible. Los unicos metadatos tecnicos del repositorio cuantizado indican que se genero con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que los pesos provienen de una conversion desde el formato Hugging Face a GGUF.

Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas. El nombre del repositorio original (`minnesotanlp/Finch-27B`) sugiere un desarrollo academico, pero no se dispone de informacion adicional que lo confirme.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` sugiere ajuste para dialogos, aunque no se detallan capacidades especificas.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el formato GGUF es compatible con servidores de inferencia estandar.
- Ejecucion local mediante cuantizacion: la disponibilidad de 12 variantes de cuantizacion permite adaptar el modelo a distintos presupuestos de memoria.
- Razonamiento, codigo, matematicas, tool calling, uso de agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- **Ejecucion local en estacion de trabajo**: usar la variante Q4_K_M o Q5_K_M con llama.cpp o LM Studio para disponer de un modelo de 27B en una unica GPU de 24 GB (RTX 4090) con contexto moderado.
- **Prototipado de aplicaciones conversacionales**: aprovechar la etiqueta `conversational` y el formato GGUF para desplegar un endpoint local compatible con clientes tipo OpenAI mediante servidores GGUF.
- **Investigacion academica sobre modelos cuantizados**: comparar las 12 variantes de cuantizacion para medir el impacto de cada nivel de precision en calidad de generacion y latencia.
- **Fine-tuning o evaluacion en entornos sin acceso a safetensors**: el repo base `minnesotanlp/Finch-27B` permite trabajar con pesos sin cuantizar cuando se necesita maxima precision.
- **Despliegue en entornos con VRAM limitada**: usar Q2_K o Q3_K_S para equipos con 12-16 GB de VRAM, aceptando mayor perdida de calidad.
- **Integracion en pipelines de inferencia compatibles con GGUF**: vLLM (con soporte experimental GGUF), llama.cpp server u Ollama pueden cargar las variantes directamente si el modelo es compatible con sus kernels.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada (inferencia, sin contar KV cache)**: aproximadamente 27 GB para x-f16; ~14,5 GB para Q8_0; ~11 GB para Q6_K; ~9,5 GB para Q5_K_M; ~8 GB para Q4_K_M; ~7,5 GB para Q4_K_S; ~6,5 GB para Q3_K_M; ~5,5 GB para Q2_K. Los valores son estimaciones basadas en el tamano de parametros (27B) y la profundidad de bits tipica de cada cuantizacion; la model card no las confirma.
- **GPU recomendadas**: A100 40/80 GB, H100 80 GB o L40S 48 GB para las variantes de mayor precision (x-f16, Q8_0); RTX 4090 24 GB para Q5_K_M o Q4_K_M.
- **Consumer GPU**: si, las variantes Q4_K_M e inferiores caben en RTX 4090 (24 GB), RTX 3090 (24 GB) y con margen en GPUs de 16 GB con cuantizaciones Q3 o Q2. En GPUs de 12 GB (RTX 3060 12 GB) solo serian viables Q2_K o Q3_K_S con contextos cortos.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. vLLM tiene soporte GGUF experimental y puede requerir conversion previa.
- **Latencia y throughput estimados**: no disponibles. No hay datos publicados en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF | Notas |
|---|---|---|---|---|---|
| Finch-27B-GGUF | 26,9B | no disponible | no disponible | si (12 cuantizaciones) | Derivado de minnesotanlp/Finch-27B |
| Alternativas de 27B (p. ej. Gemma-2-27B, Qwen2.5-32B) | 27-32B | 8K-128K | disponibilidad publica variable | si | Comparativa no verificable sin datos de rendimiento de Finch |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas concretas, dado que no hay benchmarks ni especificaciones de contexto o licencia publicadas.

## Limitaciones y advertencias

- **Ausencia de informacion tecnica**: la model card no documenta arquitectura, contexto, licencia ni idiomas, lo que impide evaluar el modelo para produccion con garantias.
- **Licencia desconocida**: al no indicarse licencia del modelo base ni del repo GGUF, no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar `minnesotanlp/Finch-27B` antes de desplegar.
- **Riesgo de alucinacion**: no cuantificado; sin benchmarks ni datos de alineacion no se puede estimar su fiabilidad.
- **Cuantizacion introducida por terceros**: los pesos GGUF los genera mradermacher, no el autor original; las variantes Q2_K y Q3_K pueden degradar notablemente la calidad.
- **Sesgos**: desconocidos, al no proporcionarse informacion sobre datos de entrenamiento.
- **Rendimiento en idiomas distintos del ingles**: no verificable; si el modelo base se entreno predominantemente en ingles, el rendimiento en castellano puede ser inferior.
- **Contexto maximo**: desconocido; configuraciones por encima del contexto entrenado pueden producir degradacion de calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Finch-27B-GGUF
- Modelo base: https://huggingface.co/minnesotanlp/Finch-27B
