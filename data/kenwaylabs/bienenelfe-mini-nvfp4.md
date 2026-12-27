# kenwaylabs/Bienenelfe-Mini-NVFP4

## Resumen
Bienenelfe-Mini-NVFP4 es una versión cuantizada a 4 bits con ajuste fino ligero del modelo Bienenelfe-Mini de Aleph Alpha, un mixture-of-experts (MoE) bilingüe (alemán/inglés) de 11,9 mil millones de parámetros totales y 650 millones activos. La cuantización NVFP4 reduce el formato de 22,2 GiB en BF16 a 6,84 GiB, lo que permite desplegarlo en una única GPU de 24 GB con espacio suficiente para la caché KV.

El modelo mantiene una precisión casi idéntica al original BF16 (diferencia media inferior a 1 punto en una batería de 2.430 preguntas no utilizadas en entrenamiento) y corrige una debilidad conocida: sin razonamiento explícito, el original tiende a adivinar problemas de matemáticas en alemán con formato de respuesta fija, mientras que esta versión calcula correctamente. Además, ofrece hasta 3,8 veces el rendimiento del archivo Q4_K_M oficial en llama.cpp sobre una RTX 3090.

Su relevancia radica en que combina el rendimiento de un MoE grande con un tamaño de repositorio de 7,3 GB, facilitando despliegues en producción con vLLM, cuantización NVFP4 y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) |
| Parámetros totales | 11,9 mil millones |
| Parámetros activos | 650 millones |
| Longitud de contexto | no disponible (los benchmarks RULER alcanzan 128.000 tokens) |
| Tipos de cuantización | NVFP4 (4 bits), FP8 KV cache compatible |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento
El modelo base Bienenelfe-Mini es un transformer de tipo mixture-of-experts con 11,9 B de parámetros totales y 0,65 B activos. La versión NVFP4 parte del modelo final en BF16 (rama `rl-step2000-bf16`, commit `50bf0e92`) y aplica una cuantización de precisión mixta a 4 bits (NVFP4) junto con un ajuste fino ligero de los expertos compartidos.

El ajuste fino corrige el comportamiento del original cuando se solicita un formato de respuesta fija en problemas de matemáticas en alemán sin modo de razonamiento. Según la model card, no se aprecia pérdida medible en código, uso de herramientas y textos largos. No se detallan la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF/DPO en esta fase de ajuste.

## Capacidades
- Generación de texto y conversación multi-turno en alemán e inglés.
- Razonamiento matemático (problemas de palabras y competición) con modos de esfuerzo de razonamiento (*thinking*): `none`, `medium` y `high`.
- Generación y comprensión de código.
- Uso de herramientas (tool calling / function calling), tanto en llamadas únicas como en conversaciones multi-turno.
- Razonamiento multi-paso y soporte para agentes de codificación (evaluado en OpenCode con SWE-bench Verified).
- Manejo de textos largos (hasta 128.000 tokens según RULER).
- Modo de razonamiento explícito mediante etiquetas *think* internas.
- Capacidad matemática en alemán corregida respecto al original sin modo thinking.

## Casos de uso
- **Atención al cliente bilingüe alemán/inglés**: el modelo gestiona conversaciones multi-turno con contexto de hasta 128.000 tokens, adecuado para historiales largos de incidencias en soporte técnico o administrativo.
- **Generación de código en producción**: soporta tool calling y ha sido evaluado en LiveCodeBench v6 (66,8 puntos), lo que permite integrarlo en pipelines de CI/CD para revisión y generación automática de código.
- **Agentes de ingeniería de software**: resuelve el 56,9 % de tareas muestreadas de SWE-bench Verified en el agente OpenCode sin acceso a internet, apto para automatización de tareas de mantenimiento de repositorios.
- **Resolución de problemas matemáticos en alemán y inglés**: corrige el fallo del original al pedir formato de respuesta fijo sin modo thinking, con 87,0 puntos en problemas de palabras en alemán.
- **Procesamiento de documentos extensos**: la ventana de 128.000 tokens permite resumir, extraer información y razonar sobre contratos, manuales o informes largos en alemán.
- **Asistentes con uso de herramientas en producción**: BFCL v4 con 75,0 puntos en llamadas únicas y 54,4 en multi-turno, adecuado para asistentes que invocan APIs y funciones estructuradas.
- **Despliegue en hardware limitado**: al ocupar 6,84 GiB, cabe en una única GPU de 24 GB, permitiendo servir este MoE en entornos con presupuesto de VRAM ajustado.

## Benchmarks y rendimiento

### Test principal: 2.430 preguntas nuevas (precisión en %)

| Tarea | Original BF16 | 4-bit sin ajuste | Este modelo | Diferencia vs. BF16 [IC 95 %] |
|---|---|---|---|---|
| Tamaño | 22,2 GiB | 6,84 GiB | 6,84 GiB | — |
| Problemas de palabras en alemán, sin thinking | 63,3 | 64,3 | 87,0 | +23,8 [+21,3, +26,4] |
| Resto de tareas | 65,5 | 64,8 | 65,3 | −0,2 [−0,6, +0,2] |

