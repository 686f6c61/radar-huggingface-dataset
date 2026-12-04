# Emily-Hui-123/Cosmos-Edge-Policy-Task2

## Resumen

Cosmos Edge Policy — LIBERO-Spatial Task2 es un checkpoint de política de acción robótica (action policy) para el modelo Cosmos Edge, publicado por el usuario Emily-Hui-123 en Hugging Face. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) sobre un world model congelado denominado "C-group post-12k", orientado a la tarea Task2 del benchmark LIBERO-Spatial, que evalúa manipulación robótica con variaciones espaciales.

El artefacto liberado no es un modelo completo ni un paquete `from_pretrained` de Transformers, sino un state dictionary de PyTorch (`policy.pt`) con 549 tensores regulares de política, con nombres de clave compatibles con el wrapper RLinf Cosmos3. El autor reporta un 74% de éxito inicial en simulador y un máximo histórico descriptivo del 100% (50/50) sobre los mismos 50 estados iniciales evaluados repetidamente, sin que se trate de una evaluación nueva o de una confirmación independiente en held-out.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, sin benchmarks estándar de NLP publicados, y cuya utilidad depende de reproducir el entorno de ejecución exacto del repositorio de código asociado. Es material de referencia para quienes trabajan en políticas robóticas post-entrenadas con RL sobre world models, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de acción sobre Cosmos Edge (world model congelado "C-group post-12k"); wrapper RLinf Cosmos3; detalles internos de la arquitectura no disponibles |
| Parametros totales | no disponible (el checkpoint contiene 549 tensores de política; el recuento de parámetros no se publica) |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 según el ejemplo de carga) |
| Idiomas soportados | no disponible (modelo orientado a robótica, no a texto) |
| Licencia | openmdw-1.1 (etiquetada como `license: other` en Hugging Face) |
| Formato de pesos | PyTorch state dictionary (`policy.pt`), más `manifest.json` con SHA-256 de tensores y ficheros; no es un paquete `from_pretrained` |

## Arquitectura y entrenamiento

El checkpoint es el resultado de aplicar GRPO (Group Relative Policy Optimization) sobre una política de acción Cosmos Edge dentro de un world model congelado identificado como "C-group post-12k". El pipeline de post-entrenamiento y los requisitos de entorno están documentados en el repositorio `cosmos-edge-post-training` del autor. No se proporcionan detalles sobre el número de tokens, la composición del dataset de entrenamiento ni la configuración exacta del bucle de RL más allá de la mención a GRPO.

El artefacto liberado es exclusivamente de inferencia: incluye 549 tensores regulares de política con los nombres de clave del wrapper RLinf Cosmos3, y excluye explícitamente optimizer, scheduler, trainer, RNG, rutas de origen y metadatos de paso de checkpoint. Por tanto, no permite reanudar el entrenamiento GRPO, solo sustituir el estado de una política construida con los assets correspondientes (processor, VAE y `policy-init`) en el runtime de la tarea. La carga se realiza con `torch.load(..., weights_only=True)` y `load_state_dict(state, strict=True)` sobre un modelo instanciado con `get_model(cfg, torch_dtype=torch.bfloat16)`.

## Capacidades

- Generación de acciones robóticas para la tarea Task2 de LIBERO-Spatial (manipulación con variaciones espaciales).
- Integración con el wrapper RLinf Cosmos3 para carga de estado de política.
- Inferencia determinista sujeta a la receta de evaluación del repositorio de código (prompt específico de tarea, muestreo determinista, normalización, manejo del gripper, orden de cámaras y estados de reset canónicos).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes multi-paso ni multilingüismo.
- No se documenta modo de razonamiento (thinking) ni procesamiento de audio.

## Casos de uso

- Reproducción de experimentos de RL sobre world models: cargar `policy.pt` en el runtime de la tarea para verificar el estado de política reportado y comparar con el máximo histórico del 100% sobre los 50 estados iniciales fijos.
- Investigación en post-entrenamiento con GRPO: servir como punto de partida o referencia para estudiar cómo el ajuste con RL modifica una política de acción sobre un world model congelado.
- Evaluación comparativa de políticas robóticas en LIBERO-Spatial: usar el checkpoint como baseline en experimentos propios, teniendo en cuenta que la métrica reportada es un máximo descriptivo de una sola semilla.
- Docencia y divulgación en robótica con aprendizaje por refuerzo: ilustrar el flujo completo de un pipeline de post-entrenamiento (world model congelado, GRPO, checkpoint de inferencia) con código de carga reproducible.
- Auditoría de artefactos de modelos: el `manifest.json` con SHA-256 de tensores y ficheros permite verificar la integridad del checkpoint y practicar flujos de validación con `sha256sum -c SHA256SUMS`.
- Desarrollo de infraestructura de despliegue robótico: integrar el state dictionary en un runtime RLinf Cosmos3 propio para probar la sustitución de estado y el pipeline de inferencia en simulador.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los siguientes:

| Metrica | Valor |
|---|---|
| Éxito inicial en simulador (Task2) | 74% |
| Máximo histórico en simulador (Task2) | 100% (50/50) |
| Naturaleza de la métrica | Máximo descriptivo de una sola semilla sobre los mismos 50 estados iniciales evaluados repetidamente; no es una evaluación nueva ni una confirmación independiente en held-out |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que el éxito predicho por el world model es una métrica distinta y no debe confundirse con el éxito en simulador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,7 GB, lo que da una cota inferior aproximada del espacio en disco de los pesos, pero no se especifica el consumo en GPU.
- GPU recomendadas: no disponible. El ejemplo de carga usa `torch_dtype=torch.bfloat16`, lo que sugiere hardware con soporte BF16 (A100, H100, RTX 4090 o similares), pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada. El autor indica que no se ejecutó ningún despliegue en GPU ni reproducción fresca de la tasa de éxito durante el empaquetado.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el único camino descrito es el runtime RLinf Cosmos3 con los assets processor, VAE y `policy-init`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de política robótica comparables ni datos que permitan establecer una comparación rigurosa de parámetros, contexto, rendimiento o licencia con alternativas de la misma categoría.

## Limitaciones y advertencias

- El 100% reportado es un máximo histórico descriptivo de una sola semilla sobre 50 estados iniciales fijos, no una evaluación independiente en held-out; no debe interpretarse como rendimiento esperado en estados nuevos.
- El autor confirma que no se ejecutó despliegue en GPU ni reproducción fresca de la tasa de éxito durante el empaquetado.
- El checkpoint es solo de inferencia: no contiene optimizer, scheduler, trainer, RNG ni metadatos de paso, por lo que no sirve para reanudar el entrenamiento GRPO.
- No es un paquete `from_pretrained` de Transformers; requiere construir la política Cosmos3 con los assets correspondientes y cargar el state dict con `strict=True`.
- La reproducibilidad depende de mantener el prompt específico de tarea, el muestreo determinista, la normalización, el manejo del gripper, el orden de cámaras y los estados de reset canónicos de la receta de código.
- El world model congelado y el checkpoint de recompensa son assets separados no incluidos en este repositorio.
- Licencia openmdw-1.1 (etiquetada como `other`): el uso queda sujeto a la licencia incluida y a las licencias de los assets dependientes; conviene revisar `LICENSE` antes de cualquier uso comercial.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática, dado que el modelo no es de propósito general.
- El repositorio presenta cero descargas y cero likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Emily-Hui-123/Cosmos-Edge-Policy-Task2
- Repositorio de código y requisitos de entorno: https://github.com/huiliu0424/cosmos-edge-post-training
