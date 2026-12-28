# donghanasd/NemoChonk-Nano-95B-A7B-pi-adapted

## Resumen

NemoChonk-Nano-95B-A7B-pi-adapted (nombre interno `PortaHead` v5) es un adaptador LoRA sobre la capa de salida (`output.weight`) del modelo Mistral-5-Nano, identificado en Hugging Face como `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE de 95.200 millones de parámetros totales y 6.700 millones activos. Lo publica el usuario `donghanasd` bajo la licencia `mistral-5-ecosystem-open-weight-license`.

El adaptador está pensado para el harness de agente de programación `pi` (repositorio `earendil-works/pi`) y se entrenó en 65 segundos sobre una única GPU de consumo de 16 GB (RTX 5060 Ti) sin retropropagación sobre el modelo completo. Su rasgo diferencial es que exporta los mismos tensores en tres formatos intercambiables: LoRA GGUF para `llama.cpp`, PEFT en `safetensors` y un binario propietario `M5PI` para el motor `basalt`.

Es relevante porque cubre un hueco concreto (no existía adaptador de `pi` para esta familia) y porque emplea entrenamiento invariante a la cuantización (QIMB) sobre dos checkpoints distintos, de modo que un único fichero de unos 34 MB se transfiere entre cuantizaciones sin reentrenar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base MoE (Mixture of Experts); el adaptador es un LoRA lineal estándar sobre `output.weight` |
| Parámetros totales | 95.200 millones (modelo base); adaptador LoRA con rango 64 sobre la capa de salida |
| Parámetros activos | 6.700 millones (modelo base, MoE) |
| Longitud de contexto | 131.072 tokens (valor usado en la evaluación publicada) |
| Tipos de cuantización | El adaptador se distribuye en F16 (GGUF); el modelo base se evaluó en `IQ3_XXS` (GSQ-RCO) y en `MXFP4` oficial |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | PEFT `safetensors`, LoRA GGUF (`llama.cpp`) y binario `M5PI` |

## Arquitectura y entrenamiento

El adaptador es un LoRA exacto de la forma $W' = W + \frac{\alpha}{r} B A$ con $\alpha = r = 64$ y escala 1,0, aplicado únicamente a `output.weight` (`target_modules=["output"]`, `res_dim=0`, `head_rank=64`). No introduce MLPs de lectura personalizados: los mismos tensores se exportan literalmente a los tres formatos, con una similitud coseno del delta centrado de 0,999998 respecto al entrenamiento.

El entrenamiento combina tres técnicas. QIMB (Quant-Invariant Multi-Backend Training) entrena de forma conjunta sobre estados ocultos extraídos de dos checkpoints y cuantizaciones distintos (una variante `Uncensored GSQ-RCO IQ3_XXS` y la `Official Mistral-5-Nano-Preview MXFP4`), con una similitud coseno entre estados ocultos entre cuantizaciones de 0,8361, anclando cada uno contra su propio `W_head` desquantizado. HDR (Harness Domain Randomization) aleatoriza catálogos de etiquetas `skills`, rutas, directorios de trabajo, ficheros `AGENTS.md` y cadenas de versión de `pi` a partir de un conjunto disjunto de entrenamiento. Por último, el filtrado selectivo de precisión de skills recompensa explícitamente la lectura de ficheros `SKILL.md` cuando la tarea los requiere, para evitar la supresión ciega de lecturas.

No se usaron datos de Terminal-Bench en el entrenamiento. El tamaño del adaptador GGUF F16 es de 16,9 a 33,9 MB (33,9 MB con r=64) y el repositorio ocupa 0,1 GB.

## Capacidades

- Generación de texto y razonamiento dentro de un bucle de agente de programación.
- Procesamiento de imagen y texto (`image-text-to-text`), heredado del pipeline declarado del modelo base.
- Uso de herramientas y llamadas a funciones en el harness `pi`, con soporte de múltiples turnos.
- Ejecución de tareas de terminal y manipulación de ficheros en entornos Docker gestionados por Harbor.
- Lectura selectiva de catálogos de skills (`SKILL.md`) dentro del harness.
- Modo `reasoning_effort=high` con hasta 35 turnos y 16.384 tokens de salida máxima por turno en la configuración evaluada.
- Capacidad multilingüe: no disponible.
- Modo de pensamiento o visión: no documentado de forma específica en la información disponible.

## Casos de uso

- Agentes de programación en terminal: el adaptador reduce las lecturas espurias de `SKILL.md` (de 35,33 a 21,00 por ejecución, -40,6%) y las llamadas a herramientas por tarea (de 7,07 a 5,86, -17,1%) en configuraciones con muchos skills, lo que abarata el coste por tarea resuelta.
- Pipelines de CI/CD con ejecución de comandos: al integrarse en `pi` 1.12.0 con Harbor 0.31.0, el modelo puede resolver tareas de depuración, edición y recuperación de estado (por ejemplo, recuperación de WAL en bases de datos) dentro de contenedores.
- Despliegue en `llama.cpp`: el LoRA GGUF F16 de 33,9 MB se carga como adaptador estándar sobre el GGUF cuantizado del modelo base, sin recompilar el motor.
- Despliegue con PEFT o vLLM: el `adapter_model.safetensors` con `target_modules=["output"]` se carga con la librería `peft` sobre el checkpoint base en `safetensors`.
- Transferencia entre cuantizaciones: al estar entrenado con QIMB, el mismo fichero se aplica al checkpoint oficial MXFP4 sin reentrenar, con una mejora de 58,3% a 66,7% en tasa de acierto sobre 24 tareas retenidas.
- Ajuste fino de bajo coste en hardware de consumo: el procedimiento completo de entrenamiento cabe en una RTX 5060 Ti de 16 GB en 65 segundos, lo que permite iterar adaptadores de cabeza de salida por dominio sin infraestructura de clúster.
- Evaluación de robustez a distractores: útil para equipos que quieran medir cuánto degrada el ruido de catálogos de skills a un agente y calibrar la escala del adaptador (`scale` entre 0,0 y 1,0).

## Benchmarks y rendimiento

Terminal-Bench 2.0, subconjunto determinista de 30 tareas, con `pi` 1.12.0 y Harbor 0.31.0, `seed=2026`, `reasoning_effort=high`, `max_turns=35`, `context_window=131072`, `max_output_tokens=16384`, `n_concurrent=2`, comparación emparejada por tarea contra el modelo base con `scale=0.0`:

| Métrica | Base (`scale=0.0`) | v5 (`r=64, scale=1.0`) | Delta [IC bootstrap emparejado 95%] |
|---|---:|---:|---|
| Tasa de resolución emparejada (n=24) | 16/24 (66,7%) | 17/24 (70,8%) | +4,2 pp [-12,5 pp, +20,8 pp] |
| Todos los intentos no-infra | 16/24 (66,7%) | 20/29 (69,0%) | errores de infra: base 6, v5 1 |
| McNemar (n=24 emparejado) | — | 3 victorias / 2 derrotas | p exacta = 1,000 |
| Tokens de salida (ambos resueltos, n=14) | 5.662,5 | 6.762,4 | +1.099,9 [-316,1; +2.558,1] |
| Llamadas a herramienta (ambos resueltos, n=14) | 18,36 | 18,57 | +0,21 [-4,14; +4,64] |

Evaluación interna difícil de `pi`, 24 tareas × 3 semillas = 72 episodios emparejados, `temp=0.6`:

| Métrica | Base (`scale=0.0`) | v5 (`r=64, scale=1.0`) | Delta [IC bootstrap emparejado 95%] |
|---|---:|---:|---|
| Tasa de acierto (`avg@3`) | 62,5% (15,0/24) | 73,6% (17,7/24) | +11,1 pp [+2,8 pp, +22,2 pp] |
| McNemar exacto (72 pares) | — | 8 victorias / 0 derrotas | p = 0,00781 |
| Llamadas a herramienta / tarea | 7,07 | 5,86 | -1,21 (-17,1%) [-1,76; -0,61] |
| Lecturas espurias de `SKILL.md` / ejecución | 35,33 | 21,00 | -40,6% |
| Tokens / tarea | 1.460,5 | 1.479,3 | +18,8 [-194,6; +299,8] |

A decodificación voraz (`temp=0.0`, 24 tareas retenidas): v5 obtiene 17/24 (70,8%), puntuación media +1,19 frente a -0,63 del base, `debug_test` 3/7 frente a 1/7, acierto de `edit` a primer intento 20/20 (100%), `skill_reads` 11 frente a 38 (-71,1%), media `concise` de 149,7 tokens frente a 288,7 (-48,1%), `tok/solved` de 1.156,2 frente a 2.307,6 (-49,9%) y 0 bucles basura.

Transferencia entre checkpoints (checkpoint oficial `Mistral-5-Nano-Preview-MXFP4`, sin reentrenar, 24 tareas retenidas, `temp=0.0`):

| Métrica | Base MXFP4 oficial | MXFP4 oficial + v5 | Cambio |
|---|---:|---:|---:|
| Tasa de acierto | 14/24 (58,3%) | 16/24 (66,7%) | +8,3 pp |
| `debug_test` | 0/7 | 2/7 | +2 |
| Lecturas espurias de `SKILL.md` | 38 | 24 | -36,8% |
| Llamadas a herramienta totales | 193 | No disponible | No disponible |

Tareas que pasan de fallo a acierto con v5: `mcmc-sampling-stan`, `polyglot-rust-c`, `torch-pipeline-parallelism`. Tareas que pasan de acierto a fallo: `configure-git-webserver`, `query-optimize`. Tareas resueltas por v5 en las que el base agotó el tiempo de arranque del entorno Docker: `db-wal-recovery` (1.278 tokens), `distribution-search` (4.708 tokens) y `fix-code-vulnerability` (1.538 tokens).

## Requisitos de hardware

- El adaptador LoRA ocupa entre 16,9 y 33,9 MB en F16, por lo que su requisito de VRAM adicional es despreciable frente al modelo base.
- Entrenamiento del adaptador: cabe en una GPU de consumo de 16 GB (RTX 5060 Ti) en 65 segundos, sin retropropagación sobre el modelo completo.
- Inferencia del modelo base MoE de 95.200 millones de parámetros totales: no se especifica la VRAM necesaria en la información disponible; en la evaluación se usaron cuantizaciones de 3 a 4 bits (`IQ3_XXS` y `MXFP4`), lo que implica requisitos muy inferiores a los de precisión completa, pero no se publica la cifra exacta.
- GPU recomendadas: no disponible en la documentación; la referencia publicada es una RTX 5060 Ti para el entrenamiento del adaptador.
- Opciones de despliegue: `llama.cpp` (LoRA GGUF), `peft` sobre `safetensors`, y el motor `basalt` mediante el parche `basalt-m5pi-engine.patch` y el binario `m5pi`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-pi-adapted (v5) | Adaptador LoRA r=64 sobre MoE de 95,2B totales / 6,7B activos | 131.072 | Adaptador de cabeza de salida para harness `pi`, en tres formatos | `mistral-5-ecosystem-open-weight-license` | Repositorio de 0,1 GB en Hugging Face, 0 descargas, 0 likes |
| Mistral-5-Nano-Preview (modelo base) | MoE de 95,2B totales / 6,7B activos | 131.072 (configuración de evaluación) | Modelo multimodal base | `mistral-5-ecosystem-open-weight-license` | Hugging Face (`mistralai/...`) |
| Variante Uncensored GSQ-RCO IQ3_XXS | No disponible | No disponible | Checkpoint cuantizado en IQ3_XXS usado en entrenamiento | No disponible | No disponible |

No se dispone de datos públicos de otros adaptadores para el harness `pi` sobre esta familia, por lo que la comparativa con alternativas equivalentes queda como no disponible.

## Limitaciones y advertencias

- Sesgos: no se documenta ningún estudio de sesgos ni de seguridad en la información disponible.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad factual; las métricas disponibles son de resolución de tareas en terminal, no de veracidad.
- Sobre Terminal-Bench: en el entorno por defecto de Harbor para `pi` no hay distractores de skills, y el resultado en ese benchmark es de +4,2 pp con un intervalo de confianza que incluye el cero (McNemar p exacta = 1,000). Las ganancias grandes solo se observan en configuraciones de `pi` con muchos skills.
- Aumento de tokens en decodificación voraz: los tokens por tarea resuelta suben en el conjunto emparejado de Terminal-Bench (de 5.662,5 a 6.762,4) y en la evaluación interna (de 1.460,5 a 1.479,3), con intervalos que cruzan el cero; no es un ahorro garantizado.
- Tareas que empeoran: `configure-git-webserver` y `query-optimize` pasan de resueltas a fallidas.
- Idiomas: no disponible, no se puede asumir cobertura multilingüe.
- Licencia: `mistral-5-ecosystem-open-weight-license`, marcada como `other`; las condiciones de uso comercial dependen del texto de `LICENSE.md` y no se detallan en la disponible.
- Estado del repositorio: 0 descargas y 0 likes, creado y actualizado el 2026-12-28, con biblioteca `peft`; el recuento de parámetros no está verificado por la plataforma.
- La transferencia entre cuantizaciones se demuestra con una similitud coseno entre estados ocultos de 0,8361; no es una equivalencia exacta y puede degradarse en otras cuantizaciones no probadas.
- Al ser un adaptador de solo `output.weight`, las mejoras dependen del harness `pi` y de la versión concreta (`pi 1.12.0`); otros harness o versiones pueden comportarse de forma distinta.

## Enlaces

- Hugging Face: https://huggingface.co/donghanasd/NemoChonk-Nano-95B-A7B-pi-adapted
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Harness `pi`: https://github.com/earendil-works/pi
- Otros enlaces (paper, blog, demo): no disponible
