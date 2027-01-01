# florian862-art/Hy4-flash-STQ-Basalt

## Resumen

Hy4-flash-STQ-Basalt es un empaquetado cuantizado de `tencent/Hy4-flash`, un modelo multimodal de tipo imagen-texto-a-texto con arquitectura Mixture of Experts (MoE), publicado por el usuario `florian862-art`. El paquete convierte los 41 bloques de 512 expertos enrutados del modelo original (pesos BF16 de `tencent/Hy4-flash`) a una cuantización uniforme de 4.000 bits por peso (bpw) denominada STQ `PAIR1` (v8), manteniendo el tronco denso en Q8_0/BF16, el codificador visual SigLIP2 y un borrador especulativo DFly2.

Su relevancia práctica está en la gestión de memoria: el repositorio ocupa 297,6 GB, pero el paquete `.basalt` principal son 138,59 GiB, de los cuales 59,01 GiB corresponden a un módulo Engram en `F8_E4M3_RAW` que se transmite directamente desde NVMe sin consumir RAM ni VRAM. El huella activa real es de 79,58 GiB (69,55 GiB de expertos y 10,03 GiB de tronco denso, visión y DFly2), lo que permite ejecutarlo en estaciones de trabajo con 96–128 GB de RAM y GPU de 16 GB o 32 GB o más.

