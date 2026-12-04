# datalab-to/surya-ocr-2.5

## Resumen

Surya OCR 2.5 es un modelo de visión-lenguaje (VLM) de 689 millones de parámetros desarrollado por Datalab, especializado en reconocimiento óptico de caracteres (OCR) y análisis de maquetación de documentos. Convierte imágenes de páginas —PDF escaneados, formularios, artículos, periódicos o documentos manuscritos— en texto estructurado, Markdown y representaciones de layout con orden de lectura, resolución de tablas en HTML y estimación de tokens por región. Está construido sobre la arquitectura Qwen3.5, según la etiqueta `qwen3_5` del repositorio, y se distribuye en formato safetensors con un tamaño de repositorio de 1,4 GB.

El modelo destaca por su relación entre precisión y coste computacional: con menos de mil millones de parámetros alcanza 85,9 puntos en OmniParseBench y un 83,7 % en olmOCR-bench, situándose según el autor como el mejor modelo abierto por debajo de 1B en esa métrica. Además, procesa 4,5 páginas por segundo en una sola H100 a 192 DPI, con una mejora de 1,7x respecto a Surya 2 gracias al uso de decodificación multi-token (MTP).

Su relevancia actual reside en que cubre un caso de uso muy demandado en pipelines de datos y agentes —la digitalización fiable de documentos con estructura— sin exigir GPUs de gran tamaño, y con una arquitectura de despliegue ligera: el paquete `surya-ocr` actúa como cliente que delega la inferencia en vLLM, llama.cpp o MLX, sin dependencias ML pesadas en local. Soporta 15 idiomas declarados y una licencia OpenRAIL-M que permite uso comercial con restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basada en Qwen3.5 (etiqueta `qwen3_5`) |
| Parametros totales | 689.356.864 (≈689M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF posible vía llama.cpp, no confirmada por el autor) |
| Idiomas soportados | ar, bn, zh, en, fr, de, hi, it, ja, ko, fa, pt, ru, es, vi |
| Licencia | OpenRAIL-M (modelo); el codigo de `surya-ocr` es Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Surya OCR 2.5 es un VLM de tipo image-text-to-text construido sobre Qwen3.5, con 689M parámetros totales. El modelo recibe una imagen de página y genera secuencias de texto que codifican tanto el contenido OCR como anotaciones de maquetación (etiquetas de región como `Table`, `Picture`, `SectionHeader`, `Equation` o `Form`), orden de lectura y estimaciones de tokens. Las tablas se emiten como HTML con `<table>`, `<tr>`, `<th>`, `<td>` y celdas combinadas representadas mediante `colspan` y `rowspan`.

El autor no detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí se documenta una innovación técnica relevante: el uso de decodificación multi-token (MTP), que aporta una mejora de throughput de 1,7x respecto a Surya 2 en una H100. La integración de layout, OCR y orden de lectura en un único modelo generativo sustituye el pipeline clásico de detección de regiones + OCR por documento, simplificando el despliegue.

## Capacidades

- OCR multilingüe en 15 idiomas (árabe, bengalí, chino, inglés, francés, alemán, hindi, italiano, japonés, coreano, persa, portugués, ruso, español y vietnamita).
- Análisis de maquetación con etiquetas de región (`Table`, `Picture`, `SectionHeader`, `Equation`, `Form`, etc.), orden de lectura y estimación de tokens por bloque.
- Extracción de tablas en HTML, incluyendo celdas combinadas mediante `colspan` y `rowspan`.
- Conversión de documentos a Markdown estructurado.
- Procesamiento de documentos manuscritos, formularios gubernamentales, periódicos históricos, artículos matemáticos y documentación corporativa.
- Inferencia como cliente ligero: `surya-ocr` orquesta vLLM (Docker/Podman), `llama-server` (llama.cpp) o `mlx_vlm.server` (Apple Silicon) sin dependencias ML pesadas en local.
- Soporte de entrada image-text-to-text conversacional a través de la librería transformers.
- No se documenta soporte explícito de tool calling, agentes multi-paso ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización masiva de PDF escaneados: el modelo convierte páginas a Markdown con estructura preservada a 4,5 páginas/s en una H100, lo que permite procesar corpus de decenas de miles de páginas en horas con una sola GPU.
- Extracción de datos de formularios: gracias a la detección de regiones `Form` y a la salida estructurada, se pueden mapear campos de formularios fiscales o administrativos (incluido el ejemplo de formulario fiscal japonés) a esquemas JSON en pipelines de back office.
- Construcción de RAG sobre documentos corporativos: la combinación de OCR, layout y orden de lectura produce chunks con jerarquía semántica correcta, mejorando la recuperación en sistemas de preguntas y respuestas sobre contratos, informes y manuales.
- Procesamiento de tablas financieras y científicas: la salida HTML con `colspan`/`rowspan` permite reconstruir tablas complejas de artículos y balances para su carga en bases de datos o hojas de cálculo.
- Preservación de archivos históricos: el modelo maneja periódicos del siglo XIX y manuscritos (los ejemplos incluyen The Alpha de 1881 y cartas de la Library of Congress), lo que lo hace adecuado para proyectos de digitalización patrimonial.
- Ingesta de documentación multilingüe: con 74,9 % en un benchmark interno de 91 idiomas y 15 idiomas declarados, sirve para normalizar documentación internacional en una única representación Markdown antes de traducción o análisis.
- Despliegue en estaciones de trabajo Apple Silicon: mediante `mlx_vlm.server`, equipos con chip M-series pueden ejecutar OCR local sin GPU dedicada, útil para procesamiento de documentos sensibles que no pueden salir de la organización.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| OmniParseBench | 85,9 |
| olmOCR-bench | 83,7 % |
| Benchmark interno multilingüe (91 idiomas) | 74,9 % |
| Throughput en 1x H100 a 192 DPI | 4,5 páginas/s |
| Mejora vs. Surya 2 (con MTP) | 1,7x |

