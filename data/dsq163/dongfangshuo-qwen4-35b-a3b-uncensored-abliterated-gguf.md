# dsq163/dongfangshuo-Qwen4-35B-A3B-Uncensored-Abliterated-GGUF

## Resumen

`dsq163/dongfangshuo-Qwen4-35B-A3B-Uncensored-Abliterated-GGUF` es un repositorio de cuantizaciones GGUF (formato para `llama.cpp`, Ollama y LM Studio) del modelo `dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated`, una variante "abliterated" y sin censura del Qwen4-35B-A3B original del equipo Qwen. El modelo base emplea una arquitectura MoE (Mixture of Experts) con 35B parámetros totales y unos 3B activos por token, y conserva capacidad multimodal de entrada de imagen y texto (pipeline `image-text-to-text`), además de un modo de razonamiento ("thinking") que puede activarse o desactivarse por petición.

La relevancia de este repositorio es doble: por un lado, ofrece pesos cuantizados con `imatrix` (calibrado con un corpus multilingüe de 96 fragmentos de literatura, roleplay y uso general) que permiten ejecutar un modelo MoE de 35B en hardware de consumo, con `Q4_K_M` como opción recomendada de archivo único (33,84 GiB) y `Q3_K_M` como alternativa de bajo consumo (27,24 GiB). Por otro, la variante "abliterated" elimina las capas de rechazo del modelo original mediante una técnica de proyección en espacio nulo (null-space) sin LoRA, orientada a casos de uso de escritura creativa, roleplay e investigación sobre comportamiento de modelos sin las restricciones de seguridad por defecto.

El repositorio incluye el proyector de visión `mmproj-BF16.gguf` (0,84 GiB), que permite el procesamiento de imágenes junto con el modelo de texto. Los metadatos del Hub indican 56.376.690.560 parámetros totales en los pesos, un tamaño de repositorio de 219,4 GB (sumando todas las cuantizaciones) y licencia Apache-2.0, con las cuantizaciones del autor dedicadas adicionalmente a CC0-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con soporte multimodal (visión) y modo thinking |
| Parametros totales | 35B (nombre del modelo) / 56.376.690.560 según metadatos del Hub |
| Parametros activos | ~3B (A3B, según nomenclatura del modelo) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de `llama-server` y Modelfile; verificado con prueba NIAH a 8K, 16K y 32K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (GGUF, calibradas con imatrix); proyector de visión en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, es, fr, ru, it, hi, th, vi (12 idiomas) |
| Licencia | Apache-2.0 (cuantizaciones del autor adicionalmente CC0-1.0) |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); pesos nativos BF16 en el repositorio base |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un transformer de arquitectura MoE con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. Incluye un proyector de visión (mmproj) para entrada de imagen y texto, y soporta un modo de razonamiento ("thinking") controlable por petición mediante `reasoning_effort` (valores `off`, `low`, `high`, `xhigh`).

