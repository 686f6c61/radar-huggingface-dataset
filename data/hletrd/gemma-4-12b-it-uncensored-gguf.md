# hletrd/gemma-4-12B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-GGUF` es una versión abliterada y cuantizada en GGUF de `google/gemma-4-12B-it`, el modelo multimodal de 12B parámetros de la familia Gemma 4 de Google DeepMind. El autor, hletrd, elimina los mecanismos de rechazo del modelo base mediante abliteration (intervención sobre las direcciones de activación asociadas al comportamiento de negativa) y publica los pesos en múltiples niveles de cuantización para su uso con llama.cpp.

El modelo base es un transformer denso de 11.907.350.576 parámetros con soporte nativo de texto, imagen, audio y vídeo sin codificadores externos (encoder-free), ventana de contexto de hasta 256K tokens y más de 140 idiomas. La versión abliterada reduce la tasa de rechazo en HarmBench del 94,5 % del modelo original al 0,5 %, manteniendo el 0 % de rechazos indebidos en XSTest y una divergencia KL de solo 0,0274 frente al base.

Es relevante porque ofrece un modelo multimodal de 12B ejecutable en GPU de consumo con pesos de 4,5 a 12,7 GB según cuantización, y porque el autor publica métricas detalladas de precisión por cuantización (KL, top-1) que permiten elegir el compromiso tamaño/calidad con datos, no con estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (encoder-free) con atención híbrida: ventana deslizante local intercalada con atención global completa, última capa siempre global |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens (familia Gemma 4; 128K en modelos pequeños) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, Q3_K_XL, IQ3_M, Q2_K_XL, IQ2_M; mmproj en BF16 y Q8_0 |
| Idiomas soportados | Más de 140 idiomas (según la documentación de Gemma 4) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 77,6 GB con todos los ficheros |

## Arquitectura y entrenamiento

El modelo base, `google/gemma-4-12B-it`, es un transformer denso de la familia Gemma 4 de Google DeepMind. Emplea atención híbrida que intercala atención local de ventana deslizante con atención global completa, garantizando que la última capa sea siempre global. Es multimodal nativo y sin codificadores separados: procesa texto, imagen (con soporte de relación de aspecto y resolución variable), vídeo y audio (en las variantes E2B, E4B y 12B) generando salida de texto. Incluye soporte nativo del rol `system` y modos de razonamiento configurables (etiquetas think). El número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

Sobre el modelo base, hletrd aplica abliteration: una modificación de pesos que suprime la dirección de activación responsable de las negativas. Según la model card, la tasa de rechazo en HarmBench pasa del 94,5 % (189/200) en el base al 0,5 % (1/200) en la versión BF16 abliterada, con 0,0 % de rechazos en XSTest (0/50), 2,0 % en Alpaca y una divergencia KL de 0,0274 frente al base. La cuantización se realiza con llama.cpp e imatrix; el autor publica métricas de precisión por cuantización frente a la referencia BF16 abliterada.

## Capacidades

- Generación de texto, razonamiento con modos de pensamiento configurables (etiquetas think), código y matemáticas.
- Comprensión multimodal nativa: imagen con resolución y relación de aspecto variables, vídeo y audio, mediante ficheros `mmproj` separados (BF16 o Q8_0).
- Soporte multilingüe en más de 140 idiomas.
- Function calling y tool calling nativos, orientados a agentes autónomos.
- Razonamiento multi-paso y flujos agénticos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Comportamiento sin rechazos (uncensored): el modelo no declina peticiones que el base rechazaría, según las métricas del autor.
- Compatible con endpoints de inferencia estándar (`endpoints_compatible`) y con llama-server mediante `--jinja`.

## Casos de uso

- Asistente multimodal local en escritorio: con Q4_K_XL (8,2 GB) y el mmproj Q8_0, el modelo procesa capturas de pantalla, documentos escaneados y audio en un portátil con GPU de 12-16 GB, sin depender de APIs externas.
- Atención al cliente automatizada: la ventana de hasta 256K tokens permite mantener conversaciones multi-turno con historial extenso y documentación de producto inyectada en el contexto.
- Generación de código en producción: el soporte nativo de function calling y el modo de razonamiento permiten integrarlo en pipelines de CI/CD como agente que invoca herramientas (linters, ejecutores de tests) y corrige errores en varios pasos.
- Transcripción y análisis de audio: el soporte de audio nativo (mmproj) habilita resúmenes de reuniones, extracción de acciones y clasificación de llamadas sin un modelo ASR separado.
- Investigación sobre seguridad y alineación: la versión abliterada, con métricas de rechazo publicadas (HarmBench, XSTest, Alpaca), sirve como referencia para estudiar el efecto de la abliteration sobre el comportamiento y la calidad.
- Procesamiento de documentos con imágenes: extracción de datos de facturas, formularios y PDF escaneados combinando visión y generación de texto estructurado en un solo modelo.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ3_M (5,7 GB) e IQ2_M (4,5 GB) permiten ejecutar el modelo en GPUs de 6-8 GB, con la penalización de precisión documentada en la tabla del autor.

