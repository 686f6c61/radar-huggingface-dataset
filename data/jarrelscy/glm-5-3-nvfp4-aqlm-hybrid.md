# jarrelscy/GLM-5.3-NVFP4-AQLM-hybrid

## Resumen

GLM-5.3-NVFP4-AQLM-hybrid es una cuantización híbrida del modelo GLM-5.3-Vision en formato NVFP4, publicada por el usuario jarrelscy sobre el checkpoint base RadixArk/GLM-5.3-NVFP4. El objetivo es comprimir un modelo multimodal de 232.324.003.876 parámetros (unos 232 mil millones) para que quepa en 384 GB de VRAM mediante un esquema de dos niveles por experto: los expertos "calientes" conservan el NVFP4 del donante (4,5 bits por peso efectivos) y los expertos "fríos" se recuantizan a 2 bits por peso con AQLM. El resultado ocupa 287,5 GiB en total.

La arquitectura subyacente es un transformer MoE con atención dispersa (GlmMoeDsa), torre de visión MoonViT y proyector PatchMerger, servido mediante un envoltorio glm5v. La revisión v3 incorpora un conjunto de calibración multimodal mixto (75% texto, 25% visión) que selecciona los expertos calientes combinando un 75% de saliencia textual REAP y un 25% de saliencia de tokens visuales. Con ello se cubre el 75% de la saliencia de visión (frente al 38% de la versión anterior) a cambio de ceder alrededor del 2% de cobertura textual.

La relevancia actual es doble: por un lado, demuestra una receta reproducible de cuantización extrema para modelos MoE de gran tamaño con preservación de capacidades de visión; por otro, incluye un paquete de reproducibilidad con 202 archivos fuente, runbook, receta y hashes de artefactos de datos. La calidad en dominio (código, agentes, técnico) se mantiene dentro del 1-3% del donante NVFP4 completo, aunque la perplejidad en wikitext-2 se degrada un 22,3%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa (GlmMoeDsa) + torre de visión MoonViT + proyector PatchMerger |
| Parametros totales | 232.324.003.876 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta ~780K tokens en este checkpoint (la variante -1m alcanza 1M) |
| Tipos de cuantizacion | NVFP4 (expertos calientes, 4,5 bpw efectivos), AQLM 2 bpw (expertos fríos, codebook 1×65536×8 por capa/proyección), BF16/NVFP4 passthrough en pesos no expertos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Expertos totales | 19.200 (7.100 calientes, 37%) |
| Tamaño del repo | 309,7 GB |
| Tamaño en VRAM | 287,5 GiB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal con 19.200 expertos distribuidos por capas. La cuantización híbrida asigna a cada experto una ruta de dequantización distinta según `hyb_kind`: los expertos calientes usan el NVFP4 del donante y los fríos usan AQLM de 2 bits por peso con un codebook de 1×65536×8 por capa y proyección, inicializado con k-means y recodificado con CD sensible a activaciones frente al profesor donante (Hessiano diagonal sobre una mezcla 75/25 texto/visión). Posteriormente se aplica un ajuste PV que entrena codebooks y escalas por descenso de gradiente sobre el MSE de salida de los expertos fríos, con códigos congelados y reversión al mejor checkpoint de validación.

La selección de expertos calientes combina la saliencia REAP textual (suma ponderada por compuerta de la norma de la salida del experto, multiplicada por el error de cuantización a 2 bits por experto sobre 15 millones de tokens) con la saliencia visual extraída de 1.200 muestras imagen+descripción (imagen médica, imágenes naturales, OCR/documentos y capturas de pantalla). La capa MTP 78 se recuantiza íntegramente de BF16 a NVFP4 (rel-frob ≈ 0,095) y su `input_scale` se sintetiza a partir de la ratio L77→L78 de la versión 5.2. Los pesos no expertos se heredan del donante sin cambios. La torre de visión y el proyector proceden de baseten/GLM-5.2-Vision-NVFP4, byte a byte idénticos, con un procesador de estilo Kimi-K2.5.

## Capacidades

