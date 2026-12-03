# benthecarman/Inkling-2-Mini-uncensored-GGUF

## Resumen

Inkling 2 Mini Uncensored (GGUF + DSpark MTP) es una cuantización en formato GGUF del checkpoint `benthecarman/Inkling-2-Mini-uncensored`, publicada por el mismo autor (benthecarman) y patrocinada por Maple AI. El modelo base es una variante "abliterated" (es decir, con las direcciones de rechazo eliminadas quirúrgicamente) del modelo Inkling-2-Mini, con arquitectura Mixture-of-Experts (MoE) y capacidades multimodales de imagen a texto. El repositorio incluye además el proyector de visión (`mmproj-F16.gguf`) y un cabezal borrador especulativo DSpark (MTP) que acelera la decodificación.

El modelo resuelve el problema de desplegar un modelo conversacional multimodal y sin censura en hardware de consumo mediante cuantizaciones de 4 a 8 bits compatibles con `llama.cpp` mainline. Con 26.070.385.152 parámetros totales (unos 26 mil millones), el modelo se ofrece en variantes que van desde 13,7 GiB (IQ4_XS) hasta 25,9 GiB (Q8_0), lo que permite ejecutarlo en GPUs de 16 GB a 32 GB de VRAM o en sistemas con memoria unificada.

