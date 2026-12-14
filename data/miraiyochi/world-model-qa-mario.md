# Miraiyochi/world-model-qa-mario

## Resumen

`world-model-qa-mario` es un archivo de investigación publicado por Miraiyochi (inc.) que recoge pesos entrenados, configuraciones y artefactos de evaluación de la línea de experimentos "Mario" del repositorio privado `world-model-qa`. No se trata de un modelo de lenguaje conversacional, sino de un conjunto de checkpoints de modelos del mundo (world models) orientados a la simulación y predicción de dinámicas del videojuego Super Mario Bros de NES, junto con utilidades de evaluación y diagnóstico.

El repositorio agrupa tres familias de experimentos: la serie DIAMOND `w`, la serie `o` (oráculos, control en bucle cerrado, escalado de error y abstracción temporal) y los experimentos MAF `m3` de escalado por niveles con latentes V-JEPA/DINOv3. Los pesos principales son checkpoints de 2,6 GB (estado completo) y 0,7 GB (EMA) correspondientes a runs de escalado por número de niveles (500, 1500, 4000, 7201), más un códec EMA de 103 MB.

Es relevante ahora como material de archivo reproducible: el autor documenta hashes SHA-256 verificados, volúmenes de origen y decisiones de exclusión, lo que lo convierte en una referencia útil para investigadores que trabajen en modelado del mundo, planificación con modelos aprendidos y control basado en modelos en entornos tipo arcade. El repositorio ocupa 17,6 GB y no incluye código fuente ni entornos Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos del mundo; se citan latentes V-JEPA/DINOv3 y un codec, sin detalle de la red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | other |
| Formato de pesos | checkpoints PyTorch (`.pt`) |
| Tamano del repositorio | 17,6 GB |
| Checkpoint principal (estado completo) | 2609 MB por run (`checkpoint_030000.pt`) |
| Checkpoint EMA | 704 MB por run (`checkpoint_030000_ema.pt`) |
| Codec EMA | 103 MB (`codec_ema_m2_chunk8.pt`) |
| Runs de escalado por niveles | levels500, levels1500, levels4000, levels7201 |
| Epocas (demo de bug) | 140 epocas; `stages_probe.pt` = 28 epocas |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de los modelos. Los nombres de los experimentos sugieren un sistema de modelado del mundo con representaciones latentes: la serie MAF `m3` se etiqueta como `vjepa_level_scaling` y el archivo `codec_ema_m2_chunk8.pt` apunta a un códec de latentes con chunks de tamaño 8. Los experimentos `o` cubren componentes de oráculo, ranking de modelos, separación causal, horizonte del predictor, abstracción temporal, control en bucle cerrado, CEM temporal y compromiso de habilidades, lo que indica un pipeline de planificación y control sobre un modelo aprendido.

En cuanto a datos, el corpus Mario M1, el juego humano M1b y los latentes DINOv3 M2 se alojan en el dataset público `Miraiyochi/world-model-qa-mario-data` (fotogramas comprimidos con zstd y verificados por SHA-256 tras descompresión). El entrenamiento de la demo `mario_wm_bug_demo` usa los datos `nes_smb/` del dataset. No se especifican número de tokens, composición del dataset ni si hubo RLHF o DPO. El autor documenta hashes SHA-256 de cada archivo verificados contra el hash LFS del Hub, y excluye a propósito checkpoints intermedios con optimizador, datasets públicos, cachés de latentes regenerables y entornos Python.

## Capacidades

