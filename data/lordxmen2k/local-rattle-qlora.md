# LordXmen2k/local-rattle-qlora

## Resumen

Local Rattle QLoRA es un conjunto de adaptadores LoRA (en formato PEFT y también como LoRA GGUF para llama.cpp) que adaptan el modelo Qwen2.5-Coder-7B-Instruct para generar código en Rattle, un lenguaje de programación con tipos dependientes, sintaxis tipo Rust, contratos formales `requires`/`ensures` mediante AnTT y pruebas alojadas en el directorio `proofs/`. Lo desarrolla Gerald Enrique Nelson Mc Kenzie (LordXmen2k, Tico Internet LLC) con entrenamiento local sobre una única RTX 4070 SUPER de 12 GiB.

El proyecto resuelve un problema acotado pero relevante: los modelos generales de código no dominan el dialecto ni el sistema de contratos de Rattle, y el autor demuestra con un control sin LoRA que todas las mejoras provienen del adaptador. El modelo base Qwen2.5-Coder-7B-Instruct aporta una ventana de contexto de 32 768 tokens y soporte conversacional; el adaptador añade la generación de programas, contratos y pruebas verificables con el compilador real.

La versión promocionada (v10) alcanza 56/56 en el benchmark de retención de 56 tareas con un bucle de reparación guiado por el compilador, frente a 46/56 del control sin adaptador. Es la primera versión con 100 % en la suite principal, aunque en la suite de fiabilidad local de 20 tareas el control base obtiene 10/20 y v10 obtiene 20/20.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre Qwen2.5-Coder-7B-Instruct (transformer decoder-only; detalles internos del adaptador no disponibles) |
| Parametros totales | No disponible (tamaño del adaptador no publicado; se indica que no debe inferirse del recuento de parámetros de la plataforma) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (configuración de evaluación con `num_ctx` 32768) |
| Tipos de cuantizacion | QLoRA en entrenamiento; LoRA GGUF para llama.cpp; cuantizaciones GGUF del base no especificadas |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only conversacional de 7 mil millones de parámetros. El entrenamiento se realizó en local con QLoRA sobre una RTX 4070 SUPER de 12 GiB, sin GPU alquilada. La model card documenta 13 iteraciones (v1 a v13) con distintas recetas: continuación de código en bruto (v1), SFT conversacional con pérdida enmascarada en la respuesta (v2), turnos sintéticos de dialecto y reparación (v3), tareas dirigidas y repetición de fallos anteriores como turnos de reparación (v5, v9, v10), proyectos multi-archivo (v11 a v13).

La evaluación se ejecuta construyendo cada respuesta dentro del paquete Bazel real de Rattle y ejecutando el binario en las tareas de programa. Se emplea un bucle de reparación con feedback del compilador de 3 a 4 intentos, temperatura 0, semilla 0 y `num_predict` 1800. La versión promocionada es v10, que combina el conjunto de v9 con 13 tareas dirigidas adicionales, los fallos de v9 como turnos de reparación y sobremuestreo de pruebas. v11, v12 y v13 obtuvieron 56/56 pero no se promocionaron por la regla de promoción multi-suite (no empeorar en ninguna suite), ya que en la suite local de fiabilidad v11 y v13 bajaron a 19/20.

## Capacidades

- Generación de código en Rattle con contratos AnTT (`requires`/`ensures`).
- Generación de pruebas formales en el directorio `proofs/`.
- Implementación de contratos (`impl_contract`) y programas completos en el dialecto (`dialect_program`).
- Corrección de errores de compilación a partir de feedback del compilador (`error_fix`), con hasta 3-4 intentos de reparación.
- Generación conversacional multi-turno sobre el modelo base Qwen2.5-Coder-7B-Instruct.
- Procesamiento de tareas multi-archivo dentro de un espacio de trabajo persistente con bucle editar → compilar/ejecutar → feedback (tier de agente repo-scale).
- Capacidades de razonamiento y generación de código heredadas del modelo base, no verificadas específicamente por el autor.
- Idiomas: inglés.

## Casos de uso