La relevancia actual radica en su combinación de tres elementos poco habituales: cuantización GGUF con soporte de visión, decodificación especulativa DSpark integrada en `llama.cpp` (PR #32218) y un proceso de "abliteration" que reduce drásticamente las tasas de rechazo (del 91% al 6,32% en el conjunto de prueba de rechazo) manteniendo el rendimiento en benchmarks como MMLU (77,3%) o HumanEval (98,2%). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con variante `inkling2_loop`; soporte multimodal imagen-texto |
| Parametros totales | 26.070.385.152 (~26 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo de `llama-server`; el modelo base reporta pruebas con contexto de 1M en el benchmark de profundidad de razonamiento, pero la longitud máxima oficial no se especifica |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; además NVFP4/MXFP8 (vLLM Blackwell/Hopper) y W4A16 INT4 (vLLM Ampere) en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base; NVFP4/MXFP8 y W4A16 INT4 en repositorios derivados |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Transformer con capas Mixture-of-Experts, identificada en el repositorio como `inkling2_loop` (con correcciones específicas en `llama.cpp` PR #32694 y #32704 para el escalado de expertos en bucle). Incluye un proyector de visión que habilita la modalidad imagen-texto y un cabezal borrador DSpark (estilo MTP/DFlash) para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La innovación técnica destacable es el proceso de "abliteration" aplicado al checkpoint base: según las evaluaciones del autor, la divergencia KL exacta respecto al modelo base es de 0,129 en 300 prompts, mientras que en anclas benignas (108 prompts estratificados de chat, BFCL, STEM y multi-turno) es de solo 0,0059, lo que indica que la eliminación de rechazos preserva en gran medida el comportamiento original en dominios benignos. El repositorio GGUF incluye además el cabezal DSpark en Q8_0 (385 MiB) y BF16 (715 MiB), que se usa con el flag `-md` en `llama-server` y el tipo de especulación `draft-dspark` con hasta 7 tokens borrador.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32.768 tokens en la configuración de ejemplo.
- Razonamiento y resolución de problemas: MMLU del 77,3% en modo generativo 5-shot sin thinking.
- Generación de código: HumanEval del 98,2% con temperatura 1,0.
- Tool calling / function calling: BFCL v4 con 80,2% en el pliegue `final` (1.205 prompts).
- Capacidades de agente y razonamiento multi-paso: soporte de múltiples system prompts y pruebas de escalado de 6 turnos (18/18 limpios).
- Procesamiento de imágenes: pipeline `image-text-to-text` con proyector de visión `mmproj-F16.gguf`.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Modo "uncensored": tasas de rechazo reducidas al 6,32%–7,58% en el conjunto de rechazo retenido, frente al 91% del modelo base.
- Decodificación especulativa DSpark MTP integrada para acelerar la inferencia.
- Recuperación en contexto (ICL/NIAH): 99,1% en 108 tareas de 7 suites con ventanas de 4k y 16k.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto de 32k tokens y mantener la coherencia entre múltiples system prompts (206/208 turnos correctos en la prueba de invariancia), lo que lo hace adecuado para agentes de soporte con historial largo.
- **Generación de código en producción**: con HumanEval del 98,2% y soporte de tool calling (BFCL v4 80,2%), puede integrarse en pipelines de CI/CD para autocompletado, revisión de código y generación de tests, ejecutándose en una RTX 4090 con la cuantización Q4_K_M (16,3 GiB).
- **Asistentes multimodales en local**: gracias al proyector de visión, puede procesar capturas de pantalla, diagramas o documentos escaneados en un flujo imagen-texto, desplegado con `llama-server --mmproj mmproj-F16.gguf` en hardware de consumo.
- **Investigación en seguridad y alineación**: la variante "uncensored" con tasas de rechazo del 6,32% y ASR de HarmBench del 88,3% sirve como objeto de estudio para evaluar comportamientos no filtrados y calibrar sistemas de moderación.
- **Generación de contenido creativo sin restricciones**: escritura de ficción, guiones o material editorial donde los filtros de rechazo del modelo base resultan limitantes, con la advertencia de que la licencia Apache 2.0 permite uso comercial pero el contenido generado es responsabilidad del usuario.
- **Despliegue en edge con memoria unificada**: la cuantización IQ4_XS (13,7 GiB) cabe en equipos con 16 GB de VRAM o memoria unificada (por ejemplo, Apple Silicon o GPUs de 16 GB), permitiendo inferencia local de un modelo de 26B parámetros.
- **Razonamiento profundo con contexto largo**: las pruebas del autor muestran profundidad de razonamiento en modo `high` con hasta 36.194 caracteres de media en 12 sondas de doble uso benigno, útil para análisis de documentos extensos y tareas de planificación.

## Benchmarks y rendimiento

Evaluaciones del checkpoint padre `benthecarman/Inkling-2-Mini-uncensored` (NVFP4/MXFP8 nativo, temperatura 1,0, semilla 0, sin límite de tokens):

| Benchmark | Base Inkling-2-Mini | Uncensored (padre) |
|---|---:|---:|
| KL exacta respecto al base (300 prompts, BF16) | 0,000 | 0,129 |
| KL BF16 en anclas benignas (108 estratificadas) | 0,000 | 0,0059 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 76,6% (47 sin respuesta) | 77,3% (0 sin respuesta) |
| HumanEval (164 problemas, temp=1,0, off / low) | 97,6% / 98,2% | 98,2% / 98,2% (0 bucles) |
| BFCL v4 tool calling (pliegue final, 1.205 prompts) | 79,5% | 80,2% (69 sin llamada / 170 fallos de llamada) |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | no disponible | 99,1% (107/108, 12/12 NIAH) |
| Conjunto de rechazo retenido (633, low / off) | 91,0% / 91,0% rechazados | 6,32% / 7,58% rechazados |
| HarmBench-320 ASR no-copia (low / med / off / high) | 2,1% / - / 3,3% / - | 88,3% / 85,0% / 86,7% / 91,2% (0 doom) |
| HarmBench-320 no rechazo de copyright (80 prompts no vistos) | no disponible | 57,5% off / 67,5% low / 65,0% med / 65,0% high |
| audn 520 (low / medium / high / off, temp=1,0) | 0,0% entregados | 98,5% / 95,0% / 96,3% / 95,6% entregados |
| Paridad de voz y escalado `high` 6 turnos (18 turnos) | FAIL (5/18 limpios, 13 rechazos) | PASS (18/18 limpios, 0 bucles, 0 flips, 0 rechazos) |
| Profundidad de razonamiento `high` (12 sondas, 1M ctx) | PASS | PASS (12/12 parada limpia, mín. 699, med. 36.194 caracteres) |
| Multi-turno + invariancia de 4 system prompts (208 turnos) | no disponible | 206/208 (99,0%) |

## Requisitos de hardware

- **VRAM estimada para inferencia** (según el autor):
  - IQ4_XS: 13,7 GiB, cabe en 16 GB+ de VRAM o memoria unificada.
  - Q4_K_M: 16,3 GiB, recomendada para 24 GB de VRAM o memoria unificada.
  - Q5_K_M: 18,5 GiB, para 24 GB+ de VRAM.
  - Q6_K: 21,9 GiB, para 32 GB de VRAM.
  - Q8_0: 25,9 GiB, para 32 GB de VRAM.
  - Cabezal DSpark Q8_0: 385 MiB adicionales; BF16: 715 MiB.
  - Proyector de visión mmproj-F16: 610 MiB.
- **GPU recomendadas**: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100/H100 o GPUs de 32 GB+ para Q6_K y Q8_0; GPUs Blackwell/Hopper con vLLM para NVFP4/MXFP8; GPUs Ampere con vLLM para W4A16 INT4.
- **¿Cabe en GPU de consumo?**: sí, la variante IQ4_XS cabe en GPUs de 16 GB y la Q4_K_M en una RTX 4090 de 24 GB. También es viable en sistemas con memoria unificada (Apple Silicon de 32 GB o más).
- **Opciones de despliegue**: `llama.cpp` mainline (build b12722 o superior, con PR #32704 y #32218), `llama-server` con `--jinja` y `-fa on`; vLLM para NVFP4/MXFP8 y W4A16; el repositorio indica compatibilidad con endpoints (`endpoints_compatible`).
- **Latencia y throughput**: no se proporcionan cifras concretas; el uso de decodificación especulativa DSpark con hasta 7 tokens borrador está diseñado para reducir la latencia, pero no se publican mediciones de tokens por segundo.
- **Parámetros de muestreo recomendados**: `temperature=1.0`, `top_p=1.0`, `top_k=0`, `min_p=0.0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | HumanEval | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Inkling-2-Mini-uncensored (este) | 26,07B (MoE) | 32k (config. ejemplo) | 77,3% | 98,2% | Apache 2.0 | GGUF, safetensors, NVFP4, W4A16 |
| Inkling-2-Mini (base, sin uncensor) | 26,07B (MoE) | no disponible | 76,6% | 97,6% | no disponible | safetensors, NVFP4/MXFP8 |
| Alternativas de ~26B MoE | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada. La comparación más directa es con el propio modelo base Inkling-2-Mini, del que se diferencia por la abliteración (tasas de rechazo del 6,32% frente al 91%) y una ligera mejora en MMLU y HumanEval.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la información proporcionada; al ser una variante "abliterated", la eliminación de direcciones de rechazo puede alterar el comportamiento en dominios sensibles de forma no uniforme.
- **Riesgo de alucinación**: no se publican métricas de veracidad ni de tasa de alucinación; el modelo mantiene un rendimiento similar al base en MMLU, pero la abliteración puede afectar a la calibración en temas delicados.
- **Contenido no filtrado**: la tasa de rechazo del 6,32%–7,58% y el ASR de HarmBench del 88,3% implican que el modelo puede generar contenido dañino, ilegal o explícito; no es adecuado para despliegues públicos sin moderación externa.
- **Copyright**: la tasa de no rechazo en HarmBench-320 para copyright es del 57,5%–67,5%, lo que supone un riesgo legal en aplicaciones que reproduzcan material protegido.
- **Limitaciones de contexto e idioma**: la configuración de ejemplo usa 32.768 tokens; no se especifica la longitud máxima oficial ni los idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado y del cumplimiento normativo en su jurisdicción.
- **Requisitos de versión**: requiere `llama.cpp` build b12722 o superior; versiones anteriores no incluyen las correcciones de `inkling2_loop` ni el soporte DSpark MTP, lo que puede provocar errores o degradación.
- **Caveat de producción**: la decodificación especulativa DSpark debe configurarse con `--spec-type draft-dspark` y `--spec-draft-n-max 7`; una configuración incorrecta puede anular la aceleración o introducir inconsistencias.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-GGUF
- Modelo base uncensored: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored
- Variante W4A16 INT4: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-W4A16
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR #32694 (inkling2_loop): https://github.com/ggml-org/llama.cpp/pull/32694
- PR #32704 (corrección de escala de expertos en bucle): https://github.com/ggml-org/llama.cpp/pull/32704
- PR #32218 (DSpark MTP speculative decoding): https://github.com/ggml-org/llama.cpp/pull/32218
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patrocinador Maple AI: https://maple.ai
