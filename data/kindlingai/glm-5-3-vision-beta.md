# kindlingai/glm-5.3-vision-beta

## Resumen

`kindlingai/glm-5.3-vision-beta` es un checkpoint piloto en fase beta que anade capacidad de vision al modelo de lenguaje GLM-5.3. No es un modelo multimodal completo: el repositorio contiene unicamente la torre de vision (`vision-glm53-part1-bf16.safetensors`, 1,09 GiB, 348 tensores BF16) y el proyector multimodal que la conecta con el backbone de lenguaje GLM-5.3, que se distribuye por separado. Lo desarrolla kindlingai mediante su herramienta `exlr8-vproj` y se sirve de forma nativa en el runtime `kindlingai/gr8`.

El componente es una ViT de 24 capas (`glm5_next_vision`) inicializada a partir de `zai-org/GLM-5.3-Flash-BF16`, con parches de 14x14, merge 2x2, RoPE 2D axial y normalizacion CLIP, seguida de un merger espacial y un proyector SwiGLU que proyecta a la dimension oculta de 6144 de GLM-5.3. El entrenamiento es deliberadamente corto: 120 pasos en dos etapas (60 de alineamiento + 60 de SFT multimodal mixto) sobre 9.110.933 tokens supervisados, ejecutado en 4 nodos NVIDIA DGX Spark.