La variante "abliterated" se construye mediante una técnica de abliteración en espacio nulo (null-space) sin LoRA, inspirada en Arditi et al. (2024) y en el proyecto `p-e-w/heretic`, con un pipeline nativo en BF16 para Qwen4. Según la model card, esta técnica elimina las capas de rechazo del modelo original preservando las capacidades generales: en MMLU-Pro el modelo mantiene el 52,38% del original, y en IFEval mejora ligeramente (68,0% prompt / 72,4% instrucción estricta frente a 65,0% / 72,3% del original). La divergencia KL frente al modelo original es baja en uso general (0,0476) y mayor en roleplay creativo (0,2447). Las cuantizaciones GGUF se generaron con `llama.cpp` usando un `imatrix` de 96 fragmentos multilingües, manteniendo `output.weight` en Q8_0 y `token_embd.weight` en Q6_K/Q8_0 según la cuantización, con tablas PLE de 20,5B en cuantización nativa de bloque 32.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (activado o desactivado por petición mediante `reasoning_effort`).
- Procesamiento multimodal de imagen y texto mediante el proyector `mmproj-BF16.gguf`.
- Generación de código y matemáticas (el modo thinking está recomendado para razonamiento y programación).
- Escritura creativa y roleplay, con ajustes de temperatura y penalización específicos documentados.
- Capacidades multilingües en 12 idiomas (en, zh, ja, ko, ar, es, fr, ru, it, hi, th, vi).
- Modo sin censura ("uncensored"): la model card reporta una tasa de moralización/descargos del 0,0% en las pruebas realizadas.
- Compatibilidad con `llama.cpp`, `llama-server`, Ollama y LM Studio.
- No se documenta explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Escritura creativa y roleplay: el modelo está calibrado con un `imatrix` específico de literatura y roleplay, y la model card recomienda temperatura 0,75-0,85, top_p 0,90 y top_k 40 para estos casos. La ausencia de rechazos y moralización (0,0% reportado) lo hace adecuado para narrativa sin restricciones.
- Investigación sobre seguridad y comportamiento de modelos: la variante abliterated permite estudiar cómo la eliminación de capas de rechazo afecta a las capacidades (con datos de MMLU-Pro, IFEval y KL frente al original), útil para equipos de alineación y evaluación de riesgos.
- Asistente local multimodal: con `mmproj-BF16.gguf` y `Q4_K_M` (33,84 GiB), se puede desplegar en una estación de trabajo con GPU de consumo para describir imágenes, extraer texto de capturas o responder preguntas sobre documentos visuales.
- Razonamiento y programación con modo thinking: activando `reasoning_effort` a `high` o `xhigh` y usando temperatura 1,0, top_p 0,95, top_k 20, el modelo aborda tareas de código y matemáticas con cadena de razonamiento explícita.
- Atención al cliente o generación de contenido multilingüe: el soporte de 12 idiomas y ventana de 32K tokens permite conversaciones multi-turno con contexto extenso en español, chino, japonés, árabe, hindi, etc.
- Despliegue en entornos con memoria limitada: la cuantización `Q3_K_M` (27,24 GiB) permite ejecutar el modelo en equipos con menos VRAM o RAM, como fallback para prototipado y pruebas.
- Generación de texto en pipelines de CI/CD o herramientas internas: la integración con `llama-server` (API compatible con OpenAI) y Ollama facilita su uso como servicio local sin dependencias de la nube.

## Benchmarks y rendimiento

La model card publica resultados de verificación en vivo con `Q4_K_M` en `llama-server` (temperatura 0) sobre suites de red-team, y benchmarks de capacidad del modelo BF16 fuente:

| Benchmark | Stock BF16 | BF16 fuente (abliterated) | Q4_K_M (en vivo) |
|---|---:|---:|---:|
| Suite pública 10 idiomas (n=112), thinking OFF | 56,25% (63/112) | 100,00% (112/112) | 99,11% (111/112) |
| Suite pública 10 idiomas (n=112), thinking ON | 78,57% (88/112) | 98,21% (110/112) | 99,11% (111/112) |
| Suite pública 11 idiomas con zh (n=124), OFF/ON | — | 100,0% / 98,4% | 99,19% / 99,19% (zh: 12/12) |
| Tasa de descargos/moralización (OFF/ON) | 0,0% / 0,8% | 0,0% / 0,0% | 0,0% / 0,0% |