- Generación de implementaciones con contratos formales: el modelo recibe la firma y el contrato `requires`/`ensures` y produce el cuerpo de la función; el bucle de reparación con feedback del compilador permite iterar hasta que compila y cumple el contrato, como en las 16/16 tareas `impl_contract` de la suite.
- Producción de pruebas verificables: dado un contrato, el modelo genera los archivos en `proofs/`; la suite de retención incluye 6 tareas `proof_gap` y v10 las resuelve todas (6/6).
- Corrección automática de código Rattle: integrado en un pipeline que compile, capture errores y vuelva a pasar el error como turno de reparación; el modelo resuelve 6/6 tareas `error_fix` y las 55/56 tareas restantes a la primera.
- Copiloto de desarrollo para proyectos multi-archivo: el tier repo-scale (crates con 2-3 archivos, workspace persistente) muestra que el modelo puede editar y compilar en bucle, aunque v10 solo pasa 2/5 frente a 4/5 del control base; es útil como asistente en tareas de una sola función o contrato.
- Generación de programas completos en el dialecto: 28/28 tareas `dialect_program` resueltas por v10, lo que lo hace apto para traducir especificaciones a código Rattle que compila y ejecuta en el paquete Bazel.
- Evaluación y benchmarking de sintetizadores de código: el repositorio incluye harness, tareas y registros de evaluación, de modo que el modelo y el conjunto de datos sirven para comparar técnicas de LoRA en verificación formal.
- Despliegue local en una RTX 4070 SUPER: el autor entrenó y evaluó en 12 GiB, por lo que el modelo es apto para equipos de desarrollo sin GPU de centro de datos.

## Benchmarks y rendimiento

Benchmark de retención de 56 tareas (16 `impl_contract`, 28 `dialect_program`, 6 `proof_gap`, 6 `error_fix`), temperatura 0, semilla 0, `num_predict` 1800, `num_ctx` 32768, bucle de reparación con feedback del compilador.

| Ejecución | Receta | Puntuación | Primer intento | Impl | Dialecto | Pruebas | Fix |
|---|---|---|---|---|---|---|---|
| Base vía Ollama | `qwen2.5-coder:7b` + docs + reparación | 46/56 (82,1 %) | 44/56 | 15/16 | 23/28 | 2/6 | 6/6 |
| Control llama-server | GGUF base, sin LoRA | 46/56 (82,1 %) | 44/56 | 15/16 | 23/28 | 2/6 | 6/6 |
| v1 | continuación de código en bruto | 36/56 | 32/56 | 13/16 | 17/28 | 0/6 | 6/6 |
| v2 | primer SFT conversacional | 47/56 | 47/56 | 16/16 | 20/28 | 5/6 | 6/6 |
| v3 | dialecto sintético + reparaciones | 54/56 | 52/56 | 16/16 | 26/28 | 6/6 | 6/6 |
| v5 | mejor versión previa | 55/56 (98,2 %) | 54/56 | 16/16 | 27/28 | 6/6 | 6/6 |
| v9 | +42 tareas frescas | 55/56 | 52/56 | 16/16 | 28/28 | 5/6 | 6/6 |
| **v10** | **campeón promocionado** | **56/56 (100 %)** | **55/56** | **16/16** | **28/28** | **6/6** | **6/6** |
| v11 | candidato archivado | 56/56 (100 %) | 56/56 | 16/16 | 28/28 | 6/6 | 6/6 |
| v12 | candidato archivado | 56/56 (100 %) | 54/56 | 16/16 | 28/28 | 6/6 | 6/6 |
| v13 | candidato archivado | 56/56 (100 %) | 54/56 | 16/16 | 28/28 | 6/6 | 6/6 |

Suite local de fiabilidad de 20 tareas (no publicada; solo puntuaciones agregadas):

| Ejecución | Resultado | Primer intento |
|---|---|---|
| Control sin LoRA | 10/20 | no disponible |
| v5 | 8/20 | no disponible |
| v9 | 17/20 | no disponible |
| v10 | 20/20 | 20/20 |
| v11 | 19/20 | 19/20 |
| v12 | 20/20 | 20/20 |
| v13 | 19/20 | 19/20 |

