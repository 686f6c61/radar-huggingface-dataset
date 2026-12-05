# joeblowma/Qwopus3.5-9B-Coder-MTP-GGUF

## Resumen

Qwopus3.5-9B-Coder-MTP-GGUF es un conjunto de cuantizaciones GGUF en formato IQ4_XS del modelo Qwopus3.5-9B-Coder, un modelo multimodal de 9.197 millones de parámetros orientado a programación, razonamiento y uso de herramientas. Lo publica el usuario joeblowma, que no es el autor original del modelo base: su aportación consiste en preservar las cabezas MTP (multi-token prediction) durante la cuantización y ajustar selectivamente el tamaño de determinadas capas para mantener la calidad con un peso reducido.

La relevancia de esta ficha reside en la técnica de cuantización: manteniendo las capas MTP en BF16 o Q5_K/Q6_K y aplicando imatrix de mradermacher, el autor consigue un archivo de aproximadamente 5,2 GiB que ofrece 98.304 tokens de contexto en unos 6 GB de VRAM, con velocidades iniciales cercanas a 60 tokens por segundo en una RTX 4060. Las cabezas MTP habilitan decodificación especulativa, lo que explica parte de esa velocidad.

El modelo base pertenece a la familia Qwen3.5 y está afinado para tareas de código, con soporte declarado de tool calling, agentes, cadena de pensamiento y visión (pipeline image-text-to-text). La licencia es Apache 2.0 y los idiomas soportados son inglés, chino, coreano, ruso, japonés y español.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5, con cabezas MTP (multi-token prediction) y módulo de visión (image-text-to-text) |
| Parámetros totales | 9.197.093.888 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 98.304 tokens (requiere yarn por encima de 32K) |
| Tipos de cuantización | IQ4_XS con imatrix; capas MTP en BF16 (v1) o Q5_K/Q6_K (v2, v3, v6); variantes de tamaño entre ~4,99 GiB y ~5,23 GiB |
| Idiomas soportados | en, zh, ko, ru, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 9.197 millones de parámetros de la familia Qwen3.5, afinado por Jackrong para tareas de código (Coder) y con un módulo multimodal que lo habilita para entradas de imagen y texto. Incorpora cabezas MTP (multi-token prediction), una técnica de decodificación especulativa en la que el modelo predice varios tokens por paso y un verificador los acepta o rechaza, lo que incrementa el throughput sin cambiar la distribución de salida. El autor de la cuantización reporta tasas de aceptación de predicción superiores al 60 % en tareas de programación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en el modelo base; estos datos no aparecen en la información proporcionada. La innovación destacable de esta publicación es la estrategia de cuantización: en lugar de cuantizar todo el modelo por igual, el autor conserva las capas MTP en mayor precisión y, en la versión v6, selecciona qué capas agrandar o mantener según análisis de curtosis, usando la herramienta GGUFY para generar el GGUF directamente desde los shards en precisión completa.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento (etiquetas think).
- Generación y comprensión de código, con especialización declarada en tareas de programación.
- Razonamiento matemático y resolución de problemas multi-paso.
- Entrada multimodal imagen-texto: el pipeline es image-text-to-text y se incluyen archivos mmproj para el módulo de visión.
- Tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Decodificación especulativa mediante cabezas MTP, con aceptación superior al 60 % en código.
- Capacidades multilingües en inglés, chino, coreano, ruso, japonés y español.
- Contexto largo de hasta 98.304 tokens con yarn.

## Casos de uso

