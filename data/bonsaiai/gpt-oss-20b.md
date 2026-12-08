# bonsaiai/gpt-oss-20b

## Resumen

`bonsaiai/gpt-oss-20b` es una conversión del modelo `openai/gpt-oss-20b` de OpenAI, empaquetada por el proyecto bonsaiai para ejecutarse sobre unidades de procesamiento neuronal (NPU) en lugar de GPU. El modelo original es un transformer de mezcla de expertos (MoE) con 21.000 millones de parámetros totales y 3.600 millones activos por token, licenciado bajo Apache 2.0. Esta versión no es un modelo nuevo ni un ajuste fino: es una cuantización y reexportación de los pesos originales en formatos específicos de NPU.

El repositorio contiene exclusivamente los artefactos que necesita el runtime bonsaiai para ejecutar el modelo sin conversión previa. Los pesos se distribuyen en formato propietario del runtime (no safetensors estándar de transformers, no GGUF, no ONNX), con los expertos en MXFP4 de 4 bits, las tablas de atención en 8 bits y la capa de salida en 6 bits, con una escala por fila. El objetivo es permitir inferencia local del modelo en hardware con NPU integrada: AMD XDNA2 (Ryzen AI, Strix Point y posteriores) y Apple Neural Engine en Macs con Core AI.

La relevancia de esta conversión radica en que traslada un MoE de 21.000 millones de parámetros a un consumo de memoria de entre 6,7 y 8,3 GB en ejecución, con descargas de entre 12,44 y 19,64 GB según plataforma. Esto lo hace viable en equipos de 16 GB de RAM sin GPU dedicada, un nicho que hasta ahora quedaba fuera del alcance de modelos de este tamaño. La ficha describe tanto las especificaciones del modelo original como las particularidades de este empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 21.000 millones (21B) |
| Parametros activos | 3.600 millones (3,6B) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MXFP4 de 4 bits (expertos), tablas de atencion en 8 bits, capa de salida en 6 bits, escala por fila |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de bonsaiai (export IRON para AMD XDNA2, export Core AI para Apple Neural Engine); no es safetensors de transformers, ni GGUF, ni ONNX |
| Modelo base | openai/gpt-oss-20b (commit 6cee5e81ee83917806bbde320786a8fb61efebee) |
| Tamano del repositorio | 45,2 GB |
| Runtime requerido | bonsaiai (exclusivamente) |
| Plataformas soportadas | AMD XDNA2 (Strix Point y posteriores) en Linux; Apple Neural Engine en macOS 27 y posteriores |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del `openai/gpt-oss-20b` original: un transformer de mezcla de expertos con 21.000 millones de parametros totales y 3.600 millones activos por token. La model card de esta conversión no aporta detalles adicionales sobre la composición del dataset de entrenamiento, el número de tokens procesados ni las técnicas de alineación (RLHF, DPO) empleadas por OpenAI; esa información corresponde a la model card del modelo base y no se incluye aquí.

La innovación técnica de este repositorio es el proceso de conversión y cuantización para NPU. Los expertos conservan su cuantización MXFP4 de 4 bits original, sin un redondeo adicional, mientras que las tablas de atención se almacenan en 8 bits y la capa de salida en 6 bits, con una escala por fila. El empaquetado separa los componentes: los expertos (10,17 GB) y las tablas (1,16 GB) en la carpeta `any`, compartidos por todas las NPU, y exportaciones específicas por plataforma en `amd-xdna2` (14,39 GB y 19,64 GB según variante IRON) y `coreai` (1,09 GB). En Macs con 16 GB de RAM, el runtime mantiene en memoria unos 4 GB de expertos (los que ejecuta cada texto y los más usados por la aplicación), con menos cuando el sistema tiene presión de memoria; en equipos de 24 GB o más, todos los expertos quedan cableados en memoria.

## Capacidades

- Generación de texto y razonamiento: el modelo siempre razona primero; el modo de bajo esfuerzo se activa con `no_think`.
- Razonamiento multi-paso: heredado del modelo base, orientado a tareas que requieren descomposición de problemas.
- Generación de código y matemáticas: capacidades del `gpt-oss-20b` original, no reentrenadas en esta conversión.
- Soporte de tool calling y function calling: disponible según el modelo base; la model card de esta conversión no lo detalla.
- Capacidades multilingües: no disponible en la información proporcionada.
- Ejecución en NPU: inferencia local sin GPU dedicada en AMD XDNA2 y Apple Neural Engine.
- Modo de razonamiento configurable: razonamiento por defecto, con opción de bajo esfuerzo.

## Casos de uso

