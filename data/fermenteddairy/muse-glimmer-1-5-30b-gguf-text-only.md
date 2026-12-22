# fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only

## Resumen

Muse-Glimmer-1.5-30B-GGUF-Text-Only es una cuantización GGUF en formato UD-Q4_K_XL del modelo Muse-Glimmer-1.5-30B de Meta, publicada por el usuario fermentedDairy. Se trata de una variante "text only" derivada del repositorio de cuantizaciones de unsloth, orientada a ejecutar el modelo en entornos con recursos limitados mediante llama.cpp y herramientas compatibles con GGUF.

El modelo base es un modelo multimodal (pipeline `image-text-to-text`) de aproximadamente 27.854.794.240 parámetros según los metadatos del Hub, lo que corresponde a la denominación comercial de 30B. Esta cuantización concreta elimina o prescinde de los componentes de visión para centrarse en la inferencia de texto, reduciendo el tamaño del repositorio a 15,7 GB.

Su relevancia práctica radica en que permite desplegar un modelo de 30B en hardware de consumo o en servidores modestos con cuantización de 4 bits, manteniendo la licencia Apache 2.0 del modelo original y la compatibilidad con el ecosistema GGUF (llama.cpp, Ollama, LM Studio, entre otros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (aprox. 27,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (variante text only) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base Muse-Glimmer-1.5-30B en la información proporcionada. Los metadatos indican que el modelo original es multimodal con pipeline `image-text-to-text`, lo que sugiere una arquitectura de transformer con codificador de visión y proyector hacia el modelo de lenguaje, aunque no se especifican detalles como el tipo de atención, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO.

Esta variante concreta es una cuantización GGUF en formato UD-Q4_K_XL (Unsloth Dynamic 4-bit) realizada a partir del repositorio `unsloth/Muse-Glimmer-1.5-30B-GGUF`, y está etiquetada como "text only", lo que indica que se ha eliminado o no se incluye la capacidad de procesamiento de imagen del modelo original. No se documentan innovaciones técnicas adicionales en la model card proporcionada.

## Capacidades

- Generación de texto conversacional (tag `conversational` en los metadatos).
- Procesamiento de texto en modo chat multi-turno.
- Capacidad multimodal de visión en el modelo base, aunque esta variante está etiquetada como "text only" y no incluye los componentes de imagen.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en estaciones de trabajo con GPU de consumo gracias a la cuantización Q4, gestionando conversaciones multi-turno mediante llama.cpp u Ollama sin depender de servicios en la nube.
- Generación de texto en entornos con restricciones de privacidad: al ejecutarse localmente con pesos Apache 2.0, es adecuado para procesar documentos internos sin enviar datos a terceros.
- Prototipado rápido de aplicaciones de chat: la compatibilidad con `endpoints_compatible` y el ecosistema GGUF permiten integrar el modelo en servidores compatibles con la API de OpenAI para pruebas de concepto.
- Despliegue en servidores sin GPU dedicada: la cuantización Q4 permite inferencia en CPU con llama.cpp, útil para entornos de desarrollo o demostraciones donde no hay acelerador disponible.
- Evaluación comparativa de cuantizaciones: este repositorio sirve como referencia para medir la pérdida de calidad de UD-Q4_K_XL frente al modelo base en tareas de texto.
- Fine-tuning posterior o destilación: al estar en formato GGUF y derivar de un modelo base con licencia Apache 2.0, puede servir como punto de partida para experimentos de adaptación en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB para la cuantización Q4_K_XL con overhead de contexto; el repositorio ocupa 15,7 GB en disco.
- GPU recomendadas: RTX 4090 (24 GB) para inferencia cómoda con contexto amplio; A100 40/80 GB o H100 para despliegues de producción con mayor throughput; RTX 3090 (24 GB) también es viable.
- GPU de consumo: cabe en GPUs de 24 GB (RTX 3090, RTX 4090) y, con contexto reducido y offloading parcial, en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; los metadatos indican `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF-Text-Only (esta ficha) | ~27,9B | no disponible | GGUF Q4_K_XL | apache-2.0 | Hugging Face |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | ~27,9B | no disponible | GGUF (varias cuantizaciones) | apache-2.0 (heredada del base) | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | ~27,9B | no disponible | safetensors (modelo base) | apache-2.0 | Hugging Face |

La diferencia principal entre esta variante y el repositorio de unsloth es que aquí se ofrece únicamente la cuantización UD-Q4_K_XL en modo text only, mientras que el repositorio de unsloth incluye múltiples cuantizaciones y presumiblemente los componentes multimodales. Frente al modelo base en safetensors, esta versión reduce drásticamente los requisitos de memoria a costa de la cuantización y de la pérdida de la capacidad de visión.

## Limitaciones y advertencias

- Al ser una cuantización de 4 bits, es esperable una degradación de calidad respecto al modelo base en tareas sensibles a precisión, aunque no se han publicado métricas que lo cuantifiquen.
- La variante "text only" elimina la capacidad multimodal del modelo base; no debe usarse para tareas de imagen.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos de este modelo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base `meta-models/Muse-Glimmer-1.5-30B` y del repositorio de cuantización de unsloth.
- El repositorio tiene 0 likes y 2009 descargas en el momento de la consulta, lo que indica una validación comunitaria limitada; conviene evaluar el modelo en el caso de uso concreto antes de llevarlo a producción.
- No se documenta la longitud de contexto soportada, dato crítico para planificar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
