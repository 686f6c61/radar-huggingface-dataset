# karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ

## Resumen

BX-Gemma-4-31B-Win12G-DFlash-VTQ es un paquete GGUF de cuantización agresiva (2,87 bits por peso, 10,26 GiB en disco) derivado de `nvidia/Gemma-4-31B-IT-NVFP4`, publicado por el usuario karwin7664 dentro del ecosistema de herramientas CUDAXceed y BlackwellXceed-Dense. El modelo base es un Gemma 4 de 31B de parámetros en modo instruct, orientado a GPUs NVIDIA Blackwell (`sm_120a`) como las RTX 5070, RTX 5060 Ti, RTX 5080 y RTX PRO 6000.

El paquete incluye tres componentes adicionales: un borrador especulativo DFlash de 5 capas (`gemma4-31b-dflash-vtq-t3.gguf` a 572 MiB, o su variante NVFP4 de 824 MiB), y una torre de visión de 27 capas en FP16 (`gemma4-vision-f16.gguf`, 1,07 GiB). El objetivo declarado es habilitar modelos de 31B con capacidades de visión y decodificación especulativa dentro de presupuestos de VRAM de 12 y 16 GB, apelando a streaming híbrido por PCIe/AVX2 cuando el modelo no cabe íntegramente en memoria de GPU.

La relevancia de esta ficha radica en que ejemplifica una tendencia de mediados-finales de 2026: cuantizaciones de formato propietario (VTQ 1.0) acopladas a motores de inferencia específicos (BlackwellXceed-Dense `bxd`) para exprimir GPUs de consumo. Es importante señalar que no se trata de una cuantización estándar (no es GGUF compatibles con llama.cpp/Ollama estándar) y que requiere el toolchain del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4, base NVFP4) con torre de visión de 27 capas y borrador DFlash de 5 capas |
| Parametros totales | Metadatos del Hub: 575.743.536; el nombre del modelo indica 31B, dato no coincidente y no aclarado en la model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 64K en GPU de 16 GB con Linux y DFlash NVFP4; 48K en Windows WDDM; no se especifica la longitud de contexto nativa del modelo base |
| Tipos de cuantizacion | 2,87 bpw efectivos: VTQ_T3 (atención y FFN global), VTQ_T2P5 (FFN local), VTQ_T3P5 (cabeza), NVFP4 (embeddings); borrador VTQ_T3 y NVFP4; visión F16 |
| Idiomas soportados | `en`, `ko`, `multilingual` (según metadatos del Hub) |
| Licencia | `other` (licencia del modelo base, no detallada en la ficha del Hub) |
| Formato de pesos | GGUF v3 (contenedor propietario VTQ 1.0), safetensors no ofrecido |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Gemma 4 en tamaño 31B, un transformer denso que, según la model card, fue convertido a NVFP4 por NVIDIA y posteriormente recuantizado por karwin7664 a VTQ (vector/lattice quantizer sin calibración, versión 1.0). El paquete añade dos componentes auxiliares: un módulo DFlash de decodificación especulativa (5 capas, tamaño de bloque B=16) que acelera la generación, y una torre de visión de 27 capas mantenida en F16 para preservar calidad visual.

En cuanto a entrenamiento, no se dispone de información sobre número de tokens, composición del dataset, ni si hubo etapas de RLHF o DPO. Los metadatos únicamente remiten al modelo base `nvidia/Gemma-4-31B-IT-NVFP4`, por lo que cualquier dato de entrenamiento debería consultarse en la ficha original de NVIDIA/Google. Técnicamente, lo destacable no es el entrenamiento sino el pipeline de cuantización: VTQ 1.0 opera sin conjunto de calibración, aplicando esquemas distintos por tipo de capa (`VTQ_T3` para atención y FFN global, `VTQ_T2P5` para FFN local, `VTQ_T3P5` para la cabeza) y NVFP4 para embeddings. El autor reporta un SQNR de 14,95 dB para el paquete principal.

## Capacidades

- Generación de texto en inglés, coreano y multilingüe (según etiquetas del Hub).
- Razonamiento y matemáticas heredados del modelo base Gemma 4 IT (sin datos de benchmark publicados en la ficha).
- Generación de código: la model card reporta pruebas sobre el prompt `code_c1` con decodificación especulativa.
- Capacidad de visión: la torre de visión de 27 capas en F16 habilita procesamiento de imagen (mmproj) con modo de streaming a 153 MiB de VRAM.
- Decodificación especulativa nativa mediante el borrador DFlash de 5 capas (B=16), citada como "lossless".
- Ejecución con streaming híbrido PCIe/AVX2 en GPUs de 12 GB (RTX 5070), manteniendo entre 86 y 96% de las capas FFN en VRAM.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en GPU de consumo: un desarrollador con RTX 5060 Ti 16 GB puede servir el paquete con `bxd serve` y decodificación especulativa DFlash, alcanzando 168 tok/s en el prompt `code_c1` medido por el autor.
- Asistente local con contexto largo en 16 GB: la configuración de 64K en Linux o 48K en Windows WDDM permite mantener conversaciones multi-turno extensas sin offload a CPU.
- Análisis de documentos con imagen: el combinado de torre de visión F16 (153 MiB de VRAM en modo stream) permite procesar capturas, diagramas o documentos escaneados junto a texto.
- Prototipado de flujos agénticos en estaciones de trabajo Blackwell pequeñas: el modelo puede servir como LLM local de respaldo para tareas de resumen, extracción y clasificación sin dependencia de API.
- Evaluación de cuantización extrema: útil para investigadores que quieran comparar la fidelidad de VTQ 2,87 bpw frente a GGUF Q4 estándar, midiendo el SQNR y el impacto en tareas reales.
- Despliegue en RTX 5070 12 GB con streaming híbrido: escenarios de batch pequeño donde este compromiso entre VRAM y velocidad sea aceptable (por ejemplo, generación estructurada a 228 tok/s en `structured_c1`).

