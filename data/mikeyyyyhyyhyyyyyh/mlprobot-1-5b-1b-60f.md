# Mikeyyyyhyyhyyyyyh/mlprobot-1.5b-1b-60f

## Resumen

MLPRobot 1.5B + 1.00B MLP (etiquetado en el repositorio como "60-Frame Visuomotor Policy") es una política visuomotora para robótica que combina un codificador visual temporal, un LLM congelado y una MLP residual para predecir acciones continuas del efector final. Lo publica el usuario Mikeyyyyhyyhyyyyyh en Hugging Face bajo licencia Apache-2.0, con código personalizado y como `AutoModel` de transformers.

El modelo resuelve el mapeo de instrucciones en lenguaje natural más una ventana de 60 fotogramas RGB y 60 acciones previas hacia un vector de 5 dimensiones (`dx, dy, dz, dyaw, grip`). Se construye sobre `Qwen/Qwen2.5-1.5B-Instruct` como base congelada y añade 1,011 millones de parámetros entrenables (CNN CoordConv de 60 fotogramas, `lm_head` entrenable y MLP residual), sumando aproximadamente 2,55 mil millones de parámetros totales en tiempo de ejecución.

Es relevante porque declara entrenamiento con GRPO y transferencia zero-shot a tareas robóticas no vistas (cocina, clasificación con obstáculos y apilado de torres) usando solo 180 demostraciones de plegado de tela en MuJoCo, con un pico de 6,85 GB de VRAM en entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: CNN CoordConv de 60 fotogramas (`FrameHistoryCNN`) + Qwen2.5-1.5B-Instruct congelado con `lm_head` entrenable + fusión multimodal + MLP residual Pre-LN de 5 bloques (`hidden_dim=9884`) |
| Parámetros totales | ~2,555 mil millones (metadatos Hub: 1.011.345.593 pesos almacenados en safetensors; base congelada de Qwen2.5-1.5B cargada aparte) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera con ventana fija de 60 fotogramas y 60 acciones) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1929,0 MB) con `trust_remote_code=True` |
| Librería | transformers (`AutoModel`) |
| Pipeline | robotics (`visuomotor-policy`) |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tamaño del repositorio | 2,0 GB |
| Tags adicionales | mujoco, cloth-folding, zero-shot-transfer, grpo, custom_code, feature-extraction |

## Arquitectura y entrenamiento

La arquitectura tiene tres etapas. Primero, una CNN CoordConv (`FrameHistoryCNN`) procesa 60 fotogramas RGB de 64x64 y produce tokens visuales por fotograma `(B, 60, 128)` además de un vector visual fusionado temporalmente de 1024 dimensiones (`z_vis`). Segundo, se intercalan tokens RMS-normalizados de pares `(frame_t, action_t)` junto con la instrucción en lenguaje natural y se introducen en `Qwen/Qwen2.5-1.5B-Instruct` congelado, con un diseño de chat que preserva un attention sink en la posición 0; el `lm_head` entrenable genera un vector `z_llm` de 1024 dimensiones. Tercero, se concatenan `[z_llm (1024), z_vis (1024), últimas 60 acciones aplanadas (300)]` formando un vector de 2348 dimensiones que alimenta una MLP residual Pre-LN de 5 bloques (`hidden_dim=9884`) que predice 5 acciones continuas en `[-1, 1]`.

El entrenamiento se realizó durante 4 épocas usando estrictamente 180 demostraciones de plegado de tela en MuJoCo, sin datos OOD (cocina, clasificación o apilado). Se menciona el uso de GRPO en los tags y de un optimizador `FusedBF16Adafactor` con estado factorizado (2,42 MB) y redondeo estocástico insesgado, con un pico de 6,85 GB de VRAM en una RTX 4070 Laptop de 8,6 GB. No se indica el número de tokens de texto consumidos ni la composición detallada del dataset más allá de las 180 demostraciones.

## Capacidades

- Generación de acciones continuas del efector final en 5 dimensiones: `[dx, dy, dz, dyaw, grip]` en el rango `[-1, 1]`.
- Condicionamiento por lenguaje natural: acepta instrucciones textuales como comandos (por ejemplo, "Fold the left edge of the cloth cleanly onto the right edge").
- Procesamiento visual temporal con ventana fija de 60 fotogramas RGB de 64x64.
- Uso del historial de las últimas 60 acciones como contexto de control.
- Transferencia zero-shot a entornos robóticos no vistos (cocina, clasificación con obstáculos, apilado de torres), según los resultados reportados por el autor.
- Soporte de tool calling y function calling: no disponible.
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).
- Capacidades de agentes/multi-step reasoning en el sentido LLM clásico: no disponibles; el uso es como política visuomotora.
- Modo "thinking": no disponible.

## Casos de uso

