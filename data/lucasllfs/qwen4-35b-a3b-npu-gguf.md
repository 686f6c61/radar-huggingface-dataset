# Lucasllfs/Qwen4-35B-A3B-NPU-GGUF

## Resumen

Qwen4-35B-A3B-NPU-GGUF es una cuantización GGUF del modelo Qwen/Qwen4-35B-A3B, desarrollada por Lucasllfs y optimizada específicamente para la NPU Hexagon de los portátiles Snapdragon X Elite y X2 Elite con Windows on ARM. El modelo original es un transformer MoE (mixture of experts) de 56.376.690.560 parámetros totales, de los cuales aproximadamente 35.000 millones pertenecen al modelo base (35B) con 3.000 millones activos (A3B) por token.

El problema que resuelve es la brecha entre cuantizaciones convencionales y ejecución en NPU: las builds GGUF estándar (como las de unsloth) almacenan los pesos de expertos en formatos que la NPU rechaza, forzando fallback a CPU, o bien usan formatos NPU-friendly que consumen demasiada RAM (23-39 GB). Esta build mantiene el 100% de los pesos de expertos en formatos aceptados por la NPU y utiliza una tabla de búsqueda n-gram de 11,5 GB que permanece en disco, logrando 15,7 GB de RAM con calidad equivalente a Q8_0.

Es relevante porque permite ejecutar un modelo de 35B en un portátil de 32 GB con las 42 capas completas en la NPU a 30,7 tok/s de decodificación y 638 tok/s de prefill, con soporte de tool calling y agentes, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 42 capas |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 3.000 millones (A3B, segun el nombre del modelo base) |
| Longitud de contexto | No disponible en la model card (la medicion de RAM se hace a 16K de contexto) |
| Tipos de cuantizacion | Mezcla de Q2_K, Q3_K y Q4_K (etiquetada como Q3_K en GenieX); pesos de expertos 100% en formatos NPU |
| Idiomas soportados | ingles (en), portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con tabla de búsqueda n-gram de 11,5 GB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE de 42 capas. Los parámetros totales ascienden a 56.376.690.560, con 3.000 millones activos por token (de ahí el sufijo A3B). No se dispone en la información proporcionada de detalles sobre datos de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

La innovación técnica principal de esta build radica en la estrategia de cuantización y descarga: los pesos de expertos se almacenan en formatos que la NPU Hexagon acepta (100% de ellos), y la tabla de búsqueda n-gram de 11,5 GB se mantiene en disco en lugar de cargarse en RAM. Esto contrasta con las builds de unsloth, donde entre el 0% y el 87% de los pesos de expertos quedan en formatos que la NPU rechaza y se ejecutan en CPU. El autor incluye un parche para el runtime GenieX de Qualcomm (basado en llama.cpp) que evita cargar la tabla n-gram en memoria. Toda la decodificación se ejecuta en las 42 capas de la NPU; la CPU solo realiza la búsqueda de filas en la tabla n-gram.

## Capacidades

- Generación de texto conversacional y razonamiento
- Soporte de tool calling y function calling (3.873 respuestas de tool-call parseadas correctamente en el benchmark)
- Soporte de agentes y razonamiento multi-paso
- Capacidades multilingües limitadas a inglés y portugués
- Ejecución on-device en NPU Hexagon sin GPU
- Integración con clientes compatibles con OpenAI API (endpoint `http://127.0.0.1:18282/v1`)

## Casos de uso

- **Asistente de código en portátil ARM sin GPU**: el modelo se ejecuta en la NPU a 30,7 tok/s de decodificación con soporte de tool calling, permitiendo un agente de programación local que no requiere GPU ni conexión a la nube, ideal para desarrolladores con hardware Snapdragon X Elite.
- **Atención al cliente conversacional multi-turno**: gestiona conversaciones con contexto de al menos 16K tokens (medido en la build) y soporte de function calling para invocar APIs de facturación o consulta de pedidos, todo en local con 15,7 GB de RAM.
- **Agentes autónomos de automatización en escritorio**: con el 100% de las respuestas de tool-call del benchmark parseadas correctamente, el modelo puede encadenar llamadas a herramientas para tareas como gestión de ficheros o consulta de servicios, ejecutándose en el portátil del usuario.
- **Generación de código y revisión en CI/CD local**: el rendimiento en MBPP+ (70,4) y el soporte de agentes lo hacen adecuado para análisis estático asistido o generación de parches en pipelines de desarrollo ejecutados en máquinas ARM.
- **Procesamiento de documentación técnica en inglés y portugués**: el modelo cubre ambos idiomas y ofrece calidad Q8_0 en instruction following (IFEval 81,5), útil para resumen y transformación de documentación local.
- **Prototipado de aplicaciones de IA con endpoint OpenAI-compatible**: el servidor GenieX expone una API compatible con OpenAI en `127.0.0.1:18282/v1`, permitiendo integrar el modelo con el SDK oficial de OpenAI en aplicaciones de escritorio sin modificar el código cliente.