- Asistente de programación en local: el GGUF de ~5,2 GiB cabe en una GPU de 8 GB y permite autocompletar, explicar y refactorizar código sin conexión, con una velocidad inicial cercana a 60 t/s en una RTX 4060.
- Agente de CI/CD con tool calling: el modelo puede invocar funciones para consultar el estado de un pipeline, leer logs o abrir incidencias, integrándose en scripts de automatización mediante llama.cpp.
- Análisis de capturas y diagramas técnicos: gracias al módulo de visión, puede recibir una imagen de un error de compilación o de un diagrama de arquitectura y generar una explicación o parche en texto.
- Documentación técnica multilingüe: con soporte de seis idiomas, puede traducir y generar documentación de API entre inglés, español, chino, japonés, coreano y ruso.
- Revisión de código en contexto largo: con 98.304 tokens de ventana puede procesar repositorios o módulos completos y detectar inconsistencias entre archivos.
- Prototipado de agentes de razonamiento: el modo de cadena de pensamiento y las cabezas MTP lo hacen adecuado para experimentar con decodificación especulativa en entornos con VRAM limitada.
- Chat de soporte técnico especializado: conversaciones multi-turno sobre errores de software con contexto largo y capacidad de llamar a herramientas de diagnóstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas operativas: tasa de aceptación de predicción superior al 60 % en tareas de código, aproximadamente 60 tokens por segundo iniciales en una RTX 4060 con Windows 11, y un consumo de unos 6 GB de VRAM con 98.304 tokens de contexto usando beellama/KVarN.

## Requisitos de hardware

- VRAM estimada: unos 6 GB para el GGUF de ~5,2 GiB con contexto de 98.304 tokens usando beellama/KVarN; el autor indica que en una GPU de 8 GB la versión v5 (~5,85 GB) consumía demasiado espacio de contexto.
- GPU recomendadas: RTX 4060 (probada por el autor), RTX 4070, RTX 4080, RTX 4090; en el ámbito profesional, A100 o H100 para mayor throughput y contexto concurrente.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM, con la salvedad de que versiones más grandes reducen el contexto disponible.
- Opciones de despliegue: llama.cpp (herramienta usada para generar los quants), Ollama, y servidores compatibles con endpoints; el pipeline image-text-to-text requiere cargar también el mmproj para visión.
- Latencia y throughput: aproximadamente 60 tokens por segundo iniciales en RTX 4060 con Windows 11; el resto de configuraciones no está medido en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwopus3.5-9B-Coder-MTP-GGUF (esta ficha) | 9.197 M | 98.304 | Apache 2.0 | GGUF IQ4_XS | Cuantización con MTP preservado y visión |
| Qwopus3.5-9B-Coder (base) | 9.197 M | no disponible | Apache 2.0 | safetensors | Modelo original de Jackrong, sin cuantizar |
| Qwopus3.5-9B-Coder-i1-GGUF (mradermacher) | 9.197 M | no disponible | Apache 2.0 | GGUF | Cuantización alternativa con imatrix, sin ajuste selectivo de capas MTP |
| Qwopus3.5-9B-Coder-GGUF (mradermacher) | 9.197 M | no disponible | Apache 2.0 | GGUF + mmproj | Origen de los archivos mmproj espejados en esta publicación |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización IQ4_XS: la pérdida de precisión frente a los pesos originales en BF16 no está cuantificada con benchmarks.
- El autor reconoce que la versión v4 resultó inconclusa y que no pudo medir ganancias al subir cuatro pesos ff_down de IQ4_S a Q5_K; el ajuste de capas es experimental.
- La ventana de 98.304 tokens exige configurar yarn por encima de 32K; sin esa configuración el contexto efectivo será menor.
- El modelo base puede presentar sesgos y alucinaciones propios de los modelos de lenguaje; no se documentan evaluaciones de sesgo en la información disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base y de los archivos mmproj espejados de mradermacher.
- El soporte de español está declarado, pero no hay evaluación de calidad por idioma en la información disponible.
- El rendimiento medido corresponde a una única configuración (RTX 4060, Windows 11, beellama/KVarN); no debe extrapolarse sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/joeblowma/Qwopus3.5-9B-Coder-MTP-GGUF
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder
- Modelo base Flash: https://huggingface.co/Jackrong/Qwopus3-5-9B-Coder-Flash
- Modelo base Flash v2: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder-Flash-v2
- Imatrix de mradermacher: https://huggingface.co/mradermacher/Qwopus3.5-9B-Coder-i1-GGUF
- mmproj de mradermacher: https://huggingface.co/mradermacher/Qwopus3.5-9B-Coder-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUFY: https://github.com/qskousen/ggufy
