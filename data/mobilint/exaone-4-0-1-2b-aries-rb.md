# mobilint/EXAONE-4.0-1.2B-aries-rb

## Resumen

El EXAONE-4.0-1.2B-aries-rb es una versión cuantizada y compilada del modelo EXAONE-4.0-1.2B de LG AI Research, preparada por la empresa Mobilint para su despliegue en hardware NPU propio. Se trata de un modelo de lenguaje ligero orientado a generación de texto conversacional, cuyo modelo base está publicado bajo la licencia Exaone y soporta inglés, coreano y castellano. La variante "aries-rb" hace referencia al formato de empaquetado de Mobilint para su pila de aceleración.

Su relevancia radica en la optimización para inferencia en NPU: en lugar de ejecutarse con librerías estándar sobre GPU o CPU, este repositorio distribuye pesos en formato safetensors con código personalizado (custom_code) y empaquetado específico para el stack de Mobilint. Esto lo hace interesante para desarrolladores que trabajen con ese hardware y busquen un modelo pequeño y eficiente para tareas de diálogo y generación de texto en dispositivos con aceleradores dedicados.

Al tratarse de un modelo cuantizado de 1.2B parámetros base, es adecuado para casos de uso con recursos limitados: asistentes conversacionales embebidos, resumido breve, generación asistida en dispositivos de borde o integración en sistemas con NPU de Mobilint donde no se dispone de GPUs de alto consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (no disponible detalle completo) |
| Parametros totales | 209.715.200 (dato real safetensors; el modelo base es EXAONE-4.0-1.2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización propia de Mobilint (detalles no disponibles) |
| Idiomas soportados | en, ko, es |
| Licencia | Exaone (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base, EXAONE-4.0-1.2B, es un modelo de lenguaje autorregresivo de tipo transformer desarrollado por LG AI Research. Mobilint no publica en la model card detalles sobre la arquitectura concreta (número de capas, cabezas de atención, dimensiones ocultas) ni sobre el proceso de cuantización aplicado, más allá de indicar que el modelo ha sido "compilado y optimizado para hardware NPU de Mobilint" y que está "empaquetado para despliegue en la pila de aceleración de Mobilint".

Tampoco se especifican en la model card los datos de entrenamiento del modelo base (número de tokens, composición del corpus ni uso de RLHF/DPO). El repositorio se declara como derivado mediante cuantización (base_model_relation: quantized) de LGAI-EXAONE/EXAONE-4.0-1.2B, por lo que cualquier capacidad o limitación del modelo base se hereda aquí, con la particularidad de que la inferencia está pensada para ejecutarse dentro del entorno de Mobilint y no con librerías estándar de forma independiente.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Soporte multilingüe declarado en inglés, coreano y castellano.
- Optimización para inferencia en NPU de Mobilint.
- Empaquetado con código personalizado (custom_code) para su uso dentro del stack de Mobilint.
- Modelo ligero (base de 1.2B parámetros), adecuado para despliegues con recursos limitados.

No se documentan capacidades específicas de tool calling, agentes, razonamiento multi-paso, visión ni audio en la model card.

## Casos de uso

- Chatbots conversacionales en NPU de Mobilint: dado que el modelo está compilado específicamente para la pila de aceleración de Mobilint, es adecuado para construir asistentes de diálogo que se ejecuten íntegramente sobre ese hardware sin depender de GPUs.
- Generación de texto en dispositivos de borde: su tamaño base de 1.2B parámetros y la cuantización lo hacen viable para escenarios donde no cabe un modelo grande y se necesita generación de texto local.
- Asistentes multilingües en inglés, coreano y castellano: el modelo base declara soporte para estos tres idiomas, lo que permite construir interfaces conversacionales que atiendan usuarios en esos idiomas.
- Integración en productos con NPU dedicadas: para fabricantes o integradores que ya dispongan de aceleradores Mobilint, este repositorio ofrece un modelo listo para desplegar sin proceso adicional de compilación.
- Prototipado de aplicaciones conversacionales ligeras: al ser un modelo pequeño, permite iterar rápidamente en tareas de diálogo simple, resumido breve o redacción asistida con bajos requisitos de cómputo.
- Sustitución de modelos mayores en tareas simples: en pipelines donde un modelo grande sería innecesario (autocompletado, clasificación textual mediante generación, reformulación de frases), este modelo puede reducir coste y latencia de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia pensada para ejecutarse sobre NPU de Mobilint; el repositorio está empaquetado para esa pila y no está pensado para su uso fuera de ese entorno.
- VRAM/ memoria estimada: no disponible. El tamaño del repositorio es de 12,5 GB, lo que da una referencia orientativa del espacio necesario para alojar los pesos.
- GPUs recomendadas: no disponible; el modelo está orientado a NPU de Mobilint y no se documentan rutas de despliegue en GPU.
- No hay información sobre si cabe en GPUs de consumo ni sobre cuáles.
- Opciones de despliegue: pila de aceleración de Mobilint (stack propio). No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobilint/EXAONE-4.0-1.2B-aries-rb | 209.715.200 (safetensors) | no disponible | Exaone (other) | Hugging Face, para NPU Mobilint |
| LGAI-EXAONE/EXAONE-4.0-1.2B (base) | 1.2B | no disponible | Exaone | Hugging Face, uso general |
| no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa más directa es con su modelo base, LGAI-EXAONE/EXAONE-4.0-1.2B: la variante de Mobilint es una cuantización compilada para NPU, mientras que el modelo base puede ejecutarse con librerías estándar (transformers) en GPU o CPU. No se han identificado otras alternativas comparables en la información disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinación ni mitigaciones aplicadas; al heredar del modelo base EXAONE-4.0-1.2B, las limitaciones de aquel se aplican aquí.
- No se especifican longitud de contexto, parámetros de decodificación recomendados ni plantillas de chat, lo que dificulta su uso sin consultar el modelo base.
- El uso comercial está sujeto a la licencia Exaone, que no es una licencia estándar (Apache/MIT): conviene revisar sus términos antes de cualquier despliegue en producción.
- El modelo está destinado a ejecutarse dentro del entorno de Mobilint; su uso fuera de esa pila no está contemplado ni soportado por el autor.
- Al ser una compilación para NPU, puede no ser compatible con herramientas habituales del ecosistema Hugging Face (transformers estándar, vLLM, etc.).
- El repositorio tiene relativamente pocas descargas (1.224) y ningún like, por lo que hay poca evidencia comunitaria sobre su comportamiento en producción.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/mobilint/EXAONE-4.0-1.2B-aries-rb
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B
- Licencia Exaone: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B/blob/main/LICENSE
- Web de Mobilint: https://mobilint.com
