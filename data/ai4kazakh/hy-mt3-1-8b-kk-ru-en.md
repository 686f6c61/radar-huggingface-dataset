# ai4kazakh/Hy-MT3-1.8B-kk-ru-en

## Resumen

Hy-MT3-1.8B-kk-ru-en es un modelo de traduccion automatica neuronal desarrollado por ai4kazakh, un proyecto centrado en el procesamiento del idioma kazajo. El modelo parte del checkpoint base tencent/Hy-MT3-1.8B (familia Hunyuan-MT de Tencent) y se ha ajustado especificamente para traduccion entre kazajo (kk), ruso (ru) e ingles (en), usando el corpus KazParC del dataset issai/kazparc.

El modelo resuelve un problema concreto: la escasez de sistemas de traduccion de calidad para kazajo, una lengua turquica de bajos recursos con cerca de 13 millones de hablantes. Al apoyarse en un modelo multilingue de traduccion preentrenado de 1.8B parametros y afinarlo con datos paralelos especificos, se busca mejorar la fidelidad en pares de traduccion que los modelos genericos suelen degradar.

La relevancia actual radica en que combina un tamano contenido (1.8B parametros, apto para inferencia en GPU de consumo) con licencia Apache 2.0 y soporte de los tres idiomas. El acceso esta restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones del repositorio antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para traduccion (heredada de tencent/Hy-MT3-1.8B); detalles internos no disponibles |
| Parametros totales | 1.8B (aproximado, segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | kazajo (kk), ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre tencent/Hy-MT3-1.8B, un checkpoint de traduccion automatica de la familia Hunyuan-MT de Tencent. La model card del repositorio indica que el ajuste se realizo mediante una combinacion de LoRA y full fine-tuning sobre el dataset issai/kazparc (KazParC), un corpus paralelo kazajo-ruso-ingles. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de una tarea de traduccion supervisada, lo habitual es entrenamiento supervisado sobre pares paralelos.

Las referencias arXiv incluidas en los tags (2403.19399 y 2611.27673) apuntan a publicaciones relacionadas con el corpus y el metodo de ajuste, pero no se dispone del contenido de dichos papers en la informacion proporcionada. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en este repositorio concreto.

## Capacidades

- Traduccion automatica entre kazajo, ruso e ingles en las combinaciones soportadas por el ajuste (kk-ru, kk-en, ru-en y sus inversas, segun el nombre del modelo).
- Generacion de texto traducido condicionada por el par de idiomas de origen y destino.
- Integracion con la libreria transformers y con endpoints compatibles (tag endpoints_compatible).
- Capacidad multilingue limitada a los tres idiomas declarados; no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta capacidad de conversacion multi-turno ni de instrucciones generales; el uso previsto es la traduccion.

## Casos de uso

- Traduccion de documentacion tecnica kk-ru: util para equipos en Kazajistan que trabajan con documentacion en ruso y necesitan versiones en kazajo, gracias a un modelo de 1.8B desplegable en infraestructura propia.
- Localizacion de interfaces y contenidos web: traduccion de cadenas de UI y textos de producto entre kk, ru y en, con la ventaja de una licencia Apache 2.0 que permite uso comercial sin restricciones de atribucion complejas.
- Atencion al cliente en kazajo: traduccion en tiempo real de mensajes de usuarios kazajos a ruso o ingles para agentes o sistemas de soporte, con latencia baja al tratarse de un modelo pequeno.
- Procesamiento de corpus y datasets: traduccion masiva de textos para construir o ampliar corpus paralelos, aprovechando el ajuste sobre KazParC para dominios similares.
- Subtitulado y transcripcion: traduccion de subtitulos entre los tres idiomas en pipelines de medios, donde un modelo de 1.8B permite procesar grandes volumenes con coste contenido.
- Investigacion en lenguas de bajos recursos: punto de partida para experimentos de ajuste fino adicional sobre kazajo, al estar disponible el checkpoint y documentarse el uso de LoRA.
- Traduccion en entornos con recursos limitados: despliegue en una unica GPU de consumo para organizaciones que no pueden depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3.6 GB solo para pesos (coincide con el tamano del repo), mas overhead de activaciones; en la practica, entre 5 y 8 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, cerca de 1 GB, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090); A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en la mayoria de GPU modernas con 8 GB o mas.
- Opciones de despliegue: transformers (soporte nativo declarado), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no se documentan explicitamente, aunque transformers es la via garantizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai4kazakh/Hy-MT3-1.8B-kk-ru-en | 1.8B | no disponible | kk, ru, en | Apache 2.0 | Gated en Hugging Face |
| tencent/Hy-MT3-1.8B (base) | 1.8B | no disponible | multilingue (familia Hunyuan-MT) | no disponible en esta ficha | Hugging Face |
| Modelos de traduccion genericos multilingues (p. ej. NLLB, M2M-100) | variable (600M-54B) | variable | decenas de idiomas | variable (a menudo CC-BY-NC) | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible. La ventaja principal de este modelo frente a alternativas genericas es el ajuste especifico a kazajo y una licencia Apache 2.0 permisiva; su limitacion es la cobertura restringida a tres idiomas y el acceso gated.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Cobertura limitada a kk, ru y en; no se garantiza calidad fuera de estos idiomas.
- No se documentan evaluaciones de sesgo, toxicidad ni robustez; el riesgo de alucinacion en traduccion existe, especialmente en textos largos o dominios alejados del corpus KazParC.
- No se detalla la longitud de contexto soportada, lo que dificulta planificar el procesamiento de documentos largos.
- El modelo esta orientado a traduccion, no a instrucciones generales ni a tareas de agente; su uso fuera de ese ambito no esta validado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del acceso gated y las de los datos de entrenamiento (issai/kazparc) para uso comercial.
- El numero de descargas y likes es cero en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad; conviene evaluar en dominio propio antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ai4kazakh/Hy-MT3-1.8B-kk-ru-en
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Dataset KazParC: https://huggingface.co/datasets/issai/kazparc
- Paper arXiv 2403.19399: https://arxiv.org/abs/2403.19399
- Paper arXiv 2611.27673: https://arxiv.org/abs/2611.27673
