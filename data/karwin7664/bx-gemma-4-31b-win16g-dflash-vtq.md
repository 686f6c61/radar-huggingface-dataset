# karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ

## Resumen

BX-Gemma-4-31B-Win16G-DFlash-VTQ es un paquete GGUF cuantizado de Gemma 4 31B (variante instruct, densa) preparado por el usuario karwin7664 para ejecutar el modelo completo en GPUs consumer Blackwell de 16 GB (RTX 5060 Ti 16GB y RTX 5080 16GB) sin descargar capas FFN a CPU ni a PCIe. Se construye sobre el checkpoint NVFP4 de NVIDIA (`nvidia/Gemma-4-31B-IT-NVFP4`, derivado de `google/gemma-4-31B-it`) y añade un drafter de decodificación especulativa DFlash de 5 capas procedente de `z-lab/gemma-4-31B-it-DFlash`, junto con una torre de visión de 27 capas en F16.

El objetivo del paquete es resolver un cuello de botella muy concreto: servir un modelo denso de 31B con visión y contexto largo dentro de 16 GB de VRAM. Para ello combina cuantización vectorial VTQ (cadena de calibración libre, formato GGUF v3), KV cache en INT8, cuantización NVFP4 del drafter y un modo de streaming de la torre de visión (153 MiB residentes frente a 1.07 GiB en VRAM completa). El repositorio ocupa 15.5 GB y se distribuye en cuatro ficheros GGUF con roles diferenciados.

