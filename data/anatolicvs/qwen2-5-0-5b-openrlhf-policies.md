# anatolicvs/qwen2.5-0.5b-openrlhf-policies

## Resumen

`anatolicvs/qwen2.5-0.5b-openrlhf-policies` es un repositorio de pesos que reúne las políticas finales obtenidas tras aplicar cinco configuraciones distintas de optimización por refuerzo (DPO, PPO, REINFORCE++ con dos tamanos de batch y REINFORCE++ con rollouts asíncronos) sobre el modelo base Qwen2.5-0.5B-Instruct. Lo publica el usuario de Hugging Face anatolicvs como material didáctico para comparar, con el mismo modelo y el mismo conjunto de datos, el comportamiento de los métodos de alineación que implementa OpenRLHF.

El interés práctico del repositorio es metodológico: permite ejecutar una comparación controlada entre DPO, PPO y REINFORCE++ sin variar el modelo base ni los datos de entrenamiento (UltraFeedback binarizado y prompts de UltraFeedback), algo poco habitual en la literatura abierta, donde cada método suele publicarse con bases y datasets distintos. Todas las ejecuciones de RL emplean como modelo de recompensa `anatolicvs/qwen2.5-0.5b-rm-openrlhf`, del mismo autor.

El modelo subyacente es un transformer decoder-only de 0,5 mil millones de parámetros con licencia Apache-2.0, orientado a generación de texto y ajuste conversacional. El repositorio ocupa 5,0 GB y contiene 30 ficheros distribuidos en cinco subcarpetas (una por política).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 0,5 mil millones (aproximadamente 500 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; cinco subcarpetas: `dpo/model`, `rl_ppo/model`, `rl_reinforce/model`, `rl_reinforce_b256/model`, `rl_async/model`) |

Detalles adicionales del repositorio:

| Concepto | Valor |
|---|---|
| Tamano total del repo | 5,0 GB (30 ficheros) |
| Tamano por politica | 999,5 MB (6 ficheros) |
| Integridad | `backup.json` con SHA-256 de cada fichero |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset | HuggingFaceH4/ultrafeedback_binarized (MIT) |
| Framework de entrenamiento | OpenRLHF (Apache-2.0) |
| Modelo de recompensa | anatolicvs/qwen2.5-0.5b-rm-openrlhf |
| Trabajo Slurm | 26188126 (estado: finished) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen2.5-0.5B-Instruct: un transformer decoder-only de 0,5 mil millones de parámetros. Sobre esos pesos se aplicaron cinco procesos independientes de ajuste por preferencias y refuerzo:

- **DPO**: ajuste directo sobre pares de preferencia de UltraFeedback binarizado.
- **PPO**: optimización con modelo de recompensa (el `qwen2.5-0.5b-rm-openrlhf` del autor) y datos de prompt de UltraFeedback.
- **REINFORCE++**: dos ejecuciones con distinto tamano de batch, entrenadas con el mismo modelo de recompensa.
- **REINFORCE++ asíncrono**: variante con generación de rollouts de forma asíncrona.

Todas las ejecuciones emplean OpenRLHF como framework y el script `slurms/openrlhf_pipeline.sh` como configuración. El autor no documenta número de tokens de entrenamiento, hiperparámetros (learning rate, KL, clipping, número de épocas) ni detalles del proceso de RLHF previo del modelo base; únicamente indica que el trabajo finalizó correctamente y que los ficheros están verificados mediante SHA-256. No se mencionan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, mezcla de expertos) más allá del propio procedimiento de optimización.

## Capacidades

- Generación de texto y ajuste conversacional heredados de Qwen2.5-0.5B-Instruct.
- Ranking de respuestas y alineación con preferencias humanas mediante DPO/PPO/REINFORCE++.
- Capacidad de razonamiento y respuesta a instrucciones limitada por el tamano de 0,5 B parámetros.
- Soporte de `transformers` con `AutoModelForCausalLM` y carga selectiva por subcarpeta (`subfolder="dpo/model"`, etc.).
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión, audio y otras modalidades: no disponibles.

## Casos de uso

- **Comparación de algoritmos de alineación**: ejecutar las cinco políticas con el mismo prompt y modelo de recompensa para medir diferencias de preferencia, longitud de respuesta y estabilidad entre DPO, PPO y REINFORCE++. Es el propósito explícito del repositorio.
- **Docencia de RLHF**: usar los cinco puntos de control como material de laboratorio para mostrar el efecto de cambiar el tamano de batch o pasar a rollouts asíncronos.
- **Investigación en reproducibilidad**: congelar el modelo base y el dataset (Apache-2.0 y MIT, respectivamente) para aislar el impacto del algoritmo de optimización en métricas de preferencia.
- **Punto de partida para ajuste adicional**: cargar la política preferida (por ejemplo, `rl_ppo/model`) como inicialización para RLHF posterior en un dominio concreto, partiendo de pesos ya alineados con UltraFeedback.
- **Evaluación de modelos de recompensa**: emplear las políticas como barrido de referencia frente al modelo de recompensa `qwen2.5-0.5b-rm-openrlhf` para medir su consistencia.
- **I+D en pipelines de RLHF con OpenRLHF**: reutilizar la configuración (`slurms/openrlhf_pipeline.sh`) y el código del repositorio `intelligentmachinevision` como plantilla para montar nuevos experimentos con otros modelos base.
- **Pruebas de inferencia en entornos con recursos limitados**: al tratarse de un modelo de 0,5 B parámetros, puede desplegarse en una única GPU de gama media o incluso en CPU para validar integrantes de pipelines antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, AlpacaEval, MT-Bench ni comparativas numéricas entre los cinco puntos de control.