- Modelado del mundo de Super Mario Bros de NES: predicción de dinámicas del entorno a partir de estados y acciones.
- Escalado por niveles: variantes entrenadas con 500, 1500, 4000 y 7201 niveles.
- Codificación de latentes con códec EMA (chunks de 8).
- Evaluación de ranking de modelos y oráculos (`o0_oracle_ranking`, `o1_model_ranking`).
- Diagnóstico causal y de horizonte del predictor (`o2_causal_split`, `o3_predictor_horizon`).
- Abstracción temporal (`o4_temporal_abstraction`).
- Control en bucle cerrado y planificación con CEM temporal (`o5_closed_loop_control`, `o6_temporal_cem`).
- Compromiso de habilidades y escalado de error (`o6h_skill_commitment`, `o8e_error_escalation`).
- Diagnóstico de mecánicas concretas (dash y salto) mediante `o6_dash_jump_diagnostic`.
- Tool calling, agentes generales, visión, audio y capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en modelado del mundo: usar los checkpoints `levels*` para reproducir experimentos de predicción de dinámicas en Super Mario Bros y comparar el efecto del escalado por número de niveles.
- Planificación con modelos aprendidos: emplear los artefactos de `o5_closed_loop_control` y `o6_temporal_cem` como base para estudiar control en bucle cerrado con CEM sobre un modelo del mundo entrenado.
- Estudio de escalado de error: reutilizar `o8e_error_escalation` para analizar cómo se acumula el error en rollouts largos y qué estrategias de escalado lo mitigan.
- Diagnóstico de mecánicas de juego: usar `o6_dash_jump_diagnostic` para aislar fallos en acciones concretas (dash, salto) y depurar el modelo del mundo.
- Abstracción temporal: aprovechar `o4_temporal_abstraction` para experimentar con representaciones de mayor nivel temporal y reducir el horizonte efectivo de planificación.
- Reproducibilidad de archivo: verificar integridad de pesos con `SHA256SUMS.volume` y los hashes documentados, útil para auditorías y para replicar resultados en nuevos volúmenes de cómputo.
- Estudio de latentes visuales: usar el códec EMA y los latentes DINOv3/V-JEPA del dataset para experimentos de representación visual en entornos de juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints de estado completo pesan 2609 MB y los EMA 704 MB, por lo que la inferencia requiere al menos espacio para pesos más activaciones y estado del entorno.
- GPU recomendadas: no disponible. Por el tamaño de los checkpoints, caben en GPUs de consumo con suficiente VRAM, pero no se documenta el mínimo.
- Cabe en consumer GPU: probablemente sí para los EMA de 704 MB, pero no confirmado en la información disponible.
- Opciones de despliegue: no disponible (no se documenta vLLM, llama.cpp, Ollama ni TGI; son checkpoints PyTorch de investigación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento general ni tool calling.
- Dominio muy restringido: exclusivamente Super Mario Bros de NES; no generaliza a otros juegos o tareas sin reentrenamiento.
- Licencia `other`: no se detallan términos de uso comercial; es imprescindible revisar las condiciones antes de cualquier uso en producción.
- Idioma declarado `en`: la documentación y los artefactos están en inglés.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la información disponible.
- Repositorio de archivo: incluye checkpoints y artefactos de diagnóstico, no un paquete listo para despliegue; requiere el código del repositorio privado `world-model-qa` (commit `5fbb2cbdc97f16c3229c45e951802745fe6fdaee`) para reproducir experimentos.
- Exclusión deliberada de checkpoints intermedios con optimizador y de cachés de latentes regenerables: no es posible reanudar entrenamientos desde este archivo.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de LLM, pero un modelo del mundo puede generar predicciones plausibles pero incorrectas; conviene validar con el entorno real.
- Falta de documentación de arquitectura y parámetros: dificulta la evaluación independiente y la reutilización fuera del pipeline original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Miraiyochi/world-model-qa-mario
- Dataset asociado: https://huggingface.co/datasets/Miraiyochi/world-model-qa-mario-data
- Pesos UniReps 2026 H3: https://huggingface.co/Miraiyochi/hierarchical-latent-subgoals
- Código fuente: repositorio privado `world-model-qa`, commit `5fbb2cbdc97f16c3229c45e951802745fe6fdaee` (no público en la información disponible)