- Plegado de tela controlado por lenguaje en simulación: el modelo recibe la instrucción textual, 60 fotogramas de estado y las últimas 60 acciones, y emite la siguiente acción. Es el caso de uso principal reportado (in-domain, 83,3% de éxito con instrucciones vistas y 4,45 cm de error medio de borde).
- Investigación en transferencia zero-shot: sirve como referencia para medir generalización de políticas entrenadas solo con plegado de tela frente a tareas distintas (cocina, clasificación, apilado) en MuJoCo.
- Integración en pipelines de robótica sim-to-real como política base: el modelo devuelve acciones continuas en `[-1, 1]`, adecuadas para normalización directa a espacios de control robótico.
- Entrenamiento e investigación en RL con preferencias: el uso documentado de GRPO permite reutilizar el modelo como política inicial para ajustes con recompensa en entornos MuJoCo.
- Referencia de diseño para arquitecturas híbridas LLM+CNN+MLP en robótica: las instrucciones y el `trust_remote_code=True` permiten inspeccionar y adaptar el pipeline a nuevos comandos de texto.
- Evaluación comparativa de políticas visuomotoras: el repositorio reporta una matriz de 12 modelos entrenados y 1.152 episodios de evaluación, útil para benchmarking interno de laboratorio.

## Benchmarks y rendimiento

Resultados publicados en la model card (24 episodios emparejados por tarea):

| Split del benchmark | Tasa de éxito | Score continuo | Diagnóstico clave |
|---|---|---|---|
| Plegado de tela in-domain (instrucciones vistas) | 83,3% | 0,749 | Error medio de borde: 4,45 cm |
| Plegado de tela in-domain (instrucciones no vistas) | 58,3% | 0,683 | Error medio de borde: 6,13 cm |
| Zero-shot cocina (transferencia de sartén) | 4,2% | 0,360 | Grasp 58,3% \| Dir-Cos +0,62 |
| Zero-shot clasificación con obstáculos y muro de 5,8 cm | 0,0% | 0,372 | Target Grasp 70,8% \| Barrier Clr 4,2% \| Intact 70,8% \| Dir-Cos +0,69 |
| Zero-shot apilado de torres con pedestal dinámico | 25,0% | 0,688 | Grasp 95,8% \| Lift 62,5% \| Base Intact 100,0% \| Dir-Cos +0,90 |
| Agregado zero-shot de 3 tareas (cocina + clasificación + apilado) | — | 0,473 | Dir-Cos medio OOD: +0,73 |

No se han publicado resultados de benchmarks clásicos de LLM (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio indica que el entrenamiento completó con un pico de 6,85 GB en una RTX 4070 Laptop de 8,6 GB usando `FusedBF16Adafactor`. En inferencia con `bfloat16` y la base Qwen2.5-1.5B cargada aparte, la huella esperada ronda los 3-4 GB de pesos más activaciones de 60 fotogramas; el autor no publica cifras exactas de inferencia.
- GPU recomendadas: cualquier GPU con al menos ~8 GB en `bfloat16`; el propio autor valida en RTX 4070 Laptop. Para mayor throughput, A100 o H100 con más VRAM.
- Cabe en GPU de consumo: sí, en GPUs de ~8 GB o superiores con `bfloat16`. La cuantización no está documentada.
- Opciones de despliegue: solo `transformers` con `AutoModel` y `trust_remote_code=True` está documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el uso de `custom_code` y la lógica de tres etapas sugiere que las alternativas genéricas no funcionarían sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado modelos comparables de política visuomotora con arquitectura LLM+CNN+MLP y métricas homogéneas en la información proporcionada. El propio repositorio menciona una matriz comparativa de 12 modelos entrenados y 1.152 episodios de evaluación, pero no desglosa los resultados por alternativa.

## Limitaciones y advertencias

- Riesgo de sobreajuste al dominio: entrenado exclusivamente con 180 demostraciones de plegado de tela en MuJoCo; el rendimiento zero-shot cae enormemente en tareas fuera de dominio (0,0% en clasificación con obstáculos, 4,2% en cocina).
- Sensibilidad a instrucciones: incluso dentro del dominio, la tasa de éxito baja de 83,3% a 58,3% cuando las instrucciones no se han visto en entrenamiento.
- Sesgos conocidos: no documentados. No se especifican los idiomas ni la cobertura lingüística.
- Riesgo de alucinación: no aplica en el sentido textual; el modelo predice acciones continuas y no genera texto libre. Aun así, las acciones pueden ser inválidas fuera del rango `[-1, 1]` si el controlador downstream no las recorta.
- Restricción de licencia: Apache-2.0, coincide con la licencia del modelo base Qwen2.5-1.5B-Instruct; no hay cláusulas adicionales documentadas. Se debe revisar igualmente la licencia de Qwen2.5-1.5B-Instruct al redistribuir.
- Carga de código remoto: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- Dependencia del modelo base: el checkpoint `model.safetensors` solo almacena pesos entrenables; el modelo base Qwen2.5-1.5B debe descargarse aparte, aumentando la huella de despliegue.
- Generalización fuera de MuJoCo: no hay datos de despliegue sim-to-real ni de hardware físico en la información disponible.
- Uso comercial: la licencia lo permite, pero no se documentan pruebas de robustez para producción.
- El repositorio muestra 0 descargas y 0 likes, sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Mikeyyyyhyyhyyyyyh/mlprobot-1.5b-1b-60f
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Autor: https://huggingface.co/Mikeyyyyhyyhyyyyyh
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
