# doctorjei/Goated-Qw4-35B

## Resumen

Goated-Qw4-35B es una cuantización híbrida de Qwen4-35B-A3B, un modelo de lenguaje con arquitectura de mezcla de expertos (MoE) desarrollado originalmente por el equipo de Qwen y distribuido por el usuario doctorjei. El modelo empaqueta los pesos en formatos propietarios Goat (4 bits para expertos enrutados) y EXL3 (códigos trellis de 5 bits para proyecciones densas), logrando una media de 4,48 bits por peso y un tamaño de 19,6 GB en disco, con el objetivo de ejecutarse en hardware integrado como AMD Strix Halo.

La cuantización reduce el peso total desde los aproximadamente 20.480 millones de parámetros del modelo base (en BF16 rondaría 41 GB) hasta 18,3 GiB, manteniendo una divergencia KL ponderada de 0,0298 frente al modelo BF16 original. Esto la sitúa cerca de alternativas como Unsloth UD-Q4_K_XL (22,5 GiB, KL 0,0208), a costa de un tamaño algo mayor y una fidelidad ligeramente inferior.

Su relevancia radica en que demuestra un enfoque de cuantización específico para MoE que separa expertos y proyecciones densas, algo que las cuantizaciones GGUF convencionales de llama.cpp no aprovechan todavía. No obstante, estos pesos solo pueden cargarse con el runtime propietario Goated, lo que limita su portabilidad en comparación con un GGUF estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), cuantización híbrida Goat/EXL3 |
| Parámetros totales | 20.480.458.752 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Goat 4 bits (expertos enrutados), EXL3-5b (proyecciones densas), Q6_K (embeddings y cabeza de salida), Q8_0/BF16/F32 (tensores pequeños), IQ4_NL (tabla de n-gramas); media de 4,48 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (parcialmente propietario, requiere el runtime Goated) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE (35B de parámetros totales, A3B indica aproximadamente 3B activos por token). doctorjei redistribuye los pesos cuantizados sin nuevo entrenamiento: los expertos enrutados usan códigos Goat de 4 bits con una escala única por grupo de 32, 64 o 128 valores (seleccionada por capa) y cada experto se almacena en una única "slab". Las proyecciones densas usan códigos trellis EXL3 de 5 bits (EXL3-5b). Los embeddings y la cabeza de salida se mantienen en Q6_K, y los tensores pequeños en Q8_0, BF16 o F32.

Una innovación destacable es la tabla de n-gramas cuantizada en IQ4_NL que se carga en un archivo separado de 11,5 GB leído desde disco bajo demanda. También incluye un drafter de decodificación especulativa DFlash2 (`Qwen4-35B-A3B-DFlash2-Q4_K_M.gguf`, 0,24 GB) tomado sin cambios de gufo-org bajo Apache 2.0.

## Capacidades

- Generación de texto y razonamiento en el dominio del modelo base Qwen4-35B-A3B (capacidades detalladas del base: no disponibles en la información proporcionada).
- Codificación: la evaluación KL se ha realizado ponderando un 62,5 % de código y un 37,5 % de prosa, lo que sugiere que el modelo fue validado específicamente para tareas de código.
- Decodificación especulativa opt-in mediante DFlash2 (puede desactivarse con `--speculative off`).
- Carga con tabla de n-gramas desde disco para reducir el uso de memoria residente.
- Soporte multilingüe: no disponible.
- Capacidades de agentes, tool calling, visión o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Ejecución local de un MoE de 35B en equipos con memoria unificada AMD Strix Halo: el tamaño de 18,3 GiB (sin tabla de n-gramas) permite cargar el modelo completo en memoria compartida de CPU/GPU integrada.
- Generación de código asistida por desfasado especulativo DFlash2: la cuantización está optimizada y evaluada con sesgo hacia código, por lo que se presta a autocompletado e industria de desarrollo en local.
- Procesado de documentos o contenido mixto prosa/código: la ponderación 62,5/37,5 del KL indica un rendimiento equilibrado entre ambos dominios.
- Integración en pipelines de desarrollo sin conexión a servicios en la nube, siempre que se disponga del runtime Goated en Linux o Windows.
- Evaluación comparativa de técnicas de cuantización para MoE: el repositorio publica métricas de KL frente a BF16 y contra Unsloth UD-Q4_K_XL para reproducir estudios de cuantización.
- Despliegue con control de memoria: la tabla de n-gramas separada permite cargar primero el modelo principal y leer la tabla desde disco, útil en entornos con presupuesto de VRAM limitado.
- Pruebas de decodificación especulativa en GPU integrada: el drafter DFlash2 de 0,24 GB está pensado para acelerar generación en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta divergencia KL frente al modelo BF16:

