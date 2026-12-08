# max00700000/Huihui-Qwen3.8-27B-abliterated-oQ4e

## Resumen

Huihui-Qwen3.8-27B-abliterated-oQ4e es una cuantizacion mixta de precision del modelo Huihui-Qwen3.8-27B-abliterated, un derivado de la familia Qwen3.5 de Alibaba. El modelo base ha sido sometido a un proceso de "abliteration", una tecnica de modificacion de pesos que elimina o atenua el comportamiento de rechazo aprendido durante el alineamiento, y posteriormente cuantizado con la herramienta oQ (oMLX v0.7.4.dev1) para su uso en el framework MLX de Apple.

El checkpoint resultante tiene 27.356.728.560 parametros (27,357 mil millones) y un tamano de repositorio de 17,2 GB. La cuantizacion emplea una mezcla de precisiones por tensor: la mayor parte de los pesos (69,683 %) se almacena en 4 bits afines con grupo de 64, mientras que un 23,932 % se mantiene en 5 bits, un 4,687 % en 6 bits, una fraccion minima en 8 bits (0,004 %) y un 1,694 % en BF16 sin cuantizar. El promedio efectivo es de 5,028 bits por peso.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: la arquitectura Qwen3.5 con capacidad de vision (0,461B de parametros dedicados a vision), una modificacion abliterated que altera el comportamiento de seguridad del modelo, y un formato de cuantizacion mixta optimizado para MLX. Es un modelo pensado para ejecucion local en hardware Apple Silicon, no para despliegue en servidores con GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), con modulo de vision |
| Parametros totales | 27.356.728.560 (27,357B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: affine 4/5/6/8 bits grupo 64 + BF16; promedio efectivo 5,028 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX), cuantizacion oQ |
| Parametros de vision | 0,461B (0,858 GiB de almacenamiento) |
| Parametros de lenguaje | 26,896B (15,155 GiB de almacenamiento) |
| Tamano del repositorio | 17,2 GB (16,013 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5 con 27,357 mil millones de parametros totales, de los cuales 26,896B corresponden al modelo de lenguaje y 0,461B a un codificador de vision. La presencia de un modulo de vision indica que el modelo base es multimodal (image-text-to-text), aunque la model card no detalla la arquitectura exacta del proyector visual ni la resolucion de imagen soportada.

Sobre el entrenamiento del modelo base no hay informacion en la model card: no se especifica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o aprendizaje por refuerzo. La modificacion "abliterated" es una alteracion post-entrenamiento de los pesos que busca suprimir la direccion de rechazo en el espacio de activaciones; el autor del modelo base (Huihui) no documenta la metodologia exacta en esta ficha. La cuantizacion oQ aplica precisiones diferenciadas por tensor segun su sensibilidad, manteniendo en BF16 los 0,463B de parametros mas criticos y degradando el resto a 4-6 bits.

## Capacidades

- Generacion de texto y razonamiento en el modelo de lenguaje de 26,896B parametros.
- Procesamiento de imagenes mediante el modulo de vision de 0,461B parametros (capacidad multimodal heredada del modelo base).
- Comportamiento abliterated: el modelo ha sido modificado para reducir los rechazos ante peticiones que el modelo original declinaria.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantizacion mixta de 5,028 bits permiten cargar los 16 GiB del checkpoint en equipos con memoria unificada de 24-32 GB, algo inviable con el modelo en BF16 (unos 55 GB).
- Prototipado de asistentes multimodales en local: el modulo de vision permite procesar imagenes junto a texto sin depender de APIs externas, util para pruebas de concepto de descripcion de imagenes o extraccion de informacion visual.
- Investigacion sobre alineamiento y seguridad: al ser un modelo abliterated, sirve para estudiar como la eliminacion de la direccion de rechazo afecta a la utilidad, la toxicidad y la calibracion, comparandolo con el modelo base sin modificar.
- Generacion de texto en flujos offline: para entornos sin conectividad o con requisitos de privacidad, el modelo puede ejecutarse integramente en local con MLX sin enviar datos a terceros.
- Evaluacion de tecnicas de cuantizacion: la distribucion documentada por precision (4/5/6/8 bits y BF16) permite analizar el impacto de la cuantizacion mixta en la calidad frente al checkpoint original.
- Base para fine-tuning con LoRA en MLX: al estar en formato MLX y safetensors, puede adaptarse con las utilidades de mlx-lm para tareas especificas sobre hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,013 GiB para los pesos en la cuantizacion oQ4e; con overhead de inferencia (KV cache, activaciones) se recomienda un minimo de 20-24 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra), dado que la libreria es MLX.
- GPU NVIDIA: no soportadas directamente por este checkpoint al estar en formato MLX; requeriria conversion a otro formato.
- Cabe en consumer GPU: si se convierte a GGUF, un modelo de 27B a ~5 bits rondaria los 16-17 GB, lo que permitiria ejecutarlo en GPUs con 24 GB (RTX 3090/4090) mediante llama.cpp, aunque esa conversion no esta incluida en el repositorio.
- Opciones de despliegue: mlx-lm y oMLX para Apple Silicon; llama.cpp/Ollama/vLLM solo tras conversion manual de los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-oQ4e | 27,357B | No disponible | Si (0,461B) | No disponible | MLX safetensors (oQ) |
| Qwen3.5 base (referencia de familia) | ~27B | No disponible | Si | No disponible | safetensors/BF16 |
| Gemma 3 27B | 27B | 128K | Si | Gemma license | safetensors, GGUF |
| Mistral Small 3.1 24B | 24B | 128K | Si | Apache 2.0 | safetensors, GGUF |

Los datos de la familia Qwen3.5, Gemma 3 y Mistral Small 3.1 se incluyen como referencia de categoria; no se dispone de comparaciones de rendimiento publicadas para este checkpoint concreto.

## Limitaciones y advertencias

- La modificacion abliterated elimina o reduce los rechazos del modelo, lo que implica un mayor riesgo de generar contenido danino, ofensivo o inseguro; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- No se dispone de informacion sobre la licencia, lo que impide confirmar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue en produccion.
- La cuantizacion a 4-6 bits puede degradar el rendimiento en tareas de razonamiento complejo y matematicas respecto al modelo en BF16; no hay evaluaciones publicadas que cuantifiquen esta perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala, agravado por la ausencia de benchmarks de fidelidad.
- La longitud de contexto no esta documentada, por lo que no puede garantizarse el manejo de conversaciones largas o documentos extensos.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es compatible con ecosistemas CUDA sin conversion previa.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- No se especifican los idiomas soportados; el rendimiento en castellano no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/max00700000/Huihui-Qwen3.8-27B-abliterated-oQ4e
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