## Benchmarks y rendimiento

| Benchmark | Que evalúa | Items | Q8_0 original | Este modelo | Diferencia [IC 95%] |
|---|---|---:|---:|---:|---:|
| BFCL pool | Tool calling | 1.240 | 86,4 | 87,5 | dentro del ruido |
| IFEval | Instruction following | no disponible | 81,5 | 81,5 | 0,0 |
| IFBench | Instruction following | no disponible | 41,2 | 43,8 | dentro del ruido |
| MBPP+ | Coding | no disponible | 70,4 | 70,4 | 0,0 |

El autor indica que todos los intervalos de confianza del 95% incluyen cero (empate estadístico frente a Q8_0). El modelo se atribuye también un empate con Claude Opus 4.8 en DeepSWE, aunque no se aportan números detallados en la información disponible. Velocidad: 30,7 tok/s de decodificación y 638 tok/s de prefill en Snapdragon X2 Elite.

## Requisitos de hardware

- **RAM**: 15,7 GB en contexto de 16K (60% menos que los 38,8 GB de Q8_0), medido en un X2 Elite; el portátil debe tener 32 GB de RAM con unos 16 GB libres.
- **Almacenamiento**: 26 GB de disco libres; la tabla n-gram de 11,5 GB permanece en disco.
- **Hardware compatible**: portátiles Windows on ARM con Snapdragon X Elite o X2 Elite (NPU Hexagon). No hay soporte para GPU en esta build.
- **Runtime**: GenieX v0.12.2 (no la versión más reciente) con parche de `llama.dll` incluido; requiere CMake, Ninja y Git en una consola de desarrollador ARM64.
- **No cabe en GPU consumer**: el diseño es exclusivo para NPU Hexagon; el fallback a CPU ocurriría solo en la búsqueda de filas de la tabla n-gram.
- **Latencia y throughput**: 30,7 tok/s decodificación y 638 tok/s prefill en Snapdragon X2 Elite.

## Comparativa con modelos similares

| Build | RAM | Pesos de expertos en formato NPU | Licencia |
|---|---:|---:|---|
| Original Q8_0 | 38,8 GB | 100% | Apache-2.0 |
| unsloth UD-Q4_K_S | 23,6 GB | 87% | Apache-2.0 |
| unsloth UD-Q3_K_XL | 20,4 GB | 33% | Apache-2.0 |
| unsloth UD-IQ3_XXS | 18,2 GB | 7% | Apache-2.0 |
| unsloth UD-Q2_K_XL | 17,2 GB | 0% | Apache-2.0 |
| unsloth UD-IQ2_M | 16,1 GB | 0% | Apache-2.0 |
| unsloth UD-IQ2_S | 15,0 GB | 0% | Apache-2.0 |
| **Esta build** | **15,7 GB** | **100%** | Apache-2.0 |

Las builds de unsloth son adecuadas para CPU y GPU, pero no están optimizadas para la NPU Hexagon; esta build es la única que combina 15,7 GB de RAM con el 100% de los pesos de expertos en formatos NPU. No se dispone de comparativa de rendimiento con modelos de otros proveedores dentro de la información proporcionada.

## Limitaciones y advertencias

- **Exclusivo para Snapdragon X Elite / X2 Elite**: no funciona en GPUs NVIDIA, AMD ni en CPUs convencionales; la build está ligada a la NPU Hexagon y al runtime GenieX.
- **Dependencia de GenieX v0.12.2**: no debe instalarse la versión más reciente (v0.14.0) porque el parche no se aplica; es necesario fijar la versión exacta.
- **Scripts no probados en portátil Snapdragon**: el autor advierte que los scripts `build-runtime.ps1` y `serve.ps1` y la instalación vía `geniex pull` son nuevos y no se han ejecutado en un portátil Snapdragon; si fallan, hay que seguir los pasos manuales de la guía de uso.
- **Idiomas limitados**: solo inglés y portugués; no es adecuado para aplicaciones en castellano u otros idiomas.
- **Riesgo de alucinación**: como cualquier modelo de lenguaje, puede generar información incorrecta; no se han publicado datos sobre mitigaciones específicas.
- **Licencia Apache-2.0**: permite uso comercial sin restricciones adicionales, igual que el modelo base.
- **Calidad frente a Q8_0**: las diferencias están dentro del ruido estadístico; no es una mejora de calidad, sino un ahorro de memoria.
- **Requiere Windows on ARM**: entorno Windows con ARM64 y consola de desarrollador de Visual Studio 2022 para compilar el parche.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasllfs/Qwen4-35B-A3B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime GenieX: https://github.com/qualcomm/GenieX
- Instalador GenieX v0.12.2 para Windows ARM64: https://github.com/qualcomm/GenieX/releases/download/v0.12.2/geniex-cli-setup-windows-arm64-v0.12.2.exe
