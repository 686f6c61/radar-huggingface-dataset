# Dolerite-Models/Step-3.7-Flash-UD-IQ3_XXS-Basalt

## Resumen

Step-3.7-Flash-UD-IQ3_XXS-Basalt es una cuantización de 3 bits del modelo Step 3.7 Flash de StepFun, empaquetada en un único archivo de 73,8 GB (68,7 GiB) en formato propietario `basalt` para el motor de inferencia Dolerite. Dolerite es un fork del proyecto Basalt, desarrollado por TigreGotico, orientado específicamente a GPU NVIDIA Blackwell y a la ejecución de modelos MoE que no caben en la VRAM de una sola tarjeta, manteniendo los expertos en RAM del sistema y copiando a la GPU los más utilizados.

Los pesos provienen del GGUF UD-IQ3_XXS publicado por Unsloth, convertido sin retocar los tensores y eliminando las capas del drafter (modelo borrador para decodificación especulativa). El resultado es un archivo de solo texto pensado para equipos con una tarjeta Blackwell de 32 GB y 96 GB de RAM, el entorno en el que el autor lo probó (RTX 5090, Linux x64).

La relevancia práctica de esta ficha es acotada: el artefacto es una conversión de infraestructura más que un modelo nuevo, no incluye mediciones de calidad y su autor declara explícitamente que la página y el archivo fueron generados por un modelo de IA sin revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), según etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No disponible en la información proporcionada |
| Longitud de contexto | Hasta 32.768 tokens recomendada en el comando de ejemplo de la model card; máximo del modelo base no disponible |
| Tipos de cuantizacion | IQ3_XXS (3 bits por peso, esquema UD de Unsloth), un solo archivo |
| Idiomas soportados | No disponible (la model card menciona prompts de código, prosa y portugués en su medición de velocidad) |
| Licencia | Apache-2.0 |
| Formato de pesos | `basalt` (archivo único de 73,8 GB / 68,7 GiB, SHA-256 `2dc67e1a32d76c91c9033ae63e3600694e06f424c702173964d7cc212a9a71c1`), derivado de GGUF UD-IQ3_XXS |

## Arquitectura y entrenamiento

El modelo base, stepfun-ai/Step-3.7-Flash, es una arquitectura MoE según las etiquetas del repositorio. Esta conversión no reentrena ni modifica los tensores: toma las tres partes del GGUF `Step-3.7-Flash-UD-IQ3_XXS` de Unsloth, las fusiona y elimina las capas del drafter, es decir, el modelo auxiliar que permitiría decodificación especulativa. No hay, por tanto, datos propios de entrenamiento, dataset, RLHF o DPO asociados a este artefacto.

La innovación de ingeniería está en el motor y no en los pesos. Dolerite mantiene los expertos del MoE en RAM del sistema y promueve a la VRAM los más usados, lo que permite ejecutar un modelo mucho mayor que una tarjeta gráfica sobre hardware de consumo de gama alta (una RTX 5090 de 32 GB con 96 GB de RAM). El servidor resultante expone una API compatible con OpenAI y otra compatible con Anthropic, con soporte de modo de razonamiento (etiquetas think) y llamadas a herramientas.

## Capacidades

- Generación de texto en modo conversacional, con API compatible con OpenAI y Anthropic.
- Modo de razonamiento activable mediante etiquetas think.
- Soporte de tool calling / function calling en el servidor incluido.
- Manejo de prompts largos: la prueba publicada usa un prompt de 15.158 tokens, dentro de un contexto configurado a 32.768 tokens.
- Capacidad multilingüe no documentada; la medición de velocidad incluye un prompt en portugués.
- Solo texto: el archivo no contiene componente de visión.
- Sin drafter: no se dispone de decodificación especulativa con este artefacto.
- Una única conversación simultánea y una sola GPU por proceso.

## Casos de uso

- **Ejecución local de un MoE grande en un solo equipo de consumo**: con una RTX 5090 de 32 GB y 96 GB de RAM se puede servir el modelo íntegro desde memoria del sistema con los expertos calientes en GPU, evitando el cuello de botella de lectura desde SSD que sufriría un archivo de 73,8 GB paginado desde disco.
- **Asistentes de código con contexto largo**: el motor reporta 3.162 tokens/s de lectura sobre un prompt de 15.158 tokens (frente a 2.852 en llama.cpp), lo que favorece escenarios de rellenado de contexto extenso repetido, como revisión de repositorios o análisis de documentos largos.
- **Agentes con tool calling sobre API compatible con OpenAI**: el servidor de Dolerite expone function calling y un endpoint compatible con clientes existentes, de modo que se puede conectar un orquestador que ya hable ese protocolo sin adaptador intermedio.
- **Prototipado de razonamiento multi-paso en local**: el modo de razonamiento con etiquetas think permite probar cadenas de razonamiento antes de pasar a un proveedor en la nube, útil para evaluar prompts y costes.
- **Servicio interno de baja concurrencia**: para cargas de un solo usuario o un único flujo de trabajo (una conversación a la vez), el despliegue en un equipo con 96 GB de RAM evita el coste de GPU de centro de datos.
- **Experimentación con cuantización de 3 bits en un MoE**: el artefacto permite medir por cuenta propia el impacto de IQ3_XXS en calidad, ya que el autor no publicó evaluación de calidad alguna.
- **Punto de partida para conversion a otros motores**: al conservar los tensores sin modificar, la conversión sirve de referencia si se necesita reconstruir el GGUF o llevarlo a otro runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. El autor indica explícitamente que no midió la calidad del archivo. Sí se publican dos medidas de velocidad en un único entorno (RTX 5090, 96 GB de RAM, una petición):

