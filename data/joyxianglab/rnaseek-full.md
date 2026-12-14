# JoyXiangLab/rnaseek-full

## Resumen

RNASeek es un conjunto de modelos y artefactos de investigación desarrollado por JoyXiangLab para tareas de biología computacional centradas en ARN. El repositorio `rnaseek-full` agrupa checkpoints preentrenados, datasets fijos, benchmarks y material de análisis para la predicción de eficiencia catalítica de ribozimas, la predicción de estabilidad del ARN mediada por regiones 3′ UTR, la generación supervisada de secuencias y el ajuste fino mediante aprendizaje por refuerzo (GRPO). No se trata de un único modelo generativo de propósito general, sino de un archivo de investigación reproducible con múltiples componentes.

El paquete incluye dos inicializaciones principales: `RNASeek-regression-pretrained/`, empleada como punto de partida para ambas tareas de regresión, y `RNASeek-lm-pretrained/`, un modelo de lenguaje causal con tokenizador propio orientado a la generación de secuencias. Además, incorpora servicios de recompensa para eficiencia catalítica y estabilidad, prompts fijos para GRPO y artefactos de benchmark para codificadores y GEMORNA. La relevancia actual reside en que ofrece una infraestructura completa y reproducible para el diseño de secuencias de ARN, un área donde escasean los pipelines abiertos con datos y caches versionados.

El repositorio es de gran tamaño (aproximadamente 1039 GB según Hugging Face, y unos 475 GB según la model card para el archivo completo), lo que refleja la inclusión de datos de secuenciación en bruto, alineamientos procesados, índices y caches inmutables de generación y análisis. La información disponible no detalla la arquitectura interna de los checkpoints ni el número de parámetros, por lo que varios datos técnicos deben considerarse no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje causal y modelos de regresión; detalles no especificados) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (según tags del repositorio); no se detalla el conjunto completo |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna de los checkpoints. El repositorio describe dos inicializaciones: un modelo de regresión preentrenado (`RNASeek-regression-pretrained/`) que sirve de base para las tareas de predicción de eficiencia catalítica de ribozimas y de estabilidad mediada por 3′ UTR, y un modelo de lenguaje causal preentrenado (`RNASeek-lm-pretrained/`) con tokenizador personalizado para generación de secuencias. El stack de generación utiliza Transformers 4.57.6 y TRL 0.23.1, mientras que el stack de benchmarks de codificadores emplea Transformers 5.5.4 y MultiMolecule 0.2.1. También se incluye un backend basado en Evo 2 1B adaptado a BF16 para benchmarks de regresión, con Torch 2.7.1 y Vortex 1.1.0.

El entrenamiento combina preentrenamiento, ajuste supervisado para generación y ajuste fino con GRPO (aprendizaje por refuerzo con recompensas específicas de eficiencia catalítica y estabilidad). La model card menciona servicios de recompensa, prompts fijos y caches inmutables de generación y análisis, lo que indica un esfuerzo por garantizar la reproducibilidad. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO más allá del GRPO citado. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de regresión de eficiencia catalítica de ribozimas.
- Predicción de regresión de estabilidad del ARN mediada por regiones 3′ UTR.
- Generación supervisada de secuencias de ARN (ribozimas y UTR).
- Ajuste fino mediante GRPO con servicios de recompensa de eficiencia y estabilidad.
- Benchmarking de codificadores y comparación con GEMORNA.
- Evaluación con el modelo Evo 2 1B adaptado a BF16 para tareas de regresión.
- Soporte de inferencia en CPU para regresión y renderizado de figuras; entrenamiento completo orientado a GPU NVIDIA.
- Idiomas: inglés (documentación y artefactos).

## Casos de uso

- Diseño de ribozimas con eficiencia catalítica mejorada: el modelo de regresión permite puntuar candidatos y el pipeline de generación supervisada propone secuencias, que luego se filtran por la recompensa de eficiencia.
- Optimización de regiones 3′ UTR para estabilidad del ARNm: se emplea el checkpoint de regresión de estabilidad para evaluar variantes y el servicio de recompensa para guiar la generación.
- Ajuste por refuerzo de generadores de secuencias: los prompts fijos y los servicios de recompensa permiten reproducir experimentos GRPO sobre ribozimas y UTR sin redefinir el entorno.
- Reproducción de benchmarks de codificadores de ARN: el entorno `rnaseek-benchmark` con MultiMolecule facilita comparar codificadores frente a GEMORNA en las mismas particiones de datos.
- Evaluación comparativa con Evo 2 1B: el entorno `rnaseek-evo2` permite ejecutar benchmarks de regresión con un backend BF16 en GPUs Ampere o superiores.
- Investigación reproducible en biología del ARN: los caches inmutables de generación y análisis y los datasets fijos permiten replicar figuras y resultados sin regenerar los datos científicos.
- Análisis de estabilidad funcional en contextos virales: el subproyecto `regression_stability_functionalviral/` incluye datos y resultados de espacio de diseño para este escenario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona artefactos de benchmark y resultados de figuras, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K u otras métricas) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los smoke tests de GPU se realizaron en dispositivos de aproximadamente 48 GB.
- GPU recomendadas: NVIDIA con CUDA; el backend Evo 2 requiere Linux x86-64 y GPU Ampere o superior.
- Cabe en GPU de consumo: no confirmado; el entrenamiento completo está pensado para GPUs NVIDIA adecuadas y la memoria depende del checkpoint, la longitud de secuencia y el tamaño de batch.
- Opciones de despliegue: entornos Conda separados (`rnaseek`, `rnaseek-benchmark`, `rnaseek-evo2`) creados con `setup_env.sh`; inferencia de regresión y renderizado de figuras en CPU; entrenamiento en GPU.
- Latencia y throughput: no disponibles.
- Almacenamiento: el archivo completo ocupa aproximadamente 475 GB (1039 GB según el tamaño del repo en Hugging Face), más espacio para entornos y caches.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RNASeek | no disponible | no disponible | Regresión y generación de ARN | no disponible | Hugging Face (JoyXiangLab/rnaseek-full) |
| GEMORNA | no disponible | no disponible | Generación de ARN | no disponible | Referenciado como benchmark en el repositorio |
| Evo 2 1B | 1B (según denominación) | no disponible | Modelo genómico | no disponible | Backend adaptado incluido en el repositorio |

No se dispone de datos suficientes para una comparación cuantitativa de rendimiento entre estos modelos.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede confirmar el uso comercial.
- El repositorio es un archivo de investigación de gran tamaño; la descarga completa requiere espacio y cuota considerables.
- El entrenamiento completo no está validado en Windows nativo ni macOS; se recomienda Linux x86-64 o WSL2 con soporte GPU NVIDIA.
- El backend Evo 2 no es un backend de inferencia en CPU.
- Los entornos deben mantenerse separados; combinar los ficheros de requisitos puede romper la reproducibilidad.
- No se detallan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma más allá del inglés.
- La información sobre arquitectura, parámetros y cuantización es insuficiente para evaluar el rendimiento en producción.
- No se deben regenerar los caches publicados; están pensados para su descarga y reutilización.

## Enlaces

- Hugging Face: https://huggingface.co/JoyXiangLab/rnaseek-full
- Preprint bioRxiv: https://www.biorxiv.org/content/10.64898/2026.09.24.754173v1
- Overview (PDF): https://huggingface.co/JoyXiangLab/rnaseek-full/resolve/main/overview_for_repo.pdf
- Imagen de overview: https://huggingface.co/JoyXiangLab/rnaseek-full/resolve/main/overview_for_repo.png