## Benchmarks y rendimiento

El autor reporta mediciones en una RTX 5060 Ti 16 GB con `Win12G-DFlash + DF VTQ_T3`, temperatura 0,0 y `--no-relax`:

| Test | Rendimiento | E[τ] | Lossless |
|---|---:|---:|---|
| EN structured_c1 | 228,37 tok/s | 11,59 | sí |
| EN code_c1 | 168,08 tok/s | 8,23 | sí |
| EN prose_c1 | 78,75 tok/s | 3,54 | sí |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10,26 GiB para el modelo principal; 572 MiB para el borrador VTQ_T3 o 824 MiB para NVFP4; 1,07 GiB en disco para la torre de visión (153 MiB en modo `--vision-mode stream`).
- GPU objetivo: NVIDIA Blackwell `sm_120a` (RTX 5070 12 GB, RTX 5060 Ti 16 GB, RTX 5080 16 GB) y `sm_121a` (RTX PRO 6000, DGX Spark). Se mencionan también los forks para Ada Lovelace (`sm_89`: RTX 40, L40S, RTX 6000 Ada) mediante `AdaXceed-Dense`.
- En 16 GB (RTX 5060 Ti, 5080): 64K de contexto con 0% de offload y DFlash NVFP4 en Linux; 48K con DFlash VTQ_T3 o 64K en modo autorregresivo en Windows WDDM.
- En 12 GB (RTX 5070): mantiene 86–96% de las capas FFN en VRAM mediante streaming híbrido PCIe/AVX2, sin OOM.
- Motores de despliegue: `bxd` (BlackwellXceed-Dense v0.3.0+) y el hub unificado CUDAXceed. No es compatible con llama.cpp estándar, Ollama ni vLLM según la información disponible (formato propietario VTQ).
- Latencia y throughput: 228 tok/s (structured), 168 tok/s (code), 78 tok/s (prose) en RTX 5060 Ti 16 GB, citados en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| BX-Gemma-4-31B-Win12G-DFlash-VTQ | 31B (nombre del repo); metadatos 575 M | 48K–64K | other (base) | bxd / CUDAXceed | VTQ 2,87 bpw; DFlash; visión F16 |
| BX-Gemma-4-31B-Win16G-DFlash-VTQ | 31B | 16K–32K | other | bxd | Del mismo autor; 3,34 bpw, mayor fidelidad para 16 GB |
| nvidia/Gemma-4-31B-IT-NVFP4 (base) | 31B | no disponible | no disponible | no disponible | Modelo base del que deriva este paquete |
| GGUF Q4_K_M estándar de Gemma 4 31B | 31B | depende del runtime | según base | llama.cpp, Ollama, vLLM | Cuantización convencional; formato estándar y ampliamente soportado; no se proporcionan datos de este paquete |

## Limitaciones y advertencias

- Dependencia fuerte de un ecosistema propietario: solo funciona con `bxd`/CUDAXceed y no con los runtimes convencionales (llama.cpp, Ollama, vLLM). La portabilidad es muy limitada.
- Licencia `other` sin texto explicativo en la ficha: antes de uso comercial es imprescindible revisar la licencia del modelo base `nvidia/Gemma-4-31B-IT-NVFP4` y de Gemma 4.
- Fidelidad reducida: 2,87 bpw es una cuantización muy agresiva; aunque el autor reporta SQNR de 14,95 dB y DFlash "lossless", no se han publicado evaluaciones de calidad en benchmarks estándar (MMLU, GSM8K, HumanEval) para verificar el impacto en tareas reales.
- Discrepancia entre el nombre del modelo (31B) y el campo `safetensors.total` del Hub (575.743.536 parámetros): conviene verificar antes de usar en producción.
- Idioma: las etiquetas del Hub solo garantizan inglés, coreano y multi-idioma genérico; el español no está explícitamente listado.
- Sin datos de sesgos, riesgo de alucinación, número de tokens de entrenamiento ni procedencia del dataset de instrucciones en la model card.
- En GPUs de 12 GB, el streaming PCIe/AVX2 introduce latencia adicional y el rendimiento depende del ancho de banda PCIe, no de la VRAM.
- Windows WDDM limita el contexto a 48K con DFlash VTQ_T3, frente a 64K en Linux.
- El modelo no es un modelo base y sí un snapshot cuantizado de un tercero: cualquier corrección de seguridad del modelo original no se propaga automáticamente.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ
- Variante de mayor fidelidad: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ
- Modelo base: https://huggingface.co/nvidia/Gemma-4-31B-IT-NVFP4
- Repositorio CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Comprobador interactivo y simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Repositorio BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Repositorio VTQ (herramienta de cuantización): https://github.com/wjsghk7664/VTQ
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
