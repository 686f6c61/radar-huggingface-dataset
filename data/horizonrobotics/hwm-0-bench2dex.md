# HorizonRobotics/HWM-0-Bench2Dex

## Resumen

HWM-0-Bench2Dex es un checkpoint de política (policy) del modelo HWM-0 publicado por HorizonRobotics en Hugging Face. Se trata de un modelo de robótica orientado a la evaluación simulada Bench2Dex, que abarca 12 configuraciones de robot (embodiments) distintas. El snapshot incluye el checkpoint de la política, configuraciones de inferencia, un codificador de texto congelado y un VAE de vídeo, lo que indica una arquitectura multimodal de tipo política condicionada por texto y vídeo.

El modelo se distribuye bajo la librería `hwm` y el pipeline `robotics`, con pesos en formato safetensors y un tamaño de repositorio de 17,3 GB. La relevancia actual radica en que propone una política generalista capaz de operar sobre múltiples morfologías robóticas en simulación, un enfoque que reduce la necesidad de entrenar políticas específicas por robot.

No se dispone de información pública sobre la licencia, los idiomas soportados, el número de parámetros ni la longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política multimodal con codificador de texto congelado y VAE de vídeo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | hwm |
| Pipeline | robotics |
| Tamano del repositorio | 17,3 GB |
| Embodiments soportados | 12 (evaluación Bench2Dex) |

## Arquitectura y entrenamiento

La información disponible indica que HWM-0-Bench2Dex es un checkpoint de política para evaluación simulada Bench2Dex sobre 12 embodiments de robot. El snapshot incluye explícitamente un codificador de texto congelado (frozen text encoder) y un VAE de vídeo, lo que sugiere una arquitectura de política condicionada por instrucciones textuales y observaciones visuales, probablemente con un módulo de difusión o generación latente dado el uso de un VAE.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. Tampoco se especifica el tipo de backbone (transformer, MoE, SSM o híbrido).

## Capacidades

- Generación de acciones de control robótico (policy) en entornos simulados.
- Evaluación en Bench2Dex sobre 12 embodiments de robot distintos.
- Condicionamiento por texto mediante codificador de texto congelado.
- Procesamiento de observaciones visuales mediante VAE de vídeo.
- Integración con la librería `hwm` y el pipeline `robotics` de Hugging Face.
- No disponible: soporte de tool calling, agentes multi-paso, capacidades multilingües, modo de razonamiento o visión/audio más allá del VAE de vídeo.

## Casos de uso

- Evaluación de políticas robóticas en simulación: el checkpoint permite reproducir la evaluación Bench2Dex sobre los 12 embodiments soportados, útil para comparar políticas antes de transferirlas a hardware real.
- Investigación en políticas generalistas multi-robot: al cubrir 12 morfologías, sirve como baseline para estudiar generalización entre embodiments.
- Integración en pipelines de simulación: el snapshot incluye configuraciones de inferencia y un VAE de vídeo, lo que facilita conectarlo a entornos de simulación existentes.
- Verificación de reproducibilidad: el repositorio incluye un archivo `SHA256SUMS` que permite validar la integridad de la descarga manual con `sha256sum --check`, adecuado para entornos de investigación que requieren trazabilidad.
- Base para fine-tuning en tareas de manipulación: al ser una política condicionada por texto, puede servir de punto de partida para adaptar el control a tareas concretas de dextrous manipulation (el nombre Bench2Dex sugiere manipulación diestra).
- Benchmarking de infraestructura de inferencia robótica: el tamaño de 17,3 GB permite medir requisitos de memoria y latencia en distintos backends antes de desplegar políticas más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 17,3 GB, por lo que se requiere al menos esa cantidad de almacenamiento y una VRAM del orden de decenas de GB si se carga el checkpoint completo en precisión nativa.
- GPU recomendadas: no disponible; por el tamaño del snapshot, GPUs de datacenter como A100 o H100 son las candidatas razonables, aunque no se confirma en la información.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería `hwm` y el pipeline `robotics` de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo relevante para producción.
- Idiomas no disponibles: no se especifica el idioma de las instrucciones textuales que acepta el codificador de texto.
- Número de parámetros y contexto no disponibles: dificulta estimar coste de inferencia y límites de entrada.
- Orientado a evaluación simulada (Bench2Dex): no hay evidencia en la información de transferencia a robots reales.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica de forma directa a una política robótica, pero no hay datos sobre fiabilidad en escenarios fuera de distribución.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-Bench2Dex
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
