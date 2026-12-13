# LeWAM/lewam-toolhang

## Resumen

LeWAM Tool Hang es un checkpoint de política (policy) para alcanzar objetivos (goal-reaching) publicado por el autor LeWAM bajo el formato interno "LeWAM v1". No se trata de un modelo de lenguaje: es un artefacto de aprendizaje por refuerzo o de control orientado a tareas, empaquetado como pesos de PyTorch (`lewam_best.pt`) junto con un fichero de configuración (`lewam_config.json`). El repositorio ocupa 0,1 GB, lo que sugiere una red de tamaño moderado, y se distribuye con licencia MIT.

El checkpoint se ha validado contra el checkpoint de origen verificando carga estricta del modelo, máscaras de atención, salida del encoder, predicción de acciones condicionada a objetivo y predicción de dinámica. No incluye estado del optimizador, por lo que está pensado para inferencia y evaluación, no para reanudar entrenamiento. La model card indica que se evalúa con el código v1 del proyecto mediante `scripts/eval_lewam.py` y el nombre de política `toolhang`.

La relevancia es acotada: es un artefacto de investigación reproducible (con hash SHA256 publicado) para la tarea Tool Hang, útil para quien trabaje con el framework LeWAM o quiera reproducir resultados de control condicionado a objetivo. No hay información pública sobre arquitectura, tamaño de parámetros, contexto ni idiomas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de política en formato LeWAM v1; incluye encoder, atención y cabezas de acción y dinámica) |
| Parametros totales | no disponible (tamaño del repo: 0,1 GB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `lewam_best.pt`, presumiblemente fp32/fp16; no se especifica) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`lewam_best.pt`) + configuración JSON (`lewam_config.json`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de los componentes verificados en la carga estricta: encoder, máscaras de atención, predicción de acciones condicionada a objetivo y predicción de dinámica. Esto es coherente con un modelo de mundo (world model) o una política con cabeza auxiliar de dinámica, típico de enfoques de control basados en modelos, pero no se confirma en la model card.

Tampoco se especifican el número de tokens o episodios de entrenamiento, la composición del dataset ni si hubo ajuste por refuerzo, imitación o aprendizaje supervisado. El dataset asociado se publica por separado en `LeWAM/lewam-toolhang`. El checkpoint conserva los pesos exactos del original y se ha validado numéricamente contra él; no incluye estado del optimizador.

## Capacidades

- Predicción de acciones condicionada a un objetivo (goal-conditioned action prediction).
- Predicción de dinámica (dynamics prediction), presumiblemente del estado siguiente.
- Procesamiento con encoder y atención con máscaras explícitas.
- Evaluación reproducible mediante el script `scripts/eval_lewam.py` del proyecto v1.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de resultados de investigación: cargar el checkpoint con el código v1 y ejecutar la evaluación de la tarea Tool Hang para contrastar métricas publicadas o verificar el hash SHA256.
- Baseline en experimentos de control condicionado a objetivo: usar este checkpoint como referencia frente a nuevas políticas entrenadas en el mismo entorno.
- Evaluación de modelos de mundo: aprovechar la cabeza de predicción de dinámica para medir la calidad de la transición de estados en Tool Hang.
- Integración en pipelines de simulación: desplegar la política en el simulador correspondiente al dataset `LeWAM/lewam-toolhang` para generar trayectorias de evaluación.
- Auditoría de artefactos: verificar la integridad del fichero `lewam_best.pt` mediante el SHA256 publicado antes de usarlo en producción o en publicaciones.
- Docencia y formación: ejemplo práctico de empaquetado de checkpoints con configuración separada y validación estricta de carga para cursos de aprendizaje por refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio (0,1 GB) sugiere que el checkpoint cabe holgadamente en cualquier GPU consumer, pero no se confirma el tamaño real de parámetros ni el estado de precisión.
- GPU recomendadas: no disponible. Por el tamaño del artefacto, cualquier GPU con al menos unos pocos GB de VRAM debería poder cargarlo; no se especifica.
- Compatibilidad con GPU consumer: probable dada la huella del repositorio, pero no confirmada.
- Opciones de despliegue: evaluación mediante `python scripts/eval_lewam.py --config-name toolhang policy=<run_name>` con el código v1 de LeWAM. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (checkpoints de política goal-reaching para la tarea Tool Hang en formato LeWAM v1).

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni comportamiento fuera de distribución; al ser un checkpoint de control, el riesgo principal es la degradación del rendimiento ante estados no vistos.
- No se especifican idiomas ni capacidades lingüísticas; no debe tratarse como modelo de lenguaje.
- El formato es específico del proyecto LeWAM v1: requiere el código y la configuración correspondientes; no es portable a otros frameworks sin conversión.
- No incluye estado del optimizador, por lo que no sirve para reanudar entrenamiento.
- Licencia MIT permite uso comercial, pero conviene revisar las dependencias del código de evaluación y del dataset asociado, cuyas licencias no se detallan aquí.
- El repositorio no tiene descargas ni likes y la información pública es mínima; validar el hash SHA256 antes de su uso en producción es recomendable.
- No hay datos de benchmarks ni de rendimiento en producción; cualquier uso real requiere evaluación propia en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeWAM/lewam-toolhang
- Dataset asociado: https://huggingface.co/datasets/LeWAM/lewam-toolhang
