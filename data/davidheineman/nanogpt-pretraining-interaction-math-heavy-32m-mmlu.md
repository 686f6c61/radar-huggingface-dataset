# davidheineman/nanogpt-pretraining-interaction-math-heavy-32m-mmlu

## Resumen

NanoGPT math-heavy, mmlu es un checkpoint de investigación publicado por davidheineman dentro de un estudio sobre interacción entre preentrenamiento y aprendizaje por refuerzo. Se trata de un modelo tipo GPT de aproximadamente 32 millones de parámetros, entrenado con la implementación NanoGPT sobre PyTorch, y su nombre indica que el preentrenamiento estuvo sesgado hacia contenido matemático y que se evaluó sobre MMLU. No es un modelo de propósito general ni un lanzamiento de producto: es un artefacto reproducible asociado a una figura de blog que compara cuatro tareas.

El repositorio incluye dos puntos de control: `model.pt`, que corresponde al endpoint final tras el entrenamiento por refuerzo, y `sft.pt`, que es el endpoint previo de ajuste supervisado (SFT). Ambos conservan los bytes originales del entrenamiento, lo que los hace útiles para replicar curvas y análisis, no para despliegue en producción. El tamaño del repositorio es de 0,3 GB y no se declaran licencia ni idiomas soportados.

Su relevancia es metodológica: permite inspeccionar cómo un preentrenamiento con mezcla de datos intensiva en matemáticas afecta al comportamiento posterior bajo RL y SFT, con evaluaciones fijas y un entrenador congelado publicados en un dataset aparte. Para desarrolladores e investigadores, sirve como referencia de ablación a pequeña escala, no como base para aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (NanoGPT), implementación en PyTorch |
| Parametros totales | Aproximadamente 32M (según el identificador del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato PyTorch nativo) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pt`, `sft.pt`), cargables con `model.py` incluido |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo GPT implementado en NanoGPT, con el código de definición incluido en el repositorio (`model.py`). El checkpoint contiene las claves `config` y `model`, de modo que la configuración exacta de capas, cabezas y dimensión oculta se puede leer directamente del archivo. El pipeline declarado en Hugging Face es reinforcement-learning, y el nombre del modelo indica un preentrenamiento con mezcla de datos intensiva en matemáticas seguido de una fase de SFT y otra de RL.

El autor documenta que `sft.pt` es el endpoint de SFT y `model.pt` el endpoint final de RL, ambos preservando los bytes originales del entrenamiento. Los datos, los paneles de evaluación fijos, el entrenador congelado y las curvas sin procesar se publican en el dataset `davidheineman/nanogpt-pretraining-interaction`, y el paquete de entrenamiento congelado expone `tiny_rl.training.sampling.load_model` para cargar el modelo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron RLHF o DPO frente a otras formas de RL.

## Capacidades

- Generación de texto autorregresiva con un modelo GPT de aproximadamente 32M de parámetros.
- Razonamiento matemático básico, favorecido por el sesgo math-heavy del preentrenamiento.
- Evaluación sobre MMLU como panel de referencia del estudio.
- Ajuste supervisado (SFT) y entrenamiento por refuerzo (RL) ya aplicados en los checkpoints publicados.
- Carga programática mediante PyTorch con el `model.py` incluido o con `tiny_rl.training.sampling.load_model`.
- No se documentan soporte de tool calling, capacidades de agente, multimodalidad ni modo de razonamiento extendido.

## Casos de uso

- Replicación de experimentos: cargar `sft.pt` y `model.pt` para reproducir la comparación entre endpoint SFT y endpoint RL de la figura de cuatro tareas del blog.
- Ablación de mezcla de datos: comparar este checkpoint math-heavy con otras variantes del mismo estudio para medir el efecto del sesgo matemático en MMLU.
- Estudio de dinámica de RL a pequeña escala: usar el entrenador congelado y las curvas publicadas para analizar cómo evoluciona la política durante el RL en un modelo de 32M.
- Docencia y formación: emplear un modelo pequeño, con código incluido y pesos de 0,3 GB, para explicar el ciclo preentrenamiento, SFT y RL sin requerir infraestructura grande.
- Validación de pipelines de evaluación: usar los paneles de evaluación fijos del dataset asociado para comprobar que una implementación de evaluación reproduce los números del autor.
- Pruebas de tooling de carga: verificar que scripts de carga basados en `model.py` o en `tiny_rl.training.sampling.load_model` funcionan sobre checkpoints reales antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El nombre del modelo hace referencia a MMLU, pero la model card no incluye cifras concretas; las curvas y paneles de evaluación se remiten al dataset `davidheineman/nanogpt-pretraining-interaction`.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 32M de parámetros en fp32 los pesos ocupan aproximadamente 128 MB, y en fp16 unos 64 MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4090 o incluso CPU son suficientes para inferencia.
- Cabe holgadamente en GPU consumer, incluidas tarjetas con 4 GB o menos de VRAM.
- Opciones de despliegue: carga directa con PyTorch mediante el `model.py` incluido o `tiny_rl.training.sampling.load_model`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 32M, la latencia esperada es de milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/nanogpt-pretraining-interaction-math-heavy-32m-mmlu | ~32M | No disponible | NanoGPT con preentrenamiento math-heavy, SFT y RL | No disponible | Hugging Face |
| Otras variantes del estudio `nanogpt-pretraining-interaction` | ~32M (por confirmar) | No disponible | Distintas mezclas de datos y tareas | No disponible | Hugging Face (dataset asociado) |
| GPT-2 small | 124M | 1024 tokens | Transformer decoder-only de propósito general | MIT | Ampliamente disponible |

La comparación con GPT-2 small es solo orientativa por escala: este checkpoint es aproximadamente cuatro veces menor en parámetros y está especializado en un experimento de investigación, mientras que GPT-2 small es un modelo de propósito general con licencia conocida. No se dispone de datos de rendimiento comparables entre ambos.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para tareas de usuario final.
- Sin licencia declarada: no se puede asumir permiso de uso comercial; hay que contactar con el autor antes de cualquier uso fuera de investigación.
- Idiomas no declarados: se desconoce si el entrenamiento cubrió más allá del inglés.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones largas sin leer la `config` del checkpoint.
- Riesgo elevado de alucinación y de errores factuales por su tamaño reducido (32M de parámetros).
- Sesgo hacia contenido matemático por el preentrenamiento math-heavy, lo que puede degradar el rendimiento en otras áreas.
- Sin soporte documentado de tool calling, agentes o multimodalidad.
- Los benchmarks no están publicados en la model card; cualquier cifra debe extraerse del dataset asociado y verificarse.
- Fechas del repositorio (creado y actualizado en diciembre de 2026) deben tratarse con cautela al citar el trabajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-math-heavy-32m-mmlu
- Dataset asociado (datos, paneles de evaluación, entrenador congelado y curvas): https://huggingface.co/datasets/davidheineman/nanogpt-pretraining-interaction
