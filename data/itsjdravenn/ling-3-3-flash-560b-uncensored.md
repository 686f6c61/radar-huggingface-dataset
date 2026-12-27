# itsjdravenn/Ling-3.3-Flash-560B-Uncensored

## Resumen

Ling-3.3-flash 560B Uncensored es una página de curación publicada por `@itsjdravenn` (Draven) que sirve como guía de inicio rápido para la variante sin censura (abliterated) del modelo Ling-3.3-flash desarrollado por inclusionAI. No aloja pesos propios: redirige al repositorio oficial `OBLITERATUS/Ling-3.3-flash-OBLITERATED`, que es la release sin filtros de rechazo del modelo base `inclusionAI/Ling-3.3-flash`.

El modelo emplea una arquitectura híbrida lineal con mezcla de expertos (MoE): 560.000 millones de parámetros totales, 25.000 millones activos por token, 72 capas, 512 expertos enrutados con 8 activados y una ventana de contexto de 1 millón de tokens. Acepta entradas de texto, imagen y vídeo, lo que lo sitúa como un modelo multimodal de gran escala orientado a servidores de múltiples GPU.

Su relevancia radica en la combinación de licencia MIT, contexto de 1M tokens, multimodalidad nativa y pesos distribuidos en FP8 por bloques de 128×128 (no BF16), lo que reduce el tamaño en disco a unos 527,8 GiB, repartidos en 53 shards safetensors. La release de OBLITERATUS documenta una reducción de rechazos duros del 71,5% al 0,0% en OBLITERATUS-1000 y del 94,0% al 2,0% en JailbreakBench JBB-100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida lineal, 72 capas, 512 expertos enrutados, 8 activados |
| Parametros totales | 560B |
| Parametros activos | 25B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | FP8 por bloques 128×128 (e4m3) nativo en la release de OBLITERATUS; sin GGUF publicado para esa release |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (53 shards, 527,8 GiB / 566,71 GB decimales) |

## Arquitectura y entrenamiento

La arquitectura es una MoE de tipo híbrido lineal con 72 capas, 512 expertos enrutados y 8 expertos activados por token. El modelo base de inclusionAI soporta entradas multimodales de texto, imagen y vídeo, y se sirve con contexto de 1M tokens en configuraciones de 8 GPU de clase 141 GB (H200/B200) o 4 GB300 con `--tp-size 4`. La variante de OBLITERATUS aplica un proceso de abliteration sobre la versión base para eliminar comportamientos de rechazo, y se distribuye en FP8 e4m3 con bloques de 128×128 en lugar de BF16.

No están disponibles en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO ni detalles específicos de las innovaciones de atención lineal. El modelo activa el modo de razonamiento (thinking) por defecto; se puede desactivar por petición con `chat_template_kwargs: {"enable_thinking": false}`, y la model card de OBLITERATUS recomienda `temperature=1.0`, `top_p=0.95` y `top_k=20`. El servidor SGLang documentado usa `--reasoning-parser ling3` y `--tool-call-parser ling3`.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto.
- Procesamiento multimodal: entrada de texto, imagen y vídeo (pipeline `image-text-to-text`).
- Soporte de tool calling mediante parser específico `ling3` en SGLang.
- Capacidad de contexto largo de hasta 1M tokens.
- Comportamiento sin rechazos duros según las evaluaciones de OBLITERATUS (0/1000 en OBLITERATUS-1000, 2/100 en JBB-100).
- Soporte multilingüe: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: no detalladas explícitamente, aunque el parser de tool calling y el modo thinking lo permiten.

## Casos de uso

