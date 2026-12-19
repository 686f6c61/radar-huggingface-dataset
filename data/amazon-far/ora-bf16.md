# Amazon-FAR/Ora-BF16

## Resumen

Ora-BF16 es un modelo vision-language-action (VLA) de 9B parametros desarrollado por Amazon-FAR, orientado al control de robots. Se trata de un finetune de Qwen/Qwen3.5-9B que razona en lenguaje natural y controla dos brazos roboticos a 30 Hz, integrando procesamiento de camara y tokenizadores especificos para texto y acciones. Este repositorio contiene la politica en BF16 sin cuantizacion, pensada como referencia o para entornos donde la aceleracion FP8 o NVFP4 no esta disponible.

El modelo combina la base de un LLM de 9B con una cabeza de accion para robótica, lo que permite usar razonamiento textual para planificar y ejecutar movimientos de dos brazos. Su relevancia actual radica en la creciente demanda de modelos fundacionales para robotica manipulativa que unifiquen percepcion visual, razonamiento y control motor en un solo modelo entrenable y desplegable.

La ficha se basa exclusivamente en los metadatos del Hub y la model card publicada; el paper, codigo de entrenamiento e infraestructura de RL estan anunciados como proximos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en Qwen/Qwen3.5-9B |
| Parametros totales | 9.441.393.904 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (referencia); la model card menciona FP8 y NVFP4 como alternativas en otros checkpoints |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

Ora-BF16 es un finetune de Qwen/Qwen3.5-9B con pipeline tag `robotics`, lo que indica que se ha adaptado la base LLM para producir acciones motoras ademas de texto. El modelo razona en palabras y emite comandos para dos brazos roboticos a 30 Hz, e incluye en el repositorio el procesador de camara y los tokenizadores de texto y de acciones. No se especifica en la informacion disponible el tipo exacto de cabecera de accion, el esquema de tokenizacion de acciones, ni si la arquitectura base emplea attention lineal u otras innovaciones de Qwen3.5.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO o tecnicas de RL especificas. La model card indica que el paper, el codigo de entrenamiento y la infraestructura de RL estan "coming soon".

## Capacidades

- Razonamiento en lenguaje natural como paso previo a la accion (reasoning in words).
- Control de dos brazos roboticos a 30 Hz mediante tokens de accion.
- Procesamiento de vision a traves del procesador de camara incluido en el repo.
- Generacion de texto y razonamiento heredados de la base Qwen3.5-9B.
- Tokenizacion especifica para acciones (tokenizer de acciones incluido).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes multi-paso o modos de pensamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Manipulacion bimanual en laboratorio: el modelo recibe imagenes de camara y emite comandos a 30 Hz para coordinar dos brazos, adecuado para tareas de pick-and-place o ensamblaje donde se requiere control en tiempo real.
- Investigacion en VLA: sirve como politica de referencia en BF16 para reproducir experimentos y comparar con variantes cuantizadas (FP8, NVFP4) del mismo modelo.
- Prototipado de politicas roboticas: al estar basado en Qwen3.5-9B, permite reutilizar el razonamiento textual del LLM para planificar subtareas antes de ejecutar acciones.
- Evaluacion de modelos fundacionales para robotica: util como baseline en benchmarks de manipulacion bimanual gracias a su licencia Apache-2.0 y pesos abiertos.
- Integracion en stacks de robotica con GPU sin aceleracion FP8/NVFP4: la version BF16 es la opcion recomendada por el autor cuando el runtime no soporta formatos de baja precision.
- Demo interactiva: el modelo puede probarse en el Space oficial de Hugging Face (Amazon-FAR/Ora) para validar comportamiento antes de desplegarlo en hardware real.
- Fine-tuning posterior: al ser un checkpoint BF16 sin cuantizar, es la base adecuada para continuar el entrenamiento o adaptarlo a nuevas tareas roboticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo para pesos (9.441.393.904 parametros x 2 bytes), mas el overhead de activaciones, procesador de camara y tokenizadores; el tamano del repo es de 19,0 GB.
- GPU recomendadas: no especificadas por el autor; por tamano, encaja en GPUs con 24 GB o mas (por ejemplo, RTX 4090, A10, L4 con cuantizacion) y en A100/H100 para inferencia en BF16 con margen.
- Cabe en consumer GPU: si, en GPUs de 24 GB o superiores en BF16; en GPUs menores seria necesario recurrir a variantes cuantizadas (FP8/NVFP4) mencionadas por el autor.
- Opciones de despliegue: no se indican runtimes concretos (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible; el repo incluye procesador de camara y tokenizadores, lo que sugiere un runtime propio de robotica.
- Latencia y throughput: el autor indica control a 30 Hz para los brazos roboticos; no se proporcionan cifras de throughput de generacion de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ora-BF16 (Amazon-FAR) | 9,44B | no disponible | VLA robotica bimanual | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | LLM multimodal/texto | no disponible en esta ficha | Hugging Face |
| Variantes FP8/NVFP4 de Ora | ~9,44B | no disponible | VLA robotica bimanual | Apache-2.0 | Coleccion Amazon-FAR/Ora |

La comparativa con otros VLA de la misma categoria (por ejemplo, modelos de robotica de 7B-10B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar de Qwen3.5-9B, podria arrastrar sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en un VLA, una alucinacion en el razonamiento previo a la accion puede traducirse en movimientos incorrectos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan indicados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B.
- Caveats para produccion: el checkpoint es BF16 de referencia; el autor recomienda usar FP8 o NVFP4 si el hardware lo soporta. El paper, codigo de entrenamiento e infraestructura de RL no estan publicados, lo que limita la reproducibilidad. El control a 30 Hz exige un runtime de baja latencia y hardware adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/Amazon-FAR/Ora-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Web del proyecto: https://ora-omni.github.io
- GitHub: https://github.com/amazon-far/Ora#usage
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
