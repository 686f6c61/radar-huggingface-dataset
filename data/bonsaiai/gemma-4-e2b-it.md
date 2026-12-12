# bonsaiai/gemma-4-E2B-it

## Resumen

`bonsaiai/gemma-4-E2B-it` es una conversión del modelo `google/gemma-4-E2B-it` de Google, publicada por el usuario bonsaiai, empaquetada específicamente para ejecutarse en unidades de procesamiento neuronal (NPU) de consumo. No se trata de un modelo nuevo ni de un ajuste fino: es una cuantización y exportación del checkpoint original de Gemma 4 E2B (variante instruction-tuned) a formatos propietarios del ecosistema bonsaiai, que cubren NPUs de AMD (XDNA2, Ryzen AI Strix Point y posteriores), Apple Neural Engine (Mac con Core AI) y Qualcomm Hexagon (Snapdragon X y X2).

El modelo subyacente pertenece a la familia Gemma 4 de Google, en su variante E2B de instrucciones, que según la model card original incluye componentes de texto, visión y audio. Esta conversión solo transforma el modelo de texto (en tablas de 6 bits); las partes de visión y audio se incluyen en la descarga pero no se convierten. El repositorio ocupa 19,8 GB y contiene exportaciones separadas por arquitectura de NPU, además de las tablas de embeddings y el tokenizador compartidos.

