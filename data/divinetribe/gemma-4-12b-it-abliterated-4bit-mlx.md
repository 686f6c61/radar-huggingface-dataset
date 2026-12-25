# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx

## Resumen

`divinetribe/gemma-4-12B-it-abliterated-4bit-mlx` es una cuantizacion en 4 bits para MLX de `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, un Gemma 4 12B instruction-tuned al que se le ha aplicado abliteration para suprimir la direccion de rechazo del modelo. El paquete esta preparado por el usuario de Hugging Face divinetribe (Matt Macosko) especificamente para Apple Silicon, con el objetivo de ejecutarlo en local en Macs sin depender de la nube ni de claves de API.

Con un tamano de repositorio de 11,0 GB, el autor lo presenta como el escalon ligero de su catalogo de modelos abliterated en MLX: cabe con holgura en un Mac de 24 GB de memoria unificada, donde la variante de 31B va mas justa. La arquitectura de origen es Gemma 4 (unified) y la conversion se realizo con mlx-vlm; el modelo esta etiquetado para generacion de texto y conversacion en ingles, con licencia Gemma.

Su relevancia actual es practica: cubre la demanda de modelos locales sin filtros de contenido ("uncensored") en hardware de consumo de Apple, empaquetados como drop-in de pilas de agentes locales como `claude-code-local`. Conviene subrayar que la abliteration no mejora las capacidades del modelo base, solo reduce la tasa de rechazos ante peticiones benignas pero sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (unified), transformer; conversion con mlx-vlm |
| Parametros totales | 12B (segun nombre del modelo y modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, group size 64 (MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors (formato MLX; libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo derivado es una cuantizacion de `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, que a su vez parte de Gemma 4 12B en su variante "it" (instruction-tuned) y de arquitectura "unified". divinetribe no modifico los pesos mas alla de la conversion y cuantizacion: la conversion se realizo con mlx-vlm y la cuantizacion a 4 bits con group size 64 en el formato nativo de MLX.

La unica tecnica reseñable en la cadena es la abliteration realizada por OpenYourMind sobre el modelo base, que suprime la direccion de rechazo aprendida durante el ajuste por instrucciones ("alignment"). No hay informacion disponible en la model card sobre datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de RLHF o DPO, ni sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Comportamiento "uncensored": reduccion de rechazos ante peticiones benignas pero sensibles (efecto de la abliteration, no una mejora de capacidad).
- Ejecucion local en Apple Silicon mediante MLX; integrable como drop-in en el stack `claude-code-local`, que expone el modelo detras de un servidor local compatible con la API de Anthropic.
- Uso como modelo de agente local en tareas de codigo mediante ese mismo stack (segun la model card).
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card, aunque la pila de agente donde se integra asume uso conversacional con herramientas).
- Capacidades multilingues: limitadas a ingles segun la etiqueta `language: en`.
- Modo thinking, vision, audio u otras modalidades: no disponible como capacidad documentada; aunque la coleccion de divinetribe se describe como "multimodal ... vision-audio", la model card de este modelo concreto no documenta entrada multimodal.

## Casos de uso

- Inferencia local en MacBook con Apple Silicon: el modelo pesa 11 GB y el autor lo declara apto para Macs de 24 GB de memoria unificada (y "comodo" en 32 GB), lo que permite ejecutar un 12B de calidad razonable sin GPU dedicada ni nube.
- Agente de programacion local: integrado como backend de `claude-code-local` mediante MLX_MODEL, sirve para tareas de edicion de codigo y agente conversacional en local sin enviar codigo a terceros.
- Escritura creativa sin censura: al haberse suprimido la direccion de rechazo, es adecuado para ficcion con temas delicados donde los modelos alineados rechazan peticiones benignas.
- Prototipado de aplicaciones conversacionales en el propio portatil: permite iterar prompts y validar flujos multi-turno offline antes de desplegar en un entorno con GPU.
- Investigacion sobre abliteration y alineacion: el modelo sirve como sujeto de estudio para medir el efecto de suprimir la direccion de rechazo sobre tasas de rechazo, calidad y seguridad, comparandolo con el Gemma 4 12B it original.
- Evaluacion de cuantizacion 4-bit en MLX: util para medir la perdida de calidad que introduce la cuantizacion a 4 bits (group size 64) frente al modelo base sin cuantizar.
- Entorno de desarrollo con privacidad estricta: uso en dominios (juridico, medico, seguridad) donde no se puede enviar el prompt a una API externa y se necesita un modelo conversacional de 12B en maquina local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el repositorio ocupa 11,0 GB; el autor indica que el modelo corre con holgura en un Mac de 24 GB y comodamente en 32 GB (el escalon de 31B de su catalogo es el que queda justo en 32 GB).
- GPU recomendadas: hardware Apple Silicon (M-series), dado que la pila es MLX. No hay version CUDA ni GGUF publicada por este autor para este modelo.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada; no hay datos sobre GPUs NVIDIA consumer para este empaquetado concreto.
- Opciones de despliegue: MLX (libreria `mlx-lm` / `mlx-vlm`) y servidor local de `claude-code-local` (API compatible Anthropic); vLLM, llama.cpp, Ollama o TGI no estan documentados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx (este) | 12B | no disponible | 4-bit MLX, safetensors | Gemma | Hugging Face, 1.745 descargas |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored | 12B | no disponible | sin cuantizar (pesos originales) | Gemma | Hugging Face |
| divinetribe (variante 31B de su catalogo abliterated MLX) | 31B | no disponible | 4-bit MLX | no disponible en la informacion | coleccion de divinetribe en Hugging Face |

No hay datos de rendimiento comparativo (benchmarks) disponibles en la informacion proporcionada para establecer diferencias de calidad entre estos modelos.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, pero no aumenta las capacidades del modelo base y puede degradar ligeramente la calidad o la coherencia en tareas de razonamiento.
- Riesgo de alucinacion: inherente a un modelo de 12B cuantizado a 4 bits; no hay evaluaciones publicadas en la informacion disponible.
- Seguridad: el modelo eliminara rechazos ante peticiones benignas pero sensibles; el propio autor advierte de que debe usarse con responsabilidad y que el modelo puede producir contenido inapropiado si se le solicita.
- Idioma: etiquetado solo para ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto: no se publica la longitud de contexto del modelo; no se puede planificar su uso en ventanas largas sin verificacion previa.
- Licencia: licencia Gemma, que impone sus propios terminos de uso, restricciones de uso aceptable y requisitos de atribucion; el autor remarca que el usuario sigue ligado a la licencia upstream.
- Ecosistema: el empaquetado es exclusivo de MLX / Apple Silicon; no hay pesos GGUF ni safetensors compatibles con CUDA en este repositorio, por lo que no sirve directamente para despliegue en servidores NVIDIA.
- Recuento de parametros sin verificar por la plataforma; el dato de 12B procede del nombre del modelo y del modelo base.
- Instrumentalizacion de benchmarks: no hay resultados publicados que permitan validar su rendimiento frente al Gemma 4 12B it sin abliterar ni frente a otros modelos de su tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Repositorio GitHub de la pila local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Coleccion de modelos abliterated MLX: https://huggingface.co/collections/divinetribe/multimodal-abliterated-mlx-vision-audio-6a7ecb01ba8283a90b0ca55b)
- Leaderboard de agentes locales (Agent-12): https://nicedreamzapp.github.io/agent12/
- Libreria MLX: https://github.com/ml-explore/mlx
- Patrocinio del autor: https://github.com/sponsors/nicedreamzapp