- Generación de texto y razonamiento de propósito general sobre un backbone MoE de 232 mil millones de parámetros.
- Comprensión de imágenes: la torre MoonViT más el proyector PatchMerger permiten procesar tokens visuales insertados en la secuencia mediante el token especial de imagen.
- OCR y comprensión de documentos: la calibración multimodal mejora un 4,7% la perplejidad de subtítulos en OCR/documentos respecto a la versión con calibración solo textual.
- Interpretación de capturas de pantalla: mejora del 2,0% en perplejidad de subtítulos, quedando incluso por debajo del donante.
- Generación de código y tareas técnicas: el conjunto de calibración está sesgado hacia código y contenido técnico, por lo que el rendimiento en dominio se mantiene dentro del 1-3% del donante.
- Capacidades agénticas y de razonamiento multi-paso: la variante hermana -1m obtiene 90,7% en Terminal-Bench 2.1 (excluyendo timeouts), lo que sugiere que la familia soporta flujos de terminal y agentes.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos escaneados y OCR a gran escala: el modelo procesa tokens visuales de documentos y genera descripciones o extracciones con una perplejidad de subtítulos de 2,56 en el dominio OCR, lo que lo hace adecuado para pipelines de digitalización y extracción de datos estructurados.
- Automatización de soporte técnico con capturas de pantalla: al interpretar screenshots con perplejidad de 8,58 (mejor que el donante), puede diagnosticar errores de interfaz o de configuración a partir de imágenes enviadas por el usuario.
- Asistencia en terminal y operaciones de sistema: la familia demuestra capacidad agéntica en Terminal-Bench 2.1, por lo que este checkpoint puede integrarse en entornos de ejecución de comandos para tareas de administración de sistemas y depuración.
- Generación y revisión de código en producción: con una degradación de perplejidad de solo el 0,8% en GitHub (posterior a 2026-06) frente al donante, es viable para autocompletado, revisión de parches y generación de tests en pipelines de CI/CD.
- Procesamiento de imágenes médicas con fines de investigación: aunque la perplejidad en imagen médica (12,96) es ligeramente superior al donante (12,89), el modelo conserva capacidad de descripción de hallazgos para tareas de triaje o anotación asistida, siempre con supervisión humana.
- Despliegue en clústeres de 4× B200 con contexto largo: con 287,5 GiB y hasta ~780K tokens de contexto, encaja en configuraciones TP4+MTP+DCP4 para servir conversaciones multi-turno o análisis de repositorios completos.
- Investigación en cuantización extrema: el paquete de reproducibilidad (runbook, receta, hashes) permite replicar el esquema híbrido NVFP4+AQLM en otros MoE, útil para laboratorios que estudien compresión de modelos.

## Benchmarks y rendimiento

Perplejidad con profesor forzado, ventanas no solapadas de 2048 tokens, dequantización en bf16 sobre A100:

| Conjunto | Donante BF16-dequant | v2 (calib. solo texto) | v3 (mezcla multimodal) |
|---|---|---|---|
| heldout | 2,9002 | 2,9331 | 2,9385 (+1,3%) |
| heldout-xl | 2,6047 | 2,6721 | 2,6880 (+3,2%) |
| wikitext-2 | 3,0150 | 3,6952 | 3,6883 (+22,3%) |
| github (post-2026-06) | 2,7469 | 2,7654 | 2,7699 (+0,8%) |

Perplejidad de subtítulos multimodales (CE con profesor forzado, tokens de imagen proyectados en el token especial de imagen, 1.200 muestras de calibración):

| Dominio | Donante | v2 (calib. solo texto) | v3 (mezcla multimodal) |
|---|---|---|---|
| imagen médica | 12,89 | 12,88 | 12,96 |
| imágenes naturales | 11,40 | 11,34 | 11,49 |
| OCR/documentos | 2,50 | 2,69 | 2,56 |
| capturas de pantalla | 8,63 | 8,76 | 8,58 |

Terminal-Bench 2.1: este checkpoint no ha sido evaluado. La variante -1m obtiene 90,7% (excluyendo timeouts).

