# draxnebula/Ajax-9B-Q2_K-GGUF

## Resumen

Ajax-9B-Q2_K-GGUF es una cuantización mixta en formato GGUF del modelo Ajax-9B, un derivado de Qwen3.5 con 9,2B de parámetros publicado por el usuario `draxnebula` a partir del repositorio GGUF de `pewdsiepie`. El paquete incluye el modelo base cuantizado (`ajax-base-Q2_K.gguf`, 4,02 GB) y el adaptador LoRA original en precisión f32 (`ajax-adapter-f32.gguf`, 346 MB), que debe cargarse de forma separada porque el adaptador no se ha fusionado en los pesos.

La operación parte del base Q8_0 de 9,79 GB y lo reduce a 4,02 GB, un 58,9 % menos, con una media de 3,49 bits por peso y un esquema de precisión mixta guiado por una importance matrix generada con llama.cpp sobre 1.024 tokens sintéticos. El modelo conserva los 442 tensores, la arquitectura, la plantilla de chat y la licencia Apache 2.0 del original, sin entrenamiento ni ajuste adicional.

Es relevante para desarrolladores que necesiten ejecutar un modelo de 9,2B en CPU o en GPU de gama media con llama.cpp, a costa de una pérdida de calidad no cuantificada: la propia model card advierte de que el razonamiento, el uso de herramientas y el contexto largo no están evaluados en esta versión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 con componentes de espacio de estados (SSM) y atención; 9,2B parámetros |
| Parámetros totales | 9,2B (recuento no verificado por el autor del release) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como máximo; el ejemplo de ejecución usa `-c 4096` |
| Tipos de cuantización | Q2_K mixta: Q2_K 47,54 %, Q3_K 22,44 %, Q4_K 18,88 %, Q5_K 11,06 %, Q8_0 0,07 %, F32 0,01 %; media de 3,49 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama.cpp`), con adaptador LoRA GGUF en F32 separado |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5 de 9,2B parámetros, una arquitectura híbrida que combina proyecciones de atención con bloques de espacio de estados: el esquema de cuantización menciona explícitamente tensores `ssm_alpha`, `ssm_beta` y `ssm_out`, además de `attn_q`, `attn_k`, `attn_v`, `attn_output` y `attn_gate`, y ocho tensores auxiliares de predicción del siguiente token. Sobre ese base se aplica un adaptador LoRA de Ajax-9B, desarrollado por `pewdsiepie`, que en este release se mantiene sin fusionar y se carga en tiempo de ejecución con `--lora`.

Este release concreto no implica entrenamiento: es una recuantización de un base ya cuantizado en Q8_0. La importance matrix se construyó con `llama-imatrix` sobre 1.024 tokens sintéticos procesados con el adaptador activo, y la cuantización se realizó con `llama-quantize` aplicando reglas por tensor (`ssm_(alpha|beta)` en Q8_0, `ssm_out` y proyecciones de atención en Q4_K, `attn_gate` en Q3_K, capa de salida en Q5_K) con tamaño de bloque 8 y `--allow-requantize`. Ocho tensores auxiliares de predicción del siguiente token carecieron de datos de calibración, y el autor no ha verificado una reconstrucción idéntica byte a byte. No se documenta composición del dataset de entrenamiento original, ni uso de RLHF/DPO.

## Capacidades

- Generación de texto en un modelo base de 9,2B parámetros derivado de Qwen3.5, con soporte de modo de razonamiento desactivable mediante la opción `--reasoning off` de llama.cpp.
- La model card menciona ajuste LoRA específico de Ajax-9B, cuya finalidad concreta no se detalla.
- Razonamiento, uso de herramientas y contexto largo: no evaluados en este release según el propio autor.
- Capacidades multilingües: no documentadas para la liberación (los idiomas aparecen como no disponibles).
- Idiomas: no disponibles.
- Visión: excluida explícitamente; el release no incluye el proyector de visión ni modelos de routing.
- Uso de herramientas y agentes: no verificados en esta cuantización; la model card afirma que el rendimiento en tool use y razonamiento queda sin evaluar.

## Casos de uso

- Inferencia local en CPU para prototipado: el archivo base de 4,02 GB con el adaptador de 346 MB cabe en equipos con 8 GB de RAM y se ejecuta con `llama-cli`, tal como prueba el autor en un CPU Windows con cinco prompts cortos.
- Despliegue en GPU de consumo: la cuantización de 3,49 bits por peso permite cargar un modelo de 9,2B en tarjetas de 8 GB de VRAM, útil para asistentes de texto en estaciones de trabajo personales.
- Chat de texto con ventana moderada: el ejemplo de ejecución fija `-c 4096`, por lo que encaja en escenarios de conversación con contexto de hasta 4K tokens sin necesidad de servidores dedicados.
- Evaluación y comparación de cuantizaciones: el paquete incluye los comandos exactos de `llama-imatrix` y `llama-quantize`, lo que permite reproducir el esquema de precisión mixta y medir la degradación respecto al Q8_0.
- Integración en pipelines de texto exclusivamente: al excluir el proyector de visión y los modelos de routing, el release solo sirve para tareas textuales; útil en sistemas que no requieren multimodalidad y buscan minimizar el tamaño del artefacto.
- Experimentación con adaptadores LoRA en GGUF: al mantener el adaptador separado, permite cargar `--lora ajax-adapter-f32.gguf` y comparar el comportamiento con y sin el adaptador sin recompilar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la evaluación se limitó a las comprobaciones de tensores de llama.cpp y a cinco prompts cortos en CPU con el adaptador cargado, y advierte explícitamente de que las puntuaciones de benchmark de otras versiones de Ajax no son aplicables a este release.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no es inferible del tamaño de los pesos; el repo ocupa 4,4 GB (base 4,02 GB + adaptador 346 MB) y la model card no publica cifras de memoria en ejecución. El tamaño de parámetros aparece marcado como no verificado, por lo que no se infiere VRAM a partir de él.
- El autor ha probado la ejecución en CPU Windows con llama.cpp y 8 hilos (`-t 8`).
- GPU recomendadas: no disponibles; el autor no publica pruebas en GPU concretas.
- Opciones de despliegue: llama.cpp (probado), con `llama-cli -m ajax-base-Q2_K.gguf --lora ajax-adapter-f32.gguf --reasoning off -c 4096 -t 8`. Otros runtimes GGUF (Ollama, TGI, vLLM) no están documentados para este release.
- Latencia y throughput estimados: no disponibles. La quantización se realizó con llama.cpp b13880.

## Comparativa con modelos similares

No disponible. La información proporcionada solo referencia el base Q8_0 del propio Ajax-9B (9,79 GB, Q8_0 frente a 4,02 GB en Q2_K mixta, con una reducción del 58,9 %) y el modelo original Qwen3.5-9B como fundación. No se incluyen datos de modelos comparables de otros autores ni resultados de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La recuantización desde Q8_0 puede reducir la calidad; el autor lo advierte explícitamente y no hay evaluación cuantitativa que la mida.
- Razonamiento, uso de herramientas y contexto largo no están evaluados en este release.
- Excluye el proyector de visión y los modelos de routing, por lo que no soporta entrada multimodal.
- Ocho tensores auxiliares de predicción del siguiente token no recibieron datos de calibración, y no se ha verificado una reconstrucción idéntica byte a byte.
- El adaptador LoRA no está fusionado: es obligatorio descargar ambos archivos en la misma carpeta y cargarlo con `--lora`; sin él, el base no equivale al modelo Ajax-9B correctamente configurado.
- El recuento de parámetros está marcado como no verificado por la plataforma.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0 declarada para el release, pero la propia model card pide verificar el archivo `LICENSE` y las obligaciones derivadas del modelo original Qwen3.5 y del adaptador de `pewdsiepie`.
- No se documentan sesgos conocidos; el riesgo de alucinación de un modelo de 9,2B cuantizado a 3,49 bits por peso no está cuantificado.
- El modelo es de generación de texto y su uso en producción sin benchmarks propios de la cuantización debe tratarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/draxnebula/Ajax-9B-Q2_K-GGUF
- Modelo base GGUF: https://huggingface.co/pewdsiepie/Ajax-9B-GGUF
- Base Q8_0 citado y adaptador: https://huggingface.co/pewdsiepie/Ajax-9B-GGUF/tree/11aa338d9eee68beb3c8aa04e8d6f9846c411548
- Modelo Ajax-9B: https://huggingface.co/pewdsiepie/Ajax-9B
- Modelo fundacional Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b13880: https://github.com/ggml-org/llama.cpp/releases/tag/b13880
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Archivo de pesos base: https://huggingface.co/draxnebula/Ajax-9B-Q2_K-GGUF/resolve/main/ajax-base-Q2_K.gguf?download=true
- Adaptador LoRA: https://huggingface.co/draxnebula/Ajax-9B-Q2_K-GGUF/resolve/main/ajax-adapter-f32.gguf?download=true
