# Kijai/MiniMax-H3_comfy

## Resumen

MiniMax-H3_comfy es un repositorio de conversión de pesos del modelo MiniMax-H3, un modelo generativo de vídeo de MiniMax, adaptado por el usuario Kijai para su uso en ComfyUI. El repositorio no contiene un modelo entrenado desde cero, sino conversiones y podas de pesos originales a formatos compatibles con el ecosistema ComfyUI, en concreto al formato int8-convrot, que reduce el peso y facilita la inferencia en entornos de consumo.

La información disponible en la model card es muy escasa: se documenta la conversión del modelo TurboH3-FL2VA-I2VA (procedente de TurboDiffusion) con ajustes de muestreo euler/simple, 4 pasos y cfg 1.0, así como una mención a un LoRA de destilación de lightx2v (Minimax-h3-Turbo). No se detallan arquitectura, número de parámetros, contexto ni licencia en la información proporcionada.

El interés de este repositorio radica en que permite ejecutar MiniMax-H3 en ComfyUI con un número de pasos muy reducido (4), lo que rebaja drásticamente los requisitos de cómputo frente a la inferencia estándar de modelos de vídeo. No obstante, al tratarse de una conversión de terceros, conviene remitirse a los repositorios originales para conocer las condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8-convrot (formato convertido para ComfyUI) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | int8-convrot para ComfyUI (repo de 31.0 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de MiniMax-H3 en la documentación proporcionada. El repositorio se limita a indicar que los pesos originales han sido convertidos y podados al formato int8-convrot para ComfyUI. El modelo base referenciado, TurboH3-FL2VA-I2VA, procede de TurboDiffusion y está pensado para generación de vídeo (las siglas FL2VA e I2VA sugieren variantes de first-last frame a vídeo y de imagen a vídeo, respectivamente, aunque esto no se confirma en la información disponible).

Respecto al entrenamiento, no se detallan tokens, composición del dataset ni si hubo RLHF o DPO. La model card sí menciona un LoRA de destilación de lightx2v (Minimax-h3-Turbo), lo que indica que existe una variante destilada para reducir el número de pasos de muestreo. Los ajustes recomendados para el modelo convertido son euler/simple, 4 pasos y cfg 1.0.

## Capacidades

- Generación de vídeo a partir de los modelos TurboH3-FL2VA-I2VA convertidos.
- Inferencia con muy pocos pasos de muestreo (4 pasos, cfg 1.0) gracias a la destilación.
- Integración con ComfyUI mediante pesos en formato int8-convrot.
- Compatibilidad con LoRA de destilación de lightx2v para acelerar la generación.
- El resto de capacidades (tool calling, agentes, multilingüismo, visión, audio, thinking mode) no están documentadas en la información disponible.

## Casos de uso

- Generación de vídeo en ComfyUI: cargar los pesos convertidos y ejecutar el pipeline con euler/simple, 4 pasos y cfg 1.0 para obtener clips con un coste computacional reducido.
- Prototipado rápido de vídeo generativo: la reducción a 4 pasos permite iterar sobre prompts y ajustes sin esperas largas, útil en fase de exploración creativa.
- Aplicaciones de imagen a vídeo: si se confirma la variante I2VA, se podría animar una imagen de entrada en un flujo de trabajo de ComfyUI.
- Aplicaciones de primer/último fotograma a vídeo: la variante FL2VA permitiría interpolar entre dos imágenes clave para generar transiciones.
- Aceleración mediante LoRA de destilación: incorporar el LoRA de lightx2v para reducir aún más el coste o mejorar la calidad con pocos pasos.
- Despliegue local en estaciones de trabajo con GPU de consumo: el formato int8-convrot y el bajo número de pasos facilitan ejecutar el modelo fuera de infraestructura de datacenter, siempre que la VRAM sea suficiente (no cuantificada en la información disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 31.0 GB, lo que da una orientación del tamaño de los pesos, pero no se especifica la VRAM necesaria en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio (31.0 GB) sugiere que podría requerir GPUs con 24 GB o más, pero es una estimación no verificada.
- Opciones de despliegue: ComfyUI (formato int8-convrot). No se documentan vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un modelo de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de generación de vídeo.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no se documentan arquitectura, parámetros, contexto ni licencia.
- Al ser una conversión de terceros (Kijai), la licencia y condiciones de uso deben consultarse en los repositorios originales (TurboDiffusion/TurboH3-FL2VA-I2VA y lightx2v/Minimax-h3-Turbo).
- El uso comercial no está confirmado; la ausencia de licencia explícita en el repositorio es un riesgo para producción.
- El formato int8-convrot es específico de ComfyUI y puede no ser portable a otros motores de inferencia.
- Los ajustes de muestreo (4 pasos, cfg 1.0) están pensados para la variante destilada; usarlos con otros pesos puede degradar la calidad.
- No se dispone de información sobre sesgos, alucinaciones o limitaciones idiomáticas del modelo base.
- El repositorio tiene 0 descargas registradas en el momento de la consulta, lo que limita la validación comunitaria de la conversión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kijai/MiniMax-H3_comfy
- Modelo original TurboH3-FL2VA-I2VA: https://huggingface.co/TurboDiffusion/TurboH3-FL2VA-I2VA
- LoRA de destilación lightx2v: https://huggingface.co/lightx2v/Minimax-h3-Turbo/tree/main
