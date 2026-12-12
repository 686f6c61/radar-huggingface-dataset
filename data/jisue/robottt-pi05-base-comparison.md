# jisue/robottt-pi05-base-comparison

## Resumen

RoboTTT pi05 base comparison es un artefacto de investigación publicado en Hugging Face por el usuario jisue, orientado a robótica y, más concretamente, al entrenamiento en tiempo de test (test-time training, TTT) sobre el modelo base pi05_base. No se trata de un modelo de lenguaje generalista, sino de un repositorio de experimentos que contiene checkpoints, datos procesados, código y registros de progreso de una comparación entre dos diseños de adaptación TTT sobre la misma base pi05 convertida.

El experimento compara dos condiciones: un diseño TTT ligero de cuatro capas que añade 561.540 parámetros entrenables, y el núcleo OpenTau fijado en las 18 capas con 85.319.824 parámetros. Ambas condiciones emplean el mismo pi05_base convertido, los mismos episodios de entrenamiento (0 a 59) y de desarrollo (60 a 69), la misma configuración T32/stride1/S8 y la misma programación de ruido guardada. El autor advierte explícitamente de que se trata de un pipeline común nuevo y no de una reproducción del entrenador histórico completo de OpenTau.

El repositorio ocupa 114,8 GB e incluye pesos en formato safetensors, el entorno de ejecución empaquetado, contratos de preprocesado, hashes de procedencia y métricas de progreso. Su relevancia es acotada: es un respaldo de experimento en curso, con actualizaciones cada cinco minutos mientras el proceso de copia está activo, y no una versión lista para producción. Las ejecuciones etiquetadas como smoke son comprobaciones de integración de dos actualizaciones, no experimentos completos de 3000 actualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en pi05_base (modelo de robótica tipo vision-language-action); adaptación TTT ligera de cuatro capas o núcleo OpenTau de 18 capas según condición |
| Parametros totales | No disponible como cifra única; el repositorio incluye la base convertida y los checkpoints de ambas condiciones |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura parte de pi05_base, un modelo de robótica que genera acciones a partir de observaciones y que en este repositorio se emplea como base congelada o parcialmente adaptada. Sobre esa base se aplican dos variantes de test-time training: una de cuatro capas ligeras con 561.540 parámetros entrenables añadidos y otra que fija el núcleo OpenTau en las 18 capas con 85.319.824 parámetros. El entrenamiento usa pérdida de flow matching y una configuración de secuencia T32 con stride 1 y S8, con episodios de entrenamiento 0 a 59 y de desarrollo 60 a 69.

El pipeline incorpora contratos de preprocesado compartidos entre ambos métodos, hashes de tensores de secuencia verificados de forma cruzada y una caché acotada de 2 GiB en RAM para generar prefijos del VLM bajo demanda, sin escribir tensores de prefijo grandes en almacenamiento efímero. El entorno Python exacto se archiva como `environment/runtime-env.tar.gz` con manifiesto de checksums, y la reanudación se realiza con `python3 scripts/resume_comparison.py`, preservando el estado del optimizador y del generador de números aleatorios. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control robótico mediante generación de acciones condicionada por observaciones, heredado de la base pi05.
- Adaptación en tiempo de test mediante TTT ligero o núcleo OpenTau, según la condición evaluada.
- Evaluación comparativa controlada con episodios de desarrollo separados (60 a 69).
- Registro de métricas separadas de pérdida de flow matching y de éxito en simulador.
- Reanudación determinista de experimentos con estado de optimizador y RNG preservado.
- Verificación de integridad mediante hashes de secuencia y manifiestos de respaldo.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general o audio en la información disponible.

## Casos de uso