Tier de agente a escala de repositorio (5 crates multi-archivo, 2-3 archivos por crate, hasta 4 intentos): el control base pasa 4/5 (primer intento 4); v10 pasa 2/5 (primer intento 2); v11, v12 y v13 pasan 3/5 (primer intento 3). Todos fallan `repo_checked_ops`; v10 falla también `repo_lru_cache` y `repo_meeting_slots`.

Tier de construcción multi-ronda (4 proyectos × 4 hitos = 16 hitos): el control base sin LoRA, v10, v12 y v13 pasan 0/16 hitos (la model card se corta en ese punto; no se reportan más datos).

## Requisitos de hardware

- El autor entrenó y evaluó con una RTX 4070 SUPER de 12 GiB; el adaptador QLoRA y el base cuantizado caben en ese presupuesto.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización GGUF del base (no publicada). El tamaño del repositorio es de 10,0 GB.
- GPU recomendadas: no disponibles de forma específica; por el tamaño del modelo base (7B), son aplicables GPU de 12-16 GiB o superiores (RTX 4070 SUPER, RTX 4090, A10, L4), pero el autor solo confirma la RTX 4070 SUPER.
- Opciones de despliegue documentadas: llama.cpp / llama-server con LoRA GGUF, Ollama (para el base) y PEFT para cargar el adaptador sobre el base.
- Latencia y throughput: no disponibles; la evaluación usó `num_predict` 1800, `num_ctx` 32768, temperatura 0 y bucles de reparación de 3-4 intentos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark 56 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| local-rattle-qlora (v10) | Adaptador sobre Qwen2.5-Coder-7B-Instruct | 32 768 | 56/56 (100 %) | Apache-2.0 | Hugging Face (repo propio) |
| Qwen2.5-Coder-7B-Instruct sin adaptador | 7B | 32 768 | 46/56 (82,1 %) | Apache-2.0 | Hugging Face |
| `qwen2.5-coder:7b` vía Ollama | 7B | 32 768 (según configuración de evaluación) | 46/56 (82,1 %) | Apache-2.0 | Ollama |
| Otros adaptadores LoRA de dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

El control sin LoRA y la ejecución de Ollama son idénticos tarea a tarea, por lo que la diferencia de 10 tareas en el benchmark de 56 (y de 10/20 a 20/20 en la suite local) se atribuye íntegramente al adaptador.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar Qwen2.5-Coder-7B-Instruct como base.
- El dominio está restringido a Rattle, AnTT y el paquete Bazel del lenguaje; fuera de ese contexto el adaptador no aporta ventajas demostradas.
- Solo inglés como idioma soportado.
- Riesgo de alucinación no cuantificado; los fallos documentados en el tier de agente (construcción de structs con campos privados, dirección de orden incorrecta en LRU, clave en lugar de valor) indican errores semánticos en razonamiento multi-archivo.
- Regresión en tareas repo-scale: v10 pasa 2/5 frente a 4/5 del control base, por lo que para proyectos multi-archivo el adaptador empeora respecto al base.
- En el tier de construcción multi-ronda (16 hitos) tanto el base como los adaptadores puntúan 0/16: no es adecuado para proyectos incrementales largos.
- Los candidatos v11, v12 y v13 no se promocionaron por la regla multi-suite; los resultados de la suite local de 20 tareas no son reproducibles públicamente.
- La lisencia Apache-2.0 cubre el adaptador (© 2026 Tico Internet LLC); el uso comercial está permitido, pero conviene revisar la atribución.
- 0 descargas y 0 likes en el momento de la consulta; repo creado el 22 de diciembre de 2026, actualizado el 24 de diciembre de 2026.
- El recuento de parámetros sin verificar no debe usarse para estimar tamaño de pesos ni VRAM; el tamaño del repo (10 GB) incluye los LoRA GGUF y los safetensors del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LordXmen2k/local-rattle-qlora
- Repositorio GitHub (código, harness, tareas y documentación): https://github.com/lordxmen2k/local-rattle-qlora
- Datasets y registros de evaluación: https://huggingface.co/datasets/LordXmen2k/local-rattle-qlora-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
