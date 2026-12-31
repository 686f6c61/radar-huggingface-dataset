# AnosVoldigoad1/Qwen3.5-2B

## Resumen

Qwen3.5-2B es una distribución cuantizada del modelo base Qwen3.5-2B, publicada por el usuario AnosVoldigoad1 bajo licencia Apache 2.0. El repositorio consolida en un único espacio varias versiones optimizadas del modelo: conversiones a INT8 con la técnica ConvRot en formato safetensors y variantes GGUF (Q4_K_M y Q8_0) para su uso con llama.cpp, además de una línea paralela denominada "heretic" y el proyecto multimodal mmproj.

El problema que resuelve es la fragmentación de formatos: en lugar de distribuir binarios dispersos, ofrece un paquete unificado pensado para las aplicaciones PAI Image Studio, PAI LLM Hub y PAI Pocket. El peso total de los parámetros según los metadatos del Hub es de 1.881.825.088 (~1,88 mil millones), lo que lo sitúa en la categoría de modelos pequeños aptos para GPUs de consumo.

El repositorio ocupa 13,5 GB, cifra coherente con la inclusión de múltiples cuantizaciones duplicadas (INT8 y GGUF) más los archivos de proyección multimodal. No consta información publicada sobre arquitectura del modelo base, longitud de contexto ni resultados de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.881.825.088 (~1,88B, según metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8-ConvRot (safetensors), GGUF Q4_K_M, GGUF Q8_0, mmproj F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base en la documentación disponible: no consta si emplea transformer denso, atención lineal o algún diseño híbrido. Tampoco se describen el número de tokens de entrenamiento ni la composición del dataset.

Lo que sí detalla la model card es el proceso de adaptación: el modelo se ofrece en dos formatos principales. Por un lado, una cuantización INT8 mediante la técnica ConvRot, destinada a PAI Image Studio. Por otro, cuantizaciones GGUF Q4_K_M, Q8_0 y un archivo mmproj-F16 para llama.cpp, orientadas a PAI LLM Hub y PAI Pocket. El tag `imatrix` indica que las GGUF se generaron con matriz de importancia. Las variantes "heretic" son cuantizaciones paralelas cuyo procedimiento específico no se documenta.

## Capacidades

- Generación de texto conversacional (el tag `conversational` sugiere fine-tuning para diálogo).
- Inferencia en formato GGUF mediante llama.cpp.
- Inferencia en runtime INT8-ConvRot dentro del ecosistema PAI.
- Soporte multimodal parcial: la presencia de `mmproj-F16.gguf` apunta a integración de visión, aunque no se especifica el encoder ni su entrenamiento.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento extendido ni matemáticas avanzadas.

## Casos de uso

- **Chat local en equipos modestos**: al existir Q4_K_M y Q8_0 en GGUF, puede ejecutarse con llama.cpp u Ollama en un portátil con GPU integrada o CPU moderno, reduciendo el consumo al rango de unos 1,2–2,1 GB de memoria según cuantización.
- **Integración en PAI LLM Hub**: el paquete está explícitamente diseñado para ser consumido por esa aplicación, lo que simplifica el despliegue sin necesidad de convertir formatos.
- **Experimentos de cuantización**: los archivos ConvRot INT8 permiten comparar fidelidad frente a cuantizaciones GGUF en el mismo contexto experimental dentro de PAI Image Studio.
- **Prototipado de pipelines multimodales**: el archivo mmproj-F16 permite conectar un encoder de visión a llama.cpp para tareas de descripción de imágenes y preguntas sobre capturas, siempre que el usuario aporte el componente de visión.
- **Prototipos de agentes conversacionales**: al ser un modelo de unos 1,88B parámetros, es viable para bucles de razonamiento cortos en entornos de pruebas, aunque no se garantiza calidad de tool calling.
- **Investigación sobre alineación y refuerzo**: las variantes "heretic" (terminología asociada a modelos con restricciones de seguridad relajadas) pueden servir como objeto de estudio comparativo en experimentos de seguridad de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**:
  - Q4_K_M (aprox. 4 bits/peso): en torno a 1,2–1,5 GB.
  - Q8_0: aproximadamente 2,0–2,3 GB.
  - INT8-ConvRot en safetensors: cerca de 2,1 GB más overhead de runtime.
- **GPUs recomendadas**: cualquier GPU con más de 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100/H100 sobran para este tamaño). Las cuantizaciones GGUF funcionan bien en CPU con llama.cpp.
- **Consumer GPU**: sí, cabe en prácticamente cualquier GPU doméstica de los últimos cinco años.
- **Despliegue**: llama.cpp, Ollama y los runtimes propios de PAI Studio. No consta soporte explícito para vLLM ni TGI en la documentación.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B (esta ficha) | ~1,88B | no disponible | safetensors INT8, GGUF | Apache 2.0 | Suites PAI |
| Modelo base Qwen3.5-2B | ~1,88B | no disponible | safetensors FP16 | Apache 2.0 | Referencia original |
| Gemma 2 2B | ~2B | 8K | safetensors, GGUF | Gemma license | Alternativa similar de tamaño |
| Llama 3.2 1B | ~1,2B | 128K | safetensors, GGUF | Llama custom | Menor, contexto mayor |

La comparativa de rendimiento no puede establecerse por la ausencia de benchmarks en la información disponible.

## Limitaciones y advertencias

- **Sin información de entrenamiento**: no consta número de tokens ni composición del corpus, por lo que los sesgos no pueden evaluarse con rigor.
- **Riesgo de alucinación**: esperable en un modelo de ~1,88B parámetros, aunque no hay mediciones publicadas.
- **Contexto e idiomas desconocidos**: no se declara la ventana de contexto ni la lista de idiomas; el uso multilingüe no está garantizado.
- **Etiquetas de seguridad relajadas**: las variantes "heretic" sugieren que se ha reducido o eliminado el filtrado de contenido; conviene extremar el control en producción.
- **Compatibilidad restringida**: el conjunto está orientado a las aplicaciones PAI; otros entornos (vLLM, TGI, TRT-LLM) no están documentados.
- **Repositorio de autor comunitario**: sin telemetría de uso (0 descargas, 0 likes) y sin revisión exhaustiva de la procedencia de los pesos, aunque la licencia declarada es Apache 2.0.
- **Tamaño del repo (13,5 GB)**: implica redundancia por duplicar cuantizaciones; revisar disco antes de clonar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AnosVoldigoad1/Qwen3.5-2B
- Colección PAI Suite: https://huggingface.co/P-AI-Studio
- Sin paper, blog o repo adicional disponible en la información proporcionada.
