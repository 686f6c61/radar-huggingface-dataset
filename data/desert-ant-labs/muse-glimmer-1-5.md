# desert-ant-labs/muse-glimmer-1.5

## Resumen

Muse Glimmer 1.5 es un modelo de lenguaje de 30 000 millones de parametros desarrollado por Meta y redistribuido por Desert Ant Labs como pesos NVFP4 nativos empaquetados en formato `.antk` para su SDK multiplataforma. El modelo resuelve el problema de ejecutar inferencia de contexto largo (hasta 1 millon de tokens nativos) en equipos de escritorio y estaciones de trabajo con 24 GB o mas de memoria, sin depender de una GPU de datacenter.

La relevancia actual radica en su combinacion de cuantizacion NVFP4 nativa, una arquitectura de 52 capas con atencion mixta (3:1 entre RoPE de ventana deslizante y NoPE global), cache KV global Q8 paginado de forma perezosa y decodificacion especulativa por difusion de bloques DFlash-2 integrada en los pesos. Con el SDK de Desert Ant alcanza 598 tokens/s en una RTX 5090 y 39,3 tokens/s en un Mac mini M6 de 32 GB, lo que lo situa como una opcion practica para programacion y razonamiento de contexto largo en local.

El repositorio ofrece dos ediciones `.antk` (Silver con cabeza draft DFlash-2 de 17,44 GB, y Standard sin ella de 15,68 GB) mas el tokenizador original, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con atencion mixta 3:1 (RoPE de ventana deslizante + NoPE global) |
| Parametros totales | 30B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1 000 000 tokens nativos |
| Tipos de cuantizacion | NVFP4 nativo (pesos base) y cabeza draft NVFP4 DFlash-2 |
| Idiomas soportados | Ingles y multilingue (sin lista detallada) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (desert-ant), tokenizer.json (28,1 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer de 52 capas y 30B de parametros con un esquema de atencion hibrido 3:1: tres capas de atencion local con RoPE y ventana deslizante por cada capa de atencion global NoPE. Esta disposicion reduce el coste de atencion en ventanas muy largas mientras mantiene acceso global mediante un cache KV Q8 paginado de forma perezosa, lo que permite sostener el contexto nativo de 1M tokens sin reservar memoria para toda la secuencia por adelantado.

Los pesos base son NVFP4 nativos (no una cuantizacion post-entrenamiento del repositorio de Desert Ant), y Desert Ant Labs solo los reempaqueta de forma sin perdida en `.antk`. La edicion Silver incorpora ademas una cabeza draft NVFP4 DFlash-2, un mecanismo de decodificacion especulativa por difusion de bloques que acelera la generacion autoregresiva. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. El modelo se publica en estado Beta.

## Capacidades

- Generacion de texto conversacional y de un solo turno con razonamiento profundo.
- Programacion: generacion de codigo, con benchmarks propios sobre las tareas `code_long` y `quicksort`.
- Matematicas: evaluado en el conjunto canonico de cuatro prompts (codigo, matematicas, JSON y prosa).
- Salida estructurada tipo JSON.
- Contexto muy largo: ventana nativa de 1M tokens gracias a la atencion hibrida y al cache KV global Q8 paginado.
- Decodificacion especulativa integrada mediante DFlash-2 (edicion Silver).
- Multilingue, aunque la lista concreta de idiomas no esta detallada.
- Plataformas: macOS (Metal en Apple silicon), Linux y Windows; CUDA en NVIDIA, Vulkan en otras GPU y ejecucion en CPU.
- No se menciona soporte de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Programacion asistida en local: el modelo esta optimizado para tareas de codigo de contexto largo (`code_long`) y alcanza 598 tokens/s en RTX 5090 o 65 tokens/s en Mac mini M6, por lo que es viable editar y razonar sobre repositorios completos en un portatil o sobremesa.
- Analisis de repositorios extensos: con 1M tokens de contexto nativo puede ingestir arboles de codigo, documentacion y trazas de error completos en una sola pasada, util para revision de arquitectura o localizacion de bugs entre modulos.
- Razonamiento matematico de un solo turno: la model card lo recomienda explicitamente para matematica y razonamiento profundo de un turno, aprovechando la ventana larga para incluir enunciados y pasos intermedios extensos.
- Generacion de JSON estructurado: los prompts canonicos incluyen JSON; es adecuado para extraer datos estructurados de documentos largos en tuberias locales sin servicio en la nube.
- Despliegue en estaciones de trabajo sin GPU de datacenter: con 24 GB de memoria y 32 GB recomendados para contexto largo, cubre escritorios Mac con Apple silicon, portatiles con RTX 5090 y estaciones con Vulkan.
- Procesamiento en el borde (on-device): los tags `on-device` y las cifras de 39,3 tokens/s en Mac mini M6 indican que su uso principal es inferencia local con privacidad, sin enviar datos a terceros.
- Prototipado rapido de aplicaciones Swift: el SDK expone `LLM.load(.museGlimmer15)` y streaming asincrono, integrable directamente en apps macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta metricas de velocidad de decodificacion propias (tokens/s, B=1 greedy, SDK 7.1.0).

Comparativa de velocidad en prompts de codigo (primeros 128 tokens, B=1 greedy):

| Dispositivo | Tarea | Desert Ant DFlash-2 | Meta muse-inference DFlash-2 | Desert Ant Plain |
|---|---|---:|---:|---:|
| RTX 5090 (32 GB, CUDA) | `code_long` | 598,0 | 580,9 | 94,4 |
| RTX 5090 (32 GB, CUDA) | `quicksort` | 266,8 | 250,4 | 95,3 |
| Mac Studio M3 Ultra (96 GB) | `code_long` | 126,7 | 97,7 | 39,7 |
| Mac Studio M3 Ultra (96 GB) | `quicksort` | 61,9 | 57,7 | 40,1 |
| MacBook Pro M4 Max (36 GB) | `code_long` | 86,1 | 77,5 | 22,5 |
| MacBook Pro M4 Max (36 GB) | `quicksort` | 45,7 | 46,4 | 23,1 |
| Mac mini M6 (32 GB) | `code_long` | 65,0 | 41,7 | 9,7 |
| Mac mini M6 (32 GB) | `quicksort` | 25,9 | 21,3 | 9,9 |

Cuatro prompts canonicos (codigo, matematicas, JSON y prosa; 256 tokens, B=1 greedy):

| Dispositivo | Desert Ant DFlash-2 | Meta muse-inference DFlash-2 | llama.cpp UD-Q4_K_XL | Desert Ant Plain |
|---|---:|---:|---:|---:|
| Mac Studio M3 Ultra (96 GB) | 77,8 | no disponible | no disponible | 40,3 |
| RTX 5090 (32 GB, Vulkan) | 56,6 | no disponible | no disponible | 35,2 |
| Apple M5 Pro (24 GB) | 56,2 | no disponible | no disponible | 17,8 |
| MacBook Pro M4 Max (36 GB) | 41,2 | no disponible | no disponible | 16,8 |
| Mac mini M6 (32 GB) | 39,3 | 26,0 | 8,8 | 9,8 |

## Requisitos de hardware

- Memoria minima: 24 GB de RAM/VRAM; 32 GB recomendados para contextos largos (la model card indica explicitamente 24 GB o mas, 32 GB para contexto largo).
- Pesos: 17,44 GB en la edicion Silver (con DFlash-2) y 15,68 GB en la edicion Standard, ambos NVFP4.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) con CUDA o Vulkan, Apple silicon (M5 Pro, M4 Max, M3 Ultra, M6) con Metal, y otras GPU mediante Vulkan; tambien ejecuta en CPU.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) y en Mac con Apple silicon de 24 GB en adelante; no se han publicado pruebas en GPU consumer de gama media con menos de 24 GB.
- Opciones de despliegue: Desert Ant SDK (Swift, paquete `desert-ant-core` >= 7.1.1) y Desert Ant CLI (`da run muse-glimmer-15`, `da bench muse-glimmer-15`). Los datos de `llama.cpp` aparecen solo como referencia comparativa de la cuantizacion `UD-Q4_K_XL`.
- Throughput estimado: 598 tokens/s en RTX 5090 (`code_long`), 126,7 tokens/s en Mac Studio M3 Ultra, 86,1 tokens/s en MacBook Pro M4 Max y 39,3-65 tokens/s en Mac mini M6 en funcion de la tarea. La latencia no se reporta de forma desagregada.

