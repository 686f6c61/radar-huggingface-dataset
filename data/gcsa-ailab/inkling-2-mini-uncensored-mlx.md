# GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX

## Resumen

Inkling-2-Mini-Uncensored-MLX es una derivación comunitaria del modelo Inkling 2 Mini de Thinking Machines, publicada por GCSA-AiLab en formato MLX-VLM para ejecución en Apple Silicon. El modelo original es un vision-language model de propósito general orientado a chat multilingüe, asistencia de código, respuestas basadas en recuperación y uso de herramientas, que procesa imágenes y texto de forma conjunta.

Arquitectónicamente se trata de un MoE disperso con 26,4B parámetros totales, enrutando 8 de 128 expertos por capa, con 3,4B parámetros activos por token (equivalentes a 5,4B al contabilizar las pasadas repetidas). El contexto declarado alcanza 1.048.576 tokens. Esta variante "Uncensored" aplica el proceso de abliteración de Abliterix sobre el modelo base y se distribuye en tres directorios de pesos MLX (4bit, 6bit y fp8-mxfp8) bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE disperso con atención local y global; 24 capas decoder, de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos (48 aplicaciones de capa por token) |
| Parámetros totales | 26,4B |
| Parámetros activos | 3,4B (5,4B equivalentes contando pasadas repetidas); 8 de 128 expertos por capa |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) según especificación upstream; el contexto usable depende de los ficheros, el runtime y la memoria |
| Tipos de cuantización | 4bit, 6bit, fp8-mxfp8 (MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX-VLM) |

## Arquitectura y entrenamiento

El modelo base emplea un transformer MoE disperso con atención híbrida local y global. La peculiaridad estructural más destacable es la repetición de las 12 capas decoder centrales: se ejecutan tres veces compartiendo pesos, de modo que cada token atraviesa 48 aplicaciones de capa aunque el modelo solo almacene 24. El enrutamiento selecciona 8 de 128 expertos por capa, lo que da 26,4B parámetros totales con 3,4B activos por token.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La variante publicada por GCSA-AiLab añade un proceso de abliteración (Abliterix) para eliminar los mecanismos de rechazo del modelo base; tampoco se documentan los detalles del procedimiento ni el impacto medido sobre capacidades.

## Capacidades

- Generación de texto e imagen-texto-a-texto (pipeline `image-text-to-text`).
- Razonamiento y asistencia de código, incluyendo generación de código y llamadas a herramientas.
- Soporte de tool calling / function calling según la descripción del modelo upstream.
- Respuestas basadas en recuperación (retrieval-based answers).
- Chat multilingüe (idiomas concretos no disponibles).
- Procesamiento conjunto de imágenes y texto mediante atención local y global.
- Capacidad de contexto largo declarada de hasta 1M tokens.

## Casos de uso

- Asistencia de código en producción: el modelo soporta tool calling y generación de código, por lo que puede integrarse en pipelines de CI/CD o en asistentes de IDE que invocan herramientas externas para ejecutar tests o consultar documentación.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto, puede extraer información de capturas, diagramas o documentos escaneados junto con el texto asociado en una misma conversación.
- Chat multilingüe de atención al cliente: su orientación a conversaciones multi-turno y su ventana de contexto de hasta 1M tokens permiten mantener historiales largos y documentación de referencia en el mismo prompt.
- Razonamiento sobre repositorios o bases de conocimiento extensas: el contexto de 1M tokens facilita pasar ficheros completos o conjuntos de documentos recuperados sin fragmentación agresiva.
- Agentes multi-paso: la combinación de tool calling y contexto largo permite construir agentes que planifican, consultan herramientas y mantienen estado a lo largo de muchas iteraciones.
- Prototipado local en Apple Silicon: al distribuirse en MLX-VLM con cuantizaciones 4bit, 6bit y fp8-mxfp8, es adecuado para experimentación en equipos Mac sin GPU dedicada.
- Evaluación de modelos sin filtros de rechazo: la variante abliterada está pensada para investigación sobre comportamiento de modelos y análisis de sesgos, no para despliegues de cara al público sin salvaguardas adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 71,0 GB y contiene tres cuantizaciones, por lo que cada versión individual es sustancialmente menor. Con 26,4B parámetros totales, una cuantización 4bit se sitúa aproximadamente en el rango de 13-15 GB de pesos, 6bit en torno a 20-22 GB y fp8 en torno a 26-28 GB, sin contar overhead de runtime ni caché KV para contexto largo.
- GPU recomendadas: el formato MLX-VLM está orientado a Apple Silicon (series M); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: en Mac con memoria unificada de 16 GB o superior para 4bit; 32 GB o más para 6bit y fp8. No hay datos para GPUs de consumo NVIDIA en esta variante.
- Opciones de despliegue: MLX-VLM (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX (este) | 26,4B totales / 3,4B activos | 1.048.576 | Apache-2.0 | safetensors MLX | Derivado abliterado, solo Apple Silicon |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | 1.048.576 | No disponible en la información | No disponible | Modelo base oficial |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo del modelo base; esto puede incrementar la probabilidad de generar contenido dañino o inapropiado y reduce las salvaguardas de seguridad. No es recomendable para despliegues públicos sin filtros adicionales.
- No se han publicado evaluaciones del impacto de la abliteración sobre capacidades (razonamiento, código, fidelidad factual).
- Riesgo de alucinación inherente a modelos de lenguaje; no hay datos específicos para esta variante.
- El contexto usable real depende de los ficheros, el runtime y la memoria disponible, y puede ser muy inferior al 1M declarado en equipos con poca RAM.
- Idiomas soportados no disponibles; el modelo base se describe como multilingüe pero no se enumeran idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base remite a una Acceptable Use Policy de Thinking Machines que puede aplicar restricciones adicionales.
- Formato MLX-VLM limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estándar para GPU NVIDIA en esta variante.
- El repositorio es un archivo con tres cuantizaciones; descargar el conjunto completo implica 71,0 GB, por lo que conviene seleccionar un único directorio.
- No hay información sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX
- Versión 4bit: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-4bit
- Versión 6bit: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-6bit
- Versión fp8-mxfp8: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuración oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Ficheros del repositorio: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/tree/main
