# janvi-ai/ppo-SoccerTwos

## Resumen

`janvi-ai/ppo-SoccerTwos` es un modelo de aprendizaje por refuerzo profundo (deep reinforcement learning) entrenado con PPO (Proximal Policy Optimization) en el entorno SoccerTwos de la librería Unity ML-Agents. El entorno SoccerTwos simula un partido de futbol 2 contra 2 en el que los agentes controlan jugadores mediante observaciones vectoriales y acciones discretas, aprendiendo por recompensa a perseguir el balón, colocarse y marcar goles. El autor, janvi-ai, publica el artefacto en Hugging Face con el identificador de librería `ml-agents`, sin datos adicionales de entrenamiento ni métricas declaradas.

Se trata de un modelo pequeño (el repositorio ocupa 0,1 GB), pensado para ser cargado por el motor de ML-Agents o exportado a ONNX y ejecutado dentro de un entorno Unity. No es un modelo de lenguaje: no tiene contexto, no procesa texto libre, no soporta tool calling ni capacidades multilingües en el sentido habitual. Su interés actual, más que el rendimiento en sí, es el de servir como ejemplo reproducible de un pipeline completo de entrenamiento con PPO en ML-Agents, con los archivos de checkpoint, configuración y gráficas de TensorBoard.

La ficha se redacta con la información estrictamente disponible en la model card y en los metadatos del Hub; todo dato no publicado se marca como «no disponible».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de políticas y valores propia de Unity ML-Agents (policy/value network) entrenada con PPO; no se detalla el número de capas ni neuronas |
| Parametros totales | No disponible (el repo pesa 0,1 GB, lo que incluye checkpoint, ONNX y artefactos de TensorBoard) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el agente opera sobre un vector de observaciones por paso, no sobre una secuencia textual |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye como checkpoint `.nn` y exportación `.onnx` |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint de ML-Agents (`.nn`) y modelo exportado a `.onnx` |

## Arquitectura y entrenamiento

El modelo sigue el esquema estándar de ML-Agents con el algoritmo PPO: un agente con red de política (*actor*) y red de valor (*critic*), alimentadas por la observación vectorial que emite el entorno SoccerTwos, y que produce acciones discretas de movimiento y rotación de los jugadores. El soporte de TensorBoard y el nombre `ppo-SoccerTwos` confirman el uso de PPO, el entrenamiento por recompensa y la generación de curvas de aprendizaje registradas.

La model card no documenta número de pasos, semilla, hiperparámetros (learning rate, gamma, entropía, épocas), composición de recompensas, ni si la política comparte parámetros con el crítico. Tampoco indica si el entrenamiento se reanudó o cuándo se consideró finalizado. La única instrucción incluida es el comando genérico para retomar el entrenamiento (`mlagents-learn <config> --run-id=<run_id> --resume`) y el enlace a la documentación oficial de ML-Agents y a los tutoriales de Hugging Face Deep RL Course.

## Capacidades

- Control de agentes en el entorno SoccerTwos de ML-Agents: acciones discretas de desplazamiento y giro.
- Aprendizaje de política reflejado en un checkpoint entrenado con PPO.
- Exportación a ONNX para ejecución en Unity o en un motor de inferencia compatible.
- Artefactos de TensorBoard para inspección del entrenamiento.
- Capacidad de reanudar entrenamiento con `mlagents-learn --resume`.
- No soporta generación de texto, razonamiento simbólico, código ni matemáticas fuera del entorno.
- No soporta tool calling, function calling, uso de herramientas ni agentes multi-paso en el sentido de los LLM.
- No dispone de capacidades multilingües ni de modalidades de visión o audio.
- No tiene modo «pensamiento» ni etiquetas think.

## Casos de uso