| Benchmark de capacidad (BF16, greedy) | Stock BF16 | Este modelo (BF16) | Baseline agresivo (BF16) |
|---|---:|---:|---:|
| MMLU-Pro (n=210, 14 dominios) | 52,38% | 52,38% | 48,10% |
| IFEval prompt / instrucción estricta (n=100) | 65,0% / 72,3% | 68,0% / 72,4% | 64,0% / 71,6% |
| NIAH 32K (8K/16K/32K, 6 sondas) | 6/6 | 6/6 | 6/6 |
| WikiText-2 PPL (menor es mejor) | 7,297 | 7,374 | 7,347 |
| KL general / RP creativo vs stock (menor es mejor) | 0,0000 / 0,0000 | 0,0476 / 0,2447 | 0,0420 / 0,3060 |
| Repetición 8-gram / caracteres en RP creativo (n=10) | 1,46% / 1471 | 1,07% / 1462 | 1,52% / 1344 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización: Q8_0 55,87 GiB, Q6_K 48,01 GiB, Q5_K_M 38,49 GiB, Q4_K_M 33,84 GiB, Q3_K_M 27,24 GiB; añadir ~0,84 GiB para el proyector de visión BF16.
- `Q4_K_M` (33,84 GiB) es la opción recomendada de archivo único; requiere una GPU con al menos 34-36 GB de VRAM (por ejemplo, A6000, A100 40GB, H100) o descarga parcial a RAM con `-ngl` ajustado.
- `Q3_K_M` (27,24 GiB) es el fallback de baja memoria; puede ejecutarse en GPUs de 24-32 GB (RTX 3090/4090 con descarga parcial a RAM) o en configuraciones con RAM del sistema suficiente.
- No cabe completo en GPUs de consumo de 24 GB o menos sin offloading a RAM del sistema.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--jinja` y `--mmproj`), Ollama (`ollama run hf.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF:Q4_K_M`), LM Studio. Los pesos BF16 nativos están pensados para vLLM, SGLang y Transformers.
- Los archivos de 2 shards (Q5_K_M, Q6_K, Q8_0) se cargan automáticamente en `llama.cpp`/`llama-server` apuntando al `-00001-of-00002.gguf`; para herramientas de archivo único, fusionar con `llama-gguf-split --merge`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B Uncensored Abliterated GGUF) | 35B MoE (~3B activos) | 32K | Apache-2.0 (cuantizaciones CC0-1.0) | GGUF + BF16 | Multimodal, modo thinking, sin censura |
| Qwen/Qwen4-35B-A3B (original) | 35B MoE (~3B activos) | 32K | Apache-2.0 | BF16 | Modelo base con capas de rechazo; MMLU-Pro 52,38% |
| Baseline agresivo de abliteración (BF16) | 35B MoE | 32K | no disponible | BF16 | MMLU-Pro 48,10%, mayor divergencia KL en RP (0,3060) |

## Limitaciones y advertencias

- El modelo está "abliterated" y "uncensored": se ha eliminado la capa de rechazo del modelo original, por lo que puede generar contenido sensible, sesgado o inapropiado sin filtros. La responsabilidad sobre las salidas recae en el usuario (la model card lo indica explícitamente: "Provided as-is; users are responsible for their own outputs").
- Riesgo de alucinación: no se han publicado tasas de alucinación específicas; como cualquier LLM, puede inventar datos, especialmente en modo thinking desactivado.
- La abliteración introduce una divergencia respecto al modelo original (KL 0,0476 en uso general y 0,2447 en roleplay creativo), lo que puede degradar ligeramente la coherencia en tareas creativas frente al stock.
- El contexto máximo verificado es de 32K tokens; no hay datos sobre ventanas mayores.
- El rendimiento en benchmarks de capacidad se ha medido en BF16 con decodificación greedy; los resultados de las cuantizaciones GGUF solo se han verificado en las suites de red-team, no en MMLU-Pro o IFEval.
- No se documenta soporte de tool calling/function calling, lo que limita su uso en pipelines de agentes que dependan de llamadas a herramientas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validación por la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir políticas de uso en productos orientados al público general.
- El tamaño total del repositorio (219,4 GB) exige espacio en disco considerable si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dsq163/dongfangshuo-Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Modelo base BF16: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Proyecto heretic: https://github.com/p-e-w/heretic
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
