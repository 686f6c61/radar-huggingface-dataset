# namansoniii/field-coder-v7

## Resumen

Field Coder v7 es un modelo especializado en programación creativa, desarrollado por Naman Soni (namansoniii) a partir del modelo base Qwen/Qwen3-4B de Alibaba Cloud. Su propósito es generar código nativo para el entorno Infinite: shaders GLSL y de píxel, DSP de audio (efectos, filtros), primitivas y modificadores 3D paramétricos, scripts Sketch/Sketch 3D y parches de grafos de nodos en formato `.inf`. Se publica como un único GGUF Q4_K_M fusionado de 2,33 GiB, sin LoRAs externos, y está diseñado para ejecutarse de forma offline sobre Apple Silicon Metal o Windows/Linux con Vulkan mediante `llama.cpp`.

Con un total de 4.022.468.096 parámetros en los metadatos del Hub, el modelo es una adaptación (CPT + SFT + DPO) del transformer de 4B de Qwen3, orientada a dominios muy concretos en los que el modelo base no tiene cobertura. Es relevante porque sustituye versiones previas con licencia no comercial (Qwen2.5-Coder-3B-Instruct) por una base Apache 2.0, y porque asegura la corrección sintáctica mediante un compilador real de `Infinite.app` con oráculos de audio y visuales, alcanzando un 66,7 % de aciertos en `bench_v3` y un 61,2 % en el conjunto total de 152 tareas, frente al 54,2 % de su versión previa v5.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-4B) |
| Parámetros totales | 4.022.468.096 (pesos completos según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (recomendado; reducido a 4.096 en los packs de Infinite) |
| Tipos de cuantización | GGUF Q4_K_M (publicado); la cuantización depende de `llama.cpp` |
| Idiomas soportados | Inglés (`en` según la model card; el campo de idiomas del Hub no está disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único fusionado, 2.497.280.448 bytes / 2,33 GiB) |

## Arquitectura y entrenamiento

El modelo parte del transformer denso Qwen/Qwen3-4B (Apache 2.0) y se adapta mediante tres fases: continuo pre-entrenamiento (CPT) con 1,56 millones de tokens durante 1 época en `bf16` con atención `sdpa`, entrenamiento supervisado (SFT) con 6.327 ejemplos de entrenamiento y 318 de validación a lo largo de 3 épocas con empaquetado por longitud (eficiencia de empaquetado del 96,8 %), y un ajuste DPO de 80 pares verificados pass/fail durante 1 época con `beta = 0.1` y `lr = 1e-5`. En DPO se precomputaron log-probabilidades de referencia ancladas a `adapter_sft_best`, corrigiendo el colapso que sufrió la versión v5.1 al partir de la base sin anclar.

El corpus de entrenamiento se limita a repositorios de código abierto con licencias permisivas (MIT, Apache 2.0, BSD, Unlicense): DaisySP, airwindows, eurorack, faustlibraries, q, signalsmith-dsp, stk, google/filament, BabylonJS, KhronosGroup/glTF-Sample-Renderer, three.js, evanw/webgl-water, ashima/webgl-noise y bibliotecas `glsl-*`, además de los esquemas exactos de los 405 nodos de Infinite (incluidos bloques `describe.json`). El SFT incorpora pares «gold» que usan `tanh()` nativo y trazas verificadas de profesor. Los resultados de entrenamiento reportados son `avg_loss = 0.9383` en CPT, `best val_loss = 0.0850` en SFT (época 2) y `acc = 0.950`, `loss = 0.1714` en DPO.

## Capacidades

- Generación de código nativo para Infinite: DSP de campo (filtros, osciladores, saturación `tanh()`), shaders GLSL y de píxel, primitivas y modificadores 3D paramétricos, scripts Sketch/Sketch 3D y parches de grafo `.inf`.
- Generación de descripciones de nodo y esquemas `describe.json` para los 405 nodos del entorno.
- Soporte multilingüe limitado al inglés (el modelo base Qwen3 es multilingüe, pero el ajuste se ha realizado en inglés).
- Capacidad de «thinking» heredada de Qwen3: el modelo puede emitir un prefijo con etiquetas think vacías que conviene eliminar en el cliente.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- No se documentan capacidades de visión, audio de entrada ni multimodalidad; el «audio» de las etiquetas hace referencia a código DSP generado, no a percepción de audio.

## Casos de uso

- Síntesis de DSP para plugins de audio: generar cadenas de filtros, osciladores y saturadores `tanh()` en el formato nativo de Infinite para prototipar efectos rápidamente sin escribir código C++ manual.
- Creación de shaders GLSL y de píxel: producir fragment shaders con ruido, iluminación o agua procedural que compilen directamente en `Infinite.app` y revisarlos con el oráculo visual.
- Prototipado de escenas 3D paramétricas: generar primitivas SDF, modificadores y materiales PBR a partir de una descripción textual, aprovechando el 82,7 % de compilación en el conjunto de test de `bench_v3`.
- Automatización de parches `.inf` en grafos de nodos: describir un flujo de señales y obtener el JSON del parche; adecuado para usuarios de Infinite que iteran sobre patches simples (con la caveat de los fallos documentados en `propose`).
- Entorno educativo de programación creativa: ejecución local offline en portátiles Apple Silicon para demostraciones de DSP y gráficos sin depender de API en la nube.
- Generación de código de referencia en un pipeline de CI: compilar cada salida con el compilador de `Infinite.app` en modo headless para filtrar automáticamente las generaciones inválidas antes de publicarlas.

## Benchmarks y rendimiento

Evaluación con el compilador headless de `Infinite.app` y oráculos de audio/visual:

| Modelo | `bench_v3` dev (39) | `bench_v3` test (81) | `bench_v3` total (120) | `bench_v4` hard (32) | Total 152 |
|---|---:|---:|---:|---:|---:|
| `1.5B v3` | — | 17/81 (21,0 %) | — | — | — |
| `3B v3.1` | 22/39 (56,4 %) | — | — | — | — |
| `v5.1` (DPO previo) | 23/39 (59,0 %) | 42/81 (51,9 %) | 65/120 (54,2 %) | — | — |
| `v6_sft` | 28/39 (71,8 %) | 47/81 (58,0 %) | 75/120 (62,5 %) | — | — |
| `v7_sft` | 28/39 (71,8 %) | 49/81 (60,5 %) | 77/120 (64,2 %) | 14/32 (43,8 %) | 91/152 (59,9 %) |
| **`v7_dpo` (esta versión)** | **29/39 (74,4 %)** | **51/81 (63,0 %)** | **80/120 (66,7 %)** | 13/32 (40,6 %) | **93/152 (61,2 %)** |
| `Haiku 5.5 + C4` (referencia cloud) | 30/39 (76,9 %) | — | — | — | — |

Desglose por dominio de `v7_dpo` (una sola pasada, sin bucle de reparación):
- `bench_v3` dev: 3d 3/8, graph 6/8, real 7/7, sound 7/8, visual 6/8; compilación 36/39 (92,3 %).
- `bench_v3` test: 3d 14/17, graph 4/17, real 10/13, sound 11/17, visual 12/17; compilación 67/81 (82,7 %).
- `bench_v4` hard: 3d 4/6, graph 1/6, sound 5/11, visual 3/9; compilación 20/32 (62,5 %).

## Requisitos de hardware

- VRAM: con la cuantización Q4_K_M publicada (2,33 GiB de pesos), el consumo de memoria residente (RSS) medido es de aproximadamente 2,95 GiB con `ctx=8192`; se reduce con `ctx=4096`.
- RAM recomendada: 16 GB; los portátiles de 8 GB pueden sufrir paginación severa.
- GPUs: probado en Apple Silicon Metal con `ngl=99`; en Windows/Linux funciona por Vulkan mediante `llama.cpp b12774`. No se han publicado pruebas específicas en A100, H100 ni RTX 4090, aunque por tamaño cabe holgadamente en cualquier GPU consumer con al menos 4 GB de VRAM dedicada.
- Despliegue: `llama.cpp` (recomendado, incluido `llama-server`), Ollama; no se ha documentado vLLM ni TGI para este GGUF.
- Latencia/throughput: no disponible; el autor indica que la ejecución solo en CPU funciona más lenta que en Metal/Vulkan.
- Comando de ejemplo: `llama-server -m field-coder-v7-dpo-q4_k_m.gguf -c 8192 -ngl 99 --port 8099`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Field Coder v7** | 4,0 B | 8.192 | 66,7 % en `bench_v3`; 61,2 % total 152 | Apache 2.0 | GGUF en Hugging Face |
| Field Coder v7 SFT | 4,0 B | 8.192 | 64,2 % en `bench_v3`; 59,9 % total | Apache 2.0 | No publicado como GGUF independiente |
| Qwen3-4B (base) | 4,0 B | hasta 131.072 en el modelo base | No disponible para estas tareas (sin esquemas de Infinite) | Apache 2.0 | Hugging Face oficial |
| Claude Haiku 5.5 + C4 | no disponible | no disponible | 76,9 % en `bench_v3` dev | Proprietaria | API en la nube |

La comparativa directa con modelos generales no es significativa porque el modelo base no conoce los esquemas de nodos de Infinite; la única referencia apta para el mismo banco es la variante `v7_sft` y la referencia cloud `Haiku 5.5 + C4`.

## Limitaciones y advertencias

- Edición de grafos y `propose` JSON: la generación de parches `.inf` en una sola pasada puede alucinar nombres de nodos o referencias `$0.index`; el rendimiento en `graph` es bajo (4/17 en test, 1/6 en `v4`).
- Shaders complejos de múltiples etapas: las tareas duras de `field-pixel` en `bench_v4` fallan la compilación en una sola pasada en 4-5 de cada 9 casos y requieren el bucle de reparación del compilador de Infinite.
- Requiere `tanh()` nativo: las salidas de DSP emplean con frecuencia saturación suave `tanh()`, soportada solo en builds de Infinite con `SampleOp::Tanh`.
- Sesgos: no se documentan sesgos específicos, pero al estar ajustado sobre corpus de audio DSP y gráficos de código abierto, su cobertura fuera de esos dominios es muy limitada.
- Multilingüe: solo inglés; el rendimiento en castellano no está evaluado.
- Prefijo de razonamiento: Qwen3 puede emitir etiquetas think vacías que el cliente debe eliminar para evitar ruido en la salida.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B conserva la atribución de Alibaba Cloud; el corpus de entrenamiento se restringió a licencias permisivas, aunque no se detalla el proceso de filtrado caso por caso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namansoniii/field-coder-v7
- Modelo base: https://huggingface.co/Qwen/Qwen/Qwen3-4B (https://huggingface.co/Qwen/Qwen3-4B)
- Repositorio previo del autor: https://huggingface.co/namansoniii/field-coder
- Sitio del autor: https://infinitedevices.org
