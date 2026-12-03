# audiohacking/Inkling-2-Mini-pi-oQ4e-mtp

## Resumen

Inkling-2-Mini-pi-oQ4e-mtp es un checkpoint cuantizado en formato oMLX del modelo Inkling 2 Mini, un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Thinking Machines. Esta variante concreta ha sido publicada por el usuario audiohacking e incorpora un LoRA (adaptador de bajo rango) entrenado especificamente para el agente de programacion pi, fusionado sobre los pesos base y posteriormente cuantizado con el cuantizador oQ de oMLX a nivel 4 en modo enhanced.

El modelo cuenta con 26.388.646.400 parametros totales y un tamano de repositorio de 16,9 GB, lo que refleja la compresion obtenida mediante cuantizacion de 4 y 8 bits. La arquitectura es de tipo Mixture of Experts (MoE) con 24 capas, segun se deduce de la descripcion de la receta de cuantizacion (expertos enrutados en capas 0-19 en NVFP4 y capas 20-23 en affine 4-bit). Incluye un modulo de decodificacion especulativa denominado DSpark, conservado para la funcionalidad Lightning MTP (multi-token prediction).

Su relevancia actual radica en que esta optimizado para ejecutarse en hardware Apple Silicon mediante MLX y oMLX, con soporte para aceleracion de prefill en GPUs AMD Strix Halo, y esta afinado especificamente para tareas de agente de programacion, reduciendo el numero de llamadas a herramientas y los tokens de salida por tarea resuelta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, con modulo DSpark de decodificacion especulativa (MTP) |
| Parametros totales | 26.388.646.400 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han probado prompts de hasta 65.536 tokens) |
| Tipos de cuantizacion | oQ nivel 4 enhanced: expertos enrutados capas 0-19 en NVFP4, capas 20-23 en affine 4-bit; proyecciones de atencion, embeddings y cabeza de vocabulario en affine 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura Mixture of Experts con 24 capas y modulos de atencion con proyecciones q/k/v/o en todas ellas. Sobre esta base se aplico un LoRA de rango 32 y alpha 64 que afecta exclusivamente a las proyecciones de atencion de las 24 capas. La fusion se realizo como `W += 2.0 * B @ A` en float32 sobre los pesos de atencion en BF16, sin modificar ningun otro componente del modelo.

El adaptador original (harness-hub/Inkling-2-Mini-pi-adapted) fue entrenado para el agente de programacion pi. Segun la model card, mantiene la misma precision que el modelo base con un presupuesto de tiempo generoso, pero reduce entre un 22 % y un 33 % las llamadas a herramientas y aproximadamente un 40 % los tokens de salida por tarea resuelta, ademas de mejorar en 13 puntos Terminal-Bench 2.1 bajo un limite de una hora por tarea. Tras la fusion, el checkpoint se cuantizo con el cuantizador streaming oQ de oMLX en nivel 4 con `enhanced=True` y `preserve_mtp=True`. El modulo DSpark de `mtp.safetensors` se conserva del modelo base para habilitar Lightning MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Programacion y tareas de agente de codigo, con afinado especifico para el agente pi.
- Soporte de tool calling y function calling, optimizado para reducir el numero de llamadas a herramientas.
- Razonamiento multi-paso orientado a agentes autonomos.
- Decodificacion especulativa mediante Lightning MTP (multi-token prediction) con el draft DSpark.
- Compatibilidad con clientes OpenAI-compatible a traves de la API de oMLX en `/v1`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion autonomo: el modelo esta afinado para el agente pi y puede ejecutar tareas de codigo multi-paso con un 22-33 % menos de llamadas a herramientas y un 40 % menos de tokens de salida, lo que reduce coste y latencia en flujos de trabajo de CI/CD o entornos de desarrollo asistido.
- Automatizacion de tareas en terminal: con la mejora de 13 puntos en Terminal-Bench 2.1 bajo limite de una hora, es adecuado para agentes que operan sobre shells, instalan dependencias, ejecutan tests y corrigen errores de forma iterativa.
- Asistente de codigo en local sobre Apple Silicon: al ejecutarse con MLX y oMLX en un Mac, permite desplegar un agente de programacion sin depender de servicios en la nube, con prompts de hasta 65.536 tokens procesados a 2.532 tok/s de prefill en un M3 Ultra.
- Revision de codigo con contexto largo: la ventana de contexto permite cargar repositorios o diffs extensos (probado con 65.536 tokens) para tareas de analisis, refactorizacion o deteccion de bugs en una sola pasada.
- Atencion al cliente tecnica con soporte visual: gracias a su pipeline image-text-to-text, puede procesar capturas de pantalla o diagramas junto con texto para diagnosticar incidencias y guiar al usuario en conversaciones multi-turno.
- Despliegue en clúster heterogeneo con aceleracion AMD: mediante el oMLX Strix/AMD Helper, el prefill se puede descargar parcialmente en una GPU Strix Halo por Thunderbolt, lo que permite servir el modelo en configuraciones con Mac mas GPU AMD externa.
- Generacion de codigo integrada en pipelines: al ser compatible con la API OpenAI en `/v1`, puede conectarse a orquestadores de agentes existentes y sustituir llamadas a APIs remotas en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible, salvo la mejora relativa reportada por el adaptador (+13 puntos en Terminal-Bench 2.1 bajo limite de una hora, 22-33 % menos llamadas a herramientas y ~40 % menos tokens de salida por tarea resuelta). Los datos de rendimiento de inferencia medidos en un M3 Ultra con una Strix Halo por Thunderbolt (oMLX 0.8.4, 24 de 48 visitas de capa en la Halo, 512 tokens generados) son los siguientes:

