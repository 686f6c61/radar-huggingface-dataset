# kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF

## Resumen

Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF es una cuantización GGUF del checkpoint Preview de Agnes-3.0-Flash, publicado por el usuario kingjones777. El modelo base, desarrollado por Agnes-AI, es un modelo denso de 33.000 millones de parámetros con arquitectura híbrida de atención global y gated-delta-rule, ventana de contexto de 262.144 tokens y capacidad multimodal de texto e imagen. Esta versión concreta está optimizada para hardware AMD, en particular el Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), mediante cuantizaciones ROCmFP4 y ROCmFPX.

La relevancia de esta ficha radica en que es la primera build ROCmFP4/Strix Halo publicada de Agnes-3.0-Flash, e incorpora un cabezal MTP (multi-token prediction) integrado en cada archivo GGUF para habilitar decodificación especulativa sin necesidad de un archivo borrador separado. Se ofrecen cuatro niveles de cuantización que equilibran velocidad de generación y calidad, con métricas medidas en el propio hardware objetivo.

Es importante señalar que se trata del checkpoint Preview: Agnes AI indica que su modelo de producción/API, con contexto de 1M, es un checkpoint distinto, por lo que los benchmarks publicados para ese modelo no son aplicables a estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: atención global + gated-delta-rule, con rama FFN paralela plegada a MLP estándar `qwen35` |
| Parametros totales | 33B (denso, según la model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (modelo base); configuración de ejemplo con `--context 65536` |
| Tipos de cuantizacion | ROCmFP4 (Q4_0, tiers STRIX_LEAN y COHERENT) y ROCmFPX (Q8_0, tiers estándar y AGENT); también build de imatrix disponible en repositorio aparte |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de visión incluido y cabezal MTP integrado |

## Arquitectura y entrenamiento

El modelo base Agnes-3.0-Flash emplea una arquitectura híbrida que combina atención global con capas de gated-delta-rule, una variante de atención lineal que reduce el coste computacional en secuencias largas. La rama FFN paralela del modelo original se ha plegado de forma exacta (verificada bit a bit) en un MLP estándar `qwen35`, lo que permite cargar los pesos en llama.cpp sin parches específicos de Agnes. El modelo es multimodal, con un proyector de visión incluido en los archivos GGUF.

El proceso de cuantización documentado incluye la conversión a BF16 con la capa MTP y la cuantización del tronco mediante `llama-quantize --output-tensor-type q6_K` con el tipo de salida Q4_0_ROCMFP4_STRIX_LEAN. Cada archivo GGUF incorpora el bloque MTP dentro del propio archivo, lo que añade entre 258 y 270 MiB a un archivo de 4 bits, frente a los 1,91 GiB del archivo de cabezal separado que sustituye. También se publica un sidecar `mtp-Agnes-3.0-Flash-Preview-Q8_0.gguf` para configuraciones que cargan el borrador con `--mtp-model`. No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento, con soporte de modo de pensamiento (configurable con `--think off`).
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`), con proyector de visión incluido.
- Generación de código, con rendimiento medido de 29,2 tok/s de media en generación de código.
- Soporte de tool calling / function calling: se registran 7/7 llamadas correctas tanto con `tool_choice` en modo required como en modo auto.
- Decodificación especulativa mediante cabezal MTP integrado (`--spec-type draft-mtp`), con 1086/1514 tokens borrador aceptados en las pruebas.
- Soporte de agentes y razonamiento multi-paso (etiqueta de tier AGENT en la cuantización Q8_0).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo AMD Strix Halo: el modelo está optimizado para el Ryzen AI Max+ 395 con 128 GB de memoria unificada, alcanzando 423 tok/s de procesamiento de prompt y 21,5 tok/s de generación, lo que permite ejecutar un modelo de 33B en local sin GPU discreta.
- Asistentes de código en local: con 29,2 tok/s de media en generación de código y soporte de tool calling verificado (7/7), es adecuado para autocompletado y generación de funciones en entornos de desarrollo sin conexión a la nube.
- Agentes autónomos con múltiples pasos: la cuantización Q8_0-ROCmFPX-AGENT ofrece 96,73 % de coincidencia top-1 con BF16 y un KLD de 0,0074, lo que la hace apta para pipelines de agentes donde la fidelidad al modelo original es crítica.
- Procesamiento de documentos largos: la ventana de contexto de 262.144 tokens del modelo base permite analizar contratos, informes o bases de código extensas en una sola pasada, con la configuración de ejemplo de 65.536 tokens como compromiso de memoria.
- Análisis de imágenes con descripción textual: el proyector de visión incluido permite tareas de image-text-to-text como descripción de capturas, extracción de información de documentos escaneados o asistencia visual.
- Servidor de inferencia compatible con API de endpoints: el repositorio está marcado como `endpoints_compatible` y se despliega con `llama-server` o Super ROC, facilitando la integración en aplicaciones existentes mediante API HTTP.
- Evaluación comparativa de cuantizaciones: los cuatro tiers publicados con métricas de KLD, perplejidad y velocidad permiten a investigadores seleccionar el punto de equilibrio calidad/velocidad adecuado para su caso.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, una petición a la vez, temperatura 0, caché de prompt en frío:

| Medición | Resultado |
|---|---|
| Procesamiento de prompt (1566 tokens) | 423,0 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 21,5 tok/s |
| Generación de código, 6 prompts, media (rango) | 29,2 tok/s (23,4-32,0) |
| Tokens borrador aceptados | 1086/1514 |
| Tool calls correctas, required / auto | 7/7 / 7/7 |

Comparativa de cuantizaciones (decode tokens/s tras prompt de ~7,1K tokens, cabezal MTP integrado, `--spec-draft-n-max 4`):

| Archivo | Tamaño | BPW | KLD vs BF16 | Top-1 igual | PPL (× BF16) | TG MTP ROCm | TG MTP Vulkan |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q4_0-ROCmFP4-STRIX_LEAN | 16,82 GiB | 4,42 | 0,0438 ± 0,0010 | 91,29 % | 6,4877 (×1,0250) | 26,64 | 27,31 |
| Q4_0-ROCmFP4-COHERENT | 17,77 GiB | 4,67 | 0,0385 ± 0,0009 | 91,39 % | 6,4290 (×1,0157) | 24,76 | 23,51 |
| Q8_0-ROCmFPX-AGENT | 31,91 GiB | 8,39 | 0,0074 ± 0,0007 | 96,73 % | 6,3014 (×0,9955) | 16,97 | 14,97 |
| Q8_0-ROCmFPX | 31,46 GiB | 8,27 | 0,0108 ± 0,0008 | 96,04 % | 6,3176 (×0,9981) | 16,42 | 16,17 |
| BF16 referencia | 60,85 GiB | 16 | 0 | 100 % | 6,3296 ± 0,0762 | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card advierte explícitamente de que los benchmarks publicados para el modelo de producción/API de Agnes AI no aplican a estos pesos Preview.

## Requisitos de hardware

- VRAM/memoria unificada estimada: entre 16,82 GiB (Q4_0 STRIX_LEAN) y 31,91 GiB (Q8_0 AGENT) para los pesos; el BF16 de referencia ocupa 60,85 GiB.
- Hardware objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada, con ROCm 7.2.4.
- Compatibilidad con GPU discreta: no se han publicado mediciones en A100, H100 ni RTX 4090; el repositorio está orientado a AMD Strix Halo.
- Cabe en GPU de consumo: sí, los tiers de 4 bits (16,82-17,77 GiB) caben en GPUs con 24 GB de VRAM; los tiers de 8 bits (31,46-31,91 GiB) requieren 32 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server` con parche para caché de prompt con MTP activo), Super ROC (https://github.com/kingjones30/superroc), y backend Vulkan como alternativa a ROCm.
- Latencia y throughput: 423,0 tok/s de prompt processing y 21,5-29,2 tok/s de generación en el hardware objetivo; en Vulkan el decode alcanza 27,31 tok/s con el tier STRIX_LEAN.
- Memoria adicional: el cabezal MTP integrado añade 258-270 MiB a los archivos de 4 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.0-Flash Preview (este, GGUF ROCmFP4) | 33B denso | 262.144 | Sí (texto+imagen) | Apache 2.0 | Hugging Face, cuantizado para AMD |
| Agnes-3.0-Flash (base BF16) | 33B denso | 262.144 | Sí | Apache 2.0 | Hugging Face (Agnes-AI) |
| Agnes-3.0-Flash Preview imatrix GGUF | 33B denso | 262.144 | Sí | Apache 2.0 | Hugging Face (kingjones777), tiers 4 bits con imatrix |

No se dispone en la información proporcionada de comparativas con modelos de otras familias (por ejemplo, Qwen, Llama o Mistral) del mismo tamaño. El repositorio menciona la arquitectura `qwen35` como referencia técnica del MLP plegado, pero no ofrece datos comparativos de rendimiento frente a esos modelos.

## Limitaciones y advertencias

- Es el checkpoint Preview: Agnes AI declara que el modelo de producción/API (1M de contexto) es un checkpoint distinto y que sus benchmarks no aplican a estos pesos.
- No hay medición de calidad registrada para el sidecar `mtp-Agnes-3.0-Flash-Preview-Q8_0.gguf` en el momento de la publicación.
- Los tiers de 4 bits presentan una degradación medible: KLD de 0,0385-0,0438 frente a BF16 y coincidencia top-1 del 91,29-91,39 %; la perplejidad aumenta entre un 1,57 % y un 2,50 %.
- La caché de prompt con MTP activado requiere un parche específico de `llama-server` incluido en `recipe/patches/`; sin él, no se reutiliza nada mientras el cabezal está cargado.
- El rendimiento medido corresponde exclusivamente a AMD Ryzen AI Max+ 395 con ROCm 7.2.4; no hay datos para otras GPU ni para CUDA.
- La cuantización ROCmFP4/ROCmFPX es específica de AMD; su uso en otras plataformas no está verificado.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un checkpoint Preview conviene validar la calidad antes de desplegarlo en producción.
- El tamaño del repositorio (109,3 GB) incluye todos los tiers y archivos auxiliares; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Flash
- Build con imatrix: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF
- Super ROC (servidor de inferencia): https://github.com/kingjones30/superroc