| Pesos | Tamaño (sin tabla de n-gramas) | KL ponderada (código 62,5 % / prosa 37,5 %) |
|---|---:|---:|
| Goated-Qw4-35B 4.48bpw (esta versión) | 18,3 GiB | 0,0298 |
| Unsloth UD-Q4_K_XL | 22,5 GiB | 0,0208 |

Menor es mejor. La versión Goated es un 18,7 % más pequeña que Unsloth UD-Q4_K_XL pero reduce ligeramente la fidelidad al BF16.

## Requisitos de hardware

- VRAM estimada: 19,6 GB para el archivo principal (18,3 GiB efectivos en memoria), más 11,5 GB en disco para la tabla de n-gramas IQ4_NL y 0,24 GB para el drafter DFlash2. Con memoria unificada AMD Strix Halo el cómputo total a reservar ronda los 20 GB.
- GPU recomendadas: diseñado específicamente para AMD Strix Halo; no indica compatibilidad con A100, H100, RTX 4090 u otras.
- Cabida en GPU de consumo: no disponible (no se especifican tamaños de VRAM en el README).
- Opciones de despliegue: solo el runtime propietario Goated (`doctorjei/goated-halo`, etiqueta `goated-0.3.20261228` o posterior), disponible en Linux y Windows. llama.cpp y Gufo estándar no pueden cargar estos pesos todavía.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Precisión | KL ponderada (vs BF16) | Runtime | Licencia |
|---|---:|---|---:|---|---|
| Goated-Qw4-35B 4.48bpw | 18,3 GiB | 4,48 bpw medio | 0,0298 | Goated (propietario) | Apache 2.0 |
| Unsloth UD-Q4_K_XL (Qwen4-35B-A3B) | 22,5 GiB | Q4 dinámico | 0,0208 | llama.cpp (estándar) | Apache 2.0 |
| Qwen4-35B-A3B BF16 (base) | ~41 GB | 16 bits | 0 | llama.cpp, vLLM, TGI, etc. | Apache 2.0 |

El criterio único de comparación publicado es la divergencia KL frente a BF16 y el tamaño en disco. Goated gana en compacidad; Unsloth gana en fidelidad y portabilidad.

## Limitaciones y advertencias

- Compatibilidad muy restringida: los pesos solo cargan con el runtime Goated, etiqueta `goated-0.3.20261228` o posterior. llama.cpp y Gufo stock fallarán al intentar cargarlos; el autor ha enviado pull requests a Gufo pero no están fusionados.
- Fidelidad cuantizada: la KL ponderada es un 43 % mayor que la de Unsloth UD-Q4_K_XL (0,0298 frente a 0,0208), lo que puede degradar tareas sensibles.
- Conjunto de evaluación reducido: la métrica KL se ha medido solo sobre ventanas de 8K tokens con una ponderación fija 62,5/37,5 código/prosa; no hay datos sobre otros idiomas, dominios o tareas exactas.
- Sin resultados de benchmarks estándar ni de capacidades agénticas o tool calling; cualquier uso en producción debe validarse localmente.
- La tabla de n-gramas IQ4_NL (11,5 GB) se lee desde disco; sin el archivo al lado del modelo el runtime puede degradar rendimiento o fallar.
- El modelo fue creado el 2026-12-28 y no tiene descargas ni likes registrados: no hay señales de comunidad ni validación independiente.
- Licencia Apache 2.0 para el modelo, pero el drafter DFlash2 tiene su propio NOTICE de atribución (mantenerlo junto a los pesos).
- Riesgo de alucinación, sesgos y adherencia multilingüe: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/doctorjei/Goated-Qw4-35B
- Runtime Goated: https://github.com/doctorjei/goated-halo
- Release del runtime: https://github.com/doctorjei/goated-halo/releases/tag/goated-0.3.20261228
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF con tokenizer usado como fuente de metadatos: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2 (GGUF): https://huggingface.co/gufo-org/Qwen4-35B-A3B-DFlash2-GGUF
- Drafter DFlash2 (original): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
