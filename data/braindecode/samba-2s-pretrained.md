# braindecode/samba-2s-pretrained

## Resumen

SAMBA-2s es un modelo fundacional para electroencefalografía (EEG) desarrollado por J. Hong, G. Mackellar y S. Ghane, presentado en NeurReps 2026. Este repositorio de `braindecode` contiene únicamente el codificador preentrenado del modelo original `Dcode-AI/SAMBA-2s`, convertido a la nomenclatura de parámetros de la librería braindecode 2.1 para su uso directo con `braindecode.models.SAMBA`.

El modelo aborda el problema de construir representaciones generalizables de señales EEG sin depender de un montaje de electrodos fijo. Para ello combina un embedding espacial guiado por coordenadas (cdse) que lee las posiciones físicas de los electrodos, y bloques diferenciales de Mamba-2 para modelar la dimensión temporal. Se preentrenó mediante reconstrucción enmascarada con un codificador-decodificador en forma de U sobre ventanas de 2 segundos (256 muestras a 128 Hz).

Es relevante porque ofrece un codificador EEG agnóstico al montaje (4, 14, 19 y 129 canales en preentrenamiento) que puede reutilizarse mediante fine-tuning o linear probing para tareas downstream de clasificación, con solo 391.987 parámetros en el checkpoint publicado. El modelo no incluye cabecera de clasificación: el usuario debe añadirla y entrenarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador EEG con embedding espacial guiado por coordenadas (cdse) y bloques diferenciales Mamba-2 (SSM), estructura U-shaped en el preentrenamiento |
| Parametros totales | 391.987 (checkpoint del codificador publicado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de 256 muestras (2 s a 128 Hz); acepta cualquier ventana de al menos 8 muestras (el codificador conserva n_times // 8 pasos) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | other |
| Formato de pesos | safetensors (float32), cargable con PyTorch y braindecode |

## Arquitectura y entrenamiento

El codificador SAMBA procesa señales EEG mediante un embedding espacial guiado por coordenadas (cdse) que incorpora las posiciones físicas de los electrodos, expresadas en metros en el sistema de referencia de la plantilla `colin27_1005` de MNE. La dimensión temporal se modela con bloques diferenciales de Mamba-2, una arquitectura de espacio de estados (SSM) que sustituye la atención cuadrática por recurrencia selectiva. El preentrenamiento empleó una estructura de codificador-decodificador en forma de U con reconstrucción enmascarada (masked reconstruction) sobre ventanas de 2 segundos (256 muestras a 128 Hz).

Los datos de preentrenamiento provienen de los conjuntos Emotiv (tareas Alpha, Attention, Crowdsource, DriverDistraction y STEW), HBN en estado de reposo, Muse en inicio de sueño y DICE en ojos cerrados, con montajes de 4, 14, 19 y 129 canales EEG. El checkpoint publicado en este repositorio contiene solo el codificador (178 tensores), con los pesos idénticos bit a bit a los del modelo original `Dcode-AI/SAMBA-2s`; se eliminaron los 29 tensores del decodificador de reconstrucción. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO (no aplicable a este dominio).

## Capacidades

- Extracción de características de señales EEG: produce un vector de 256 dimensiones por ventana (media y desviación típica en el tiempo de la salida del codificador, 2 × 128).
- Agnosóstico al montaje: acepta cualquier conjunto de electrodos con posiciones y los mapea sobre los 94 electrodos objetivo de los pesos.
- Procesamiento de ventanas variables: lee ventanas de al menos 8 muestras; el preentrenamiento usó 256 muestras (2 s a 128 Hz).
- Base para clasificación downstream: requiere añadir una cabecera (`n_outputs`) y hacer fine-tuning o linear probing.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.
- No es un modelo multilingüe ni de propósito conversacional.

## Casos de uso

- Clasificación de estados cognitivos: conectar el codificador a una cabecera lineal y hacer fine-tuning sobre datos de atención o carga mental (por ejemplo, los conjuntos Emotiv Attention o STEW) para detectar estados de concentración en tiempo real.
- Detección de somnolencia: usar las características de 256 dimensiones sobre ventanas de 2 s para entrenar un clasificador de inicio de sueño, aprovechando el preentrenamiento sobre Muse sleep onset.
- Interfaz cerebro-computadora (BCI): emplear el codificador como extractor de características en pipelines de decodificación motora o de imaginación, con la ventaja de que admite montajes reducidos de 4 o 14 canales.
- Investigación clínica en reposo: hacer linear probing sobre HBN resting state para estudiar patrones de actividad en reposo y comparar poblaciones, sin reentrenar el codificador completo.
- Monitorización con wearables EEG de pocos canales: el modelo acepta montajes de 4 electrodos, lo que lo hace adecuado para dispositivos de consumo que no disponen de casco de 64 canales.
- Evaluación de calidad de señal y reconstrucción de representaciones: usar las características medias y de desviación típica como descriptor compacto de ventanas EEG para tareas de segmentación o detección de artefactos.
- Pipeline de investigación reproducible: integrar `SAMBA.from_pretrained` en flujos de braindecode para comparar arquitecturas SSM frente a transformers en tareas EEG estandarizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint tiene 391.987 parámetros en float32 (aproximadamente 1,6 MB de pesos).
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada son suficientes para inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 2 GB de VRAM; también en CPU.
- Opciones de despliegue: PyTorch con la librería `braindecode` (2.1 o superior) mediante `SAMBA.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este dominio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni comparaciones con otros modelos fundacionales EEG (como LaBraM, BIOT o EEGPT), por lo que no es posible establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- No incluye cabecera de clasificación: `from_pretrained` construye una nueva con inicialización por defecto de PyTorch; es obligatorio hacer fine-tuning o linear probing antes de usar el modelo.
- Requiere normalización manual: el modelo no normaliza la señal; cada canal debe dividirse por el percentil 95 de su valor absoluto, como en el preentrenamiento.
- Dependencia estricta del sistema de referencia de electrodos: las posiciones deben expresarse en el marco de la plantilla `colin27_1005` de MNE; usar `raw.set_montage` introduce desviaciones de hasta 5,7 cm y degrada el rendimiento.
- Ventana de preentrenamiento de 2 s: ventanas mucho más largas o más cortas pueden alejarse de la distribución de entrenamiento, aunque el codificador las acepte.
- Licencia "other": no se especifican los términos exactos; es necesario consultar el repositorio original `Dcode-AI/SAMBA-2s` y el paper antes de un uso comercial.
- Sesgos y alucinación: no aplican en el sentido habitual de modelos de lenguaje, pero el modelo puede generalizar mal a montajes, poblaciones o equipos de adquisición no representados en el preentrenamiento (Emotiv, HBN, Muse, DICE).
- Solo codificador: no puede realizar reconstrucción ni generación de señal, ya que el decodificador fue eliminado del checkpoint.
- Repositorio con pocas descargas (87) y sin likes: ecosistema aún incipiente; conviene validar el comportamiento en el dominio concreto antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/samba-2s-pretrained
- Modelo original: https://huggingface.co/Dcode-AI/SAMBA-2s
- Paper: https://arxiv.org/abs/2511.18571
- Código: https://github.com/Jiazhen-Hong/SAMBA
- Documentación de braindecode: https://braindecode.org/stable/generated/braindecode.models.SAMBA.html