## Requisitos de hardware

- VRAM estimada: 287,5 GiB para los pesos cuantizados; el repo completo ocupa 309,7 GB.
- GPU recomendadas: 4× B200 para servir con TP4+MTP+DCP4 y contexto de hasta ~780K tokens; la variante -1m está pensada para 1M de contexto en la misma configuración.
- No cabe en GPU de consumo: un solo RTX 4090 (24 GB) o A100 (80 GB) no puede alojar el modelo completo; se requiere un clúster multi-GPU.
- Despliegue: se necesita una build de sglang o vLLM con el método de cuantización `nvfp4_aqlm_hybrid` y el envoltorio glm5v (torre MoonViT, proyector PatchMerger y backbone GlmMoeDsa). No hay soporte indicado para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.
- Verificaciones de dequantización: los expertos calientes son bit-exactos frente al NVFP4 del donante y los códigos fríos son bit-exactos frente a la salida PV (SC-2 max|d| = 0).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-NVFP4-AQLM-hybrid (este) | 232,3 B | ~780K | NVFP4 + AQLM 2 bpw | MIT | Hugging Face, 25 descargas |
| GLM-5.3-Vision-NVFP4-AQLM-hybrid-1m | no disponible | 1M | NVFP4 + AQLM (5.750 expertos calientes, 272,7 GiB) | MIT | Hugging Face |
| RadixArk/GLM-5.3-NVFP4 (donante) | no disponible | no disponible | NVFP4 | no disponible | Hugging Face |
| jarrelscy/GLM-5.2-NVFP4-AQLM-hybrid | no disponible | no disponible | NVFP4 + AQLM | MIT | Hugging Face |

## Limitaciones y advertencias

- Degradación notable en wikitext-2: la perplejidad sube un 22,3% respecto al donante (3,6883 frente a 3,0150), atribuida al sesgo del conjunto de calibración hacia código y contenido técnico.
- Degradación en heldout-xl del 3,2%, superior a la del conjunto heldout (1,3%), lo que sugiere pérdida de calidad fuera de dominio.
- La calidad fina de VQA y OCR frente a 5.2V no se ha medido con benchmarks específicos; solo hay una sonda con A100 sobre preferencia de subtítulos.
- El checkpoint no ha sido evaluado en Terminal-Bench; el 90,7% corresponde a la variante -1m, no a este modelo.
- La capa MTP 78 se recuantizó con un `input_scale` sintetizado a partir de la ratio de la versión 5.2; el autor recomienda validar la tasa de aceptación MTP al servir.
- La licencia MIT se hereda del autor de la cuantización, pero conviene verificar las condiciones del modelo base RadixArk/GLM-5.3-NVFP4 antes de uso comercial.
- La reproducibilidad histórica exacta no está garantizada: algunos corpus locales originales, revisiones de datasets en streaming y locks de entorno no se preservaron.
- El modelo requiere hardware de gama alta (4× B200) y una build personalizada de sglang/vLLM; no es desplegable en infraestructura convencional.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible, lo que impide evaluar el rendimiento multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jarrelscy/GLM-5.3-NVFP4-AQLM-hybrid
- Variante de 1M de contexto: https://huggingface.co/jarrelscy/GLM-5.3-Vision-NVFP4-AQLM-hybrid-1m
- Modelo base: https://huggingface.co/RadixArk/GLM-5.3-NVFP4
- Cuantización hermana 5.2: https://huggingface.co/jarrelscy/GLM-5.2-NVFP4-AQLM-hybrid
- Torre de visión de origen: https://huggingface.co/baseten/GLM-5.2-Vision-NVFP4
- Guía de reproducibilidad: reproduce/README.md (dentro del repo)
- Runbook por etapas: reproduce/RUNBOOK.md (dentro del repo)
- Receta: reproduce/recipe.json (dentro del repo)
- Hashes de artefactos de datos: reproduce/data_artifacts.json (dentro del repo)
- Árbol de fuentes: reproduce/source (dentro del repo)
