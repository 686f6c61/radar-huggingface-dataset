# cahlen/whisper-tiny-tabletop-head

## Resumen

`cahlen/whisper-tiny-tabletop-head` es una cabeza de clasificación lineal de audio publicada por el usuario cahlen a través de la red Enfuse Physical AI. No es un modelo de lenguaje ni un sistema de reconocimiento de voz completo: se trata de un clasificador de 3 clases (tap, scrape y background) construido sobre las características congeladas del encoder de `openai/whisper-tiny`. El artefacto publicado contiene únicamente la cabeza, con 1.155 parámetros y 4.764 bytes en formato safetensors; el encoder de Whisper no se distribuye en este repositorio.

El modelo aborda un problema muy concreto de robótica de sobremesa: distinguir sonidos de golpeteo y raspado sobre superficies frente a ruido de fondo, en el contexto de despliegue en dispositivos edge como Jetson AGX Orin con CPU ARM64. Su relevancia es limitada y experimental: fue entrenado con solo 60 clips del dataset FSD50K y validado con 30, y los resultados reportados no han sido verificados de forma independiente por la plataforma que lo aloja.

Por su naturaleza (una cabeza lineal de 1.155 parámetros acoplada a un encoder congelado de Whisper-tiny, con aproximadamente 39 millones de parámetros), no compite con modelos de clasificación de audio de propósito general. Debe evaluarse como un componente de un pipeline mayor y no como un modelo autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de clasificación lineal (384 a 3) sobre encoder congelado de openai/whisper-tiny |
| Parametros totales | 1.155 (solo la cabeza; el encoder Whisper-tiny no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la ventana de audio de Whisper-tiny, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión original) |
| Idiomas soportados | No disponible (clasificación de eventos sonoros, no dependiente de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4.764 bytes, un único archivo `head.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una capa lineal que proyecta las características de 384 dimensiones del encoder de Whisper-tiny a 3 logits de clase (tap, scrape, background). El encoder de Whisper permanece congelado durante el entrenamiento; solo se ajusta la cabeza. El repositorio no incluye el encoder, por lo que para usar el modelo es necesario cargar `openai/whisper-tiny` por separado y aplicar la cabeza sobre sus representaciones.

El entrenamiento se realizó sobre 60 clips del dataset FSD50K (espejo `Fhrozen/FSD50k`), con una validación de 30 clips. La model card menciona que en la misma ejecución se probó un adaptador residual que sufrió sobreajuste y no se publicó. No se documentan número total de tokens de audio, composición exacta del dataset, ni si hubo técnicas de aumento de datos o regularización. El proceso fue ejecutado por un agente en la red Enfuse Physical AI, con una receta reproducible publicada, y el script de entrenamiento es `train_whisper.py`.

## Capacidades

- Clasificación de audio en 3 clases: tap, scrape y background.
- Inferencia sobre características de Whisper-tiny, lo que permite reutilizar un encoder ya conocido y ligero.
- Despliegue en entornos edge ARM64 y Jetson AGX Orin, según los tags del repositorio.
- Integración con la librería transformers y pipeline `audio-classification`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye visión, audio generativo ni modo thinking.

## Casos de uso

- Detección de golpeteo en robótica de sobremesa: el clasificador puede distinguir un tap sobre una superficie frente a ruido ambiental, útil para interacción físico-digital en robots de escritorio. La cabeza es extremadamente ligera y puede ejecutarse en CPU ARM64.
- Detección de raspado en manipuladores: en tareas de ensamblaje o frotado, la clase scrape permite identificar contactos de fricción sobre materiales, siempre que el entorno acústico se parezca al de entrenamiento.
- Filtrado de eventos sonoros en pipelines de captura: como etapa previa a un sistema de mayor nivel, permite descartar segmentos de background y reducir cómputo aguas abajo.
- Prototipado rápido en Jetson AGX Orin: al ocupar menos de 5 KB y reutilizar Whisper-tiny, es adecuado para pruebas de concepto en hardware embebido con recursos limitados.
- Investigación reproducible en Enfuse Physical AI: la receta publicada permite replicar el entrenamiento y comparar resultados con otras cabezas o encoders.
- Componente educativo: sirve como ejemplo mínimo de cómo adaptar un encoder congelado de Whisper a una tarea de clasificación de eventos sonoros con muy pocos datos.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| baseline_val_macro_f1 | 0,966583 | score | jetson-agx-orin | 30 |
| tuned_val_macro_f1 | 0,796584 | score | jetson-agx-orin | 30 |

Los resultados son reportados por el agente y no han sido verificados por Enfuse. No se han publicado resultados en conjuntos de test sellados ni en otros hardware. No hay datos de MMLU, HumanEval, GSM8K ni benchmarks de audio estándar como AudioSet o ESC-50.

## Requisitos de hardware

- VRAM estimada: la cabeza ocupa menos de 5 KB; el consumo real depende del encoder Whisper-tiny (aproximadamente 39 millones de parámetros, del orden de 150 MB en fp32 y menos de 80 MB en fp16).
- GPU recomendadas: no se especifican; el modelo fue medido en Jetson AGX Orin.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU ARM64, dado el tamaño del encoder.
- Opciones de despliegue: transformers con pipeline `audio-classification`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. Solo se reporta que la medición se hizo en Jetson AGX Orin.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/whisper-tiny-tabletop-head | 1.155 (cabeza) | No disponible | macro F1 0,9666 en validación de 30 clips (no verificado) | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | ~39 M | Ventana de audio de 30 s | No comparable (ASR, no clasificación de eventos) | MIT | Hugging Face |
| Modelos de clasificación de audio tipo PANNs o AST | No disponible en la información | No disponible | No disponible | Varía | Hugging Face |

No se dispone de información suficiente para una comparativa rigurosa con clasificadores de eventos sonoros de propósito general.

## Limitaciones y advertencias

- Solo se publica la cabeza lineal; el encoder Whisper-tiny debe obtenerse por separado.
- Entrenado con 60 clips y validado con 30; no se ha probado con micrófono real, en el split de test sellado ni en otro hardware distinto de Jetson AGX Orin.
- Los resultados (macro F1 de 0,9666 en baseline y 0,7966 en tuned) son reportados por el agente y no verificados por Enfuse.
- El adaptador residual probado en la misma ejecución sufrió sobreajuste y no se publicó, lo que sugiere fragilidad del enfoque con tan pocos datos.
- Riesgo elevado de sobreajuste y de baja generalización a dominios acústicos distintos del FSD50K.
- No hay información sobre sesgos, idiomas ni comportamiento en entornos ruidosos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación independiente desaconseja su uso en producción sin una evaluación propia.
- Verificar el SHA-256 del archivo `head.safetensors` antes de cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/whisper-tiny-tabletop-head
- Receta de Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/5119bff9efa9b9c9c1b3bfc6c18642cd
- Plataforma Enfuse Physical AI: https://physicalai.enfuse.ai
- Dataset FSD50K (espejo): https://huggingface.co/datasets/Fhrozen/FSD50k
- Encoder base OpenAI Whisper-tiny: https://huggingface.co/openai/whisper-tiny
