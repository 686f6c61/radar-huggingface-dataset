# florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-STQ-Basalt es una cuantización experimental del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario florian862-art bajo licencia MIT. Se distribuye como un único archivo `.basalt` v2 para el motor de inferencia Basalt (v0.8.0 o superior), con el pipeline `image-text-to-text`, y está orientada a estaciones de trabajo con GPU NVIDIA y memoria del sistema amplia (el perfil "Zero-Spill" asume 122 GiB de RAM+VRAM activos).

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 40 capas MoE y 15.360 expertos enrutados, según la model card. La cuantización emplea STQ `PAIR1` v8, un esquema de codificación trellis estructurada sobre bloques rotados con Hadamard, asignación de bits mixta por experto y calibración Hessiana consciente de activaciones. Se preservan el backbone nativo MXFP8/BF16, el proyector de visión BF16, un drafter especulativo DSpark en Q8_0 y una tabla Engram convertida a Q6_K.

Su relevancia es de nicho: no es un modelo nuevo, sino un empaquetado de cuantización para ejecutar un MoE multimodal grande en hardware de consumo o estación de trabajo, con soporte de decodificación especulativa y tool calling paralelo. El autor advierte de que la evaluación multi-dominio extendida está aún en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (40 capas MoE, 15.360 expertos enrutados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan pruebas de estrés a 16k y `pp16384`) |
| Tipos de cuantizacion | STQ PAIR1 v8 (trellis + Hadamard, bits mixtos por experto); backbone MXFP8/BF16; proyector de visión BF16; drafter DSpark Q8_0; Engram Q6_K |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (archivo único autocontenido) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas MoE y 15.360 expertos enrutados. La cuantización STQ `PAIR1` v8 aplica codificación trellis estructurada sobre bloques de pesos rotados con Hadamard, asignación de tasa de bits mixta por experto (más precisión para expertos de alto impacto, menos para expertos fríos) y compensación de error consciente de activaciones, con calibración Hessiana y ajuste posterior de escalas de salida SwiGLU. Según el autor, la cuantización se realizó directamente desde los pesos oficiales de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, sin pesos GGUF de terceros ni expertos reempaquetados.

Se conservan el backbone nativo MXFP8/BF16 (atención, expertos compartidos, embeddings y `lm_head`), el proyector de visión BF16 con modo `--vision dynamic`, un drafter especulativo DSpark en Q8_0 para decodificación especulativa y una tabla Engram convertida a Q6_K (coseno > 0,9997 frente a MXFP8, con 38,6 GiB menos en disco y 0 GiB en RAM mediante `--ple-io direct`). El motor Basalt incorpora kernels de decodificación CUDA y AVX2 optimizados manualmente, modo multi-GPU `--gpu-mode peer` y enrutado por niveles de VRAM.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento mediante etiquetas think.
- Procesamiento de imagen y texto (`image-text-to-text`) con proyector de visión BF16.
- Tool calling y function calling, incluido tool calling paralelo.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües limitadas a inglés y chino (incluye CJK).
- Decodificación especulativa mediante el drafter DSpark en Q8_0.
- Ejecución con contexto largo (pruebas de estrés a 16k y `pp16384`).

## Casos de uso

- Asistente multimodal de escritorio: el modelo acepta imagen y texto, por lo que puede usarse en una estación de trabajo para analizar capturas, diagramas o documentos escaneados junto con preguntas en inglés o chino, ejecutándose localmente en el motor Basalt.
- Automatización de agentes con tool calling paralelo: el soporte de llamadas a herramientas en paralelo permite orquestar flujos que consultan varias APIs a la vez, por ejemplo búsqueda y cálculo simultáneos en un pipeline de agentes.
- Generación y revisión de código en local: con modo de razonamiento y tool calling, puede integrarse en un flujo de desarrollo para explicar código, proponer parches y ejecutar herramientas de análisis, sin salir del equipo.
- Atención al cliente bilingüe inglés/chino: el modelo cubre ambos idiomas y puede gestionar conversaciones multi-turno con contexto largo, aunque la ventana exacta no está documentada.
- Procesamiento de documentos con imagen: extracción y resumen de información de documentos escaneados o capturas mediante el pipeline image-text-to-text.
- Evaluación e investigación de cuantización: sirve como banco de pruebas para comparar STQ PAIR1 v8 frente a cuantizaciones escalares o por bloques, con métricas KLD-100, p99 y PPL publicadas por el autor.
- Despliegue en estación de trabajo con VRAM limitada: el empaquetado Zero-Spill y el enrutado por niveles de VRAM permiten ejecutar un MoE grande sin desbordamiento a SSD en equipos con 122 GiB de RAM+VRAM activos.