| Metrica | Este archivo en Dolerite | Mismo GGUF en llama.cpp |
|---|---:|---:|
| Escritura, tokens/s | 75 | 82 |
| Lectura de prompt de 15.158 tokens, tokens/s | 3.162 | 2.852 |

La velocidad de escritura de 75 tokens/s es la media de tres prompts: uno de código, uno de prosa y uno en portugués.

## Requisitos de hardware

- **Entorno probado**: RTX 5090 (32 GB de VRAM, arquitectura Blackwell) con 96 GB de RAM del sistema y Linux x64. Es la única configuración validada por el autor.
- **VRAM estimada**: no disponible de forma desglosada; el diseño asume que los expertos residen en RAM del sistema y solo los más usados se copian a la tarjeta, por lo que la memoria en GPU puede ser bastante menor que el tamaño del archivo.
- **RAM del sistema**: al menos 96 GB en el entorno de referencia; un archivo de 73,8 GB exige ese orden de magnitud para evitar paginación desde SSD.
- **GPU recomendadas**: GPU Blackwell con 32 GB de VRAM (RTX 5090 según la prueba publicada). Otras GPU Blackwell no han sido verificadas por el autor.
- **Consumer GPU**: el modelo completo no cabe en ninguna tarjeta de consumo; la estrategia de offload a RAM permite usar una RTX 5090 como única GPU.
- **Opciones de despliegue**: exclusivamente Dolerite (fork de Basalt, rama `dev`), compilado con `cmake --workflow --preset release`; el servidor expone API compatible con OpenAI y con Anthropic. Usar llama.cpp con este archivo no está soportado: las cifras comparativas de la tabla anterior corresponden al GGUF original, no al archivo `basalt`.
- **Latencia y throughput**: 75 tokens/s de generación y 3.162 tokens/s de lectura de contexto en la configuración de referencia.
- **Restricciones de concurrencia**: una GPU y una conversación simultánea por proceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dolerite-Models/Step-3.7-Flash-UD-IQ3_XXS-Basalt (IQ3_XXS) | No disponible | 32.768 en configuración de ejemplo | 75 tok/s escritura, 3.162 tok/s lectura (RTX 5090 + 96 GB RAM) | Apache-2.0 | HF, requiere Dolerite |
| unsloth/Step-3.7-Flash-GGUF (UD-IQ3_XXS) | No disponible | No disponible | 82 tok/s escritura, 2.852 tok/s lectura en llama.cpp (mismo hardware) | Apache-2.0 (heredada) | HF, formatos GGUF estándar |
| stepfun-ai/Step-3.7-Flash (modelo original) | No disponible | No disponible | No disponible | Apache-2.0 | HF |

La diferencia entre el archivo `basalt` y el GGUF original es de motor de inferencia: el `basalt` gana un 10,9 % en lectura de contexto y pierde un 8,5 % en generación, según las cifras del autor. Ambos se apoyan en los mismos pesos cuantizados a 3 bits por Unsloth.

## Limitaciones y advertencias

- **Sin evaluación de calidad**: el autor no midió el impacto de la cuantización de 3 bits en la calidad de las respuestas; no hay pruebas de que IQ3_XXS preserve el rendimiento del modelo original en este modelo concreto.
- **Artefacto generado por IA**: la propia model card declara que la página y el archivo fueron creados por un modelo de IA (Claude Opus 5.6) sin revisión humana, lo que reduce la fiabilidad de la documentación.
- **Dependencia de un fork no oficial**: requiere Dolerite (rama `dev`), un fork de Basalt cuyos autores originales no soportan este archivo; es un punto único de fallo para mantenimiento y actualizaciones.
- **Sin soporte en runtimes estándar**: no es un GGUF; vLLM, llama.cpp, Ollama y TGI no pueden cargarlo directamente.
- **Solo texto**: no incluye visión.
- **Sin drafter**: no hay decodificación especulativa, lo que limita el techo de velocidad de generación.
- **Concurrencia nula**: una GPU y una sola conversación simultánea por proceso, por lo que no sirve para cargas de producción multiusuario.
- **Hardware muy específico**: verificado únicamente en Linux x64 con RTX 5090; el soporte en otras GPU Blackwell es una incógnita.
- **Riesgo de alucinación**: no mitigado ni evaluado para esta cuantización; al tratarse de 3 bits los errores de cuantización pueden agravar la degradación en tareas sensibles a precisión, como matemáticas o código.
- **Idiomas**: no se documenta la cobertura de idiomas del modelo base para esta conversión.
- **Licencia**: Apache-2.0, heredada del modelo original; permite uso comercial, pero conviene verificar las condiciones de los pesos GGUF de Unsloth de los que se deriva.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de redactar esta ficha, lo que sugiere que el artefacto no está probado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dolerite-Models/Step-3.7-Flash-UD-IQ3_XXS-Basalt
- Modelo base: https://huggingface.co/stepfun-ai/Step-3.7-Flash
- GGUF cuantizado de Unsloth: https://huggingface.co/unsloth/Step-3.7-Flash-GGUF
- Motor de inferencia Dolerite: https://github.com/TigreGotico/dolerite
- Guía del modelo en Dolerite: https://github.com/TigreGotico/dolerite/blob/dev/docs/models/step-3-7-flash.md
- Fork Basalt (origen de Dolerite): https://github.com/jesdga95/basalt
- Imagen del proyecto: https://huggingface.co/spaces/Dolerite-Models/README/resolve/main/dolerite-mark.png