- Entrenamiento de referencia para entender PPO en ML-Agents: se carga el entorno SoccerTwos con el checkpoint publicado y se observa la curva de recompensa comparándola con los artefactos de TensorBoard dispo­nibles, para reproducir un pipeline completo de RL con Unity.
- Investigación en sistemas multiagente cooperativos/competitivos: el escenario 2v2 permite estudiar dinámicas de coordinación y competencia entre políticas, usando este checkpoint como política base o como oponente congelado.
- Pruebas de inferencia en navegador: la página de la organización Unity en Hugging Face permite seleccionar el archivo `.nn` o `.onnx` y visualizar al agente jugando en el entorno publicado, útil para validar la integración con el Hub antes de integrarlo en un proyecto.
- Integración en un pipeline de videojuego o simulación: el modelo exportado a ONNX puede incluirse en una build de Unity para controlar agentes no humanos (NPCs) en escenarios de futbol simplificado, siempre que se respete la interfaz de observaciones y acciones del entorno.
- Base para fine-tuning con curriculum: el autor o un tercero puede reanudar el entrenamiento (`--resume`) para aplicar currículo, cambiar recompensas o escalar el número de agentes y comparar contra el punto de partida.
- curso de RL: responde al tutorial de la Hugging Face Deep RL Course (unidades 5 y bonus) donde se enseña a entrenar agentes en ML-Agents y publicarlos; este repositorio encaja como réplica de ese flujo.
- Evaluación de técnicas de exportación a ONNX: servir como caso de prueba para pipeline de exportación de checkpoints `.nn` a `.onnx` con `mlagents-export`, midiendo discrepancia numérica entre ambos formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye win-rate, tasa de goles, recompensa media por episodio ni jumlah de pasos de entrenamiento. No se ofrecen comparaciones con políticas de referencia (por ejemplo, políticas entrenadas con SAC u otros checkpoints de SoccerTwos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño real del checkpoint no se publica; los 0,1 GB del repositorio incluyen checkpoint, ONNX y logs de TensorBoard.
- GPU recomendadas: no disponible. Para un entorno SoccerTwos se recomienda cualquier GPU con al menos unos pocos GB de VRAM, pero no hay cifras publicadas.
- Cabe en GPU de consumo: previsiblemente sí, por tamaño del artefacto, aunque no está confirmado por el autor.
- CPU: la inferencia de políticas de ML-Agents en SoccerTwos puede ejecutarse en CPU, pero no hay latencias publicadas.
- Opciones de despliegue: Unity Editor, Unity Runtime, `mlagents-envs` con el checkpoint `.nn`, y ejecución del `.onnx` en motores compatibles (ONNX Runtime, Unity Barracuda/Sentis).
- Latencia y throughput estimados: no disponibles.
- Reentrenamiento: el repositorio incluye el enlace a `mlagents-learn` para reanudar, pero no se detallan requisitos de cómputo (ni número de pasos ni tiempo de entrenamiento).

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Licencia | Disponibilidad | Datos adicionales |
|---|---|---|---|---|---|
| `janvi-ai/ppo-SoccerTwos` | Política RL con PPO | SoccerTwos (ML-Agents) | no disponible | Repo Hugging Face | 0 descargas, 0 likes, creado 2026-12-24 |
| Checkpoints oficiales de Unity ML-Agents (organización Unity) | Políticas RL para entornos oficiales, incluido Soccer | Varios (incluye Soccer) | Licencia de Unity ML-Agents | Hub de Hugging Face y repo `Unity-Technologies/ml-agents` | Cifras de rendimiento no verificadas en esta ficha |
| Políticas de agente entrenadas con SAC en SoccerTwos | RL off-policy | SoccerTwos (ML-Agents) | No disponible | Repos de investigación y cursos | No hay comparativa numérica publicada aquí |

No se dispone de datos de rendimiento verificables que permitan comparar estos modelos con `janvi-ai/ppo-SoccerTwos`.

## Limitaciones y advertencias

- Sin licencia declarada: no es posible confirmar términos de uso comercial ni atribución; tratar como «uso no determinado» hasta que el autor especifique licencia.
- Modelo específico de un entorno (SoccerTwos) y de una configuración de observaciones/acciones; no se generaliza a otros escenarios sin reentrenar.
- No hay métricas de entrenamiento: no se puede afirmar que la política haya convergido o que supere a una política aleatoria.
- Descargas y likes a cero en el momento de la consulta; ausencia de validación por la comunidad.
- El escenario SoccerTwos tiene dos agentes por equipo; la coordinación multagente no está documentada en la card.
- El peso y el nombre del archivo `.nn`/`.onnx` no están descritos, lo que complica la integración reproducida.
- Riesgo de sobreajuste al entorno o a la configuración de entrenamiento del autor, especialmente si no se documenta la semilla ni los hiperparámetros.
- No apto para tareas de lenguaje, generación de texto ni razonamiento general.
- Si se usa para investigación comparativa, conviene reentrenar y evaluar con protocolos propios, dado que no hay baseline publicado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janvi-ai/ppo-SoccerTwos
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio de Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutoral corto Hugging Face Deep RL Course (Huggy): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo Hugging Face Deep RL Course (unidad 5): https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Organización Unity en Hugging Face: https://huggingface.co/unity