- Asistentes de desarrollo en portátiles sin GPU: un portátil con Ryzen AI (Strix Point) y 16 GB de RAM puede ejecutar el modelo en la NPU con 8,3 GB en ejecución, permitiendo autocompletado y generación de código en local sin depender de la nube.
- Procesamiento de texto en Macs de gama media: en un Mac con Apple Neural Engine y 16 GB, el modelo ocupa 6,7 GB con aproximadamente 4 GB de expertos cableados, suficiente para resumen y redacción de documentos en local.
- Automatización de tareas de razonamiento en el borde: el modo de razonamiento por defecto permite resolver problemas de varios pasos en dispositivos sin conexión, útil en entornos con requisitos de privacidad.
- Prototipado de agentes locales: con soporte de tool calling heredado del modelo base, se pueden construir agentes que consulten APIs locales sin enviar datos a servicios externos.
- Investigación sobre inferencia en NPU: el repositorio sirve como referencia para estudiar el rendimiento de un MoE de 21B cuantizado en MXFP4 sobre XDNA2 y Neural Engine, comparando latencia y consumo frente a GPU.
- Despliegue en entornos educativos o de laboratorio: la licencia Apache 2.0 y la ejecución local sin GPU permiten montar prácticas de IA generativa en equipos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo base (`openai/gpt-oss-20b`) para datos de calidad y rendimiento, y no incluye mediciones de latencia ni throughput específicas para las NPU soportadas.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en NPU, no en GPU.
- Memoria en ejecución: 8,3 GB en AMD Ryzen AI NPU (XDNA2); 6,7 GB en Apple Neural Engine.
- Memoria mínima de máquina: 16 GB de RAM en ambas plataformas.
- Descarga: 19,64 GB en AMD XDNA2; 12,44 GB en Apple Neural Engine.
- GPU recomendadas: no aplica; el runtime bonsaiai no ejecuta el modelo en GPU.
- ¿Cabe en GPU de consumo? No es el objetivo de este paquete; requiere el runtime bonsaiai y una NPU compatible.
- Opciones de despliegue: exclusivamente el runtime bonsaiai (`bonsaiai-chat -m gpt-oss-20b`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Chips Apple soportados: M1 (h13g), M2 (h14g), M3 (h15g), M4 (h16g), M5 (h17g) y sus variantes c/s/d; un Mac sin carpeta precompilada para su chip compila `coreai` la primera vez.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| bonsaiai/gpt-oss-20b | 21B totales, 3,6B activos | no disponible | Propietario bonsaiai | Apache 2.0 | NPU AMD XDNA2, Apple Neural Engine |
| openai/gpt-oss-20b (original) | 21B totales, 3,6B activos | no disponible | Safetensors, MXFP4 | Apache 2.0 | GPU, CPU |
| Versiones GGUF de gpt-oss-20b (comunidad) | 21B totales, 3,6B activos | no disponible | GGUF | Apache 2.0 | CPU, GPU (llama.cpp) |
| Versiones ONNX de gpt-oss-20b (comunidad) | 21B totales, 3,6B activos | no disponible | ONNX | Apache 2.0 | CPU, GPU, algunos aceleradores |

La diferencia clave frente a las alternativas es el soporte nativo de NPU y el consumo de memoria reducido (6,7-8,3 GB), a cambio de quedar atado al runtime bonsaiai y perder portabilidad hacia el ecosistema transformers, llama.cpp u ONNX.

## Limitaciones y advertencias

- Dependencia total del runtime bonsaiai: los archivos no funcionan con transformers, llama.cpp ni ONNX, y el `config.json` es una lista propia de bonsaiai, no una configuración de transformers.
- Portabilidad limitada: solo AMD XDNA2 (Linux; Windows mediante XRT no verificado) y Apple Neural Engine en macOS 27 o posterior.
- En Macs de 16 GB, solo una parte de los expertos (unos 4 GB) permanece en memoria; el rendimiento puede degradarse bajo presión de memoria.
- Riesgo de alucinación: inherente al modelo base; esta conversión no lo mitiga ni lo modifica.
- Sesgos: no documentados en la información proporcionada; se heredan los del modelo original.
- Idiomas: no disponible en la información proporcionada.
- Licencia: Apache 2.0, permisiva para uso comercial; los pesos derivados mantienen la misma licencia que el modelo original.
- Sin benchmarks publicados para esta conversión: no hay datos de latencia ni calidad medidos sobre NPU.
- Fecha de creación del repositorio en 2026 y ausencia de descargas o likes: ecosistema y validación comunitaria aún incipientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/gpt-oss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Commit del modelo base: https://huggingface.co/openai/gpt-oss-20b/tree/6cee5e81ee83917806bbde320786a8fb61efebee
- Licencia del modelo base: https://huggingface.co/openai/gpt-oss-20b/blob/main/LICENSE
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
