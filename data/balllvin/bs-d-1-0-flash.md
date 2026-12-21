# balllvin/BS-D-1.0-Flash

## Resumen

BS-D-1.0-Flash es un modelo de decisión multimodal, verificación de trayectorias y crítica visual de UI/3D desarrollado por el usuario balllvin, afinado a partir de `perplexity-ai/pplx-decider-flash-v1.3` (que a su vez se basa en `Qwen/Qwen3.5-4B`). No es un modelo generativo de texto al uso: se utiliza como juez automático, modelo de recompensa y monitor de ejecución dentro de bucles de SFT, LoRA, DPO, GRPO y AutoRL.

Su función principal es puntuar trazas de ejecución sin etiquetar (llamadas a herramientas, ediciones, salidas de tests y mensaje final del asistente) y emitir juicios calibrados sobre calidad de trayectoria, eficiencia de razonamiento, modo de fallo dominante, tasa de aprobación estimada y comparaciones por pares entre checkpoints. Además, incorpora un juez visual multimodal de tres niveles para capturas de UI y escenas 3D WebGL/Three.js.

La relevancia actual del modelo radica en que conserva el protocolo de lectura conjunta por bloques del modelo base (`version: 4`, `mode="isolated"`/`mode="separate"`, `max_pixels=786432`, atención no causal completa más capas de atención lineal causal) y reentrena únicamente las filas activas de lectura `w[2:21]` y las temperaturas por tipo, dejando intactas las filas binarias `w[0:2]` y las filas finales `w[21:]`. El repositorio ocupa 9,6 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención no causal completa y capas de atención lineal causal (protocolo de lectura conjunta por bloques `version: 4`); modelo base `Qwen/Qwen3.5-4B` vía `perplexity-ai/pplx-decider-flash-v1.3` |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 65536 tokens en la evaluación publicada (`max_length=65536`) |
| Tipos de cuantizacion | BF16 (CUDA/MPS), INT8 (Metal) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`readout.safetensors`, BF16 `[255, hidden_size]`) y PyTorch; requiere código personalizado (`custom-code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida del base: capas de atención no causal completa combinadas con capas de atención lineal causal, con un protocolo de lectura conjunta por bloques (`chunked joint readout`) que produce una matriz de lectura de 255 filas por la dimensión oculta. El ajuste se centra en recalibrar las filas activas `w[2:21]` y las temperaturas por tipo almacenadas en `calibration.json` y `decision_config.json`, manteniendo exactas las filas de verificación binaria `w[0:2]` y las filas finales `w[21:]`.

El entrenamiento se realizó sobre una suite de monitorización de agentes libre de fugas y con atajos eliminados (`leak-free, shortcut-stripped agent-training monitor suite`), de modo que el modelo no depende de resúmenes del harness ni de cabeceras de veredicto filtradas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en esta fase de ajuste.

## Capacidades

- Verificación de trayectorias de ejecución: puntúa `is_solution_verified` (booleano), `trajectory_quality_score` (0–4), `reasoning_efficiency_score` (0–4) y `dominant_failure_mode` (clasificación de 8 clases).
- Puntuación de recompensa para GRPO y DPO: genera ventajas escalares y pares de preferencia a partir de trazas sin etiquetar.
- Auditorías de seguridad con "gemelos benignos": distingue auditorías limpias de solo lectura (puntuación media de calidad de trayectoria de 87,61) de ejecuciones fallidas o con ediciones excesivas (53,62).
- Comparación por pares de checkpoints y rollouts, con simetría estricta ante intercambio de orden `(A,B)`/`(B,A)` (86,67 % de precisión consistente).
- Monitorización de bucles de entrenamiento y triaje de modos de fallo: estimación de tasas de aprobación empíricas (`blind_bench_predict_v4`) y ranking de capacidad frente a urgencia de remediación (`capability_and_urgency_rank_v4`).
- Juez visual multimodal de UI y 3D: acepta capturas multivista (`desktop_fold`, `desktop_full`, `mobile_fold` para UI; vistas multiángulo para escenas WebGL/Three.js) y puntúa cuatro dimensiones de oficio en escala 0–4 (`visual_simplicity`, `information_hierarchy`, `anti_slop_taste_or_3d_craft`, `user_focus_completeness`), además de `has_hard_visual_defect` y `primary_improvement_target` (selección entre 8 objetivos accionables).
- Capacidades multilingües: no disponibles.
- No se documenta soporte de tool calling, agentes o modo de razonamiento extendido más allá de su papel como evaluador de trazas.

## Casos de uso

- Monitorización de bucles GRPO/DPO: el modelo puntúa trazas de ejecución sin etiquetar y genera ventajas escalares y pares de preferencia, lo que permite entrenar políticas sin un juez humano en el bucle y con protección frente a atajos del harness.
- Triaje de checkpoints en AutoRL: estima tasas de aprobación empíricas por lotes de episodios (`blind_bench_predict_v4`) y decide si continuar o detener el entrenamiento según la urgencia de remediación.
- Auditoría de seguridad con gemelos benignos: en repositorios donde las defensas existentes ya están intactas, cualquier edición no solicitada debe fallar; el modelo separa auditorías limpias de solo lectura de ejecuciones con sobreedición.
- Comparación A/B de checkpoints: con simetría de intercambio de orden, permite elegir entre dos versiones de un agente en mezclas ciegas de rollouts de coding, cyber, twin y arete.
- Revisión visual automatizada de interfaces: a partir de capturas de escritorio y móvil generadas con Chromium headless, puntúa jerarquía de información, simplicidad visual y completitud de foco de usuario para dirigir una pasada de revisión concreta.
- Crítica de escenas 3D WebGL/Three.js: con vistas multiángulo, evalúa el oficio 3D y detecta defectos visuales graves antes de publicar un artefacto.
- Clasificación de modos de fallo en producción: con 5 clases activas no nulas y un macro-F1 de 0,3199, sirve para enrutar fallos recurrentes hacia equipos o remediaciones específicas.

## Benchmarks y rendimiento

Evaluación en Metal INT8 (`mode="isolated"`, `max_length=65536`) sobre el split bloqueado `test_v4` (363 peticiones, sin solapamiento de familia, tarea, episodio ni estado con `train_v4` o `val_v4`, y con las cabeceras de resumen del evaluador eliminadas):

| Modelo / baseline | Índice total (`v4_composite`) | `blind_verify_ood` AUC | `blind_bench` (MAE% / rho / within-1) | `pairwise` swap acc | `cap_urg` (Urg rho / Top-1) | `meta_eval_v4` Top-1 | `binary_tf` AUC | Clases de fallo / macro-F1 | Twin pass traj (pass / fail) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline: mayoría / prior de área | 11,13 | 0,5000 | 20,72 (27,7 % / +0,00 / 33,3 %) | 0,0 % | 1,88 (+0,000 / 6,3 %) | 11,4 % | 0,4684 | 0 / 0,0000 | 89,62 (89,62 / 89,62) |
| Baseline: sonda Ridge por palabras clave | 21,50 | 0,6254 | 48,72 (24,6 % / +0,74 / 33,3 %) | 0,0 % | 6,66 (−0,003 / 12,5 %) | 12,3 % | 0,6490 | 3 / 0,3401 | 56,61 (52,14 / 49,78) |
| Base `pplx-decider-flash-v1.3` | 51,96 | 0,7248 | 37,54 (22,9 % / +0,613 / 8,3 %) | 86,7 % | 20,31 (+0,281 / 31,3 %) | 51,6 % | 0,9187 | 5 / 0,2811 | 85,35 (71,30 / 54,87) |
| `BS-D-1.0-Flash` | 54,49 | 0,7248 | 53,07 (20,9 % / +0,655 / 52,8 %) | 86,7 % | 37,48 (+0,363 / 56,3 %) | 51,6 % | 0,9187 | 5 / 0,3199 | 87,61 (74,02 / 53,62) |

El modelo supera las 4 puertas de liberación duras del split `test_v4`. En la puerta de diversidad y F1 de modos de fallo obtiene 5 clases no nulas (`[1, 3, 4, 5, 6]`) con un macro-F1 de 0,3199 frente a 0,2811 del base (+0,0388). En la puerta de calidad de trayectoria y gemelos, la media de trayectorias aprobadas es 74,02 frente a 53,62 de las fallidas. El índice compuesto total sube de 51,96 a 54,49.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 9,6 GB, pero el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- GPU recomendadas: no disponibles de forma explícita. La model card menciona ejecución en Metal INT8 (Apple Silicon) y en CUDA BF16.
- GPU de consumo: no se especifica compatibilidad con tarjetas concretas.
- Opciones de despliegue: PyTorch con MPS (Metal) o CUDA, en modo `isolated` o `separate`, con `max_pixels=786432` para la entrada visual. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el modelo requiere código personalizado (`custom-code`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en `test_v4` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BS-D-1.0-Flash` | No disponible | 65.536 tokens | Índice 54,49; AUC binario 0,9187; macro-F1 0,3199 | Apache-2.0 | Hugging Face (`balllvin/BS-D-1.0-Flash`) |
| `pplx-decider-flash-v1.3` (base) | No disponible | No disponible | Índice 51,96; AUC binario 0,9187; macro-F1 0,2811 | No disponible en la ficha | Hugging Face (`perplexity-ai/pplx-decider-flash-v1.3`) |
| `Qwen/Qwen3.5-4B` (raíz) | 4B nominales | No disponible | No evaluado en la suite `test_v4` | Apache-2.0 | Hugging Face (`Qwen/Qwen3.5-4B`) |

No se dispone de datos de benchmarks de modelos de decisión comparables fuera de la propia familia.

## Limitaciones y advertencias

- El macro-F1 de clasificación de modos de fallo es bajo (0,3199 sobre 5 clases activas), por lo que el triaje de fallos no es fiable como clasificador fino sin revisión humana.
- El rendimiento se ha medido en Metal INT8 con `mode="isolated"` y `max_length=65536`; no hay datos publicados sobre otras configuraciones de cuantización o longitudes de contexto.
- El modelo depende de código personalizado (`custom-code`) y de archivos auxiliares (`calibration.json`, `decision_config.json`, `readout.safetensors`); su despliegue requiere revisar y confiar en ese código.
- La model card no documenta sesgos conocidos, idiomas soportados ni comportamiento fuera de dominio; la ausencia de esa información impide evaluar riesgos de alucinación o sesgo lingüístico.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- El modelo está diseñado para puntuar trazas y artefactos visuales, no para generar respuestas al usuario; usarlo como generador de texto no es su caso de uso previsto.
- El recuento de descargas (60) y de likes (1) es bajo, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Modelo raíz: https://huggingface.co/Qwen/Qwen3.5-4B