| Prompt (tokens) | Prefill (tok/s) | Time to first token | Decode (tok/s) |
|---:|---:|---:|---:|
| 8.192 | 2.488 | 3,3 s | 121 |
| 32.768 | 2.701 | 12,1 s | 115 |
| 65.536 | 2.532 | 25,9 s | 96 |

## Requisitos de hardware

- VRAM/espacio en disco: el repositorio ocupa 16,9 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar el modelo cuantizado.
- GPU recomendadas: Apple Silicon (M3 Ultra es la configuracion de referencia reportada). Compatible con aceleracion de prefill en AMD Strix Halo mediante el oMLX Strix/AMD Helper.
- Cabe en GPU consumer: si, en equipos Apple Silicon con al menos 24-32 GB de memoria unificada; no se dispone de datos para GPUs NVIDIA consumer.
- Opciones de despliegue: oMLX (libreria nativa del checkpoint, con API OpenAI-compatible en `/v1`), y cualquier cliente OpenAI-compatible apuntando al servidor oMLX. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 121 tok/s de decode con prompt de 8.192 tokens, 115 tok/s con 32.768 y 96 tok/s con 65.536 en la configuracion M3 Ultra + Strix Halo reportada. El time to first token oscila entre 3,3 s y 25,9 s segun longitud del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-oQ4e-mtp (este) | 26.388.646.400 | no disponible | oQ4e (4/8-bit) | Apache-2.0 | Hugging Face, MLX/oMLX |
| mlx-community/Inkling-2-Mini-oQ4e-mtp | no disponible | no disponible | oQ4e (4/8-bit) | Apache-2.0 | Hugging Face, MLX/oMLX |
| audiohacking/Inkling-2-Mini-pi (base sin cuantizar) | no disponible | no disponible | BF16 | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (modelo original) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base ni del adaptador.
- Riesgo de alucinacion no cuantificado; al ser un modelo orientado a agentes de codigo, las alucinaciones en llamadas a herramientas o rutas de ficheros pueden provocar acciones erroneas en entornos de produccion.
- La longitud de contexto no se declara explicitamente; solo se han validado empíricamente prompts de hasta 65.536 tokens.
- Los idiomas soportados no estan documentados.
- El checkpoint esta empaquetado para MLX y oMLX; no se garantiza su funcionamiento en otros runtimes (vLLM, llama.cpp, TGI) sin conversion adicional.
- El rendimiento reportado depende de una configuracion muy concreta (M3 Ultra + Strix Halo por Thunderbolt, oMLX 0.8.4); en otros equipos las cifras pueden diferir sustancialmente.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del adaptador original por si existieran restricciones adicionales no reflejadas en la model card.
- El modelo esta afinado para el agente pi; su comportamiento fuera de ese harness puede no reflejar las mejoras reportadas en eficiencia de herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/audiohacking/Inkling-2-Mini-pi-oQ4e-mtp
- Modelo base cuantizado de referencia: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Modelo base sin cuantizar: https://huggingface.co/audiohacking/Inkling-2-Mini-pi
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador LoRA original: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Repositorio oMLX: https://github.com/jundot/omlx
- Agente pi: https://github.com/earendil-works/pi
- oMLX Strix/AMD Helper: https://github.com/audiohacking/omlx-strix-helper
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
