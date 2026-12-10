# florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt

## Resumen

DeepSeek-V4.1-Flash-1017-STQ-Basalt es un empaquetado comunitario cuantizado del modelo DeepSeek-V4.1-Flash-1017, publicado por el usuario florian862-art en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos a formatos de baja precisión optimizados para el motor de inferencia Basalt (CUDA para NVIDIA Blackwell y extensiones AVX2/AVX-512 en CPU). El paquete redistribuye los expertos enrutados del modelo original en un formato de cuantización trellis denominado STQ `PAIR1` v8, desarrollado por Theinruj Toranavikrai (beamivalice), combinado con el backbone de alta precisión Unsloth Dynamic V3.1.

El modelo base es un transformer de tipo mezcla de expertos (MoE) multimodal, con 40 capas, 384 expertos enrutados por capa y una ventana de contexto nativa de 1 millón de tokens, además de capacidades de visión y un mecanismo de decodificación especulativa llamado DSpark. Este empaquetado concreto se distribuye en dos variantes: una orientada a velocidad y consumo reducido de RAM (1,75 bpw en todas las capas) y otra híbrida orientada a calidad y razonamiento recurrente (capas superiores a 2,7 bpw).

La relevancia de esta ficha radica en que ilustra el ecosistema de cuantización comunitaria que rodea a los modelos abiertos de gran tamaño: permite ejecutar un modelo multimodal de escala muy grande en configuraciones de 128-192 GiB de RAM combinando GPU y CPU, a costa de depender de una build específica del motor (PR #1793 de Basalt) y de una licencia MIT heredada del modelo base. El repositorio ocupa 572,1 GB e incluye los dos packs `.basalt` con sus artefactos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (40 capas, 384 expertos enrutados por capa, vision + DSpark) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | STQ `PAIR1` v8 (trellis, expertos enrutados); Q8_0 (atencion, expertos compartidos, embeddings); Q6_K (cabeza de salida); Q5_K (tabla Engram); F32 (normas, routers, sinks); BF16 (proyector de vision); Q8_0 (DSpark drafter) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (packs binarios propios del motor Basalt) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer de mezcla de expertos con 40 capas y 384 expertos enrutados por capa. Incorpora un mecanismo de razonamiento recurrente por bucles: las capas 24 a 35 forman un "Loop Core" de 12 capas que se ejecuta varias veces por token antes de pasar a una "Coda / Readout" de 4 capas (36-39). Esta estructura hace que los errores de cuantización en las capas superiores se amplifiquen a través de las pasadas sucesivas, lo que motiva el diseño híbrido del pack FullLoopCoda. El modelo incluye además visión (proyector BF16) y un borrador de decodificación especulativa DSpark.

Este empaquetado no entrena pesos nuevos: reempaqueta los expertos enrutados del modelo original en el formato STQ `PAIR1` v8 (trellis) sin recuantizar ningún tensor, manteniendo el backbone no-experto en precisión Unsloth Dynamic V3.1. Los 15.360 expertos enrutados por pack se reordenan en orden canónico de router BF16 (0..383), con verificación de `router_min_cos = 0.9999995` y `router_max_bias_abs = 0.0`. El pack incluye el tokenizador, el proyector de visión BF16 y el drafter especulativo DSpark en Q8_0. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multilingüe en inglés y chino.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con proyector de visión incluido en el pack.
- Razonamiento recurrente por bucles (`T=2`, `T=3`), con una arquitectura Loop Core + Coda específicamente sensible a la cuantización de las capas superiores.
- Decodificación especulativa mediante el drafter DSpark (Q8_0), que acelera el throughput en el motor Basalt.
- Contexto largo nativo de 1 millón de tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- No se dispone de información sobre soporte de tool calling, function calling o razonamiento agéntico multi-paso en la información proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: con 1M de tokens de contexto nativo, el modelo puede ingerir informes, expedientes o bases de código completas en una sola pasada sin fragmentación, lo que resulta adecuado para tareas de resumen y extracción sobre corpus largos.
- Análisis de imágenes con descripción textual: el pipeline `image-text-to-text` y el proyector de visión BF16 permiten tareas de captioning, VQA o extracción de información de capturas y diagramas, siempre que el motor Basalt soporte la ruta multimodal.
- Razonamiento iterativo con bucles: el pack FullLoopCoda está optimizado para ejecuciones con `T=2` y `T=3`, útil en escenarios donde se requiere refinamiento sucesivo de la respuesta (por ejemplo, verificación de soluciones o cadenas de razonamiento largas) manteniendo estabilidad.
- Despliegue en estaciones de trabajo con 128-192 GiB de RAM: el pack de 1,75 bpw ocupa 121,0 GiB activos sin spill, lo que permite ejecutar el modelo en un equipo con dos GPU consumer de 16 GiB y RAM DDR5 abundante, sin necesidad de clúster.
- Generación de código y texto técnico en inglés y chino: el modelo base está orientado a这两个 idiomas y el pack mantiene la cabeza de salida en Q6_K, por lo que es viable para asistentes de programación en esos idiomas.
- Investigación en cuantización: el repositorio documenta métricas de KLD-100, PPL y acuerdo Top-1 frente a referencias BF16, lo que lo convierte en un material útil para estudiar el impacto de distintas asignaciones de bits por capa en modelos MoE.
- Prototipado de inferencia híbrida GPU+CPU: la configuración `--gpu-mode split` con reparto de expertos entre VRAM y RAM permite validar arquitecturas de serving mixtas antes de invertir en hardware dedicado.

## Benchmarks y rendimiento

Los datos proceden de la model card y se midieron en `2× RTX 5070 Ti 16 GiB` + `Intel Core Ultra 7 270K Plus` + `192 GiB DDR5`, con Basalt `r19-stq` y DSpark activado. KLD-100 se midió con `basalt-bench --kld 100` (T=1, 100 chunks de WikiText-2, 25.500 filas puntuadas) contra la referencia BF16 con PPL 2,7314.

| Metrica | UD-IQ2_XXS (ref.) | STQ-1.75bpw-Q8Trunk | STQ-FullLoopCoda |
|---|---:|---:|---:|
| RAM+VRAM activa | 161,4 GiB | 121,0 GiB | 145,6 GiB |
| Disco (incl. Engram Q5_K) | 292 GiB | 254,09 GiB | 278,73 GiB |
| bpw medio de expertos | ~2,65 | 1,750 | 2,139 |
| KLD-100 media | 0,2408 | 0,21532 | 0,15183 |
| KLD-100 p99 | 2,53 | 2,5906 | 1,7908 |
| PPL (±SE) | no disponible | 2,8691 ± 0,0364 | 2,7332 ± 0,0343 |
| Same Top-1 | 85,50% | 86,23% | 88,56% |
| pp16384 | 1.875 t/s | 1.979 t/s | 1.563-1.588 t/s |
| tg struct / conv / prose | 93 / 56,5 / 54,6 t/s | 134,9 / 59,8-62,1 / 59,7-60,2 t/s | 111,2 / 56,7 / 51,4-52,5 t/s |
| Looped T=2 | 43,2 t/s | 48,6 t/s (LCB30: 21/30) | 42,8 t/s (LCB30: 20/30, TAIL 2,18%) |

## Requisitos de hardware

- VRAM/RAM activa: 121,0 GiB para el pack de 1,75 bpw y 145,6 GiB para FullLoopCoda, sin spill en el sistema de referencia (192 GiB DDR5).
- Configuración mínima probada: 2× RTX 5070 Ti de 16 GiB con reparto `--gpu-mode split` y `--split-peer-fetch 8`, más 192 GiB de RAM del sistema.
- Configuración alternativa para FullLoopCoda: 128 GiB de RAM más 2× 32 GiB de VRAM.
- GPU recomendadas: el motor Basalt requiere CUDA para NVIDIA Blackwell; la referencia usa RTX 5070 Ti. No se dispone de datos para A100, H100 u otras GPU en la información proporcionada.
- No cabe en una única GPU consumer de 16 GiB; requiere reparto entre varias GPU y RAM del sistema.
- Opciones de despliegue: exclusivamente el motor Basalt compilado desde el PR #1793 (o una release posterior de jesdga95/basalt una vez fusionado). Las builds estándar de Basalt no pueden cargar estos ficheros. Los packs Sushi de beamster son la alternativa para Apple Silicon/macOS mediante beamivalice/sushi.
- Throughput medido: hasta 1.979 t/s en pp16384 y 134,9 t/s en tg struct con el pack de 1,75 bpw; 48,6 t/s en modo bucle T=2. El tiempo de carga del pack de 1,75 bpw es de aproximadamente 32 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (original) | 40 capas, 384 expertos/capa | 1M | safetensors/BF16 (no confirmado) | no disponible | Hugging Face |
| UD-IQ2_XXS (Unsloth Dynamic V3.1) | mismo modelo base | 1M | GGUF/llama.cpp | no disponible | Hugging Face |
| STQ-1.75bpw-Q8Trunk (este repo) | mismo modelo base | 1M | `.basalt` v2 | MIT | Hugging Face |
| STQ-FullLoopCoda (este repo) | mismo modelo base | 1M | `.basalt` v2 | MIT | Hugging Face |
| Sushi-STQ-1.75bpw / 2.7bpw (beamster) | mismo modelo base | 1M | formato Sushi | no disponible | Hugging Face |

La comparación relevante es entre los distintos empaquetados del mismo modelo base: el pack de 1,75 bpw reduce el consumo activo un 25% frente a UD-IQ2_XXS (121,0 frente a 161,4 GiB) y mejora el KLD-100 un 10,6%, mientras que FullLoopCoda se acerca a la calidad BF16 (PPL 2,7332 frente a 2,7314) a costa de 24,6 GiB adicionales de memoria activa.

## Limitaciones y advertencias

- Compatibilidad estricta: los packs solo cargan con Basalt compilado desde el PR #1793. Una build estándar fallará al leer los ficheros.
- Dependencia de un ecosistema comunitario pequeño: el motor Basalt y el formato STQ `PAIR1` no son estándar y su soporte a largo plazo no está garantizado.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano ni de otras lenguas.
- El pack FullLoopCoda documenta un `TAIL 2,18%` en modo bucle T=3, lo que indica cierta degradación residual en las colas de la distribución.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.
- La licencia MIT se hereda del modelo base según los metadatos, pero conviene verificar las condiciones del modelo original DeepSeek-V4.1-Flash-1017 antes de un uso comercial, ya que la model card no detalla restricciones adicionales.
- El repositorio ocupa 572,1 GB, lo que exige espacio de almacenamiento considerable incluso para descargar una sola variante.
- Solo 1 like y 36.191 descargas en el momento de la consulta: es un artefacto de comunidad sin validación independiente más allá de las métricas aportadas por el autor.
- No se dispone de información sobre parches de seguridad, actualizaciones previstas ni soporte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Packs Sushi de referencia (beamster): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Packs Sushi de referencia (beamster, 2.7bpw): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Pack Basalt de jesdga: https://huggingface.co/jesdga/DeepSeek-V4.1-Flash-1017-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- PR #1793 de Basalt: https://github.com/jesdga95/basalt/pull/1793
- Repositorio Sushi: https://github.com/beamivalice/sushi
- Perfil de beamster en Hugging Face: https://huggingface.co/beamster
- Perfil de giveen (referencia BF16 PPL): https://github.com/giveen
