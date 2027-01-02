# Kawlyn/qwen3-14b-dflash2-q4_k_m-loom

## Resumen

Kawlyn/qwen3-14b-dflash2-q4_k_m-loom es un paquete compilado de HRX Loom v0.3.0 que combina los pesos cuantizados Q4_K_M de Qwen3-14B con un modelo borrador DFlash2 para decodificación especulativa de profundidad 3. Lo publica el usuario Kawlyn sobre el modelo base Qwen/Qwen3-14B de Alibaba y esta orientado a GPU AMD de consumo de las generaciones RDNA3 y RDNA4, con verificación en RX 9070 XT (16 GB), Legion Go Z1 Extreme y Radeon 780M.

El paquete resuelve la baja velocidad de decodificación autoregresiva de un modelo denso de 14B en hardware gráfico de consumo mediante decodificación especulativa: el borrador DFlash2 propone varios tokens por paso y el modelo base los verifica en paralelo. Según la model card, en RX 9070 XT se alcanzan 115,3 tok/s en código frente a 62,8 tok/s del modelo denso sin borrador (1,84x). El repositorio ocupa 10,1 GB e incluye tanto los pesos base como los del borrador.

No se trata de un modelo nuevo: es una distribución de inferencia optimizada y empaquetada para el runtime hrx-loom (compatible con lemonade-serve), con un parche para kernels en gfx1103. Su relevancia es práctica para quien despliega Qwen3-14B en GPU AMD sin soporte nativo de decodificación especulativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B: L=40, H=5120, 40 cabezas / 8 KV) más borrador DFlash2 de profundidad 3 |
| Parámetros totales | 1.875.055.872 (metadatos del Hub); 14B nominales para el modelo base |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en el preset `chat` del build de 15,92 GiB; contexto máximo del modelo base no especificado en la información disponible |
| Tipos de cuantización | Q4_K_M (base y borrador), runtime en FP16 (Loom FP16) |
| Idiomas soportados | no disponibles en los metadatos del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (bundle hrx-loom; integra Qwen3-14B-Q4_K_M.gguf y qwen3-14b-dflash2-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El componente principal es Qwen3-14B, un transformer denso de 40 capas, dimensión oculta 5120 y 40 cabezas de atención con 8 cabezas KV, cuantizado a Q4_K_M. El segundo componente es un borrador DFlash2 de profundidad 3 (drafter) proporcionado por oneiron-dev/Qwen3-14B-DFlash2-GGUF, también en Q4_K_M, que se emplea en decodificación especulativa: propone hasta tres tokens por paso y Qwen3-14B los valida en una sola pasada, reduciendo el número de evaluaciones del modelo grande.

El bundle no aporta detalles de entrenamiento propios (datos, número de tokens, fases de RLHF/DPO, composición del dataset): esos datos corresponden a Qwen3-14B y no están en la información proporcionada. La innovación técnica relevante está en el runtime: HRX Loom v0.3.0 con soporte de decodificación especulativa, y un parche para RDNA3 (gfx1103) que redirige los lanzamientos matvec `k=17408 t16_q8_r32` (AMDGPU/052, 207 VGPRs) a kernels `t8_q8` y elimina dos definiciones `t16_q8_r32` sin uso en `program/llm.loom`, igual que el commit 1bdef83 de Qwen3-14B stock. El build necesita 5,6 GiB de espacio de trabajo para el borrador además de 9,4 GiB de pesos y 0,7 GiB de KV.

## Capacidades

- Generación de texto conversacional en modo instruct, con razonamiento interno mediante etiquetas think (la model card reporta 0 filtraciones de think en la evaluación de usabilidad).
- Generación de código y ensayos, con benchmarks de decodificación diferenciados por tipo de contenido.
- Soporte de JSON y llamadas a herramientas (tool calling): 8/8 en la evaluación de herramientas/JSON reportada.
- Seguimiento de instrucciones (IFEval): 10/10 en la evaluación reportada.
- Razonamiento multietapa y agentes: no documentado específicamente para este bundle.
- Capacidades multilingües: no disponibles en los metadatos del repositorio.
- Aceleración de decodificación especulativa integrada (DFlash2, profundidad 3) como capacidad de rendimiento del paquete.
- Despliegue compatible con Lemonade Server (`lemonade pull Kawlyn/qwen3-14b-dflash2-q4_k_m-loom`) y endpoints compatibles.

## Casos de uso

- Asistente de código en estación de trabajo con GPU AMD RDNA4: con 115,3 tok/s en código en RX 9070 XT, el modelo resulta viable para autocompletar y editar código en el IDE, donde la latencia de decodificación es el cuello de botella.
- Chat conversacional local en portátil con GPU integrada: en Radeon 780M se obtienen 7,9 tok/s en código y 5,8 tok/s en ensayo, suficiente para asistencia interactiva de un turno a otro con el límite de contexto de 4.096 tokens.
- Despliegue en dispositivos portátiles gaming/PC de mano: verificado en Legion Go Z1 Extreme con 19,4 tok/s en código y carga de 2,49 s, utilizable para asistentes integrados en el dispositivo.
- Extracción estructurada y llamadas a herramientas en servicios internos: el modelo cumple 8/8 en tool calling/JSON, por lo que puede alimentar pipelines de extracción de datos con salida JSON validada.
- Servidor de inferencia con Lemonade Server en red local: el paquete se instala con `lemonade pull` y expone endpoints compatibles, lo apropiado para un equipo pequeño con varias consultas concurrentes sobre un solo RX 9070 XT.
- Evaluación de decodificación especulativa en GPU AMD: el repositorio incluye métricas comparativas (prefill, TTFT, throughput) y resultados de usabilidad, útil como punto de partida reproducible para probar DFlash2 frente al modelo denso stock.
- Despliegues en entornos sin soporte CUDA: al estar optimizado para kernels gfx1201 y gfx1103, cubre escenarios donde las alternativas orientadas a NVIDIA no están disponibles.

## Benchmarks y rendimiento

| Plataforma | Métrica | Resultado |
|---|---|---|
| RX 9070 XT (RDNA4, 16 GB, gfx1201) | Código | 115,3 tok/s (vs 62,8 stock, x1,84) |
| RX 9070 XT | Ensayo | 77,8 tok/s (vs 62,8 stock, +83,6%) |
| RX 9070 XT | Prefill 1K | 3.459 tok/s |
| RX 9070 XT | TTFT | 37,6 ms |
| RX 9070 XT | Carga del modelo | 2,54 s |
| RX 9070 XT | Usabilidad | 18/18 (8/8 JSON/Tools, 10/10 IFEval, 0 think leaks) |
| Legion Go Z1 Extreme (RDNA3, gfx1103, 12 GB GTT) | Código | 19,4 tok/s (vs 11,1 stock, x1,75) |
| Legion Go Z1 Extreme | Ensayo | 13,9 tok/s (+74,8%) |
| Legion Go Z1 Extreme | Prefill 1K | 274,2 tok/s |
| Legion Go Z1 Extreme | Carga | 2,49 s |
| Legion Go Z1 Extreme | Usabilidad | 18/18 |
| Radeon 780M (RDNA3, gfx1103) | Código | 7,9 tok/s (vs 3,8 stock, x2,08) |
| Radeon 780M | Ensayo | 5,8 tok/s (+107,9%) |
| Radeon 780M | Prefill 1K | 247,7 tok/s |
| Radeon 780M | Carga | 2,66 s |
| Radeon 780M | Usabilidad | 18/18 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card enlaza un informe interactivo de benchmarks en https://lemoncream.paniclab.org/head-to-head/.

## Requisitos de hardware

- VRAM: el build ocupa 9,4 GiB de pesos más 5,6 GiB de espacio de trabajo del borrador y 0,7 GiB de KV, para un total de 15,92 GiB en el build por defecto con contexto de 4.096 tokens.
- No cabe en tarjetas de 8 GB (la model card cita explícitamente RX 9060 XT como incompatible).
- GPU recomendadas verificadas: RX 9070 XT (16 GB, RDNA4) y Radeon 780M (iGPU, RDNA3); también probado en Legion Go Z1 Extreme (gfx1103) con 12 GB de memoria GTT.
- No hay datos de RTX 4090, A100 ni H100: el bundle está optimizado para AMD (gfx1201, gfx1103) y no es una opción para CUDA en la información disponible.
- Despliegue: Lemonade Server con `lemonade pull Kawlyn/qwen3-14b-dflash2-q4_k_m-loom`; el formato GGUF podría abrir la puerta a llama.cpp, pero la model card solo documenta el runtime hrx-loom y Lemonade.
- Latencia y rendimiento: según tabla anterior; TTFT de 37,6 ms y 3.459 tok/s de prefill 1K en RX 9070 XT; 274,2 y 247,7 tok/s de prefill 1K en Legion Go Z1E y Radeon 780M respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kawlyn/qwen3-14b-dflash2-q4_k_m-loom | 14B denso + borrador DFlash2 | 4.096 tokens (preset chat) | 115,3 tok/s código en RX 9070 XT; 7,9 tok/s en 780M | Apache 2.0 | Hub HF, runtime hrx-loom |
| ggml-org/Qwen3-14B-GGUF (stock denso) | 14B denso | no especificado | 62,8 tok/s código en RX 9070 XT (referencia de la model card) | Apache 2.0 | Hub HF, llama.cpp/GGUF |
| oneiron-dev/Qwen3-14B-DFlash2-GGUF (borrador) | Borrador DFlash2 | no especificado | Solo borrador; no es modelo de inferencia completo | no disponible | Hub HF, GGUF |
| Qwen/Qwen3-14B (base original) | 14B denso | no especificado | Base de ambos; pesos sin cuantizar | Apache 2.0 | Hub HF |

No se dispone de comparaciones con otros modelos de 14B no basados en Qwen3 en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: los metadatos no enumeran sesgos concretos; al derivar de Qwen3-14B hereda los sesgos y errores del modelo base.
- Riesgo de alucinación: no se reportan métricas de alucinación; la model card reporta 10/10 en IFEval, pero IFEval no mide factualidad.
- Contexto limitado a 4.096 tokens en el preset `chat`: el build por defecto reserva 5,6 GiB para el borrador y solo deja 0,7 GiB para KV, por lo que ventanas más largas requieren reconstruir o ajustar el build.
- No cabe en GPU de 8 GB: cualquier tarjeta con menos de 16 GB de memoria gráfica no puede ejecutar el build predeterminado.
- Restricción de plataforma: los kernels y parches están dirigidos a AMD gfx1103 y gfx1201; no hay soporte documentado para CUDA ni para otras arquitecturas.
- Licencia Apache 2.0: sin restricciones de uso comercial conocidas, pero conviene verificar los términos del modelo base Qwen3-14B antes de producción.
- Dependencia de un runtime poco extendido: hrx-loom v0.3.0 no tiene el mismo ecosistema que llama.cpp o vLLM; la compatibilidad con herramientas estándar no está documentada.
- Riesgo de reproducibilidad: los datos de rendimiento proceden de la model card y de un informe enlazado, sin resultados de benchmarks estándar publicados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Kawlyn/qwen3-14b-dflash2-q4_k_m-loom
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/head-to-head/
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Base GGUF: https://huggingface.co/ggml-org/Qwen3-14B-GGUF
- Borrador DFlash2: https://huggingface.co/oneiron-dev/Qwen3-14B-DFlash2-GGUF
