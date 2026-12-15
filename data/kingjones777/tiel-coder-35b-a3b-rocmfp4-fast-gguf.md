# kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF

## Resumen

Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF es una cuantización GGUF en formato ROCmFP4 del modelo Tiel-Coder-35B-A3B, un fine-tune orientado a programación agéntica construido sobre el modelo base Ornith-1.5-35B-A3B de ornith-ai. La publicación la firma el usuario kingjones777 y deriva del trabajo previo de peculiar-ragdoll, que realizó el fine-tune original y la primera conversión a GGUF. Se trata de un modelo de arquitectura MoE con 34.660.610.688 parámetros totales según los metadatos del Hub, etiquetado con la arquitectura `qwen35moe` en el ecosistema de llama.cpp.

La relevancia de esta ficha es fundamentalmente práctica: es una cuantización de 17,37 GiB diseñada específicamente para ejecutarse en la GPU integrada de un AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151), con memoria unificada y sin VRAM discreta. El autor reporta 1740,2 tok/s de procesamiento de prompt y 74,82 tok/s de generación en esa plataforma, lo que permite ejecutar un modelo de 35B con contexto de 131.072 tokens en un equipo de consumo con 128 GB de RAM. La licencia es Apache 2.0.

Un caveat importante que el propio autor declara de forma explícita: esta cuantización se generó re-cuantizando un GGUF `UD-Q8_K_XL` (35,81 GiB), no pesos BF16, por lo que acumula pérdida de cuantización sobre cuantización. Es un artefacto de despliegue, no una referencia de fidelidad del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta de runtime `qwen35moe` en llama.cpp) |
| Parámetros totales | 34.660.610.688 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (cargados y verificados en la medición del autor) |
| Tipos de cuantización | ROCmFP4 (`TYPE_101`, 4,251 bpw) en atención, expertos MoE y token embeddings; `Q6_K` en la cabeza de salida (`output.weight`); `F32` en normas y sesgos. `general.file_type` = 103 (`Q4_0_ROCMFP4_FAST`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (17,37 GiB; repositorio de 18,6 GB) |

## Arquitectura y entrenamiento

El modelo base es Ornith-1.5-35B-A3B, una arquitectura MoE con 35B parámetros totales y una designación "A3B" que sugiere del orden de 3B parámetros activos por token, aunque el dato exacto de parámetros activos no está disponible en la información proporcionada. El runtime que carga estos ficheros es `qwen35moe`, lo que indica una arquitectura de tipo Qwen 3.5 MoE. El fine-tune Tiel-Coder está orientado a "agentic coding", es decir, generación de código con soporte de llamadas a herramientas y flujos multi-paso.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se sabe que el autor original del fine-tune y de la primera conversión GGUF es peculiar-ragdoll, y que esta versión es una re-cuantización de su tier `UD-Q8_K_XL` mediante `--allow-requantize`, aplicando cuantización sobre cuantización. La innovación técnica destacable de esta publicación no está en el modelo sino en el formato de pesos: los tipos de tensor ROCmFP4 (`TYPE_101`, 4,251 bits por peso) proceden del trabajo del equipo ROCmFPX (Carlo Pasquale y colaboradores) sobre llama.cpp, y requieren un fork específico del runtime, no el llama.cpp upstream. La cabeza de salida se mantiene deliberadamente en `Q6_K` porque cada token muestreado pasa por ella y su error impacta directamente en el argmax.

## Capacidades

- Generación de texto conversacional y de código, con etiqueta `conversational` y pipeline `text-generation`.
- Programación agéntica: el autor reporta 7/8 llamadas a herramientas correctas tanto en modo requerido como en modo automático.
- Soporte de tool calling / function calling, verificado empíricamente en las mediciones publicadas.
- Modo de razonamiento opcional: desactivado por defecto en el comando de ejemplo, activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Contexto largo de 131.072 tokens, con caché de prompt funcional (6.962 de 6.986 tokens reutilizados en el segundo turno).
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente de programación local en estación de trabajo: el modelo puede ejecutarse íntegramente en la GPU integrada de un Ryzen AI Max+ 395 con 128 GB, sirviendo un endpoint compatible con la API de OpenAI (`endpoints_compatible`) para autocompletado, refactorización y explicación de código sin depender de la nube.
- Agente de código con llamadas a herramientas: los 7/8 aciertos en tool calling reportados lo hacen apto para bucles agénticos que invocan herramientas de sistema de archivos, ejecución de tests o consultas a APIs, siempre que el prompt de herramientas esté bien definido.
- Revisión de repositorios completos: con 131.072 tokens de contexto puede ingerir varios ficheros grandes o un árbol de proyecto reducido en una sola pasada, útil para auditorías de seguridad o revisiones de cambios extensos.
- Integración en pipelines de CI/CD: el endpoint HTTP compatible permite lanzar tareas de generación de tests, resúmenes de diffs o detección de regresiones en un runner con hardware AMD Strix Halo, evitando costes de API externa.
- Chat multi-turno con caché de prompt: la reutilización de 6.962 tokens en el segundo turno reduce la latencia en conversaciones largas de depuración, donde el contexto del código se mantiene estable entre preguntas.
- Despliegue en portátiles y mini-PC con memoria unificada: al ocupar 17,37 GiB y residir en la apertura GTT, cabe en equipos de 32 GB o más con GPU AMD gfx1151, un escenario donde los modelos de 35B en cuantizaciones convencionales resultan inviables.
- Experimentación e investigación en cuantización de bajo bit: el fichero sirve como caso de estudio de ROCmFP4 con cabeza en Q6_K y de la pérdida asociada a la re-cuantización desde Q8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor lo indica explícitamente: "Quality was not benchmarked". Las únicas métricas publicadas son de rendimiento de inferencia y de fiabilidad de tool calling, medidas en un AMD Ryzen AI Max+ 395 con 128 GB, ROCm 7.2.4, descarga completa en GPU y una petición a la vez.

| Métrica | Super Roc 0.20.0 (2026-11-23) | ROCmFPX, prompt de 4.000 tokens |
|---|---|---|
| Tiempo de carga | 20 s | no disponible |
| Prompt tok/s (p1k) | 1740,2 | no disponible |
| Prompt tok/s (p8k) | 1841,5 | no disponible |
| Prompt processing (mediana) | no disponible | 1174 tok/s |
| Generación tok/s (p1k) | 74,82 | no disponible |
| Generación tok/s (p8k) | 68,04 | no disponible |
| Generación (mediana) | no disponible | 60,28 tok/s |
| Generación de código | 74,9 tok/s (media de 2 prompts) | no disponible |
| Tool calls (required / auto) | 7/8 / 7/8 | no disponible |
| Caché de prompt, turno 2 | 6962 / 6986 tokens | no disponible |
| Contexto cargado | 131.072 tokens | no disponible |
| GTT residente | no disponible | 18,0 GiB |

Comparación del propio autor frente al `UD-Q8_K_XL` del que deriva, misma máquina y mismo método:

| | Este build | `UD-Q8_K_XL` |
|---|---|---|
| Tamaño | 17,37 GiB | 35,81 GiB |
| GTT residente | 18,0 GiB | 36,9 GiB |
| Prompt processing | 1174 tok/s | 794 tok/s |
| Generación | 60,28 tok/s | 46,5 tok/s |

## Requisitos de hardware

- VRAM/GTT estimada: 17,37 GiB de fichero y 18,0 GiB residentes en la apertura GTT según medición del autor. En un sistema con memoria unificada se recomienda al menos 32 GB de RAM totales para dejar margen al sistema operativo y al contexto.
- GPU objetivo: AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151, Radeon 8060S), con memoria unificada y ancho de banda medido de aproximadamente 215 GB/s. El autor advierte explícitamente de que las cifras no son comparables con GPU discretas.
- GPU discretas: no disponible; no hay mediciones en A100, H100 ni RTX 4090. Por tamaño, 18 GiB encajarían en tarjetas de 24 GB o más, pero los tipos de tensor ROCmFP4 requieren el fork ROCmFPX con soporte HIP.
- Cabe en GPU de consumo: sí, en el caso concreto de Strix Halo con 128 GB. En tarjetas de consumo NVIDIA no hay soporte documentado para ROCmFP4.
- Opciones de despliegue: Super Roc 0.20.0 (motor propio del autor, con `superroc serve`), Lemonade (configurando `llamacpp.rocm_bin=/opt/superroc/lemonade`), y llama.cpp mediante el fork ROCmFPX compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. El llama.cpp upstream no funciona porque no incluye los tipos de tensor ROCmFP4.
- Latencia y throughput: 1174–1841 tok/s de prompt processing y 60–75 tok/s de generación según motor y longitud de prompt; 20 s de carga.
- Parámetros de ejecución recomendados en el ejemplo del autor: `--n-gpu-layers 999 --flash-attn on --fit off --ctx-size 32768 --threads 16`, y en Super Roc `--context 131072 -t 0 --presence-penalty 0 --think off`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiel-Coder-35B-A3B-ROCmFP4-FAST (este) | 34,66B totales, MoE | 131.072 | 1174–1841 tok/s prompt, 60–75 tok/s gen en Strix Halo; calidad no evaluada | Apache 2.0 | GGUF en HF, requiere ROCmFPX o Super Roc |
| peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF (`UD-Q8_K_XL`) | 35B, MoE | no disponible | 794 tok/s prompt, 46,5 tok/s gen en la misma máquina | Apache 2.0 (según el modelo base) | GGUF en HF, 35,81 GiB |
| ornith-ai/Ornith-1.5-35B-A3B | 35B, MoE | no disponible | no disponible | no disponible | Modelo base en HF |

