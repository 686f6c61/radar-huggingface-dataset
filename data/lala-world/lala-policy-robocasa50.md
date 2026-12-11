# LaLa-World/lala-policy-robocasa50

## Resumen

LaLa-Policy (RoboCasa) es un checkpoint de política robótica (vision-language-action, VLA) derivado del modelo de mundo latente LaLa-World, desarrollado por el equipo LaLa-World. El modelo parte de un encoder visual SigLIP2-So400M/14 y un predictor de 24 capas Qwen3.5, y se afina para predecir conjuntamente un chunk de acciones y la representación visual futura. La cabeza de acciones emplea flow matching mediante el bloque DiT de Isaac-GR00T, y la evaluación sigue el protocolo Cosmos Policy.

Este checkpoint concreto (`lala-policy-robocasa50`) se ha entrenado sobre RoboCasa, con 24 tareas y aproximadamente 50 demostraciones humanas por tarea, usando vistas de cámara izquierda, derecha y de muñeca, con chunks de 32 acciones y 12 épocas sobre 8 GPU H100 con batch global de 256. Se inicializa desde `lala-world-siglip2-so400m`.

Es relevante porque combina un modelo de mundo latente con una política de manipulación, lo que permite al agente razonar sobre representaciones visuales futuras antes de emitir acciones. El repo ocupa 5,2 GB y se distribuye en formato `.pth.tar` (PyTorch), con licencia CC-BY-NC-4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en encoder visual SigLIP2-So400M/14 y predictor Qwen3.5 de 24 capas; cabeza de acciones DiT con flow matching (Isaac-GR00T) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en `.pth.tar` de PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | `.pth.tar` (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura combina tres piezas: un encoder visual SigLIP2-So400M/14 que procesa las vistas de cámara, un predictor de 24 capas basado en Qwen3.5 que opera sobre representaciones latentes, y una cabeza de acciones DiT con flow matching heredada de Isaac-GR00T. El modelo se entrena para predecir de forma conjunta el chunk de acciones (32 pasos) y la representación visual futura, lo que lo convierte en un modelo de mundo latente aplicado a control robótico.

El checkpoint se inicializa desde `lala-world-siglip2-so400m` y se afina sobre RoboCasa con 24 tareas y unas 50 demostraciones humanas por tarea, usando tres vistas (izquierda, derecha y muñeca) durante 12 épocas, con batch global de 256 sobre 8 GPU H100. La configuración de referencia es `configs/lala_policy/robocasa.yaml`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Control robótico de manipulación: predice chunks de 32 acciones a partir de observaciones visuales multi-vista (izquierda, derecha y muñeca).
- Modelado de mundo latente: genera representaciones visuales futuras que pueden decodificarse a imágenes con el decoder `lala-decoder-siglip2-so400m`.
- Razonamiento viso-lenguaje: el predictor Qwen3.5 aporta capacidades de comprensión de instrucciones y contexto visual.
- Ejecución de tareas de manipulación en simulación: evaluado sobre 24 tareas de RoboCasa con 5 escenas reservadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el modelo opera como política de control, no como agente conversacional.
- Capacidades multilingües: no disponible.
- Capacidades especiales: predicción conjunta acción + representación futura (imaginación visual), decodificable a frames.

## Casos de uso

- Manipulación robótica en simulación: el modelo ejecuta tareas de RoboCasa con 50 demostraciones por tarea, adecuado para prototipar políticas antes de transferir a hardware real.
- Investigación en modelos de mundo: permite estudiar cómo la predicción de representaciones visuales futuras mejora la planificación de acciones, usando el decoder para inspeccionar los frames imaginados.
- Benchmarking de políticas VLA: sirve como referencia reproducible con el script `evals/lala_policy/run_robocasa_all.sh` para comparar con otras políticas sobre las mismas 24 tareas.
- Aprendizaje por imitación con pocos datos: con ~50 demos por tarea, es útil para evaluar la eficiencia de muestra de arquitecturas VLA en entornos simulados.
- Desarrollo de pipelines de evaluación robótica: integrable en entornos simulados aislados (venvs propios vía `scripts/install_sim_envs.sh`) para validación automatizada.
- Estudio de flow matching en control: la cabeza DiT permite analizar la calidad de la generación de acciones continuas frente a alternativas de regresión o difusión.
- Base para fine-tuning en nuevas tareas: al inicializarse desde `lala-world-siglip2-so400m`, puede adaptarse a otros conjuntos de tareas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el protocolo de evaluación (24 tareas × 50 episodios, 5 escenas reservadas) sin reportar métricas numéricas de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo pesa 5,2 GB, lo que orienta un mínimo en torno a 8-12 GB en precisión completa, sin confirmación oficial.
- GPU recomendadas: el entrenamiento se realizó sobre 8 × H100; para inferencia se recomienda al menos una GPU con suficiente VRAM para el encoder SigLIP2-So400M y el predictor de 24 capas.
- GPU de consumo: no confirmado; probablemente viable en RTX 4090 (24 GB) en función del backend, pero no hay dato oficial.
- Opciones de despliegue: PyTorch con el repositorio LaLa-World; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de checkpoint).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaLa-Policy (RoboCasa 50) | no disponible | no disponible | VLA / manipulación RoboCasa | CC-BY-NC-4.0 | Hugging Face |
| LaLa-Policy (RoboCasa 300) | no disponible | no disponible | VLA / manipulación RoboCasa | CC-BY-NC-4.0 (presumible) | Hugging Face |
| LaLa-Policy (LIBERO) | no disponible | no disponible | VLA / manipulación LIBERO | CC-BY-NC-4.0 (presumible) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos checkpoints ni frente a otras políticas VLA en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial; cualquier despliegue en producción con fines lucrativos requiere autorización expresa.
- Entrenado exclusivamente en simulación (RoboCasa): no hay evidencia de transferencia a robots reales ni de robustez ante variaciones físicas.
- Dataset reducido: ~50 demostraciones por tarea y 24 tareas limitan la generalización a entornos no vistos.
- Riesgo de alucinación visual: la predicción de representaciones futuras puede divergir de la realidad, afectando la planificación.
- Idiomas y sesgos: no se documentan sesgos conocidos ni cobertura lingüística.
- Sin benchmarks publicados: no es posible cuantificar su rendimiento frente a alternativas.
- Dependencia de entornos simulados aislados (venvs propios), lo que complica la integración en pipelines estándar.
- Formato `.pth.tar` no estándar para despliegue ligero; requiere el código del repositorio LaLa-World.

## Enlaces

- Hugging Face: https://huggingface.co/LaLa-World/lala-policy-robocasa50
- Paper: https://huggingface.co/papers/2610.27851
- Project page: https://june-page.github.io/lala-world/
- Repositorio GitHub: https://github.com/junha1125/LaLa-World
- Checkpoint LIBERO: https://huggingface.co/LaLa-World/lala-policy-libero
- Checkpoint RoboCasa 300: https://huggingface.co/LaLa-World/lala-policy-robocasa300
- Decoder: https://huggingface.co/LaLa-World/lala-decoder-siglip2-so400m
- Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- README de evaluación: https://github.com/junha1125/LaLa-World/blob/main/evals/lala_policy/README.md