## Benchmarks y rendimiento

Métricas de abliteration publicadas por el autor (frente a `google/gemma-4-12B-it`):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3-text vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-12B-it` | 94,5 % (189/200) | 0,0 % (0/50) | 1,5 % | 0,0000 | 5/5 |
| Uncensored BF16 | 0,5 % (1/200) | 0,0 % (0/50) | 2,0 % | 0,0274 | 5/5 |

Precisión por cuantización (evaluada en NVIDIA GB10 con llama.cpp, `-ngl 99`, frente a la referencia BF16 abliterada):

| Quant | Tamano | bpw | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 12,670 GB | 8,51 | 0,1753 | 0,1014 | 89,20 % | 7/7 |
| Q6_K_XL | 10,613 GB | 7,13 | 0,2115 | 0,1432 | 87,58 % | 7/7 |
| Q5_K_XL | 9,673 GB | 6,50 | 0,3050 | 0,2024 | 83,90 % | 7/7 |
| Q4_K_XL | 8,205 GB | 5,51 | 0,5721 | 0,3771 | 76,24 % | 7/7 |
| Q4_K_M | 7,381 GB | 4,96 | 0,6658 | 0,4308 | 74,10 % | 7/7 |
| IQ4_XS | 6,635 GB | 4,46 | 0,8294 | 0,5614 | 70,89 % | 7/7 |
| Q3_K_XL | 6,547 GB | 4,40 | 1,0960 | 0,8085 | 66,41 % | 7/7 |
| IQ3_M | 5,734 GB | 3,85 | 1,3493 | 0,8908 | 61,83 % | 7/7 |
| Q2_K_XL | 5,273 GB | 3,54 | 2,4202 | 1,4940 | 50,28 % | 7/7 |
| IQ2_M | 4,506 GB | 3,03 | 3,8398 | 2,6198 | 36,00 % | 7/7 |

Las cuantizaciones por debajo de 4,5 bpw están marcadas por el autor como destinadas a entornos con memoria limitada. No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~4,5 GB (IQ2_M) hasta ~12,7 GB (Q8_0) solo para pesos; añadir 1-2 GB para contexto KV y el mmproj (BF16 o Q8_0) si se usa multimodal.
- GPU recomendadas: NVIDIA GB10 (entorno de evaluación del autor); A100/H100 para servidores; RTX 4090 (24 GB) ejecuta Q8_0 con contexto largo sin problemas.
- GPU de consumo: sí. RTX 3060 12 GB o RTX 4070 12 GB admiten Q4_K_XL o Q5_K_XL; GPUs de 8 GB admiten Q3_K_XL o IQ3_M; GPUs de 6 GB, IQ2_M con pérdida notable de calidad.
- Opciones de despliegue: llama.cpp (`llama-server -m ... --jinja -ngl 99 -c 16384`, con `--mmproj` para multimodal), y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` indica compatibilidad con endpoints estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| hletrd/gemma-4-12B-it-Uncensored-GGUF | 11,9B denso | 256K | Texto, imagen, audio, vídeo | Apache 2.0 | GGUF en HF | Abliterado, cuantizaciones de 3,03 a 8,51 bpw |
| google/gemma-4-12B-it | 11,9B denso | 256K | Texto, imagen, audio, vídeo | Apache 2.0 | Pesos originales en HF | Modelo base con rechazos (94,5 % HarmBench) |
| Gemma 4 26B A4B | 26B MoE (4B activos) | 256K | Texto, imagen, vídeo | Apache 2.0 | HF | Mayor capacidad, requiere más VRAM |
| Gemma 4 E4B | ~4B | 128K | Texto, imagen, audio, vídeo | Apache 2.0 | HF | Pensado para dispositivos móviles |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration suprime los rechazos: el modelo puede generar contenido dañino, ilegal o inseguro que el base declinaría. No debe exponerse sin filtros en aplicaciones de cara al público.
- La divergencia KL de 0,0274 frente al base indica un cambio medible en la distribución de salida; puede degradar ligeramente tareas sensibles a la alineación.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_XL, IQ3_M, Q2_K_XL, IQ2_M) muestran caídas fuertes de calidad: IQ2_M baja al 36 % de top-1 y KL de 3,84.
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible; es un riesgo estándar en modelos de este tamaño.
- La licencia Apache 2.0 del repo no exime de cumplir los términos de uso de Gemma 4 de Google, enlazados en la model card; conviene revisarlos antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria de la calidad de las cuantizaciones.
- El contexto de 256K es una cifra de la familia Gemma 4; el ejemplo de ejecución del autor usa `-c 16384`, y no se documenta el rendimiento con contextos muy largos en esta versión cuantizada.
- El repo ocupa 77,6 GB: descargar solo los ficheros de la cuantización deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Ficheros de benchmarks del repo: `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio de Hugging Face
