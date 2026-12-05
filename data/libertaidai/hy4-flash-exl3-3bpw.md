# LibertAIDAI/Hy4-flash-EXL3-3bpw

## Resumen

Hy4-flash EXL3 3 bpw es una cuantización de 3 bits por peso (bpw) del modelo base tencent/Hy4-flash, publicada por el usuario LibertAIDAI. El modelo base es un transformer disperso de tipo Mixture of Experts (MoE) con 220 000 millones de parámetros totales y 12 000 millones activos, desarrollado por Tencent, que combina atención MLA híbrida dispersa/deslizante, LatentMoE, iHC y un mecanismo denominado Engram con 63 500 millones de parámetros. Esta versión cuantizada reduce el peso de los expertos enrutados a 3 bpw manteniendo el resto de tensores en BF16.

El objetivo de esta publicación es hacer desplegable un modelo de 220B en hardware de gama alta pero no masivo: el trunk (la parte que debe residir en GPU) ocupa 67,57 GiB, lo que permite cargarlo en una sola tarjeta de 96 GB o de 128 GB. Las tablas Engram (118 GiB en total) se mantienen sin cuantizar en el repositorio y se leen por filas desde disco en tiempo de ejecución, por lo que no necesitan estar residentes en VRAM.

Es relevante ahora porque demuestra una estrategia de cuantización selectiva: solo se comprimen los módulos de expertos (62 976 módulos, codebook `mul1`) y se preserva byte a byte el resto de tensores, incluidas las proyecciones de atención, el experto compartido, el router y las tablas Engram. El modelo es solo texto: la torre de visión y los tensores DFly2 se incluyen en el checkpoint pero el runtime actual no los conecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención MLA híbrida (dispersa/deslizante), LatentMoE, iHC y Engram; 42 capas |
| Parametros totales | 220 000 millones (99 724 269 478 según safetensors del artefacto cuantizado) |
| Parametros activos | 12 000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3 bpw para expertos enrutados (`mul1`, 62 976 módulos); BF16 para el resto de tensores; variantes disponibles a 2.5, 3.0, 3.5 y 4.0 bpw |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (derivada de Apache-2.0, con términos MaaS en la sección 10) |
| Formato de pesos | safetensors (EXL3, 23 shards; 185,77 GiB) |

## Arquitectura y entrenamiento

El modelo base Hy4-flash es un transformer de 42 capas con arquitectura MoE dispersa: 220B parámetros totales y 12B activos por token. Incorpora atención MLA híbrida que combina atención dispersa con ventana deslizante, un compresor de índice (indexer) para seleccionar tokens relevantes, proyecciones LatentMoE, componentes iHC y un mecanismo Engram con 63 500 millones de parámetros distribuidos en cuatro tablas de embedding de 164-165 millones de filas por 96 dimensiones. Los expertos enrutados son 41 por capa, cada uno con proyecciones gate/up/down de 512 dimensiones.

Esta publicación no entrena el modelo: es una cuantización del checkpoint tencent/Hy4-flash. La innovación técnica está en la estrategia de compresión selectiva. Los 62 976 módulos de expertos se almacenan en EXL3 3 bpw con formato `trellis` I16 más escalas `suh`/`svh` F16 y marcador `mul1`, sin dejar tensores `.weight` residuales. Todo lo demás (atención, indexer comprimido, experto compartido, proyecciones LatentMoE, router, capa densa 0, iHC, proyecciones Engram y las cuatro tablas Engram) se mantiene en BF16 y es byte-idéntico al checkpoint base. Las tablas Engram se leen por filas desde disco en tiempo de ejecución mediante streaming, de modo que sus 118 GiB no consumen VRAM. El autor verificó una porción de 3 capas (capas 0-2, incluida la tabla Engram de 31,7 GB de la capa 1): correlación 0,999910 y 92 % de acuerdo en argmax frente a la misma porción en BF16.

## Capacidades

- Generación de texto en inglés y chino; el modelo es solo texto en este build (la torre de visión se incluye pero no está conectada).
- Modo de razonamiento con esfuerzo configurable: la plantilla de chat acepta `reasoning_effort="no_think"` para respuestas directas o el modo de pensamiento de alto esfuerzo por defecto, con etiquetas think.
- Razonamiento multi-paso y cadenas de pensamiento extensas, apoyado en el modo de pensamiento del modelo base.
- Capacidades de código y matemáticas heredadas del modelo base (no se documentan benchmarks específicos en esta publicación).
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.
- Soporte de agentes: no documentado explícitamente en la información disponible.
- Plantilla de chat Jinja incluida (`chat_template.jinja`) con tokens especiales `hy_start`, `hy_middle` y `hy_end`.
- Multilingüismo limitado a inglés y chino según los metadatos del modelo.

## Casos de uso