## Comparativa con modelos similares

No dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada. La unica alternativa evaluada en la model card es la propia implementacion de Meta (`muse-inference` 0.1.0rc6) y `llama.cpp` con cuantizacion Q4_K_XL, que usan los mismos pesos base:

| Alternativa | Peso/formato | Contexto | Velocidad en Mac mini M6 (4 prompts) | Licencia |
|---|---|---|---:|---|
| Desert Ant SDK 7.1.0 + DFlash-2 | `.antk` NVFP4 (17,44 GB) | 1M | 39,3 tokens/s | Apache-2.0 |
| Meta muse-inference 0.1.0rc6 + DFlash-2 | NVFP4 (upstream) | 1M | 26,0 tokens/s | Apache-2.0 |
| llama.cpp UD-Q4_K_XL | GGUF Q4 | no disponible | 8,8 tokens/s | Apache-2.0 |

## Limitaciones y advertencias

- Estado Beta: el repositorio se marca como beta y la primera version publicada es v0.1.0, con 42 descargas y 1 like en el momento de la consulta.
- Es un reempaquetado, no un modelo propio: Muse Glimmer 1.5 es un modelo de pesos abiertos de Meta; Desert Ant Labs solo repaqueta los pesos NVFP4 en `.antk`. Cualquier limitacion del modelo original aplica igualmente.
- Solo texto: no hay soporte documentado de vision ni audio.
- Idiomas: la lista concreta de idiomas cubiertos por el campo `multilingual` no se detalla; el ingles es el unico idioma declarado explicitamente.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos del modelo en la model card.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del repositorio upstream `meta-models/Muse-Glimmer-1.5-30B-NVFP4` antes de distribuir productos derivados.
- Requisito de memoria: contexto de 1M tokens solo en equipos con 32 GB o mas; inferencia en 24 GB con contextos largos puede requerir reducir la ventana efectiva.
- Formato propietario: los pesos `.antk` solo son utilizables con el SDK de Desert Ant; no hay archivos GGUF ni safetensors en este repositorio. Los SHA-256 de los archivos estan publicados para verificacion de integridad.
- Los datos de rendimiento son mediciones del propio proveedor con condiciones fijadas (B=1 greedy, 128 o 256 tokens, prompts concretos) y no equivalen a rendimiento sostenido en produccion multi-cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/muse-glimmer-1.5
- Pesos version v0.1.0: https://huggingface.co/desert-ant-labs/muse-glimmer-1.5/tree/v0.1.0
- Modelo base upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- SDK desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- CLI de Desert Ant: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Documentacion de origen del modelo: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/muse-glimmer-1.5.md
- Grafico de velocidad de decodificacion: https://raw.githubusercontent.com/Desert-Ant-Labs/desert-ant-core/main/docs/models/assets/muse-glimmer-1.5/speed-sdk-7.1.0.png
- Instalador macOS/Linux: https://desertant.com/install.sh
- Instalador Windows: https://desertant.com/install.ps1
