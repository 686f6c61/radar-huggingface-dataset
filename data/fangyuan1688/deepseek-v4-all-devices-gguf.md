# fangyuan1688/DeepSeek-V4-All-Devices-GGUF

## Resumen

DeepSeek-V4-All-Devices-GGUF es un repositorio de cuantizaciones GGUF mantenido por el usuario fangyuan1688 que agrupa, ordenadas por requisitos de memoria, distintas variantes derivadas de la familia DeepSeek V4 y V4.1: destilados de 4B y 9B basados en Qwen3.5, versiones sin censura ("uncensored-heretic") y enlaces a cuantizaciones de 2 bits del modelo completo V4-Flash. El problema que resuelve es logístico: ofrece al usuario una tabla única que empareja su RAM o VRAM disponible con el archivo GGUF concreto que debe descargar, desde un teléfono de 4-6 GB hasta un servidor multi-GPU.

Es importante entender que los archivos de 4B y 9B incluidos no son el modelo DeepSeek V4 original, sino destilados de Qwen3.5 entrenados sobre salidas de DeepSeek V4. Los metadatos del Hub registran 4.326.350.848 parámetros para la variante principal de pesos, y el repositorio ocupa 42,1 GB en total por acumular múltiples cuantizaciones y modelos base. La relevancia actual es que permite ejecutar variantes del ecosistema DeepSeek V4 en hardware de consumo mediante llama.cpp, aunque con las limitaciones propias de un destilado pequeño.

