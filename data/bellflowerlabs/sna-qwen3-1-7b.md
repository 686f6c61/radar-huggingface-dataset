# BellflowerLabs/SNA-Qwen3-1.7B

## Resumen

BellflowerLabs/SNA-Qwen3-1.7B es un repositorio de investigación que contiene 16 conjuntos independientes de pesos de enrutamiento (routers) entrenados sobre el modelo base Qwen/Qwen3-1.7B congelado. No se trata de un modelo de lenguaje autónomo, sino de un artefacto de interpretabilidad mecanicista orientado a la activación selectiva de neuronas (Selective Neuron Activation, SNA) en las capas MLP del transformer. El objetivo es aprender máscaras de selección de canales por token que permitan estudiar cómo se distribuye el cómputo en la red y qué subconjuntos de neuronas son suficientes para reproducir la distribución del modelo docente.

El repositorio cubre anchos activos que van del 50 % (3.072 canales por capa) hasta el 0,1 % (6 canales por capa), con dos semillas (13 y 37) por configuración, lo que da los 16 checkpoints mencionados. Cada checkpoint incluye un fichero `routers.pt` para evaluación y un `resume.pt` con el estado terminal del optimizador. El tamaño total del repositorio es de 13,2 GB, coherente con almacenar los estados completos de entrenamiento en FP32 para routers de rango 128.

Su relevancia actual es metodológica: proporciona un banco reproducible de políticas de enrutamiento a distinta anchura para analizar el compromiso entre dispersión de activaciones y fidelidad al modelo original, así como para estudiar el comportamiento agéntico bajo restricciones de activación. El autor advierte explícitamente de que no se reclama ninguna aceleración de inferencia ni competencia agéntica validada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Routers de rango 128 sobre las capas MLP del transformer Qwen3-1.7B (28 capas físicas, 0-27) |
| Parámetros totales | No disponible para los routers; el modelo base Qwen3-1.7B tiene 1.700 millones |
| Parámetros activos | No aplica (no es MoE; es enrutamiento selectivo de canales MLP) |
| Longitud de contexto | No disponible (heredada del base Qwen3-1.7B, no especificada en la model card) |
| Tipos de cuantización | No disponible (checkpoints en FP32 para routers y BF16 para el base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`routers.pt`, `resume.pt`); modelo base en safetensors aparte |

## Arquitectura y entrenamiento

Los routers son proyecciones sin sesgo de rango 128 que operan sobre la entrada normalizada post-atención de cada capa MLP física (capas 0 a 27). Para cada token se calculan 6.144 puntuaciones (concatenando la proyección con su negativa, aplicando SiLU y una proyección de salida con sesgo), se estandarizan con layer normalization (épsilon 1e-5) y se seleccionan los k canales con mayor puntuación, rompiendo empates por ID de canal ascendente. La máscara resultante se aplica al intermedio SwiGLU con signo antes de la proyección down. La política A enruta todas las capas; la política B omite los routers de los extremos y usa MLPs densos en esas capas. Las cachés deben reconstruirse para cada política.

El entrenamiento consistió en 1.024 actualizaciones AdamW con 8.192 slots programados, dos filas de 4.096 tokens por actualización, y objetivos duales procedentes de texto general e historiales de agente simulados. La función de pérdida combina KL forward contra la distribución del profesor más 0,1 veces una pérdida residual normalizada. El modelo base se mantuvo en BF16 y los routers de rango 128 en FP32. Se entrenaron dos semillas (13 y 37) para cada ancho activo: 50 % (3.072 canales), 40 % (2.458), 30 % (1.843), 20 % (1.229), 10 % (614), 5 % (307), 1 % (61) y 0,1 % (6).

## Capacidades

- No es un modelo de lenguaje utilizable de forma directa: requiere cargar Qwen3-1.7B por separado y aplicar los routers como restricción de activación.
- Selección de canales MLP por token con ancho configurable entre 6 y 3.072 canales por capa.
- Evaluación de fidelidad al modelo docente mediante KL forward y pérdida residual normalizada.
- Soporte de dos políticas de enrutamiento (A: todas las capas; B: endpoints densos).
- Reproducibilidad mediante dos semillas independientes por configuración y verificación con SHA256SUMS.
- No incluye generación de texto, tool calling, agentes, visión ni capacidades multilingües propias; estas dependen exclusivamente del modelo base Qwen3-1.7B.

## Casos de uso

- Investigación en interpretabilidad mecanicista: analizar qué subconjuntos de canales MLP son suficientes para preservar la distribución de salida del modelo original a distintos niveles de dispersión (50 % a 0,1 %).
- Estudio de compresión estructurada: comparar la degradación de fidelidad (KL forward y pérdida residual) frente al ancho activo para informar futuras técnicas de poda o enrutamiento disperso.
- Análisis de comportamiento agéntico bajo restricción: los objetivos de entrenamiento incluyen historiales de agente simulados, lo que permite estudiar cómo la dispersión afecta a la planificación multi-paso y al encadenamiento de llamadas a herramientas.
- Reproducción de experimentos: los checkpoints `resume.pt` con estado terminal del optimizador permiten reanudar o auditar el entrenamiento con las mismas semillas y configuración.
- Benchmarking de políticas de enrutamiento: comparar la política A (todas las capas enrutadas) frente a la B (endpoints densos) sobre las mismas cachés reconstruidas.
- Docencia y divulgación: servir como ejemplo reproducible de cómo se entrena un router de activación selectiva sobre un transformer congelado con objetivos duales texto/agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama aceleración de inferencia ni competencia agéntica validada, y que las comprobaciones de desarrollo detectaron fallos frecuentes al detener tras una sola llamada a herramienta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 13,2 GB, pero contiene 16 checkpoints completos; cada checkpoint individual es sustancialmente menor. Los routers en FP32 de rango 128 sobre 28 capas y 6.144 puntuaciones por token implican un consumo de memoria moderado en comparación con el modelo base.
- GPU recomendadas: no disponibles. Al operar sobre Qwen3-1.7B en BF16, el modelo base requiere aproximadamente 3,5-4 GB de VRAM para pesos, más overhead de activaciones y KV cache.
- Compatibilidad con GPU de consumo: previsiblemente sí en GPUs con 8 GB o más (RTX 3060, RTX 4060, RTX 4090), aunque no está confirmado en la información proporcionada.
- Opciones de despliegue: carga mediante PyTorch con `torch.load(path, map_location="cpu", weights_only=True)` y acceso a `state["routers"]`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte de que los productos densos se siguen calculando, por lo que no hay ganancia de velocidad.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de enrutamiento selectivo de canales MLP sobre Qwen3-1.7B ni artefactos equivalentes de interpretabilidad mecanicista con esta configuración de anchos activos.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar Qwen3-1.7B por separado en la revisión `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`.
- Los productos densos se siguen calculando, por lo que no hay aceleración de inferencia demostrada.
- No se reclama competencia agéntica validada; las comprobaciones de desarrollo encontraron fallos frecuentes al detener tras una sola llamada a herramienta.
- La confirmación independiente y los análisis causales están incompletos según el propio autor.
- Las restricciones de activación son a profundidad física fija; las cachés deben reconstruirse para cada política de enrutamiento.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles.
- Los checkpoints son de investigación; no deben tratarse como modelos listos para producción.
- Cargar ficheros con `torch.load` requiere `weights_only=True` y verificación con SHA256SUMS por seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BellflowerLabs/SNA-Qwen3-1.7B
- Dataset complementario de máscaras por token: https://huggingface.co/datasets/BellflowerLabs/SNA-Qwen3-1.7B-Token-Masks
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