La comparación relevante es frente al `UD-Q8_K_XL` del mismo fine-tune: este build ocupa la mitad de espacio y es entre un 30 % y un 48 % más rápido en las métricas medidas, a cambio de una pérdida de fidelidad no cuantificada por re-cuantización. No hay datos de benchmarks que permitan comparar calidad con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Calidad no evaluada: el autor no publica benchmarks de precisión, y advierte de que la re-cuantización desde Q8 introduce pérdida adicional frente a una cuantización Q4 construida desde BF16/F32. Si se necesita máxima fidelidad, recomienda usar el `UD-Q8_K_XL` original.
- Dependencia de runtime no estándar: el llama.cpp upstream no carga estos ficheros; hace falta el fork ROCmFPX (commit `d3ca537` en el ejemplo) o Super Roc. Esto complica el despliegue en producción y la portabilidad.
- Plataforma muy específica: las mediciones y el soporte están orientados a gfx1151 (Ryzen AI Max+ 395). No hay datos para NVIDIA, Apple Silicon ni otras GPU AMD.
- Idiomas no declarados: la model card no especifica cobertura lingüística, por lo que no se puede asumir un buen rendimiento multilingüe sin evaluarlo.
- Riesgo de alucinación: no hay evaluación publicada de fiabilidad factual; en tareas de código conviene validar la salida con tests automáticos.
- Tool calling no perfecto: 7/8 llamadas correctas en las mediciones del autor implica aproximadamente un 12,5 % de fallos en la selección o formato de herramientas, lo que exige validación y reintentos en bucles agénticos.
- Sesgos: no disponibles; no se documenta ninguna evaluación de sesgo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Ornith-1.5-35B-A3B, no disponibles en la información proporcionada.
- Fecha de creación futura en los metadatos (2026-08-27): los datos de la ficha reflejan lo publicado en el Hub, sin verificación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF
- Modelo base GGUF del fine-tune: https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF
- Modelo base original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
