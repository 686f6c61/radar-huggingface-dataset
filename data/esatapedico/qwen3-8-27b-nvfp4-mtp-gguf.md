# esatapedico/Qwen3.8-27B-NVFP4-MTP-GGUF

## Resumen

Qwen3.8-27B-NVFP4-MTP-GGUF es una familia de nueve conversiones a formato GGUF del modelo Qwen3.8-27B, un modelo denso de 27.000 millones de parametros con capacidad nativa de vision y lenguaje, desarrollado originalmente por el equipo Qwen y cuantizado a NVFP4 por Unsloth. Esta publicacion, mantenida por el usuario esatapedico, adapta ese checkpoint a llama.cpp para su uso en GPUs Blackwell (sm_120), preservando la densidad nativa de NVFP4 en el backbone y ofreciendo una escalera de precision para las cabezas que mas afectan a la calidad de salida.

El modelo emplea una arquitectura hibrida de Gated DeltaNet y Gated Attention, con una longitud de contexto nativa de 262.144 tokens y una cabeza de decodificacion especulativa MTP (multi-token prediction) integrada en cada uno de los ficheros, de modo que no se necesita un drafter separado. La familia incluye desde una variante `ORIG` que preserva el esquema del checkpoint fuente hasta siete niveles compactos que comparten un backbone NVFP4 identico byte a byte, y un nivel `HIGHEST` que recupera Q8_0 en atencion y capas MLP tardias.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de 27B con contexto de 256K en configuraciones de consumer GPU relativamente modestas (el autor lo valida en un sistema de doble GPU Blackwell de 16 GB), algo que las cuantizaciones tradicionales de 4 bits no logran con la misma fidelidad en hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated DeltaNet + Gated Attention, con cabeza MTP de decodificacion especulativa |
| Parametros totales | 460.730.096 (dato reportado en safetensors; el modelo se denomina comercialmente 27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (backbone), BF16, Q8_0, Q6_K, Q5_0, Q4_K, Q3_K, Q2_K, IQ4_XS, F32 (normas y escalas) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (nueve ficheros) mas proyector de vision `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 64 capas que combina capas de Gated DeltaNet (atencion lineal con estado recurrente) y capas de Gated Attention clasica, un diseno hibrido orientado a mantener eficiencia en contextos muy largos sin renunciar a la calidad de atencion completa. Incorpora una cabeza MTP (multi-token prediction) que actua como drafter interno para decodificacion especulativa, eliminando la necesidad de un modelo borrador externo. El contexto nativo alcanza los 262.144 tokens.

La conversion a GGUF preserva el esquema NVFP4 del checkpoint fuente de Unsloth. En la variante `ORIG`, las capas MLP de las capas 0-55 mantienen NVFP4 nativo (168 tensores, 8,42 GB) mientras que la atencion y embeddings se dequantizan a BF16 (338 tensores, 24,69 GB) porque GGML no dispone de tipo tensorial F8. Las siete variantes compactas comparten un backbone NVFP4 de 448 tensores identico byte a byte (13,69 GB) que cubre atencion y MLP de las 64 capas, diferenciandose unicamente en los 10 tensores de cabeza (LM head, token embedding y bloque MTP). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO aplicadas al modelo original.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventanas de hasta 262.144 tokens.
- Vision nativa: procesamiento de imagenes y video mediante el proyector `mmproj-BF16.gguf` (931 MB), byte a byte identico al del repositorio oficial de Unsloth.
- Decodificacion especulativa integrada mediante la cabeza MTP presente en los nueve ficheros, sin drafter externo.
- Soporte multilingue (ingles y otros idiomas, segun la etiqueta `multilingual`).
- Capacidad de ejecucion en llama.cpp con todas las optimizaciones de este runtime.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Analisis de documentos largos con imagenes intercaladas: el contexto de 262.144 tokens permite ingerir informes completos, contratos o articulos cientificos con figuras y tablas, manteniendo coherencia entre el texto y las imagenes a lo largo de toda la ventana.
- Transcripcion y descripcion de video: al ser un VLM nativo con soporte de video, puede resumir secuencias, extraer eventos temporales o generar subtitulos descriptivos en pipelines de postproduccion.
- Asistencia tecnica sobre manuales extensos: la combinacion de contexto largo y vision permite responder preguntas sobre diagramas de arquitectura, esquemas electricos o capturas de pantalla de errores dentro de una misma conversacion.
- Procesamiento por lotes en GPUs Blackwell de consumo: las variantes `VERY-LOW` (14,86 GB) y `COMPACT-LOW` (15,16 GB) caben en GPUs de 16 GB y permiten desplegar el modelo en estaciones de trabajo sin hardware de datacenter.
- Decodificacion de alta velocidad en produccion: la cabeza MTP integrada acelera la generacion sin necesidad de gestionar un modelo drafter separado, simplificando el despliegue en llama.cpp.
- Evaluacion comparativa de cuantizaciones: la escalera de nueve niveles con backbone identico permite medir el impacto aislado de la precision de las cabezas (LM head, embeddings, MTP) sobre la calidad de salida, util para investigacion en cuantizacion.
- Prototipado multimodal en local: desarrolladores que necesitan validar flujos de vision-lenguaje sin coste de API pueden ejecutar la variante `MEDIUM` (16,38 GB) o `HIGHEST` (23,19 GB) segun su VRAM disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 14,86 GB (`VERY-LOW`) hasta 33,13 GB (`ORIG`); el proyector de vision anade 931 MB.
- GPUs recomendadas: Blackwell sm_120 (RTX 50xx, B100/B200) por el soporte nativo de NVFP4; el autor valida el funcionamiento en un sistema de doble GPU Blackwell de 16 GB.
- Cabe en consumer GPU: si, las variantes `VERY-LOW` a `COMPACT-LOW` en GPUs de 16 GB; `MEDIUM` a `HIGH` en 24 GB; `VERY-HIGH` y `HIGHEST` en 24-32 GB; `ORIG` requiere 40 GB o mas.
- Opciones de despliegue: llama.cpp (runtime de referencia, con soporte `--mmproj` para vision); no se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-NVFP4-MTP-GGUF (esta ficha) | 27B (denso) | 262.144 | Si (imagen y video) | Apache 2.0 | GGUF NVFP4 |
| unsloth/Qwen3.8-27B-NVFP4 | 27B (denso) | 262.144 | Si | Apache 2.0 | Safetensors NVFP4 |
| unsloth/Qwen3.8-27B-GGUF | 27B (denso) | 262.144 | Si | Apache 2.0 | GGUF estandar (Q4_K, Q8_0, etc.) |
| esatapedico/Qwen3.8-27B-NVFP4-BUDGET-GGUF | 27B (denso) | no disponible | Si | Apache 2.0 | GGUF NVFP4 sin MTP |

La diferencia principal frente a las conversiones GGUF convencionales es el uso de NVFP4 en el backbone, que ofrece mayor densidad que Q4_K_M con mejor fidelidad numerica en hardware Blackwell, ademas de la cabeza MTP integrada para decodificacion especulativa.

## Limitaciones y advertencias

- El dato de parametros totales reportado en safetensors (460.730.096) es incoherente con la denominacion 27B del modelo; conviene verificar el checkpoint antes de dimensionar infraestructura.
- La cuantizacion NVFP4 solo es eficiente en GPUs Blackwell (sm_120); en arquitecturas anteriores el rendimiento puede degradarse o requerir dequantizacion.
- Las variantes compactas comparten backbone, pero difieren en las cabezas; la calidad de salida varia significativamente entre `VERY-LOW` y `MID-HIGH`, por lo que no son intercambiables en produccion sin evaluacion previa.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El soporte de idiomas se limita a ingles y multilingue generico; no se garantiza calidad uniforme en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen puede tener terminos adicionales que conviene revisar.
- El autor advierte explicitamente de que las cifras de rendimiento en su setup de doble GPU de 16 GB no deben tomarse como referencia sin validacion propia.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agenticos sin capas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esatapedico/Qwen3.8-27B-NVFP4-MTP-GGUF
- Modelo base (Unsloth NVFP4): https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4
- GGUF oficial de Unsloth (proyector de vision): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Variante BUDGET para 16 GB: https://huggingface.co/esatapedico/Qwen3.8-27B-NVFP4-BUDGET-GGUF
- Sitio del autor: https://www.esatapedico.com
