# karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-ATXQ-Mixed-2.25

## Resumen

XQ-Muse-Glimmer-1.5-30B-Uncensored-ATXQ-Mixed-2.25 es un checkpoint cuantizado en formato GGUF v3 del modelo denso OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, elaborado por el usuario karwin7664 mediante la herramienta XQ v4.0 y destinado al motor de inferencia CUDAXceed y sus forks por arquitectura de GPU. La cuantizacion emplea un esquema ATXQ v2 de 208 grupos calibrados con Fisher, con tasa completa INT8 IMMA y las tecnicas GPTAQ, BCD y LA-4, que permite ejecutar el modelo completo en VRAM en tarjetas de 8 y 12 GB.

El modelo subyacente es un transformer denso de aproximadamente 27.850 millones de parametros de pesos segun los metadatos del Hub, orientado a generacion de texto conversacional y con soporte para ingles, coreano, chino y japones. Su rasgo distintivo es que deriva de una variante "uncensored", es decir, con los mecanismos de rechazo reducidos por el autor original.

Es relevante ahora porque demuestra una via practica de servir un modelo de casi 28.000 millones de parametros en GPU de consumo mediante cuantizacion especifica por arquitectura de tensor cores, algo que hasta hace poco exigia hardware de centro de datos. El repositorio ocupa 9,2 GB y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `dense` en el repo; detalles internos del backbone no disponibles) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; la nomenclatura del repo indica 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ATXQ v2 Mixed 2.25: 208 grupos calibrados con Fisher, INT8 IMMA a tasa completa, GPTAQ + BCD + LA-4; `token_embd.weight` en Q8_0 (~1,33 GiB) |
| Idiomas soportados | Ingles, coreano, chino simplificado y japones |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (codec VTQ 1.0), 8,585 GiB el archivo principal; repo de 9,2 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del transformer denso Muse-Glimmer-1.5-30B-Uncensored de OpenUncensored. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni longitud de contexto del modelo base en la documentacion proporcionada.

En cuanto al proceso de cuantizacion, XQ v4.0 genera un formato ATXQ v2 especifico por arquitectura de GPU, calibrado con 208 grupos Fisher y con las tecnicas GPTAQ, BCD y LA-4, que preservan la precision de los tensor cores INT8 (IMMA a tasa completa). La matriz de embeddings `token_embd.weight` se mantiene en Q8_0 (~1,33 GiB) y reside en RAM del host (0 GiB de VRAM) mediante acceso O(1) por fila. No hay datos sobre el entrenamiento original, dataset, tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multilingue en ingles, coreano, chino y japones.
- Razonamiento y generacion de codigo: no documentado en la model card; no disponible.
- Tool calling / function calling: no documentado; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no disponible.
- Modo "uncensored": el autor original reduce los rechazos del modelo base, lo que amplia la cobertura tematica a costa de controles de seguridad.
- Ejecucion en GPU de 8 y 12 GB con el motor CUDAXceed (Turing, Ampere, Ada, Hopper, Blackwell y Volta en modo compatible).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de texto conversacional en produccion: el modelo puede gestionar dialogos multi-turno en ingles, coreano, chino y japones con el esquema de chat conversacional declarado por el repo.
- Despliegue local en estaciones de trabajo con GPU de 8 o 12 GB: al caber en VRAM gracias al formato ATXQ 2.25, permite prototipar con un modelo de ~28.000 millones de parametros sin alquilar GPU en la nube.
- Procesamiento de contenido creativo sin filtros de moderacion: la variante "uncensored" es adecuada para investigacion sobre sesgos, red teaming y evaluacion de filtros de seguridad en entornos controlados.
- Multilingue en lenguas de Asia oriental: cubre casos de traduccion o generacion en coreano, chino y japones junto con ingles, usando un unico checkpoint.
- Investigacion en cuantizacion: sirve como caso de estudio reproducible de ATXQ v2 con calibracion Fisher y su impacto en tareas de generacion comparado con el modelo BF16 original.
- Pipeline de generacion de texto en backend propio: integrable via CUDAXceed o sus forks por arquitectura (TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed), lo que facilita fijar un build concreto por tipo de GPU.
- Evaluacion de despliegue en la nube: la model card incluye plantillas de despliegue en Vast.ai y RunPod con compuerta de hardware, utiles para benchmarking con distintas arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,585 GiB en disco para el archivo GGUF; la model card indica ejecucion completa en VRAM en GPU de 8 GB y 12 GB, con `token_embd.weight` (~1,33 GiB) en RAM del host.
- GPU recomendadas: Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, CMP 170HX, RTX 30), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada), Hopper (H100 SXM5/PCIe/NVL, H200, GH200), Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark) y Volta (V100, Titan V) en modo compatible.
- Cabe en GPU de consumo: si, en tarjetas de 8 y 12 GB del ecosistema CUDAXceed; la RTX 4090 y la RTX 3090 disponen de 24 GB, por lo que tambien son compatibles.
- Opciones de despliegue: CUDAXceed y sus forks por arquitectura (TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense, VoltaXceed-Dense) y las variantes completas MoE+Dense; el repo no indica compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se identifican modelos comparables con cuantizacion ATXQ v2 y soporte CUDAXceed en la informacion disponible, por lo que la comparativa con alternativas de la misma categoria se marca como no disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Compatibilidad |
|---|---|---|---|---|---|
| XQ-Muse-Glimmer-1.5-30B-Uncensored-ATXQ-Mixed-2.25 | 27.854.794.240 | No disponible | Apache-2.0 | GGUF v3 (ATXQ v2) | CUDAXceed |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~30B (etiqueta del nombre) | No disponible | Apache-2.0 | No disponible | No disponible |

## Limitaciones y advertencias

- Al ser una variante "uncensored", el modelo tiene controles de seguridad reducidos; no es adecuado para aplicaciones orientadas al usuario sin filtros adicionales.
- Riesgo de alucinacion y de generacion de contenido danino propio de modelos sin alineamiento: no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas: solo ingles, coreano, chino simplificado y japones; el espanol no esta listado.
- Longitud de contexto y limites de truncacion: no disponibles.
- Licencia Apache-2.0: permite uso comercial con obligaciones de atribucion y aviso de cambios; no se han documentado restricciones adicionales.
- Modelo de autor individual con 0 descargas y 0 likes en el Hub: trazabilidad y mantenimiento limitados; se recomienda validar la calidad frente al modelo base.
- Depende de un ecosistema propietario (CUDAXceed/XQ): sin compatibilidad verificada con llama.cpp, vLLM, Ollama ni TGI, lo que limita la portabilidad.
- Los requisitos de VRAM indicados por el autor no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-ATXQ-Mixed-2.25
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Herramienta de cuantizacion XQ: https://github.com/wjsghk7664/XQ
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cloud templates: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