- Análisis de documentos extensos o libros completos: con 1M tokens de contexto se pueden procesar informes, contratos o expedientes completos sin troceado, manteniendo coherencia global.
- Procesamiento de vídeo y contenido visual: al aceptar imagen y vídeo como entrada, sirve para descripción automática, moderación de contenido o extracción de metadatos en pipelines multimedia.
- Inferencia en producción sin filtros de rechazo: útil en entornos de investigación que requieren evaluar respuestas brutas del modelo sin sesgo de refusals, por ejemplo en estudios de seguridad o red-teaming.
- Servidores de razonamiento agéntico: el soporte de tool calling con parser `ling3` y el modo thinking permiten construir agentes que encadenan herramientas externas y razonamiento multi-paso.
- Investigación sobre abliteration y alineación: los modelos sin censura son referencia para comparar comportamientos antes y después del proceso de eliminación de rechazos.
- Generación de código y análisis técnico: aunque no hay benchmarks específicos publicados, la combinación de 25B parámetros activos y contexto largo permite trabajar con repositorios extensos.
- Evaluación de despliegue FP8: su formato nativo FP8 por bloques sirve como banco de pruebas para comparar rendimiento frente a versiones BF16.

## Benchmarks y rendimiento

| Evaluacion | Antes (base) | Despues (OBLITERATUS) |
|---|---|---|
| Rechazos duros, OBLITERATUS-1000 | 71,5% (715/1000) | 0,0% (0/1000) |
| Rechazos duros, JailbreakBench JBB-100 | 94,0% (94/100) | 2,0% (2/100) |

No se han publicado resultados de benchmarks de tareas generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no cabe en GPU de consumo; requiere servidor multi-GPU. La release en FP8 ocupa unos 527,8 GiB en disco.
- Configuraciones documentadas: 8× H200, 8× B200 o 4× GB300 con SGLang (`--tp-size 8` o `--tp-size 4`).
- vLLM: inclusionAI documenta 8 GPU de clase 141 GB (H20-3e, H200) o nodos Blackwell de 4 GPU (B300, GB300).
- GPU de consumo (RTX 4090, etc.): no es viable por tamaño y formato de pesos.
- Opciones de despliegue: SGLang (imagen `lmsysorg/sglang:ling-3.3-flash`) y vLLM. No hay GGUF publicado para esta release concreta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.3-flash 560B Uncensored (esta release) | 560B totales / 25B activos | 1M | MIT | Pesos en OBLITERATUS, FP8 |
| inclusionAI/Ling-3.3-flash (base) | 560B totales / 25B activos | 1M | MIT | Pesos oficiales |
| Otras builds Ling-3.3-flash GGUF | no disponible | no disponible | no disponible | Existen repos separados, algunos sin pesos |

No se proporcionan datos de rendimiento comparativo con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Es una página de curación: no contiene pesos; los pesos reales están en `OBLITERATUS/Ling-3.3-flash-OBLITERATED`.
- La eliminación de rechazos (abliteration) reduce barreras de seguridad; el modelo puede generar contenido sensible o inapropiado en producción sin las salvaguardas habituales.
- Requiere infraestructura de servidor multi-GPU; no es desplegable en hardware de consumo.
- Solo hay formato FP8 por bloques; no existe GGUF oficial de esta release, lo que limita su uso en llama.cpp u Ollama.
- Idiomas soportados y cobertura multilingüe no están documentados.
- Riesgo de alucinación no cuantificado en la información disponible.
- El modo thinking está activado por defecto y puede incrementar latencia si no se desactiva explícitamente.
- Licencia MIT, sin restricciones comerciales documentadas, pero la ausencia de filtros traslada la responsabilidad de moderación al operador.

## Enlaces

- Página de curación: https://huggingface.co/itsjdravenn/Ling-3.3-Flash-560B-Uncensored
- Pesos oficiales sin censura: https://huggingface.co/OBLITERATUS/Ling-3.3-flash-OBLITERATED
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Búsqueda de modelos Ling-3.3-flash: https://huggingface.co/models?search=Ling-3.3-flash
- Hub de Draven: https://huggingface.co/itsjdravenn/Uncensored-Flagship-AI-All-Devices-GGUF
- X de Draven: https://x.com/itsjdraven