La licencia declarada por el autor es "mixed-mit-apache-2.0" (etiqueta `other` en el Hub), heredada de los modelos base de los que derivan los archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (destilados de Qwen3.5 entrenados sobre salidas de DeepSeek V4) |
| Parametros totales | 4.326.350.848 (variante principal de pesos en el Hub); 9B en las variantes 9B |
| Parametros activos | No disponible (no consta que los destilados sean MoE; el V4-Flash completo se describe con 284B totales y 13B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q6_K, Q8_0 (destilados 4B y 9B); Q2, Q2_K y UD-Q2_K_XL (V4-Flash completo en repositorios externos enlazados) |
| Idiomas soportados | No disponibles |
| Licencia | mixed-mit-apache-2.0 (etiqueta Hub: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Los archivos de 4B y 9B son destilados de Qwen3.5 entrenados con salidas generadas por DeepSeek V4, según la model card del repositorio. La model card menciona explícitamente que el modelo completo V4-Flash tiene 284B parámetros con 13B activos, lo que indica una arquitectura Mixture-of-Experts en el modelo original, y que V4.1-Flash escala a 552B parámetros más 196B de un componente denominado Engram. No hay información sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO para los destilados.

Las variantes "UNCENSORED-heretic" son versiones modificadas para reducir rechazos, no para eliminarlos por completo, según indica la propia model card. El repositorio incluye además enlaces a versiones "abliterated" del V4-Flash completo alojadas por huihui-ai. No se documentan innovaciones técnicas propias del empaquetado: el valor añadido es la cuantización con llama.cpp/GGUF y la guía de selección por dispositivo.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto, con pipeline `text-generation` y etiqueta `conversational`.
- Reducción de rechazos en las variantes uncensored (la model card advierte que no es garantía de cero rechazos).
- Ejecución local en llama.cpp y herramientas compatibles con GGUF.
- Comportamiento de razonamiento y codigo heredado de los destilados Qwen3.5 sobre salidas de DeepSeek V4: no disponible en detalle.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: los idiomas no están declarados en el Hub.
- Modo "thinking" con etiquetas think: no disponible.

## Casos de uso

- Asistente local en un teléfono o portátil antiguo: la variante 4B Q3_K_M (2,32 GB) o Q4_K_M (2,78 GB) puede cargarse en 3,3-4,8 GB libres de RAM con llama.cpp para chat offline sin enviar datos a la nube.
- Prototipado en GPU de 8 GB: los archivos 4B Q6_K (3,56 GB) y Q8_0 (4,61 GB) encajan en tarjetas de 8 GB con suficiente VRAM libre, permitiendo pruebas de prompts conversacionales a velocidad razonable.
- Equipos con 16 GB de RAM sin GPU: las variantes 9B Q4_K_M (5,78 GB) ofrecen mayor calidad que las 4B manteniéndose en CPU, adecuadas para generación de textos y resúmenes en local.
- Evaluación de modelos sin censura: las variantes "heretic" y "abliterated" permiten a investigadores estudiar el comportamiento de modelos con filtros de seguridad relajados en entornos controlados.
- Despliegue en estación de trabajo con 128 GB o más: los enlaces a V4-Flash en 2 bits (86,72-98,59 GB) permiten ejecutar el modelo completo (284B, 13B activos) en Mac Studio o servidores de gran memoria, algo imposible con el destilado.
- Servidor multi-GPU para producción: los enlaces a safetensors del V4-Flash oficial (159,62-166,89 GB) sirven para despliegues con vLLM en nodos de alrededor de 170 GB de VRAM.
- Integración en pipelines locales de código y texto: los archivos GGUF funcionan con llama.cpp y, por tanto, con interfaces locales tipo Ollama o servidores compatibles con la API de OpenAI, para automatizar tareas de generación sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- 4B Q3_K_M: 2,32 GB; requiere 3,3-4,3 GB libres, apto para teléfonos con 4-6 GB de RAM.
- 4B Q4_K_M: 2,78 GB; requiere 3,8-4,8 GB libres, teléfonos de 8 GB u ordenadores antiguos.
- 4B Q6_K: 3,56 GB; requiere 4,6-5,6 GB de VRAM, cabe en GPU de 8 GB.
- 4B Q8_0: 4,61 GB; requiere 5,6-6,6 GB de VRAM, cabe en GPU de 8 GB.
- 9B Q3_K_M: 4,74 GB; requiere 5,7-6,7 GB libres, PC con 8 GB de RAM sin GPU (ajustado).
- 9B Q4_K_M: 5,78 GB; requiere 6,8-7,8 GB, PC de 16 GB de RAM o GPU de 8 GB.
- 9B Q6_K: 7,56 GB; requiere 8,6-9,6 GB de VRAM, GPU de 12 GB.
- 9B Q8_0: 9,79 GB; requiere 10,8-11,8 GB, GPU de 16 GB o más, o 32 GB de RAM.
- V4-Flash completo en 2 bits: 86,72-98,59 GB; estación de trabajo o Mac con 128 GB o más.
- V4-Flash completo en safetensors: 159,62-166,89 GB; alrededor de 170 GB de VRAM en multi-GPU para vLLM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); la model card menciona ds4/llama.cpp para el V4-Flash y vLLM para los safetensors. Ollama y TGI no se mencionan explícitamente, aunque los GGUF son compatibles con Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro Qwen3.5 4B (destilado oficial, mradermacher) | ~4B | No disponible | No disponible | No disponible | GGUF en Hub |
| DeepSeek-V4-Pro Qwen3.5 9B (destilado, mradermacher) | ~9B | No disponible | No disponible | No disponible | GGUF en Hub |
| DeepSeek-V4.1-Flash-1017 Distill Qwen 9B (Jackrong) | ~9B | No disponible | No disponible | No disponible | GGUF en Hub |
| DeepSeek-V4-Flash completo (deepseek-ai) | 284B (13B activos) | No disponible | No disponible | No disponible | Safetensors en Hub |

La diferencia respecto a los destilados oficiales es la variante uncensored de este repositorio, que reduce rechazos a cambio de posibles cambios en el comportamiento del modelo. Frente al V4-Flash completo, los destilados pierden gran parte de la capacidad del modelo original pero reducen los requisitos de memoria de más de 86 GB a entre 2 y 10 GB.

## Limitaciones y advertencias

- Los archivos de 4B y 9B no son DeepSeek V4: son destilados de Qwen3.5, por lo que su calidad y capacidades no representan al modelo original.
- Las versiones uncensored reducen rechazos pero no los eliminan; pueden generar contenido sensible, y su uso en producción exige filtros externos.
- Riesgo de alucinación propio de modelos destilados pequeños, no medido en la información disponible.
- No hay datos de sesgos, idiomas soportados ni longitud de contexto.
- La licencia mixta MIT-Apache-2.0 debe verificarse archivo a archivo en los repositorios base antes de uso comercial.
- El repositorio de 42,1 GB agrupa múltiples archivos y enlaces externos; conviene descargar solo la cuantización correspondiente al hardware.
- Los archivos de 2 bits del V4-Flash completo sufren pérdida de calidad significativa frente a las cuantizaciones superiores.
- Muchos enlaces de la model card apuntan a repositorios de terceros (pengsonal, mradermacher, huihui-ai, unsloth, ggml-org, Jackrong) con sus propias condiciones.

## Enlaces

- Repositorio principal: https://huggingface.co/fangyuan1688/DeepSeek-V4-All-Devices-GGUF
- Enlace de licencia citado: https://huggingface.co/pengsonal/DeepSeek-V4-All-Devices-GGUF#sources-and-license
- Modelo base 4B uncensored: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Modelo base 9B uncensored: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Cuantizaciones 4B: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF
- Cuantizaciones 9B: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF
- Destilado V4.1-Flash 9B: https://huggingface.co/Jackrong/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-GGUF
- V4-Flash GGUF (unsloth): https://huggingface.co/unsloth/DeepSeek-V4-Flash-0731-GGUF
- V4-Flash GGUF (ggml-org): https://huggingface.co/ggml-org/DeepSeek-V4-Flash-0731-GGUF
- V4-Flash abliterated (huihui-ai): https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF
- V4-Flash oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