- Investigación en test-time training para robótica: el repositorio permite reproducir y comparar dos diseños de adaptación TTT sobre una misma base pi05, con episodios y programación de ruido idénticos, lo que aísla el efecto del diseño de adaptación.
- Auditoría de experimentos: los manifiestos de respaldo, los hashes de procedencia y los contratos de preprocesado permiten verificar que los checkpoints corresponden a las condiciones declaradas y detectar desviaciones.
- Reanudación de entrenamientos largos: el script de reanudación y el archivo de entorno permiten retomar ejecuciones interrumpidas sin perder estado del optimizador ni del RNG, útil en clústeres con reinicios frecuentes.
- Desarrollo de pipelines de evaluación en simulador: la separación entre pérdida de flow matching y éxito en simulador sirve de plantilla para montar evaluaciones pareadas que no confundan métricas de optimización con métricas de tarea.
- Estudio de eficiencia de parámetros: la comparación entre 561.540 y 85.319.824 parámetros entrenables añadidos permite analizar el compromiso entre capacidad de adaptación y coste computacional.
- Reproducción de entornos: el archivo `runtime-env.tar.gz` con checksums facilita reconstruir el entorno Python exacto en otra máquina, reduciendo discrepancias de dependencias en experimentos de robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que las métricas finales aparecen en `progress/comparison-results.json` solo tras completar las evaluaciones pareadas, y que ni la pérdida de flow matching ni el éxito en simulador deben inferirse de un checkpoint smoke.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 114,8 GB e incluye pesos safetensors de la base y de los checkpoints, pero no se detalla el tamaño por checkpoint ni la precisión.
- GPU recomendadas: no disponible. Por el tamaño del artefacto y el carácter de investigación, se requiere almacenamiento amplio y probablemente GPU de centro de datos, pero no se confirma en la información.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el flujo previsto es la ejecución de scripts de entrenamiento y evaluación del propio repositorio (`scripts/resume_comparison.py`).
- Latencia y throughput: no disponibles. La caché de prefijos VLM está acotada a 2 GiB de RAM, lo que condiciona el rendimiento en máquinas con memoria limitada, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros añadidos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RoboTTT pi05 base comparison (TTT ligero) | 561.540 | No disponible | No disponible | Hugging Face (jisue) |
| RoboTTT pi05 base comparison (OpenTau 18 capas) | 85.319.824 | No disponible | No disponible | Hugging Face (jisue) |
| pi05_base original | No disponible | No disponible | No disponible | No disponible en la información |

No se dispone de datos de rendimiento comparativo ni de especificaciones de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Es un respaldo de experimento en curso, no un modelo final ni una release estable; el contenido cambia cada cinco minutos mientras el proceso de copia está activo.
- Las ejecuciones smoke son comprobaciones de integración de dos actualizaciones y no deben interpretarse como resultados de los experimentos de 3000 actualizaciones.
- La comparación es un pipeline común nuevo y no reproduce el entrenador histórico completo de OpenTau, por lo que las conclusiones no son directamente extrapolables a trabajos previos.
- La licencia no está disponible, lo que impide determinar si el uso comercial está permitido.
- No se documentan idiomas soportados ni sesgos conocidos; al ser un modelo de robótica, los riesgos de alucinación textual no aplican de forma directa, pero sí los fallos de política de acción en entornos reales.
- El tamaño del repositorio (114,8 GB) y la dependencia de un entorno Python archivado complican el despliegue en infraestructuras modestas.
- No se publican métricas finales; cualquier evaluación de rendimiento basada en checkpoints intermedios es inválida según el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/jisue/robottt-pi05-base-comparison
- Estado de la comparación: `progress/comparison-status.json` (dentro del repositorio)
- Manifiesto de respaldo: `backup-manifest.json` (dentro del repositorio)
- Resultados finales: `progress/comparison-results.json` (dentro del repositorio)
- Procedencia de la base: `provenance/base_comparison_assets.json` (dentro del repositorio)
- Estado del respaldo de activos: `progress/hf-assets-backup-status.json` (dentro del repositorio)
- Estado del respaldo del entorno: `progress/hf-runtime-backup-status.json` (dentro del repositorio)
- Script de reanudación: `scripts/resume_comparison.py` (dentro del repositorio)