## Benchmarks y rendimiento

La model card incluye una tabla de métricas de cuantización, aunque el fragmento disponible está truncado. Los datos visibles son:

| Metrica | Valor |
|---|---|
| Perfil | Zero-Spill Daily Driver |
| RAM+VRAM activa | 122 GiB |
| Avg bpw | no disponible (la fila está truncada) |
| KLD-100 | no disponible (la fila está truncada) |
| PPL base de referencia | 2,7997 |
| Pruebas superadas | KLD-100 WikiText-2, estrés de bucles a 16k con 0 degeneraciones, throughput sin spill, `--vision dynamic`, tool calling paralelo |

El autor indica que la suite extendida de 96 conversaciones multi-dominio (C++20/CUDA, Python, razonamiento con etiquetas think, herramientas paralelas, multilingüe/CJK y contexto largo) está en ejecución y que los resultados por dominio se añadirán más adelante. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el perfil Zero-Spill declara 122 GiB de RAM+VRAM activos; el tamaño en disco incluye la tabla Engram Q6_K y no está desglosado en el fragmento disponible.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona estaciones de trabajo con GPU NVIDIA y soporte multi-GPU con `--gpu-mode peer`.
- GPU de consumo: no hay confirmación de que quepa en una GPU de consumo individual; el diseño asume reparto entre RAM del sistema y VRAM.
- Despliegue: requiere el motor Basalt v0.8.0 o superior (soporte nativo de DeepSeek-V4.1-Flash-1214 y STQ PAIR1 v8). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se afirma que el perfil logra 0,0 % de spill en 192 GiB de RAM y que los kernels CUDA/AVX2 descomprimen pesos al vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-STQ-Basalt | no disponible (MoE, 15.360 expertos) | no disponible | `.basalt` v2 | MIT | Cuantización STQ PAIR1 v8 del modelo oficial |
| DeepSeek-V4.1-Flash-1214 (oficial) | no disponible | no disponible | MXFP8/BF16 | no disponible | Modelo base sin cuantizar; requiere más memoria |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | GGUF | no disponible | El autor indica que no se usaron pesos GGUF de terceros |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental: la evaluación multi-dominio extendida está en curso y los resultados por dominio no están publicados.
- Dependencia estricta del motor Basalt v0.8.0 o superior; no es utilizable con otros runners habituales.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos no documentados.
- La licencia MIT se aplica al empaquetado, pero no se aclara la licencia del modelo base oficial ni sus restricciones de uso comercial.
- El perfil Zero-Spill exige 122 GiB de RAM+VRAM activos, muy por encima de un equipo de consumo típico.
- Las métricas de calidad de la tabla están truncadas en la información disponible; no deben asumirse valores concretos de KLD o PPL.
- Descargas y likes registrados: 0 en el momento de la consulta, lo que indica un artefacto sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Basalt: https://github.com/jesdga95/basalt
- PR de soporte nativo DeepSeek-V4.1-Flash-1214: https://github.com/jesdga95/basalt/pull/2694
- PR STQ PAIR1 v8: https://github.com/jesdga95/basalt/pull/1793
- PR multi-GPU peer: https://github.com/jesdga95/basalt/pull/2215
- PR kernels AVX2 y enrutado VRAM: https://github.com/jesdga95/basalt/pull/2422
- Perfil del autor: https://huggingface.co/florian862-art
- Licencia: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
