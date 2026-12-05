# dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO

## Resumen

RECAP-22835 es un artefacto de investigación en robótica que empaqueta una política de control entrenada para el benchmark LIBERO-Spatial, junto con los materiales de entrenamiento que la rodean: 500 trayectorias de simulador, un modelo de mundo de doble vista entrenado por el autor, un modelo de recompensa y la configuración de un pipeline de PPO+GRPO sobre ocho GPU. Lo publica el usuario dyk111zn en Hugging Face y no es un modelo de lenguaje: es un conjunto de pesos de política, checkpoints de modelo de mundo y datos de recolección orientados a manipulación robótica.

La relevancia del repositorio es metodológica más que de producto. La model card documenta que la política inicial alcanza 434/500 éxitos (86,8 %) en LIBERO-Spatial, que el modelo de mundo Cosmos se continuó entrenando 2000 pasos desde el paso 4000 hasta un checkpoint EMA en el paso 6000, y que los dos primeros intentos de PPO abortaron antes de la primera actualización. El repositorio incluye la receta FSDP corregida validada en CPU monoproceso, pero el entrenamiento en ocho GPU y el bucle cerrado con el modelo de mundo quedan pendientes de verificación.

El tamaño del repositorio es de 0,0 GB según los metadatos, lo que sugiere que los pesos y datos pueden no estar materializados o que el cálculo de tamaño no refleja el contenido real. La licencia no está disponible y el único idioma declarado es el chino, con documentación de traspaso en ese idioma. No se trata, por tanto, de un modelo listo para producción, sino de un paquete de reproducibilidad para investigación en aprendizaje por refuerzo aplicado a robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para robótica (no especificada en detalle) más modelo de mundo Cosmos de doble vista; pipeline PPO+GRPO con FSDP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) en documentación; el modelo opera sobre observaciones del simulador LIBERO, no sobre texto |
| Licencia | no disponible (existe un NOTICE.txt con aclaraciones de licencia de pesos y dependencias, sin texto de licencia declarado) |
| Formato de pesos | checkpoints PyTorch (`.pt` para el modelo de mundo, p. ej. `wm/checkpoints/step_006000.pt`); datos en HDF5 empaquetados en tar; JSON para configuración y manifiestos |

## Arquitectura y entrenamiento

El repositorio combina tres piezas. La primera es una política RECAP con CFG=1.0 que actúa como punto de partida y que fue evaluada en LIBERO-Spatial con 434/500 éxitos (86,8 %). La segunda es un modelo de mundo de doble vista, basado en Cosmos, que se continuó entrenando desde el paso 4000 durante 2000 pasos adicionales hasta el paso 6000, cuyo peso final es una media exponencial (EMA). La tercera es un modelo de recompensa alojado en `reward/`, que se usa junto con el modelo de mundo para el bucle de optimización por refuerzo.

El entrenamiento por refuerzo emplea PPO y GRPO distribuidos con FSDP sobre ocho GPU. La model card indica que los dos primeros intentos de PPO se interrumpieron antes de la primera actualización, y que la receta FSDP corregida solo se ha validado en un proceso en CPU. Por tanto, la actualización en ocho GPU y la tasa de éxito del bucle cerrado con el modelo de mundo no están verificadas. El repositorio conserva los estados completos del optimizador para permitir la reanudación, además de la configuración de ejecución, el estado de la cola y los registros en `run/`. Los datos de recolección incluyen 500 trayectorias de simulador en HDF5 con marcas de tiempo en nanosegundos preservadas.

## Capacidades

