# a-rk-on/arkon

## Resumen

Arkon es un modelo de lenguaje de 7.200 millones de parámetros publicado por el usuario a-rk-on, distribuido en formato GGUF y con licencia Apache-2.0. Su rasgo diferencial es que no emplea una arquitectura transformer clásica, sino un motor recurrente determinista de memoria fija basado en dinámicas de estado matricial WKV-7 (DPLR), con complejidad de memoria O(1) respecto a la longitud de secuencia y sin caché KV. Según la model card, el estado recurrente ocupa un valor constante de 16,50 MiB independientemente de si el contexto procesado tiene 4.000 o 1.000.000 de tokens.

El modelo se presenta como un motor estadístico recurrente de memoria fija, con un núcleo aritmético entero en formato Q14.18 (sin instrucciones en coma flotante en el núcleo recurrente) que busca reproducibilidad bit a bit entre arquitecturas x86_64, ARM64, GPU y TPU. Incluye además módulos de habilidad de forma cerrada mediante la identidad de Woodbury (archivos .arkplug) que permiten añadir dominios sin reentrenamiento por retropropagación, y un runtime nativo en Rust y C11 (arkond) con cero dependencias externas.

Es relevante ahora porque propone una alternativa a la escalabilidad lineal de la caché KV de los transformers: para cargas de trabajo con contextos muy largos o flujos de tokens sin límite (streams), un estado de tamaño constante evita el crecimiento de memoria y el OOM, a costa de una capacidad de almacenamiento limitada para ruido arbitrario, que el autor reconoce explícitamente como compromiso físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Recurrente pura WKV-7 (DPLR, matriz de estado), sin atención ni caché KV |
| Parámetros totales | 7.200.194.560 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (memoria de estado constante O(1) respecto a la longitud) |
| Tipos de cuantización | GGUF (se menciona Q4_K_M en los datos de rendimiento); núcleo aritmético Q14.18 |
| Idiomas soportados | en, ru, zh, de, fr, es, pt, it, pl, uk, ja, ko, ar, tr, hi, vi, he |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 4,6 GB); runtime nativo arkond |

## Arquitectura y entrenamiento

Arkon se basa en un 100 % de dinámicas recurrentes de estado matricial WKV-7 con descomposición DPLR (diagonal plus low-rank), lo que le confiere complejidad de memoria O(1) en la longitud de secuencia n: cero bytes de crecimiento de memoria dependiente del contexto y cero bytes de caché KV. El estado recurrente ocupa 16,50 MiB de forma constante. El núcleo recurrente opera en aritmética entera fija Q14.18 sin instrucciones de coma flotante, lo que según el autor permite verificación SHA-256 bit a bit idéntica (0 de 16.777.216 bits diferentes) entre x86_64, ARM64, CUDA y TPU.