Su relevancia es practica: permite probar inferencia multimodal extremo a extremo con GLM-5.3 de inmediato, con una huella de GPU muy reducida (~1,83 GiB incluyendo workspace) y latencias de 23-56 ms por imagen en el ViT+merger, mientras avanza el entrenamiento comunitario a escala completa. La licencia MIT facilita su experimentacion, pero al ser un checkpoint de 120 pasos sus capacidades de OCR fino y alineamiento de graficos son todavia limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT `glm5_next_vision` de 24 capas + merger espacial 2x2 Conv2d + proyector SwiGLU hacia hidden 6144 |
| Parametros totales | no disponible (peso del artefacto: 1.169.248.576 bytes, 1,09 GiB en BF16) |
| Parametros activos | no aplica (no es MoE; el backbone de lenguaje GLM-5.3 se distribuye aparte) |
| Longitud de contexto | no disponible (depende del backbone GLM-5.3) |
| Tipos de cuantizacion | BF16 (unico formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (348 tensores BF16) |

## Arquitectura y entrenamiento

La torre de vision es una ViT de 24 capas con `patch=14`, `merge=2`, `TPS=2`, RoPE 2D axial con `theta=10000`, RMSNorm Q/K por cabeza con `eps=1e-5` y normalizacion CLIP. La salida pasa por un downsample espacial 2x2 Conv2d (`4096 x 1024 x 2 x 2`), un `merger.proj` (`4096 x 4096`), LayerNorm + GELU, un SwiGLU con clipping en `[-10, 10]` y un `merger.down_proj` (`6144 x 10240`) que proyecta directamente al espacio oculto de 6144 dimensiones de GLM-5.3. Incluye un embedding aprendido `model.visual.row_break_embed` de forma `[1, 6144]` que se inserta al final de cada fila de parches fusionados, generando un span de `H_p x (W_p + 1)` tokens entre `<|begin_of_image|>` y `<|end_of_image|>`.

El entrenamiento se ejecuto en dos etapas de 60 pasos cada una: alineamiento inicial y SFT multimodal mixto, sumando 9.110.933 tokens supervisados, sobre 4 nodos NVIDIA DGX Spark, con el backbone de lenguaje GLM-5.3 EXLR8 (k2/k3/k4) congelado. La innovacion practica esta en el runtime: el modelo se sirve con `kindlingai/gr8` y puede combinarse con el drafter especulativo `incoai/GLM-5.3-DFlash2`, alcanzando 49-57 tokens efectivos por segundo en prompts estructurados y de matematicas visuales.

## Capacidades

- Comprension de imagenes: descripcion de escenas naturales y captioning.
- OCR de documentos y escritura manuscrita en fase temprana (funciona, con limitaciones en numeros muy pequenos y logos estilizados).
- Preguntas y respuestas visuales de multiples pasos (VQA).
- Alineamiento de graficos y tablas en fase inicial (etiquetas de graficos de barras multiples aun imprecisas).
- Razonamiento matematico sobre contenido visual, combinando el ViT con el backbone GLM-5.3.
- Integracion con API compatible con OpenAI (`/v1/chat/completions`) con contenido multimodal `image_url` en base64.
- Compatibilidad con decodificacion especulativa mediante `incoai/GLM-5.3-DFlash2`.
- Soporte de modo thinking del backbone, con la salvedad de que este checkpoint no emite cierre de etiquetas think en prompts de imagen (ver limitaciones).

## Casos de uso

- Prototipado rapido de asistentes visuales: permite montar un endpoint multimodal compatible con OpenAI sobre GLM-5.3 con solo 1,09 GiB adicionales de pesos y ~1,83 GiB de huella en GPU, ideal para validar producto antes de invertir en un modelo mayor.
- Descripcion automatica de imagenes en catalogo: captioning de escenas naturales para generar metadatos de productos o contenido, aprovechando que el captioning ya funciona bien en este checkpoint.
- Extraccion de texto de documentos escaneados: OCR de documentos y escritura manuscrita en flujos internos, aceptando que numeros muy pequenos o tipografias estilizadas requeriran revision humana hasta el run completo.
- Analisis de capturas y diagramas en soporte tecnico: el modelo puede responder preguntas sobre imagenes enviadas por usuarios en conversaciones multi-turno, delegando el contexto largo al backbone GLM-5.3.
- Evaluacion de VQA en investigacion: punto de partida reproducible (SHA-256 y `gr8_file_id` publicados) para medir mejoras del entrenamiento comunitario frente a esta linea base de 120 pasos.
- Despliegue en hardware modesto: con 4x DGX Spark y el drafter DFlash2 se obtienen 49-57 tokens efectivos por segundo, suficiente para demos y pruebas de integracion en entornos con GPU de gama de workstation.
- Pipeline de matematicas visuales: resolucion de problemas con figuras y tablas en cuadernos o examenes, combinando la torre de vision con el razonamiento del backbone y modo thinking desactivado o con `thinking_budget` explicito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de inferencia: 23-56 ms de latencia ViT+merger por imagen y 49-57 tokens efectivos por segundo con el drafter `incoai/GLM-5.3-DFlash2` sobre 4x NVIDIA DGX Spark.

## Requisitos de hardware

- VRAM: ~1,83 GiB de huella en GPU para la torre de vision mas workspace (peso del artefacto 1,09 GiB en BF16). El backbone GLM-5.3 se sirve aparte y domina el consumo total.
- GPU recomendadas: 4x NVIDIA DGX Spark es la configuracion validada por el autor (TP=4). No se documentan otras configuraciones.
- GPU de consumo: el componente de vision por si solo cabe en cualquier GPU consumer moderna; el modelo completo depende del backbone GLM-5.3.
- Despliegue: runtime `kindlingai/gr8` (requiere el merge `#650` o superior, sha-e4950b4; se recomienda `gr8#700` para el cierre limpio de etiquetas think). Se activa con `GR8_GLM53_VISION=1` y `GR8_GLM53_VISION_PATH`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 23-56 ms por imagen en ViT+merger; 49-57 tokens efectivos por segundo con decodificacion especulativa DFlash2 en prompts estructurados y de matematicas visuales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| kindlingai/glm-5.3-vision-beta | Torre de vision + proyector para GLM-5.3 | 1,09 GiB (BF16) | no disponible | MIT | Checkpoint beta de 120 pasos; requiere runtime gr8 |
| zai-org/GLM-5.3-Flash-BF16 | Modelo base multimodal de referencia | no disponible | no disponible | no disponible | Origen de la inicializacion de la ViT |
| incoai/GLM-5.3-DFlash2 | Drafter especulativo | no disponible | no disponible | no disponible | Complementario, no alternativo; acelera la decodificacion |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint beta de solo 120 pasos y 9,11 millones de tokens supervisados: las capacidades son preliminares y estan sujetas a cambios en el run completo.
- En prompts de imagen no emite el cierre de etiquetas think, porque la etapa 2 enmascaro esa secuencia con `-100`. Requiere `gr8#700` o un `thinking_budget` explicito para evitarlo.
- OCR fino debil: numeros muy pequenos, logos estilizados y alineamiento de etiquetas en graficos de barras multiples fallan con frecuencia.
- No incluye el backbone de lenguaje: es un artefacto parcial que solo funciona junto a GLM-5.3 servido en `kindlingai/gr8`.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Licencia MIT, permisiva para uso comercial, pero sin garantias implicitas sobre calidad o idoneidad en produccion.
- Alucinacion: riesgo inherente al backbone GLM-5.3, agravado en tareas visuales por la escasez de datos de entrenamiento de esta torre.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/glm-5.3-vision-beta
- Modelo base (BF16): https://huggingface.co/zai-org/GLM-5.3-BF16
- Modelo base Flash (BF16): https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Backbone EXLR8 k2/k3/k4: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Drafter especulativo: https://huggingface.co/incoai/GLM-5.3-DFlash2
- Repositorio del runtime: https://github.com/kindlingai/gr8
- Entrenamiento (campfire): https://campfire.kindlingai.dev/vproj/glm-5.3-vision
- Run comunitario completo: https://campfire.kindlingai.dev/vproj/glm-5.3-vision-full