Su relevancia es acotada pero clara: es una receta reproducible de bajo nivel orientada a un runtime propietario del autor (BlackwellXceed-Dense / CUDAXceed) y a GPUs sm_120a, no un modelo entrenado desde cero ni un formato plug-and-play para vLLM, llama.cpp u Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 31B) + drafter DFlash de 5 capas + torre de visión de 27 capas |
| Parámetros totales | 31B (modelo base); metadatos del Hub: 575.743.536 tensores/entradas de pesos |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K en 32 GB con NVFP4 puro; 24K (Linux) / 8K (Windows WDDM) con drafter NVFP4 en 16 GB; 32K (Linux) / 16K (Windows WDDM) con drafter VTQ_T3 en 16 GB |
| Tipos de cuantización | VTQ_T3P5 y VTQ_T3 (GGUF v3); NVFP4 (drafter); INT8 KV cache; F16 para la torre de visión |
| Idiomas soportados | en, ko, multilingüe |
| Licencia | other (licencia del modelo base; restricciones no detalladas) |
| Formato de pesos | GGUF (4 ficheros: principal 11.96 GiB, drafter NVFP4 824.2 MiB, drafter VTQ_T3 572.4 MiB, visión F16 1.07 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B en su variante instruct, una arquitectura transformer densa. Este repositorio no entrena pesos: requantiza el checkpoint NVFP4 de NVIDIA con el cuantizador VTQ 1.0 del propio autor (cuantización vectorial por red, sin calibración, sobre GGUF v3). La receta aplica precisió variada por bloques: VTQ_T3P5 para atención, FFN global y cabeza de salida, y VTQ_T3 para las FFN locales, lo que da una media de 3.34 bits por peso en el fichero principal.

Sobre el modelo principal se añaden dos componentes auxiliares. El primero es un drafter DFlash de 5 capas (grupo de 16, B=16) para decodificación especulativa, ofrecido en dos cuantizaciones: NVFP4 (hasta E[τ] = 14.17 tokens aceptados por paso) y VTQ_T3, más pequeño a cambio de reducir la tasa de aceptación. El segundo es una torre de visión de 27 capas en F16 como `mmproj`, que puede residir completa en VRAM o en modo streaming para consumir solo 153 MiB. No se publica información sobre los datos de entrenamiento originales (tokens, composición del dataset, RLHF/DPO) ni sobre innovaciones de atención más allá del uso de decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados de Gemma 4 31B instruct.
- Capacidad de visión a través de la torre de visión de 27 capas (`gemma4-vision-f16.gguf`) con modo de streaming en RAM.
- Decodificación especulativa con drafter DFlash integrado, con dos perfiles de VRAM/calidad.
- Soporte multilingüe (inglés, coreano y etiqueta genérica `multilingual`; el resto de idiomas no detallados).
- Contexto extensible hasta 256K con NVFP4 puro en GPUs de 32 GB; 8K–32K con los drafter en 16 GB según sistema operativo y configuración.
- Ejecución con 0 % de offload de FFN a CPU/PCIe en GPUs Blackwell de 16 GB.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o modo thinking: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local de un modelo 31B con visión en una estación de trabajo con RTX 5060 Ti 16GB: el paquete permite mantener pesos, drafter y KV cache INT8 en VRAM sin descargar capas a CPU, lo que hace viable trabajar con un dense de 31B en tarjetas de 16 GB.
- Asistentes de visión sobre documentos e imágenes en local: la torre de visión de 27 capas en F16, con modo streaming (153 MiB), permite análisis de imágenes y OCR junto al modelo de texto en el mismo presupuesto de VRAM.
- Generación de código y razonamiento técnico en entornos sin GPU de datacenter: usando el drafter NVFP4 (E[τ] hasta 14.17) para acelerar la decodificación en tareas de programación con contexto medio (8K–24K).
- Evaluación de contexto largo en investigación: con la versión NVFP4 pura en 32 GB (RTX 5090, DGX Spark) se alcanzan 256K de contexto, útil para resúmenes de documentos largos y análisis de repositorios completos.
- Prototipado de pipelines de decodificación especulativa: los dos drafter (NVFP4 y VTQ_T3) permiten comparar tasa de aceptación frente a consumo de VRAM en un mismo modelo objetivo, un caso interesante para quien investiga este tipo de aceleración.
- Despliegue en clústeres de GPU rentados para pruebas puntuales: el propio autor ofrece plantillas de despliegue en Vast.ai y RunPod, útil para validar el modelo en Blackwell sin hardware propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos de rendimiento son los del drafter DFlash, que reporta una tasa de aceptación esperada E[τ] de hasta 14.17 tokens por paso en su variante NVFP4, y una referencia a 776.3 tok/s con NVFP4 puro en 32 GB (sin condiciones de medida detalladas).

## Requisitos de hardware

- VRAM mínima para el paquete en 16 GB: 11.96 GiB (modelo principal) + 824.2 MiB (drafter NVFP4) o 572.4 MiB (drafter VTQ_T3) + 153 MiB (visión en modo streaming) + KV cache INT8, con 0 % de offload de FFN.
- GPU objetivo principal: RTX 5060 Ti 16GB y RTX 5080 16GB (sm_120a). Otras Blackwell soportadas por el runtime: B200, B300 Ultra, RTX PRO 6000, DGX Spark (sm_100a/103a/120a/121a).
- Opción de 32 GB (RTX 5090, DGX Spark): conversión a NVFP4 puro (16.10 GiB) con 256K de contexto en VRAM completa.
- Opción de 12 GB: existe un paquete hermano, `karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ`, para RTX 5070.
- Forks compatibles fuera de Blackwell: AdaXceed-Dense (sm_89) y HopperXceed-Dense (sm_90a), con soporte nativo o portable según el runtime.
- Motor de inferencia: BlackwellXceed-Dense (bxd v0.3.0+) o el hub CUDAXceed (v1.1.0). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles salvo la referencia de 776.3 tok/s con NVFP4 puro en 32 GB.

## Comparativa con modelos similares

| Aspecto | BX-Gemma-4-31B-Win16G-DFlash-VTQ | nvidia/Gemma-4-31B-IT-NVFP4 | BX-Gemma-4-31B-Win12G-DFlash-VTQ |
|---|---|---|---|
| Parámetros | 31B (denso) | 31B (denso) | 31B (denso) |
| Cuantización | VTQ_T3P5 / VTQ_T3 + NVFP4 (drafter) | NVFP4 | VTQ (no detallado) |
| VRAM objetivo | 16 GB | 32 GB aprox. (pesos NVFP4 de 16.10 GiB) | 12 GB |
| Contexto | Hasta 256K (32 GB); 8K–32K en 16 GB | 256K en VRAM completa | Hasta 64K con 0 % offload en 16 GB (según model card) |
| Visión | Sí (torre 27L F16, modo streaming) | No detallado | No detallado |
| Licencia | other | other | other |
| Motor | BlackwellXceed-Dense / CUDAXceed | Runtime NVFP4 de NVIDIA | BlackwellXceed-Dense |
| Disponibilidad | GGUF en Hub | Checkpoint HF | GGUF en Hub |

No hay datos públicos de comparación de calidad frente a otras cuantizaciones de Gemma 4 31B (por ejemplo, GGUF Q4_K_M) en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": las condiciones exactas de uso comercial dependen de la licencia de Gemma 4 y no se detallan en la ficha del repositorio; conviene revisar los términos del modelo base antes de producción.
- Dependencia fuerte de un runtime propietario del autor (CUDAXceed / BlackwellXceed-Dense): no se anuncia compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Restricción de hardware: el objetivo primario es NVIDIA Blackwell sm_120a; en Ada u Hopper requiere los forks específicos, y en GPUs no NVIDIA no hay soporte declarado.
- Metadatos inconsistentes: el número de entradas de pesos del Hub (575.743.536) no corresponde a los 31B indicados en el nombre, lo que puede complicar la verificación.
- El contexto efectivo en 16 GB está muy lejos de los 256K del modelo: 8K–24K con drafter NVFP4 y 16K–32K con VTQ_T3, con diferencias entre Windows WDDM y Linux.
- Numéricos no validados: no hay benchmarks de calidad (MMLU, HumanEval, GSM8K) que verifiquen la pérdida de precisión de VTQ_T3P5/T3 frente al checkpoint original, ni detalles de la calibración.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; aplican los sesgos habituales de Gemma 4 y de modelos cuantizados a 3.34 bpw.
- El repo incluye enlaces de afiliación a proveedores de GPU en la nube y contenido promocional del runtime, algo a tener en cuenta al evaluar su neutralidad.
- Fecha de creación en el Hub (2026-12-21) y actualizaciones muy recientes: ecosistema joven, con menor base instalada y menos validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ
- README en coreano: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ/blob/main/README.ko.md
- Repo hermano 12 GB: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ
- Modelo base NVFP4: https://huggingface.co/nvidia/Gemma-4-31B-IT-NVFP4
- Runtime principal: https://github.com/wjsghk7664/CUDAXceed
- Fork Blackwell denso: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- X (CudaXceed): https://x.com/CudaXceed