### Benchmarks largos (esfuerzo `high`, hasta 61.440 tokens)

| Benchmark | Publicado original | Q4_K_M oficial (prueba propia) | Este modelo |
|---|---|---|---|
| AIME 2025 (EN) | 82,1 | 81,2 | 84,0 |
| AIME 2025 (DE) | 72,3 | 70,8 | 75,8 |
| AIME 2026 (EN) | 86,9 | 84,2 | 86,9 |
| AIME 2026 (DE) | 80,8 | 75,8 | 76,7 |
| BeyondAIME | 62,6 | 60,5 | 65,2 |
| GPQA Diamond (EN) | 73,9 | 73,0 | 74,5 |
| GPQA Diamond (DE) | 70,1 | 69,0 | 65,9 |
| Media | 75,5 | 73,5 | 75,6 |

### Código, uso de herramientas y textos largos

| Área | Test | Original BF16 | Este modelo | Diferencia [IC 95 %] |
|---|---|---|---|---|
| Código | LiveCodeBench v6 (131 problemas) | 67,2 | 66,8 | −0,4 [−3,0, +2,1] |
| Tool use, llamadas únicas | BFCL v4 (3.641 casos) | 75,6 | 75,0 | −0,6 [−1,6, +0,4] |
| Tool use, multi-turno | BFCL v4 (800 casos) | 54,8 | 54,4 | −0,3 [−2,1, +1,4] |
| Textos largos | RULER (13 tareas, 520 prompts) | 83,2 | 82,5 | −0,6 [−2,5, +1,1] |

- IFEval (estricto, nivel prompt): 87,6 con thinking y 68,8 sin thinking, frente a 89,6 y 67,1 del original BF16.
- SWE-bench Verified: 56,9 % [50,6, 63,4] en 200 tareas aleatorias en OpenCode.

## Requisitos de hardware
- VRAM estimada para inferencia: 6,84 GiB de pesos; con KV cache FP8 en una GPU de 24 GB queda espacio suficiente.
- GPU recomendadas: una RTX 3090 (24 GB) es suficiente; también cabría en RTX 4090 (24 GB) o GPUs de centros de datos como A100/H100 para mayor throughput.
- Cabe en GPU de consumo con al menos 24 GB de VRAM.
- Opciones de despliegue: vLLM (librería principal, con `aleph-alpha-inference` 1.0.0/vLLM 0.29 y 4.0.0/vLLM 0.35), compatible con compressed-tensors; el archivo Q4_K_M oficial se ejecuta en llama.cpp.
- Latencia y throughput: hasta 3,8 veces el throughput del Q4_K_M oficial en llama.cpp sobre una RTX 3090 con muchos usuarios simultáneos. No se proporcionan cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| Bienenelfe-Mini-NVFP4 (este) | 11,9 B totales / 0,65 B activos | 128.000 tokens (RULER) | 6,84 GiB | Apache 2.0 | 87,0 en problemas en alemán sin thinking; 75,6 media en benchmarks largos |
| Bienenelfe-Mini BF16 (original) | 11,9 B totales / 0,65 B activos | 128.000 tokens | 22,2 GiB | Apache 2.0 | 63,3 en problemas en alemán sin thinking; 75,5 media |
| Bienenelfe-Mini FP8 oficial | 11,9 B totales / 0,65 B activos | no disponible | 11,4 GiB | Apache 2.0 | no disponible |
| Q4_K_M oficial (llama.cpp) | 11,9 B totales / 0,65 B activos | no disponible | 7,45 GiB | Apache 2.0 | 73,5 media en benchmarks largos |

## Limitaciones y advertencias
- Sesgos conocidos: no se detallan en la información disponible.
- Riesgo de alucinación: inherente a los modelos de lenguaje; los benchmarks de conocimiento muestran precisiones del 40-67 % en MMLU-Pro y variantes, lo que implica un margen de error notable en preguntas de conocimiento.
- Limitaciones de idioma: solo alemán e inglés; no se garantiza rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución, pero conviene revisar los términos del modelo base Aleph-Alpha/Bienenelfe-Mini.
- En GPQA Diamond (DE) este modelo obtiene 65,9 frente a 70,1 del original, una caída de más de 4 puntos en ese subconjunto concreto.
- La ventaja sobre Q4_K_M en benchmarks largos es pequeña (+2,1 puntos, intervalo [+0,3, +3,9]) y proviene de matemáticas, no de GPQA.
- El ajuste fino se centra en los expertos compartidos; no se documenta el impacto en dominios no evaluados.
- No se han ejecutado las partes de búsqueda web y memoria de BFCL v4.

## Enlaces
- Hugging Face: https://huggingface.co/kenwaylabs/Bienenelfe-Mini-NVFP4
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