El formato requiere la pila de ejecución Basalt (proyecto `jesdga95/basalt`, con soporte nativo de `hy4flash` STQ `PAIR1` v8 fusionado en `main`) y la librería de verificación `skalith-verify`, también del autor. El modelo soporta inglés, chino, alemán y otros idiomas, y se distribuye bajo la licencia Tencent Hy v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, con alternancia de 41 bloques y 512 expertos enrutados por bloque, tronco denso, codificador visual SigLIP2 y borrador especulativo DFly2 |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No disponible en la información proporcionada |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | STQ `PAIR1` v8 uniforme a 4.000 bpw en expertos; tronco denso en Q8_0/BF16; módulo Engram en F8_E4M3_RAW (lossless) |
| Idiomas soportados | Inglés, chino, alemán y multilingüe |
| Licencia | Tencent Hy License v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.basalt` (paquete STQ-Trellis para el motor Basalt) |

## Arquitectura y entrenamiento

La arquitectura base es un modelo MoE multimodal de `tencent/Hy4-flash` con 41 secciones de expertos y 512 expertos enrutados por sección. Esta versión no es un entrenamiento nuevo: es una cuantización directa desde los pesos BF16 oficiales sin modificar. Los expertos enrutados se cuantizan a 4.000 bpw con STQ `PAIR1` (v8), mientras que el tronco denso se conserva en Q8_0/BF16 (etiquetado como "100% Q8_0/BF16 dense trunk"). El codificador visual SigLIP2 y el borrador especulativo DFly2 también forman parte del paquete, orientados a la tarea imagen-texto-a-texto.

El componente diferenciador es el módulo Engram, un flujo de 59,01 GiB en `F8_E4M3_RAW` (lossless) que se lee por streaming desde NVMe mediante `--ple-io direct`, reduciendo el consumo en RAM/VRAM a cero para esa parte. El autor describe también mejoras en los kernels de decodificación del runtime Basalt (CUDA y AVX2), integración de `experts.layout v8`, modo multigráfico `--gpu-mode peer` y enrutado por niveles de VRAM, aportadas a través de varios pull requests en el repositorio Basalt. No se dispone de información sobre el proceso de entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO), más allá de su procedencia de Tencent.

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto-a-texto mediante el codificador SigLIP2.
- Soporte multilingüe: inglés, chino, alemán y otros idiomas.
- Decodificación especulativa mediante el borrador DFly2, con tasas de aceptación reportadas en el pack.
- Ejecución en GPU de 16 GB o configuraciones de dos GPU de 16 GB con `--gpu-mode split` y `--gpu-mode peer`.
- Streaming del módulo Engram desde NVMe sin consumo de RAM/VRAM.
- Verificación local en CPU de los archivos `.basalt` `PAIR1 v8` mediante `skalith-verify`.
- No se dispone de información sobre soporte de tool calling, function calling o capacidades de agente en la documentación proporcionada.

## Casos de uso

- Inferencia multimodal en estación de trabajo: el paquete está diseñado para un PC con 96–128 GB de RAM y GPU de 16–32 GB, permitiendo usar un modelo MoE grande sin salida a disco (`0% disk spill`) gracias a los 79,58 GiB de huella activa.
- Servicios de imagen-texto en local: el codificador SigLIP2 y la ventana de prefill (medidas de 1.441 t/s en pp8k y 1.801 t/s en pp16k) permiten procesar entradas con imágenes en despliegues locales.
- Despliegue con memoria muy limitada en VRAM: el módulo Engram en `F8_E4M3_RAW` se puede servir por streaming desde NVMe, útil en máquinas con espacio de RAM ajustado o cuando se quiere reducir la huella activa a los 79,6 GiB.
- Generación de texto conversacional en inglés, chino y alemán: el modelo cubre esos idiomas y la decodificación en prosa alcanza 51,9 t/s/s鮥
- Pipeline de verificación de cuantizaciones: `skalith-verify` permite validar en CPU la deriva de logits y la KLD frente a BF16 de cualquier archivo `.basalt` `PAIR1 v8`, aplicable a integraciones de CI.
- Multigpu en estaciones con 2×16 GB: el modo `--gpu-mode peer` reparte el modelo entre dos GPU y permite ejecutar el pack en hardware consumer de gama alta.

## Benchmarks y rendimiento

Los datos publicados por el autor son mediciones de calidad de cuantización y de rendimiento del runtime, no benchmarks de tareas como MMLU o HumanEval.

| Métrica | Valor |
|---|---|
| BF16 KLD-100 (mediana / p99) | 0.1601 (0.0220 / 2.559) |
| BF16 Top-1 | 87,82 % |
| KLD multi-dominio (Top-1) | 0.0135 (97,05 %) |
| Prefill pp8k / pp16k | 1.441 / 1.801 t/s |
| Decode conv / struct / prose (DFly2) | 52,0 / 95,9 / 51,9 t/s |
| RAM+VRAM activa | 79,6 GiB |
| Tamaño del paquete `.basalt` | 138,59 GiB |
| Repositorio completo | 297,6 GB |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM activa recomendada: 79,58 GiB en total (69,55 GiB de expertos y 10,03 GiB de tronco denso, visión y DFly2), más 59,01 GiB de Engram en NVMe con `--ple-io direct` (0 GiB extra de RAM/VRAM).
- Configuración objetivo declarada: 96–128 GB de RAM de sistema y GPU de 16 GB o 32 GB o más.
- Configuraciones compatibles: una GPU de 16 GB con el resto en RAM, o `2× 16 GB` con `--gpu-mode split`; también `--gpu-mode peer` para múltiples GPU.
- Opciones de despliegue: motor Basalt (`jesdga95/basalt`, rama `main` con soporte nativo de `hy4flash` STQ `PAIR1` v8), con kernels CUDA y AVX2. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Throughput medido: prefill de 1.441 t/s (8k) y 1.801 t/s (16k); decodificación de 52,0 t/s en conversacional, 95,9 t/s en estructurado y 51,9 t/s en prosa con DFly2.
- No se dispone de datos específicos de modelos de GPU individuales (A100, H100, RTX 4090); la documentación solo indica los rangos de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-STQ-Basalt (4.000 bpw) | MoE, 41×512 expertos; parámetros no disponibles | No disponible | KLD-100 0.1601; Top-1 87,82 %; 79,6 GiB activos | Tencent Hy v1.0 | Hugging Face, requiere Basalt |
| Tencent/Hy4-flash (BF16 original) | MoE, 41×512 expertos; parámetros no disponibles | No disponible | Referencia BF16 frente a la cual se mide la KLD | Tencent Hy v1.0 | Hugging Face |
| Hy4.1-flash-STQ-Basalt (DFly2.1, 4.000/3.500/3.000 bpw) | MoE; parámetros no disponibles | No disponible | No disponible | No disponible | Hugging Face |
| Basalt NVFP4 pack del mismo modelo base | MoE; parámetros no disponibles | No disponible | No disponible en detalle | Tencent Hy v1.0 | Repositorio del autor |

La única comparación cuantitativa publicada es la KLD y Top-1 frente a BF16; no hay datos de otros paquetes de cuantización en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: la calidad depende de la fidelidad a BF16 y cualquier repack de terceros sin verificación de KLD y deriva de logits puede degradar la calidad de forma silenciosa.
- La model card advierte explícitamente contra repacks no verificados y archivos STQ parcialmente recodificados o parcheados selectivamente, por riesgo de reducción en la aceptación del borrador especulativo.
- Licencia Tencent Hy v1.0 con condiciones que no se detallan en la información: conviene revisar el archivo `LICENSE` antes de uso comercial.
- Requiere el runtime Basalt y la pila STQ-Trellis del autor; no es compatible con runtimes estándar como llama.cpp, vLLM u Ollama.
- El repositorio completo ocupa 297,6 GB; el despliegue útil depende de conservar el archivo `.basalt` de 138,59 GiB y de disponer de un NVMe rápido para el Engram de 59,01 GiB.
- No hay información sobre sesgos, tasas de alucinación ni longitud de contexto del modelo base.
- Los idiomas declarados se limitan a inglés, chino, alemán y una etiqueta genérica multilingüe; no se especifica cobertura para español.

## Enlaces

- https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt
- https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt/blob/main/LICENSE
- https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt/tree/v1
- https://huggingface.co/florian862-art/Hy4.1-flash-STQ-Basalt
- https://huggingface.co/tencent/Hy4-flash
- https://github.com/jesdga95/basalt
- https://github.com/jesdga95/basalt/pull/1793
- https://github.com/jesdga95/basalt/pull/1887
- https://github.com/jesdga95/basalt/pull/2593
- https://github.com/jesdga95/basalt/pull/2215
- https://github.com/jesdga95/basalt/pull/2422
- https://github.com/florian862-art/skalith
- https://florian862-art.github.io/skalith/
