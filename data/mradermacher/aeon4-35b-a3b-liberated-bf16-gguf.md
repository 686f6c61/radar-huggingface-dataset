# mradermacher/AEON4-35B-A3B-LIBERATED-BF16-GGUF

## Resumen

AEON4-35B-A3B-LIBERATED-BF16-GGUF es el repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo AEON-7/AEON4-35B-A3B-LIBERATED-BF16. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, derivado de la familia Qwen4 (etiqueta `qwen4_moe`) y con las capas de rechazo eliminadas mediante técnicas de abliteration, de ahí el sufijo LIBERATED.

La relevancia del modelo radica en tres factores: su naturaleza MoE, que reduce el coste computacional por token frente a un modelo denso del mismo tamaño; su ventana de contexto larga y sus capacidades multimodales (visión) y de razonamiento con modo think; y su disponibilidad en licencia Apache 2.0, lo que permite uso comercial sin restricciones. El repositorio de mradermacher facilita el despliegue en entornos locales mediante llama.cpp y Ollama, con cuantizaciones desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4, con soporte de decodificación especulativa y MTP |
| Parametros totales | 35B nominales (56.376.690.560 pesos en metadatos del Hub) |
| Parametros activos | ~3B (según etiquetas `3b-active`) |
| Longitud de contexto | No disponible (etiqueta `long-context` sin cifra concreta) |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Inglés (`en`); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas y proyecciones multimodales mmproj) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de la familia Qwen4, con 35B parámetros totales y aproximadamente 3B activos por token. Las etiquetas indican soporte de decodificación especulativa (`speculative-decoding`), multi-token prediction (`mtp`) y un mecanismo denominado `dflash`, además de compatibilidad con vLLM y GPUs Blackwell (DGX Spark, GB10). La variante LIBERATED ha sido sometida a un proceso de abliteration para eliminar los mecanismos de rechazo (`refusal-removed`, `uncensored`), es decir, se han intervenido direcciones en el espacio de activaciones para suprimir la tendencia a rechazar peticiones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo base está publicado en BF16 (`AEON-7/AEON4-35B-A3B-LIBERATED-BF16`), y este repositorio contiene únicamente las cuantizaciones GGUF derivadas, generadas con cuantización estática (`quantize_version: 2`, `output_tensor_quantised: 1`).

## Capacidades

- Generación de texto conversacional y razonamiento con modo think (etiquetas think).
- Soporte de tool calling / function calling, según la etiqueta `tool-calling`.
- Capacidades agenticas y de razonamiento multi-paso (`agentic`).
- Multimodalidad con visión: el repositorio incluye ficheros `mmproj` (Q8_0 y f16) para integrar el codificador visual.
- Contexto largo (`long-context`), aunque la cifra exacta no está publicada en la información disponible.
- Decodificación especulativa y multi-token prediction (MTP) para acelerar la inferencia.
- Compatibilidad con vLLM y con el stack GGUF (llama.cpp, Ollama).
- Modo sin censura: los rechazos han sido eliminados mediante abliteration.

## Casos de uso

- Asistente de código en local: con ~3B parámetros activos y cuantización Q4_K_M (36,7 GB), el modelo puede ejecutarse en una estación de trabajo con 48 GB de VRAM y ofrecer generación de código con tool calling integrada en pipelines de CI/CD.
- Agentes autónomos multi-paso: la combinación de `agentic`, `tool-calling` y contexto largo permite orquestar tareas que requieren varias llamadas a herramientas y mantener el estado de la conversación.
- Atención al cliente automatizada: el modo conversacional y la ventana de contexto larga permiten gestionar diálogos multi-turno con historial extenso.
- Análisis de documentos e imágenes: gracias a los ficheros `mmproj`, puede procesar capturas, diagramas o documentos escaneados junto con texto para extracción de información.
- Razonamiento con modo think para tareas de matemáticas y lógica: el modo de razonamiento explícito mejora la trazabilidad en problemas complejos.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, es útil para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con la versión original.
- Despliegue en hardware Blackwell (DGX Spark, GB10): las etiquetas indican compatibilidad con estas plataformas, lo que facilita la inferencia en dispositivos de borde con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Añadir ~0,7-1,0 GB si se usa el codificador visual mmproj.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para cuantizaciones altas; RTX 4090 (24 GB) solo permite cuantizaciones muy bajas (Q2_K) con offloading parcial a CPU.
- Cabe en GPU de consumo: sí, en RTX 4090/5090 con Q2_K o Q3_K_S y offloading; en GPUs con 48 GB (RTX 6000 Ada, A6000) caben Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (etiqueta `vllm`), y servidores compatibles con GGUF. El repositorio incluye también cuantizaciones con imatrix en `mradermacher/AEON4-35B-A3B-LIBERATED-BF16-i1-GGUF`.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, el throughput esperado es superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AEON4-35B-A3B-LIBERATED-BF16-GGUF | 35B totales / ~3B activos | No disponible (long-context) | Apache 2.0 | GGUF en HF |
| Qwen4 MoE (base) | 35B / ~3B activos | No disponible | Apache 2.0 | BF16 en HF |
| Modelos MoE de ~30B con ~3B activos (p. ej. Qwen3-30B-A3B) | 30B / ~3B activos | 32K-128K según variante | Apache 2.0 | GGUF y BF16 |

La comparativa detallada con alternativas concretas no está disponible en la información proporcionada; los datos de Qwen3-30B-A3B se incluyen solo como referencia de categoría y deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo puede producir contenido que la versión original rechazaría; esto implica riesgos legales y de seguridad en producción y requiere filtros externos.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Idioma: solo se declara inglés (`en`); el rendimiento en castellano no está garantizado.
- La longitud de contexto exacta no está publicada, aunque la etiqueta `long-context` sugiere ventanas extensas.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; se recomienda Q4_K_M o superior para uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero la eliminación de rechazos puede vulnerar políticas de uso de plataformas o legislación local.
- El repositorio ocupa 413 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.
- No hay información sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AEON4-35B-A3B-LIBERATED-BF16-GGUF
- Modelo base BF16: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/AEON4-35B-A3B-LIBERATED-BF16-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#AEON4-35B-A3B-LIBERATED-BF16-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