- Control robótico en el benchmark LIBERO-Spatial: la política genera acciones para tareas de manipulación espacial en el simulador.
- Modelado de mundo de doble vista: el checkpoint de Cosmos predice la evolución del entorno para su uso en planificación o entrenamiento por refuerzo.
- Modelo de recompensa: permite puntuar trayectorias para optimización por RL.
- Entrenamiento por refuerzo con PPO y GRPO sobre configuración FSDP de ocho GPU (receta corregida validada solo en CPU monoproceso).
- Reanudación de entrenamiento: se incluyen estados completos del optimizador y checkpoints EMA.
- Reproducibilidad: manifiestos de artefactos, sumas SHA-256 y dependencias externas fijadas por versión.
- No dispone de capacidades de generación de texto, código, matemáticas, visión general, tool calling ni razonamiento multi-paso en el sentido de un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de RL en robótica: el paquete permite descargar la política, el modelo de mundo, el modelo de recompensa y los datos para repetir la evaluación de 434/500 en LIBERO-Spatial y comparar con variantes propias.
- Investigación en modelos de mundo: el checkpoint EMA del paso 6000 y el estado del optimizador permiten estudiar la dinámica aprendida de doble vista y continuar el entrenamiento desde un punto documentado.
- Desarrollo de recetas distribuidas con FSDP: la configuración corregida y los registros de fallo de los dos intentos de PPO sirven como material de depuración para quien monte pipelines PPO+GRPO en ocho GPU.
- Evaluación de modelos de recompensa: `reward/` se puede usar para puntuar trayectorias nuevas y medir la correlación entre recompensa aprendida y éxito real en el simulador.
- Análisis de datos de recolección: las 500 trayectorias HDF5 con marcas de tiempo en nanosegundos permiten estudios de sincronización, calidad de demostraciones y sesgos de recolección.
- Docencia y formación: el paquete de traspaso en chino, con comandos de descarga, recuperación y reintento, sirve para ilustrar un flujo completo de experimento fallido y su recuperación.
- Punto de partida para ablaciones: al incluir política inicial, modelo de mundo padre y checkpoints, se pueden aislar contribuciones de cada componente en el rendimiento final.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| LIBERO-Spatial (política inicial, CFG=1.0) | 434/500 éxitos (86,8 %) | Evaluación original incluida en el repositorio |
| PPO+GRPO en ocho GPU | sin resultado | Dos intentos abortados antes de la primera actualización |
| Bucle cerrado con modelo de mundo | sin resultado | Pendiente de medición según la model card |
| Modelo de mundo Cosmos | sin métrica publicada | Entrenado 2000 pasos desde el paso 4000 hasta el 6000 (EMA) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño de la política y del checkpoint de Cosmos, que no se declara.
- GPU recomendadas: el pipeline de entrenamiento está diseñado para ocho GPU con FSDP; no se especifican modelos concretos (A100, H100 u otros).
- GPU de consumo: no disponible; no hay datos que permitan confirmar que la política o el modelo de mundo quepan en una RTX 4090 u otra GPU de consumo.
- Despliegue: no se documentan opciones de servicio como vLLM, llama.cpp, Ollama o TGI; el repositorio está orientado a ejecución de scripts de entrenamiento y evaluación en PyTorch.
- Latencia y throughput: no disponibles.
- Almacenamiento: el tamaño del repositorio figura como 0,0 GB, pero incluye pesos, datos HDF5 y estados de optimizador; conviene verificar el tamaño real tras la descarga con `sha256sum -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RECAP-22835-LIBERO-Spatial-PPO-GRPO | Política robótica + modelo de mundo para LIBERO-Spatial | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| Políticas base para LIBERO (p. ej. difusión o BC sobre LIBERO) | Política robótica | no disponible | no disponible | variable | no disponible en la información proporcionada |
| Cosmos (modelo de mundo base) | Modelo de mundo | no disponible | no disponible | no disponible | Dependencia externa referenciada en `public_sources.json` |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas; la información proporcionada no incluye parámetros, contextos ni resultados de modelos comparables.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje: no debe evaluarse con benchmarks de texto, código o matemáticas.
- Los dos intentos de PPO abortaron antes de la primera actualización; la receta FSDP corregida solo se validó en CPU monoproceso, por lo que el entrenamiento distribuido no está demostrado.
- La tasa de éxito del bucle cerrado con el modelo de mundo no se ha medido; el 86,8 % corresponde únicamente a la política inicial en evaluación.
- La licencia no está declarada; el uso comercial requiere revisar `NOTICE.txt` y las licencias de las dependencias externas (Cosmos y otras).
- El tamaño del repositorio figura como 0,0 GB, lo que puede indicar que los artefactos no están completamente materializados; verificar antes de asumir disponibilidad.
- La documentación está en chino; no hay traducción oficial al castellano ni al inglés.
- El modelo está especializado en LIBERO-Spatial; no hay evidencia de generalización a otros entornos o tareas robóticas.
- Riesgo de sobreajuste al simulador y de brecha sim-to-real no cuantificada.
- No se documentan sesgos, pero al tratarse de datos de simulador, las distribuciones de escenas y objetos pueden ser limitadas.
- No hay resultados publicados sobre alucinación o robustez fuera de distribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO
- Documento de traspaso en chino: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/docs/recap22835_cfg1_handoff.md
- Dependencias públicas con versiones y SHA-256: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/public_sources.json
- Instrucciones de recuperación del código fuente: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/code/SOURCE-README.md
- Manifiesto de artefactos: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/artifacts.json
- Sumas SHA-256: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/SHA256SUMS
- Aviso de licencias de pesos y dependencias: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/NOTICE.txt