- Despliegue de un modelo de 220B en una sola GPU de 96 GB: el trunk de 67,57 GiB cabe en una tarjeta de 96 GB, lo que permite servir un MoE de gran escala sin clúster multi-GPU; adecuado para equipos con una A100 80GB (ajustado) o H100 96GB.
- Inferencia en estación de trabajo con GB10 de 128 GB: el autor indica que una GB10 de 128 GB es cómoda para este build, lo que habilita prototipado local de un modelo de 220B con las tablas Engram en SSD.
- Razonamiento y análisis en inglés y chino: el modelo soporta ambos idiomas y su modo de pensamiento de alto esfuerzo encaja en tareas de análisis documental, resumen y respuesta razonada en esos dos idiomas.
- Servicio con caché paginada: el script `run_smoke.py` incluido demuestra prefill con caché paginada y decodificación greedy, patrón reutilizable para servir conversaciones multi-turno con exllamav3.
- Evaluación comparativa de cuantización: al existir builds a 2.5, 3.0, 3.5 y 4.0 bpw con el mismo trunk en BF16, sirve para medir la degradación de calidad por bpw en un MoE de 220B en tareas de texto.
- Investigación sobre arquitecturas MoE con Engram: el checkpoint permite estudiar el comportamiento de las tablas Engram con streaming desde disco sin necesidad de cuantizarlas, al conservarse en BF16.
- Despliegue en dos GPU con layer split: en configuraciones de 2×96 GB se puede repartir por capas usando `-gs` de exllamav3, útil para servir el modelo con mayor margen de KV.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reclama ningún benchmark de throughput ni de calidad en esta publicación. La única verificación publicada es la de una porción de 3 capas frente a BF16: correlación 0,999910 y 92 % de acuerdo en argmax.

## Requisitos de hardware

- VRAM para inferencia: el trunk debe caber en GPU. Para este build de 3 bpw, 67,57 GiB de trunk más el presupuesto de KV; el total del repositorio es 185,77 GiB pero las tablas Engram (118 GiB) se leen por filas desde disco.
- GPU recomendadas: una tarjeta de 96 GB (H100 96GB, o A100 80GB con margen muy ajustado) para este build; una GB10 de 128 GB resulta cómoda; dos GPU de 96 GB con layer split para mayor holgura de KV.
- Cabe en consumer GPU: no. El trunk de 67,57 GiB excede la VRAM de cualquier GPU de consumo actual (máximo 24-32 GB); se requiere hardware de centro de datos o GB10.
- Opciones de despliegue: exllamav3, concretamente el fork de moshemalawach con la arquitectura `hy_v4_flash` (commit `1af65c4`); se incluye un parche `hy4-exllamav3.patch` para instalaciones existentes. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta publicación.
- Almacenamiento: mantener los 118 GiB de tablas Engram en SSD, ya que se leen por filas en tiempo de ejecución.
- Multi-GPU: usar layer split (`-gs`) de exllamav3, no tensor parallelism, porque los módulos personalizados de atención y Engram no se reparten por TP.
- Latencia y throughput: no disponibles; el autor no reclama cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash EXL3 3 bpw (este) | 220B / 12B | no disponible | EXL3 3 bpw (expertos), BF16 resto | Tencent Hy 1.0 | Hugging Face, 221 descargas |
| Hy4-flash EXL3 3.5 bpw | 220B / 12B | no disponible | EXL3 3.5 bpw (expertos), BF16 resto | Tencent Hy 1.0 | Hugging Face (misma colección) |
| Hy4-flash EXL3 4 bpw | 220B / 12B | no disponible | EXL3 4 bpw (expertos), BF16 resto | Tencent Hy 1.0 | Hugging Face (misma colección) |
| tencent/Hy4-flash (base) | 220B / 12B | no disponible | BF16 | Tencent Hy 1.0 | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de otros fabricantes; la comparación se limita a las variantes de cuantización de la misma familia publicadas por el mismo autor.

## Limitaciones y advertencias

- Solo texto: la torre de visión y los tensores DFly2 se incluyen en el checkpoint pero no están conectados en el runtime actual, por lo que no hay capacidades multimodales.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- La licencia Tencent Hy 1.0 incluye términos específicos para MaaS (Model as a Service) en la sección 10; revisar antes de ofrecer el modelo como servicio comercial.
- La cuantización a 3 bpw de los expertos puede degradar la calidad frente al modelo base en BF16; el autor no publica benchmarks de calidad, solo la verificación de 3 capas con correlación 0,999910 y 92 % de acuerdo en argmax.
- El runtime requerido es un fork específico de exllamav3 (rama `hy4-flash`, commit `1af65c4`); no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue en producción.
- No se puede usar tensor parallelism; solo layer split, lo que condiciona el escalado multi-GPU.
- Las tablas Engram requieren SSD y streaming desde disco; un almacenamiento lento puede afectar la latencia.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base, no evaluados en esta publicación.
- Longitud de contexto no disponible; no se puede planificar el presupuesto de KV sin consultar el config del modelo base.
- Repositorio con solo 221 descargas y 1 like: ecosistema de validación muy reducido.

## Enlaces

- [Hugging Face: LibertAIDAI/Hy4-flash-EXL3-3bpw](https://huggingface.co/LibertAIDAI/Hy4-flash-EXL3-3bpw)
- [Modelo base: tencent/Hy4-flash](https://huggingface.co/tencent/Hy4-flash)
- [Licencia Tencent Hy 1.0](https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE)
- [Colección Hy4-flash EXL3](https://huggingface.co/collections/LibertAIDAI/hy4-flash-exl3-6afe62b412b76248d8d29b0b)
- [Variante 4 bpw](https://huggingface.co/LibertAIDAI/Hy4-flash-EXL3-4bpw)
- [Variante 3.5 bpw](https://huggingface.co/LibertAIDAI/Hy4-flash-EXL3-3.5bpw)
- [Variante 2.5 bpw](https://huggingface.co/LibertAIDAI/Hy4-flash-EXL3-2.5bpw)
- [Repositorio exllamav3 (fork con soporte hy_v4_flash)](https://github.com/moshemalawach/exllamav3)