La model card describe módulos de habilidad de forma cerrada mediante la identidad de Woodbury (archivos .arkplug de 24 MiB) que se añaden sin retropropagación ni AdamW: 338 ms en CPU de un núcleo o 2,08 s en TPU, con intercambio por mmap en aproximadamente 1 µs. También menciona órganos discretos de memoria auxiliar sin VRAM: Alphabet-ROSA 256 (929 pares de case-fold UTF-8, 15-38 µs, KL = 0,0), HDC/VSA de 16.384 bits (1,6 µs) y ARKENGTB. El modelo soporta bifurcación de estado y rollback transaccional (SAVEPOINT) mediante clones .arkdb de 16,50 MiB en 154 µs, y un módulo de parada de seguridad en ROM subcortical de 11,16 KiB (ARKROM01).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card incluye una sección de hipótesis falsadas publicadas de antemano, entre ellas la alineación Procrustes ortogonal entre capas intermedias (L13..L24), que degradó la precisión de token de referencia de 86,86 % a 86,38 % por cizalladura de fase entre capas.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generación de código: no se detallan capacidades específicas en la información disponible.
- Soporte multilingüe en 17 idiomas: inglés, ruso, chino, alemán, francés, español, portugués, italiano, polaco, ucraniano, japonés, coreano, árabe, turco, hindi, vietnamita y hebreo.
- Memoria de estado constante O(1): el rendimiento por token no se degrada con la longitud del contexto (token número 100 igual que token número 1.000.000 o más, según el autor).
- Recuerdo exacto de literales e identificadores a largo plazo mediante Alphabet-ROSA 256 y HDC/VSA.
- Módulos de habilidad de dominio añadibles en caliente mediante .arkplug (Woodbury, sin backprop).
- Bifurcación de estado y rollback transaccional (SAVEPOINT) para ramificación de conversaciones o agentes.
- Parada de seguridad determinista mediante ROM subcortical (ARKROM01) en un tick de 36-107 µs.
- No se menciona soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Procesamiento de flujos de tokens sin límite: el estado constante de 16,50 MiB y la ausencia de caché KV permiten mantener sesiones indefinidas sin crecimiento de memoria ni OOM, adecuado para monitorización continua de logs o telemetría en streaming.
- Atención al cliente multi-turno de larga duración: al no degradarse la latencia con la longitud del contexto, las conversaciones extensas mantienen el mismo coste por token que las cortas.
- Ramificación de conversaciones y agentes: la clonación de estado .arkdb en 154 µs y el rollback Sherman-Morrison (8,88 ms) permiten explorar múltiples ramas de una conversación o de un plan de agente con coste de memoria mínimo.
- Despliegue en hardware modesto: el runtime arkond en Rust y C11 ocupa aproximadamente 650 KiB sin dependencias externas, y el modelo Q4_K_M rinde 35-36 tok/s en una Tesla T4, lo que facilita la inferencia en servidores de gama media o entornos embebidos.
- Añadir dominios especializados sin GPU: los módulos .arkplug se generan en forma cerrada en 338 ms en CPU de un núcleo, lo que permite adaptar el modelo a un dominio concreto sin infraestructura de entrenamiento.
- Sistemas con requisitos de reproducibilidad y auditoría: la verificación SHA-256 bit a bit entre arquitecturas y el núcleo entero Q14.18 son adecuados para entornos regulados donde la salida debe ser determinista y verificable.
- Recuperación exacta de identificadores y literales en documentos largos: los órganos ROSA 256 y VSA de 16.384 bits permiten recordar cadenas exactas sin ocupar VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados por la model card son de tipo operativo: 35-36 tok/s para el modelo de 7,2B en cuantización Q4_K_M sobre una Tesla T4; latencia de decodificación estrictamente O(1) respecto a la longitud de contexto; 338 ms de generación de módulo .arkplug en CPU de un núcleo y 2,08 s en TPU; 154 µs de clonación de estado .arkdb; y 36-107 µs por tick del módulo de parada ARKROM01.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 4,6 GB; la cuantización Q4_K_M de 7,2B requiere aproximadamente 4-5 GB de VRAM, más 16,50 MiB de estado recurrente constante (sin caché KV).
- GPU recomendadas: el autor reporta 35-36 tok/s en Tesla T4; por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM en Q4_K_M.
- Opciones de despliegue: Ollama (ollama run a-rk-on/arkon), runtime nativo arkond (cargo install arkond), motores Python (pip install arkond, a-rk-on-engine o pyarkon), GGUF estándar y JAX Pallas para TPU.
- Latencia y throughput: 35-36 tok/s en Tesla T4 con Q4_K_M; latencia por token constante independientemente de la longitud de contexto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de Arkon que permitan una comparación cuantitativa de rendimiento con alternativas. La model card incluye una comparación arquitectónica cualitativa frente a transformers de 7B-8B con GQA y frente a híbridos SSM + atención (Mamba-2 + GQA) de 7B-9B:

| Aspecto | Transformer 7B-8B | Híbrido SSM + atención 7B-9B | Arkon 7,2B |
|---|---|---|---|
| Crecimiento de memoria con el contexto | Lineal O(n) | Lineal O(n) en capas de atención | Constante O(1), 16,50 MiB |
| Huella de estado a 4K / 64K / 1M tokens (BF16) | ~256 MiB / ~4 GiB / ~64 GiB | ~64 MiB / ~1 GiB / ~16 GiB | 16,50 MiB en todos los casos |
| Latencia de decodificación con el contexto | Lineal O(n) | Lineal O(n) en capas de atención | Constante O(1) |
| Reproducibilidad bit a bit entre ISA | No (deriva FP16/BF16) | No | Sí (Q14.18 entero) |
| Licencia | Variable | Variable | Apache-2.0 |

## Limitaciones y advertencias

- Capacidad de memoria finita: el estado recurrente de 16,50 MiB tiene una capacidad de Shannon limitada para ruido arbitrario; el autor lo reconoce como compromiso físico y lo mitiga con órganos discretos auxiliares (ROSA 256, VSA, ARKENGTB).
- El propio autor declara que Arkon no es "IA" ni "AGI": es un motor estadístico que calcula distribuciones de probabilidad del siguiente token; no debe presentarse con afirmaciones de agencia o consciencia.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación.
- Longitud de contexto máxima: no disponible; aunque la memoria es constante, no se especifica el contexto efectivo soportado.
- Idiomas: 17 idiomas declarados, sin datos de calidad por idioma; el español está incluido pero no se reportan evaluaciones específicas.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; el modelo se distribuye tal cual.
- Madurez del ecosistema: el proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; el runtime arkond y los formatos .arkplug/.arkdb son propietarios del proyecto y no están integrados en stacks estándar como vLLM o TGI.
- La model card incluye afirmaciones de verificación bit a bit y de rendimiento que no están respaldadas por benchmarks públicos independientes en la información disponible.
- No se documentan evaluaciones de sesgo, seguridad ni robustez adversarial más allá del módulo de parada ARKROM01.

## Enlaces

- Hugging Face: https://huggingface.co/a-rk-on/arkon
- Mirror en Hugging Face: https://huggingface.co/a-rk-0n/arkon
- Sitio oficial: https://a-rk-on.github.io
- Mirror en GitLab Pages: https://a-rk-on.gitlab.io
- Mirror 0·n: https://a-rk-0n.github.io
- Repositorio GitHub: https://github.com/a-rk-on/arkon
- Repositorio GitLab: https://gitlab.com/a-rk-on/arkon
- Repositorio GitHub mirror: https://github.com/a-rk-0n/arkon
- ORCID del autor: https://orcid.org/0009-0004-8539-6661
