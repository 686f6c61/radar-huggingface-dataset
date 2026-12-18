# hex-community/gemma4-26b-a4b-it-vision

## Resumen

`hex-community/gemma4-26b-a4b-it-vision` es una conversión del modelo multimodal Gemma 4 26B-A4B-it de Google DeepMind al formato HNF v10, un contenedor propietario diseñado para el motor de inferencia local Héctor (C++/CUDA). El modelo original es una mezcla de expertos (MoE) con 30 capas, 128 expertos por capa y 8 expertos activos por token, capaz de procesar texto e imágenes y generar texto. Esta conversión mantiene la torre de visión en FP16 (1,15 GB) y cuantiza los pesos de texto en HQ8, HQ44 y HQ52 calibrados, reduciendo el peso total a 18,08 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal MoE de 26B parámetros totales en hardware de consumo (una RTX 4070 Ti de 12 GB con 30 GB de RAM del sistema), gracias a la combinación de cuantización agresiva y offloading de expertos a RAM. El modelo está pensado para desarrolladores que quieran inferencia local de un modelo de visión-lenguaje sin depender de GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, 30 capas, 128 expertos por capa, 8 activos por token |
| Parametros totales | 26B (según nombre del modelo base) |
| Parametros activos | 4B (según nombre A4B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada; el motor Héctor aplica contexto automático de 8k tokens en el ejemplo de RTX 4070 Ti |
| Tipos de cuantizacion | HQ8, HQ44 y HQ52 calibrados (formato propietario HNF); torre de visión en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | HNF v10 (contenedor propietario del motor Héctor); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B-it de Google DeepMind, una arquitectura MoE con 30 capas, 128 expertos por capa y 8 expertos activos por token, con entrada de texto e imagen y salida de texto. La conversión a HNF v10 renombra y reempaqueta los tensores en un contenedor único, cuantiza los pesos de texto con esquemas HQ8, HQ44 y HQ52 calibrados (con importancia por experto y por columna) y mantiene la torre de visión en FP16. Las 11 capas cuyas proyecciones `down` de experto se cuantizan en HQ52 son 0, 1, 2, 5, 11, 17, 23 y 26-29.

No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información disponible. La innovación técnica destacable es el propio formato HNF v10 y el motor Héctor, que permite offloading de expertos a RAM del sistema cuando no caben en VRAM, manteniendo un throughput de 68-72 tokens/s en una RTX 4070 Ti. La fidelidad medida frente a la implementación oficial en transformers (fp32) es del 80,1 % de coincidencia en el token más probable sobre 3.550 posiciones de cuatro textos (prosa técnica y narrativa en español, model card en inglés y código Python).

## Capacidades

- Generación de texto e imagen-texto a texto (pipeline `image-text-to-text`).
- Procesamiento de imágenes mediante torre de visión en FP16.
- Razonamiento y generación de código (se evaluó fidelidad sobre código Python con 87,4 % de coincidencia).
- Capacidades multilingües: no confirmadas en la información disponible; la evaluación incluye textos en español e inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de visión-lenguaje en estación de trabajo: con una RTX 4070 Ti (12 GB) y 30 GB de RAM se puede ejecutar el modelo con contexto automático de 8k tokens, útil para prototipos de descripción de imágenes y respuesta a preguntas visuales sin depender de la nube.
- Procesamiento de documentación técnica con imágenes: el modelo acepta texto e imagen y puede resumir capturas, diagramas o documentación escaneada en un flujo local, aprovechando la torre de visión en FP16.
- Asistencia de código en local: la fidelidad del 87,4 % en código Python sugiere que el modelo es adecuado para autocompletado y explicación de fragmentos en entornos de desarrollo con requisitos de privacidad.
- Evaluación de fidelidad de cuantización: investigadores que necesiten medir el impacto de esquemas HQ8/HQ44/HQ52 frente al modelo oficial pueden usar este checkpoint como referencia reproducible con el motor Héctor.
- Despliegue en entornos con RAM abundante y VRAM limitada: el offloading de expertos a RAM permite servir el modelo en máquinas con GPUs de gama media, adecuado para laboratorios o equipos de desarrollo.
- Experimentación con arquitecturas MoE: el formato HNF v10 expone la estructura de 128 expertos por capa y 8 activos, útil para estudiar el comportamiento de enrutamiento y la calibración por experto.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento es la fidelidad frente a la implementación oficial en transformers (fp32), medida como coincidencia del token más probable en modo teacher-forced sobre 3.550 posiciones:

| Texto | Coincidencia |
|---|---:|
| Español, técnico | 72,1 % |
| Español, narrativo | 74,5 % |
| Model card en inglés | 82,5 % |
| Código Python | 87,4 % |
| Total | 80,1 % |

Esta métrica mide fidelidad al modelo original, no calidad de respuesta. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 18,08 GB; en una RTX 4070 Ti de 12 GB el motor Héctor mantiene en RAM los expertos que no caben en VRAM.
- RAM del sistema: el ejemplo de la model card usa 30 GB de RAM junto con la GPU de 12 GB.
- GPU recomendadas: RTX 4070 Ti (12 GB) validada en la model card; no se especifican otras.
- Cabe en GPU de consumo: sí, con offloading a RAM; no cabe completa en una GPU de 12 GB.
- Opciones de despliegue: motor Héctor (C++/CUDA) mediante `helios_runtime --model gemma4-26b-a4b-it-hq44-d52-vision.v10.hnf --ctx auto`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato HNF v10 es propietario.
- Latencia y throughput: carga en aproximadamente 45 s en RTX 4070 Ti con 30 GB de RAM y contexto automático de 8k tokens; generación de 68-72 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hex-community/gemma4-26b-a4b-it-vision | 26B totales, 4B activos (MoE) | No disponible (8k automático en ejemplo) | HNF v10 | Apache 2.0 | Hugging Face, requiere motor Héctor |
| google/gemma-4-26B-A4B-it | 26B totales, 4B activos (MoE) | No disponible | Safetensors (original) | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con el modelo base original de Google, que conserva el formato estándar y es compatible con transformers, mientras que esta conversión sacrifica compatibilidad de ecosistema a cambio de inferencia local eficiente en el motor Héctor.

## Limitaciones y advertencias

- El formato HNF v10 es propietario y solo lo lee el motor Héctor (commit `2bdffba`, rama `gemma-expertos-hq52`, y releases posteriores); versiones anteriores del motor no pueden abrir el archivo.
- La fidelidad del 80,1 % frente al modelo original implica divergencias en el 19,9 % de las posiciones evaluadas; en español la coincidencia baja al 72,1 % en texto técnico.
- La cuantización HQ8/HQ44/HQ52 puede degradar la calidad en tareas no evaluadas (razonamiento complejo, matemáticas, multilingüismo).
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de alucinación en esta conversión.
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a la página de licencia de Gemma 4 de Google, que puede imponer condiciones adicionales.
- No se dispone de información sobre sesgos, idiomas soportados ni capacidades de tool calling o agentes.
- El contexto automático de 8k tokens en el ejemplo de hardware puede ser insuficiente para tareas que requieran ventanas más largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hex-community/gemma4-26b-a4b-it-vision
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Motor Héctor: https://github.com/andres-agv/Hector-engine-v1.1
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