El autor afirma que 85,9 en OmniParseBench es la puntuación más alta entre los modelos abiertos de menos de 1B parámetros evaluados por Datalab. No se proporcionan resultados desglosados por tarea (tablas, fórmulas, manuscritos) ni comparaciones numéricas con modelos competidores concretos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 689M parámetros en safetensors (aproximadamente 1,4 GB en fp16), el modelo requiere del orden de 2-4 GB de VRAM para los pesos, más memoria para el procesamiento de imágenes y el KV cache; la cifra exacta no está publicada.
- GPU recomendadas: H100 para máximo throughput (4,5 páginas/s a 192 DPI); A100 y L40S como alternativas de centro de datos; RTX 4090 y GPUs consumer de 8 GB o más deberían acomodar el modelo en fp16.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo; se espera funcionamiento en RTX 3060/4060 de 8 GB o superiores, aunque el rendimiento no está documentado para esas tarjetas.
- Opciones de despliegue: vLLM (vía Docker o Podman), `llama-server` de llama.cpp y `mlx_vlm.server` en Apple Silicon; el paquete `surya-ocr` actúa como cliente orquestador.
- Latencia y throughput: 4,5 páginas/s en una H100 a 192 DPI con MTP; no se publican cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Surya OCR 2.5 | 689M | no disponible | 85,9 OmniParseBench; 83,7 % olmOCR-bench | OpenRAIL-M | Hugging Face |
| Surya 2 | no disponible | no disponible | 1,7x menor throughput que 2.5 | no disponible | Referenciado por el autor |
| Chandra (Datalab) | no disponible | no disponible | Modelo de mayor precisión de Datalab, sin cifras en esta ficha | no disponible | GitHub datalab-to/chandra |

No se dispone en la información proporcionada de datos numéricos de modelos competidores de la misma categoría (por ejemplo, otros VLM de OCR como olmOCR o similares) para establecer una comparación cuantitativa rigurosa. La comparación con Surya 2 se limita a la mejora de throughput indicada por el autor.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la información disponible; al entrenarse sobre documentos, puede heredar sesgos de representación de los corpus utilizados.
- Riesgo de alucinación inherente a los modelos generativos: en regiones de baja calidad, texto manuscrito o tablas complejas puede generar contenido plausible pero incorrecto, por lo que se recomienda validación en flujos críticos.
- La longitud de contexto no está publicada, lo que dificulta planificar el procesamiento de páginas muy densas o de documentos de varias páginas en una sola pasada.
- Cobertura lingüística limitada a 15 idiomas declarados; el rendimiento en idiomas no listados no está garantizado.
- Licencia OpenRAIL-M: permite uso comercial pero impone restricciones de uso (cláusulas de uso responsable); es necesario revisar el archivo LICENSE antes de integrarlo en productos. El código de `surya-ocr` es Apache 2.0, pero los pesos no.
- El despliegue requiere un servidor de inferencia externo (vLLM, llama.cpp o MLX); no es un paquete autónomo con backend ML embebido, lo que añade complejidad operativa.
- No se documentan garantías de precisión para documentos con resoluciones inferiores a las de referencia (192 DPI) ni para imágenes degradadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/datalab-to/surya-ocr-2.5
- Página principal de Datalab: https://www.datalab.to
- Documentación: https://docs.datalab.to
- Playground público: https://www.datalab.to/playground
- Comunidad en Slack: https://www.datalab.to/community
- Precios y licencias: https://www.datalab.to/pricing
- Dataset OmniParseBench: https://huggingface.co/datasets/datalab-to/omni_parse_bench
- Dataset olmOCR-bench: https://huggingface.co/datasets/allenai/olmOCR-bench
- Dataset ParseBench: https://huggingface.co/datasets/llamaindex/ParseBench
- Repositorio de Chandra: https://github.com/datalab-to/chandra