## Requisitos de hardware

- **VRAM para inferencia**: al tratarse de un modelo de 0,5 B parámetros, los pesos en fp16/bf16 ocupan aproximadamente 1 GB por política; en int8 se estiman ~500 MB y en int4 ~250 MB. No se han publicado mediciones de VRAM ni requisitos del autor.
- **GPU recomendadas**: cualquier GPU con ≥2 GB de VRAM para fp16 (RTX 3060, RTX 4060, GTX 1650 de 4 GB, etc.). A100, H100 o RTX 4090 no son necesarias y su uso sería desproporcionado.
- **GPU de consumo**: sí cabe holgadamente en GPUs de consumo. Puede ejecutarse en CPU con cuantización si el despliegue no es sensible a latencia.
- **Opciones de despliegue**: carga con `transformers` (`AutoModelForCausalLM.from_pretrained(..., subfolder="...")`). Los tags indican `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados explícitamente; la publicación no incluye cuantizaciones GGUF.
- **Latencia y throughput**: no disponibles en la información proporcionada.
- **Almacenamiento**: 5,0 GB para el repositorio completo; 999,5 MB por política.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/qwen2.5-0.5b-openrlhf-policies` | 0,5 B | no disponible | DPO, PPO y REINFORCE++ (5 variantes) | Apache-2.0 | HF y Kaggle |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,5 B | no disponible en la ficha | SFT/RLHF cerrado | Apache-2.0 | HF |
| `anatolicvs/qwen2.5-0.5b-rlhf-openrlhf` | 0,5 B | no disponible | RLHF (ficha no consultada) | no disponible en la informacion | HF |
| `anatolicvs/qwen2.5-0.5b-rm-openrlhf` | 0,5 B | no disponible | Modelo de recompensa | no disponible en la informacion | HF |

La comparativa con otros modelos abiertos de 0,5 B (por ejemplo, SmolLM2-360M, Phi-1.5 o TinyLlama-1.1B) no está disponible en la información proporcionada porque la model card no aporta métricas comparativas.

## Limitaciones y advertencias

- **Tamano y calidad**: con 0,5 B parámetros, el modelo tiene capacidad de razonamiento y de resolución de tareas complejas muy limitada frente a modelos de 7 B o superiores. Puede ser insuficiente para producción real.
- **Sesgos**: heredados del modelo base Qwen2.5-0.5B-Instruct y de UltraFeedback; no se documenta ninguna mitigación.
- **Riesgo de alucinación**: no cuantificado en la ficha. Al ser un modelo pequeno, conviene tratarlo como experimental.
- **Idiomas**: no disponible; la model card no enumera los idiomas soportados.
- **Contexto**: no disponible; no se indica la longitud máxima en la información consultada.
- **Licencia**: Apache-2.0 (tanto el modelo como OpenRLHF); el dataset UltraFeedback es MIT. El uso comercial parece permitido, pero el dataset y el modelo base tienen sus propias atribuciones.
- **Datos de entrenamiento incompletos**: no se publica el número de tokens, el número de pasos, los hiperparámetros ni las métricas de convergencia de los cinco experimentos, por lo que la reproducibilidad es parcial.
- **Carga selectiva**: es obligatorio indicar `subfolder` al cargar pesos, ya que el repositorio contiene cinco politicas distintas.
- **Sin cuantizaciones publicadas**: no hay versión GGUF ni cuantizaciones listas, lo que puede impedir el despliegue directo en llama.cpp/Ollama sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/qwen2.5-0.5b-openrlhf-policies
- Modelo en Kaggle: https://www.kaggle.com/models/aytacozkan/qwen2-5-0-5b-openrlhf-policies
- Código y lección (repositorio intelligentmachinevision): https://github.com/anatolicvs/intelligentmachinevision/tree/main/reinforcement_learning/openrlhf
- Modelo de recompensa: https://huggingface.co/anatolicvs/qwen2.5-0.5b-rm-openrlhf
- Modelo chat tras RLHF: https://huggingface.co/anatolicvs/qwen2.5-0.5b-rlhf-openrlhf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset UltraFeedback binarizado: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Framework OpenRLHF: https://github.com/OpenRLHF/OpenRLHF
