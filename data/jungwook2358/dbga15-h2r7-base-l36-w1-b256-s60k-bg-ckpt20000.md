# jungwook2358/dbga15-h2r7-base-l36-w1-b256-s60k-bg-ckpt20000

## Resumen

dbga15-h2r7-base-l36-w1-b256-s60k-bg-ckpt20000 es un punto de control intermedio de un modelo de política robótica (visión-lenguaje-acción) publicado por el usuario jungwook2358 en Hugging Face. Se trata de un fine-tune sobre el conjunto DexBench GA15 que combina datos humanos de EgoPro con co-entrenamiento humano-robot (receta H2R), y aplica la función de pérdida point-flow (PF) en la capa 36. El checkpoint corresponde al paso 20.000 de un total de 60.000 de la ejecución `jungwook-dbga15-h2r7-base-l36-w1-b256-s60k-g4-bg-1130`.

El modelo está pensado para control robótico a partir de observaciones visuales: consume una composición de 9 fotogramas RGB (ventana de 33 fotogramas con paso 4, tres latentes de vídeo) dispuestos en un lienzo de 320x256 píxeles y produce acciones y estados según el contrato definido en `run_meta/EFFECTIVE_ACTION_CONTRACT.json`. La relevancia radica en que documenta una receta de co-entrenamiento humano-robot reproducible, con metadatos de procedencia y configuración de entrenamiento, útil para investigadores que trabajan en imitación y políticas visomotoras.

El repositorio ocupa 96,7 GB e incluye los pesos en formato de checkpoint distribuido de PyTorch (torch.distributed.checkpoint), no en safetensors ni GGUF. No se proporcionan datos sobre número de parámetros, longitud de contexto ni idiomas soportados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de política robótica visión-lenguaje-acción; capas hasta al menos la 36) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | torch.distributed.checkpoint (shards `.distcp` + `.metadata`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de una inicialización pública sobre el benchmark DexBench GA15, con una receta de co-entrenamiento que mezcla datos humanos de EgoPro y datos de robot (H2R). La pérdida point-flow (PF) se activa en la capa 36, lo que sugiere una arquitectura profunda con al menos 36 capas y un mecanismo de flujo de puntos integrado en una capa intermedia. No se detalla en la información disponible el tipo de backbone (transformer, híbrido u otro) ni el número de parámetros.

El entrenamiento se realizó en 4 GPU H200 con batch global de 256 (64 clips por rango, sin acumulación de gradientes), 9 fotogramas RGB por clip con paso 4 sobre una ventana de 33 fotogramas y 3 latentes de vídeo. El lienzo de entrada es de 320x256 píxeles (192x256 para ego en la parte superior y dos mosaicos de muñeca de 128x128 estirados debajo), con color jitter aplicado en GPU por mosaico (brillo/contraste/saturación 0,3, gamma 0,15), muestreo de flujo de episodios, 20 workers de carga por rango y semilla 42. El checkpoint incluye estado del modelo, scheduler y trainer, pero no el estado del optimizador (unos 89 GB), por lo que sirve para evaluación o inicialización de pesos, no para reanudar el entrenamiento de forma exacta.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales compuestas (ego + dos muñecas).
- Procesamiento de secuencias de vídeo de 9 fotogramas con 3 latentes de vídeo.
- Co-entrenamiento humano-robot: capacidad de transferir comportamiento desde datos humanos a política robótica.
- Integración con el contrato de acción/estado definido en `EFFECTIVE_ACTION_CONTRACT.json` (diseño y normalización de acciones).
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento explícito.
- No se documentan capacidades de visión general, audio ni generación de texto libre.

## Casos de uso

- Investigación en imitación robótica: usar el checkpoint como inicialización para fine-tunes en tareas de manipulación con el benchmark DexBench GA15, aprovechando que el estado del optimizador no está incluido y el modelo está pensado para evaluación o inicialización.
- Evaluación de políticas visomotoras: cargar los shards distribuidos y ejecutar el servidor de política componiendo el mismo lienzo de 320x256 para medir el rendimiento en tareas del benchmark.
- Estudio de co-entrenamiento humano-robot: comparar esta receta H2R con variantes sin datos humanos para analizar la transferencia de EgoPro a robot.
- Análisis de la pérdida point-flow en capa 36: ablaciones sobre la posición de la pérdida PF para entender su impacto en la política final.
- Reproducción de recetas de entrenamiento: usar `PREFLIGHT.json` y `RESUME_ARGS.txt` para replicar la configuración de 4 H200, batch 256 y muestreo de episodios.
- Desarrollo de servidores de política: integrar el checkpoint en un servidor de inferencia que respete el contrato de acción y la composición de canvas documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 96,7 GB, pero no se especifica el tamaño de los pesos del modelo).
- GPU recomendadas: el entrenamiento usó 4 GPU H200; para inferencia se desconoce el mínimo, aunque por el tamaño del checkpoint se probable que requiera GPU de datacenter (A100/H100/H200) o varias consumer de gama alta.
- ¿Cabe en GPU consumer?: no disponible; el tamaño de 96,7 GB del repo (incluyendo trainer y scheduler) sugiere que no cabe en una sola GPU consumer de 24 GB sin cuantización, pero no se confirma.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el formato torch.distributed.checkpoint requiere cargadores específicos de PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas robóticas visión-lenguaje-acción) con parámetros, contexto o rendimiento verificables.

## Limitaciones y advertencias

- Checkpoint intermedio (20.000 de 60.000 pasos): no representa el modelo final de la ejecución.
- No incluye estado del optimizador (unos 89 GB), por lo que no permite reanudar el entrenamiento de forma exacta.
- Licencia "other": no se especifican términos de uso comercial; es necesario contactar con el autor o revisar la licencia completa antes de un uso en producción.
- El servidor de inferencia debe componer exactamente el mismo lienzo de 320x256; cualquier desviación invalida las predicciones.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas; al ser un modelo de política robótica, el riesgo principal es la generalización fuera de la distribución de entrenamiento (DexBench GA15/EgoPro).
- No se dispone de información sobre parámetros, contexto ni cuantizaciones, lo que dificulta la planificación de despliegue.
- Los shards distribuidos (`__{0..3}_0.distcp`) requieren los cuatro ficheros y el `.metadata` para cargar el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/dbga15-h2r7-base-l36-w1-b256-s60k-bg-ckpt20000
