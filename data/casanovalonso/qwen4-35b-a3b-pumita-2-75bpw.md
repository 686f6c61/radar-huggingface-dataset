# casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw

## Resumen
Qwen4-35B-A3B-Pumita-2.75bpw es una cuantizacion agresiva del modelo MoE Qwen/Qwen4-35B-A3B, desarrollada por el usuario casanovalonso bajo el formato propietario Pumita/Caldera. El pack "D275" aplica cuantizacion mixta por experto: los 32 expertos mas seleccionados en calibracion reciben Q4 escalar en las tres proyecciones, los siguientes 96 usan Q4 solo en la proyeccion down y los 128 restantes emplean H64 (formato Trellis de 64 estados) en toda la seccion. El resultado es un archivo `.basalt` de 27.337.869.216 bytes (25,46 GiB) con una tasa media declarada de 2,75 bits por peso en las proyecciones enrutadas.

El modelo busca hacer viable un MoE de 35B parametros en una GPU de consumo de 16 GiB (RX 9070 XT) mediante lecturas directas desde SSD y un lector especifico (Caldera H64, alias `qwen4exp`). No es un formato compatible con Transformers ni con llama.cpp/GGUF: requiere el lector H64 y las tablas de nivel fijadas a 16 KiB.

Es relevante ahora porque demuestra una via de ejecucion de modelos MoE grandes en hardware AMD en Windows mediante ROCm/HIP 7.2.1, con un pipeline reproducible y checksums verificables, aunque las cifras de calidad son mediciones de desarrollo (PPL 4,97541; KL 0,10889 nats) y no equivalen a paridad con BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Qwen/Qwen4-35B-A3B); cuantizacion mixta por experto H64 + Q4 escalar |
| Parametros totales | 35B nominales (segun el nombre del modelo base; no disponible detalle desglosado) |
| Parametros activos | A3B nominales (no disponible detalle desglosado) |
| Longitud de contexto | No especificada en la model card; la guia recomienda iniciar con contexto de 1024 tokens |
| Tipos de cuantizacion | Mixta: 32 expertos por capa con Q4 en las tres proyecciones; 96 con Q4 solo en down projection; 128 con H64 (Trellis, 64 estados); seccion experta de 10,31 GiB; media enrutada de 2,75 bpw (2,25 bpw en el pack alternativo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` propietario (requiere lector H64-enabled / Caldera); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del MoE Qwen4-35B-A3B. Las secciones no enrutadas proceden del base STQ 3.000 bpw de Caldera para 16 GB; los pesos enrutados se cuantizaron desde Qwen BF16 con H64 calibrado por activaciones y proyecciones Q4 seleccionadas. Cada canal experto tiene un presupuesto distinto en funcion de su frecuencia de seleccion durante la calibracion, lo que concentra mas precision (Q4) en los expertos mas usados y reduce el coste en los fríos (H64).

El formato incluye metadatos en el computo del promedio de 2,75 bpw y separa la seccion experta (10,31 GiB) del resto del archivo. La tabla de embedding por capa ocupa 10,73 GiB y se lee directamente desde SSD. La ficha no detalla los datos de entrenamiento del base (tokens, composicion, RLHF/DPO), por lo que esa informacion no esta disponible.

## Capacidades
- Generacion de texto autoregresiva (pipeline `text-generation`).
- Ejecucion en modo chat local via API ofrecida por la guia de Pumita en Windows.
- Tokenizer embebido en el archivo del modelo.
- Razonamiento, codigo, matematicas, tool calling, agentes o capacidades multilingues: no documentadas en la informacion proporcionada para el modelo base; no disponible.
- No soporta vision ni audio segun la informacion disponible.
- No se mencionan modos "thinking" ni etiquetas think en la model card.

## Casos de uso
- Experimentacion con MoE de 35B en GPU de consumo AMD: ejecutar el MoE en una RX 9070 XT (16 GiB) con streaming de capas desde SSD y lector Caldera, util para investigar cuantizacion de bajo bit y politicas de asignacion de bits por experto.
- Evaluacion de tecnicas de cuantizacion mixta H64/Q4: reproducir las mediciones de PPL (4,97541) y divergencia KL (0,10889 nats) frente a BF16 en un conjunto fijo de 8.128 posiciones, comparando con el pack 2,25 bpw.
- Chat local en Windows sin GPU de datacenter: usar la API de chat de Pumita con contexto 1024 y un unico usuario, adecuado para pruebas de usabilidad sin depender de la nube.
- Desarrollo de runtimes de lectura mixta: integrar el lector H64 en forks de Caldera o en herramientas propias, aprovechando el formato `.basalt` y los checksums SHA-256 para verificacion de integridad.
- Validacion de pipelines CI: usar el bloque de descarga y verificacion con `hf download`, comprobacion de SHA-256 y la regresion de cinco peticiones como test de integracion para sistemas de despliegue en AMD.
- Benchmarking reproducible de hardware: medir latencia y throughput en la configuracion de referencia (HIP 7.2.1, RX 9070 XT, 32 GiB RAM) frente al pack 2,25 bpw para decidir el punto de precision/coste.

## Benchmarks y rendimiento
Las cifras publicadas son mediciones de desarrollo, no benchmarks completos.

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad | 4,97541 | Posiciones de desarrollo reutilizadas |
| Divergencia KL vs BF16 | 0,10889 nats | 8.128 posiciones evaluadas |
| MMLU zero-shot (subconjunto) | 372/456 | Subconjunto de MMLU; no comparable a MMLU completo |

## Requisitos de hardware
- VRAM: el sistema de referencia usa una RX 9070 XT de 16 GiB con 32 GiB de RAM; el modelo requiere streaming de la tabla de embedding (10,73 GiB) desde SSD y de la seccion experta (10,31 GiB).
- GPU recomendadas: RX 9070 XT (gfx1201) con Windows x64 y ROCm/HIP 7.2.1; otras GPUs AMD con soporte HIP son compatibles a nivel de formato pero no probadas oficialmente segun la ficha.
- GPU NVIDIA: no soportadas por el lector documentado (el formato requiere el lector Caldera H64 con tabla de nivel fijada a 16 KiB).
- Cabe en consumer GPU de 16 GiB combinando RAM y SSD; no cabe completamente en VRAM.
- Despliegue: solo Caldera (build Pumita) con el lector `qwen4exp`; también la CLI de desarrollo con alias `qwen4:2.75`; no hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la guia recomienda un unico usuario y contexto de 1024 como configuracion inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Cuantizacion | Licencia | Observaciones |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pumita-2.75bpw | 35B / A3B | no disponible | `.basalt` | H64 + Q4 mixta (2,75 bpw) | Apache 2.0 | Requiere Caldera H64 en AMD HIP |
| Qwen4-35B-A3B-Pumita-2.25bpw | 35B / A3B | no disponible | `.basalt` | H64 puro (2,25 bpw) | Apache 2.0 | Archivo de 23,58 GiB; menor precision |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / A3B | no disponible | safetensors | BF16 | Apache 2.0 | Base de referencia; precision maxima |
| Qwen4-35B-A3B-Trellis-H64-Caldera | 35B / A3B | no disponible | `.basalt` | H64 mixto (contenido identico a D275) | Apache 2.0 | Mismo archivo con otro nombre |

## Limitaciones y advertencias
- Formato cerrado: el archivo `.basalt` no se puede abrir con Transformers ni con cargadores GGUF; requiere el lector Caldera H64 con `qwen4exp` y la tabla de nivel de 16 KiB fijada.
- Las cifras de PPL, KL y MMLU son mediciones de desarrollo sobre entradas reutilizadas y no establecen precision de benchmark completo ni paridad con BF16.
- La cuantizacion media de 2,75 bpw implica degradacion frente a BF16; no hay estudio publicado de sesgos o alucinacion para este pack.
- Las secciones no enrutadas provienen de un base STQ 3.000 bpw de 16 GB, de modo que la calidad global depende tambien de esa base y no solo de los expertos.
- Soporte GPU limitado oficialmente a AMD (RX 9070 XT, gfx1201) en Windows x64 con ROCm/HIP 7.2.1; no hay pruebas documentadas en NVIDIA ni en Linux.
- Contexto efectivo inicial recomendado de 1024 tokens; no se documenta soporte de ventanas largas en este formato.
- Idiomas soportados no disponibles; no se documentan capacidades de tool calling, agentes, vision o audio.
- En produccion, este pack solo tiene sentido como entorno de investigacion o desarrollo en un unico usuario; no es apto para despliegues multi-cliente sin validacion adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw
- Descarga directa del archivo `.basalt`: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw/resolve/9e708489955a6a05e8de3a15028e3c99ff9ecf8a/Qwen4-35B-A3B-Pumita-2.75bpw.basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de instalacion y chat en Windows: https://github.com/casanovaalonso/pumita/blob/main/docs/qwen4-amd-windows.md
- Build de Caldera con lector H64: https://github.com/casanovaalonso/caldera
- Metodologia y mediciones de desarrollo: https://github.com/casanovaalonso/pumita/blob/main/experiments/trellis_hip/QWEN_D275.md#development-measurements
- Pack alternativo 2.25 bpw: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw
- Repositorio Trellis-H64-Caldera: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Trellis-H64-Caldera
- Licencia: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw/blob/main/THIRD_PARTY_NOTICES.md