La relevancia de esta ficha radica en que permite ejecutar un modelo Gemma 4 de instrucciones en hardware de consumo sin GPU dedicada, delegando la inferencia a la NPU integrada. Es un caso práctico de despliegue en el borde (edge) sobre portátiles y equipos de sobremesa con aceleradores neuronales, con requisitos de memoria tan bajos como 8 GB de RAM en la máquina y entre 2,3 y 2,4 GB en ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 E2B; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la exportacion Core AI incluye un identificador `c131072`, que sugiere 131072 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | Tablas de 6 bits (texto); exportaciones con LUT8 y LUT6; q8/q128 en las exportaciones Core AI |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base, con la licencia propia de Gemma 4) |
| Formato de pesos | Formatos propietarios de bonsaiai: `amd-xdna2` (IRON), `coreai` (Core AI), `qnn-v73` y `qnn-v81` (Qualcomm Hexagon), mas `tables.safetensors` y tokenizer |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it` (commit `4adf15748de9e1a0097b6274cee9c15836c41c37`), la variante instruction-tuned de Gemma 4 en tamano E2B. La model card de esta conversión no describe la arquitectura interna del modelo original (número de capas, dimensiones, mecanismo de atención ni composición del dataset de entrenamiento); remite a la card de Google para esos detalles. Lo que sí se documenta es que el modelo original incluye componentes de texto, visión y audio, y que esta conversión solo transforma el modelo de texto.

La innovación técnica de este repositorio no está en el entrenamiento, sino en el empaquetado para inferencia en NPU. El texto se cuantiza a tablas de 6 bits y se exporta a formatos nativos de cada acelerador: IRON para AMD XDNA2, Core AI para Apple Neural Engine (con compilación anticipada por chip: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d) y paquetes QNN compilados para los drivers HTP de Qualcomm (v73 y v81). El repositorio incluye además las tablas de embeddings y el tokenizador compartidos en `any/`, de modo que la máquina no descarga el checkpoint original ni compila nada cuando existe un paquete precompilado para su NPU.

## Capacidades

- Generación de texto y razonamiento: es la variante instruction-tuned del modelo base, orientada a seguir instrucciones y mantener conversaciones multi-turno.
- Capacidades multimodales del modelo base: la card original menciona visión y audio, pero en esta conversión esos componentes no están convertidos y no se ejecutan en la NPU.
- Tool calling y function calling: no se documenta explícitamente en la información disponible; debe verificarse en la card de Google.
- Agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no se listan en esta conversión.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución en NPU de consumo: capacidad diferencial de este empaquetado, con soporte para AMD Ryzen AI (XDNA2), Apple Neural Engine y Qualcomm Hexagon.

## Casos de uso

- Asistente conversacional local en portátil: el modelo se ejecuta en la NPU integrada de un Ryzen AI o un Mac con Neural Engine, con un consumo de memoria de 2,3 a 2,4 GB, lo que permite mantener un chat de instrucciones sin GPU dedicada ni conexión a la nube.
- Procesamiento de texto en el borde para privacidad: al ejecutarse íntegramente en el dispositivo, es adecuado para resumir documentos, clasificar correos o redactar respuestas sin que los datos salgan del equipo.
- Automatización de flujos en Windows on Arm: en equipos Snapdragon X o X2, los paquetes `qnn-v73` y `qnn-v81` permiten integrar generación de texto en aplicaciones de escritorio sin compilar el modelo, descargando solo el paquete de 6,08 GB correspondiente.
- Prototipado en macOS: la exportación Core AI (1,72 GB) y la compilación anticipada por chip permiten probar el modelo en cualquier Mac con Core AI y macOS 27 o posterior, con una descarga de 4,89 GB.
- Evaluación de hardware NPU: el repositorio sirve como banco de pruebas para medir latencia y throughput de un modelo de instrucciones en distintas NPU, comparando las exportaciones AMD, Apple y Qualcomm.
- Despliegue de bajo consumo en kioscos o dispositivos empotrados: con solo 8 GB de memoria mínima de máquina, encaja en equipos compactos que necesitan generación de texto continua sin ventilación dedicada a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión remite a la card de `google/gemma-4-E2B-it` para conocer el rendimiento del modelo, y no incluye métricas propias de latencia ni throughput por NPU.

## Requisitos de hardware

- Memoria mínima de máquina: 8 GB en las tres plataformas documentadas (AMD, Apple y Qualcomm).
- Memoria en ejecución: 2,4 GB en AMD XDNA2, 2,3 GB en Apple Neural Engine y 2,4 GB en Qualcomm Hexagon.
- Descarga por plataforma: 7,59 GB en AMD XDNA2, 4,89 GB en Apple (Core AI) y 7,59 GB en Qualcomm (qnn-v73 y qnn-v81).
- GPUs: no aplica; el modelo está diseñado para ejecutarse en NPU, no en GPU. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en hardware de consumo: sí, en portátiles y equipos con Ryzen AI (Strix Point o posterior), Mac con Core AI (macOS 27+) y Snapdragon X/X2 con Windows on Arm.
- Opciones de despliegue: exclusivamente mediante la herramienta `bonsaiai` (`bonsaiai-chat -m gemma-4-E2B-it`). No es compatible con transformers, llama.cpp, Ollama, vLLM ni ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| bonsaiai/gemma-4-E2B-it | no disponible | no disponible | Apache 2.0 | NPU via bonsaiai | Conversion del Gemma 4 E2B-it para AMD, Apple y Qualcomm |
| google/gemma-4-E2B-it | no disponible | no disponible | Apache 2.0 | GPU/CPU via frameworks estandar | Modelo base original, incluye vision y audio |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

La comparación con alternativas de la misma categoría (modelos de instrucciones de tamano pequeno para edge) no está disponible en la información proporcionada; no se dispone de parámetros, contexto ni benchmarks de otros modelos para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Dependencia exclusiva de bonsaiai: los archivos solo funcionan con la herramienta `bonsaiai`; no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` no es un config de transformers.
- Cobertura multimodal incompleta: aunque el modelo base incluye visión y audio, esta conversión solo transforma el texto; las partes multimodales no se ejecutan en la NPU.
- Cobertura de plataformas limitada: AMD XDNA2 está verificado en Linux; en Windows mediante XRT no está verificado. Apple requiere macOS 27 o posterior. Qualcomm requiere Windows on Arm.
- Idiomas no documentados: la conversión no lista los idiomas soportados, por lo que el comportamiento multilingüe debe validarse contra la card original.
- Riesgo de alucinación y sesgos: no se documentan en esta conversión; son los del modelo base Gemma 4 E2B-it y deben consultarse en su card.
- Restricciones de licencia: aunque la licencia indicada es Apache 2.0, la card remite a la licencia propia de Gemma 4 (`https://ai.google.dev/gemma/docs/gemma_4_license`), que puede imponer condiciones adicionales para uso comercial; conviene revisarla antes de producción.
- Compilación en primera ejecución: un Mac sin carpeta `coreai-<chip>` compila `coreai` la primera vez, lo que añade latencia inicial y requiere toolchain de Core AI.
- Sin benchmarks propios: no hay métricas de latencia ni throughput publicadas para esta conversión, lo que dificulta estimar el rendimiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/gemma-4-E2B-it
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
