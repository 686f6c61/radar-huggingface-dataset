# heabsy/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 es una cuantización en formato NVFP4 (FP4 de NVIDIA) del modelo heabsy/DeepSeek-V4.1-Flash-1214-Uncensored, un derivado "uncensored" de la familia DeepSeek-V4.1 Flash. Lo publica el usuario heabsy en Hugging Face y se distribuye con acceso restringido (gated), lo que obliga a aceptar condiciones antes de descargar los pesos. El pipeline declarado es image-text-to-text, por lo que el modelo maneja entradas de imagen y texto, y las etiquetas indican capacidades de razonamiento, tool calling y contexto largo sobre una arquitectura MoE.

La relevancia de esta ficha radica en que se trata de una variante cuantizada a 4 bits en formato NVFP4, pensada para reducir el espacio de pesos y acelerar la inferencia en hardware NVIDIA con soporte de FP4 (arquitecturas Blackwell y posteriores). El repositorio ocupa 429,0 GB, un tamaño que refleja un modelo de gran escala, aunque no se dispone de datos verificados sobre el número de parámetros totales ni activos. La licencia es una licencia propia del autor (heabsy-model-license), distinta de la licencia del modelo base original de DeepSeek, lo que introduce caveats importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiquetas del repositorio); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato FP4 de NVIDIA); el repositorio incluye etiquetas 8-bit y fp8 |
| Idiomas soportados | inglés y multilingüe (sin lista cerrada de idiomas) |
| Licencia | heabsy-model-license (licencia propia, acceso restringido/gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican una arquitectura de mezcla de expertos (MoE) con capacidades de razonamiento, tool calling y contexto largo, además de entrada multimodal imagen-texto. El modelo deriva de heabsy/DeepSeek-V4.1-Flash-1214-Uncensored, que a su vez es un ajuste "uncensored" de la familia DeepSeek-V4.1 Flash. Esta versión concreta aplica una cuantización NVFP4 sobre el modelo base, es decir, reduce los pesos a 4 bits en un formato optimizado para hardware NVIDIA con unidades FP4.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). Tampoco se documenta qué modificaciones concretas introduce el ajuste "uncensored" respecto al modelo original, más allá de la eliminación declarada de restricciones de contenido en las etiquetas.

## Capacidades

- Generación de texto conversacional multi-turno, según el pipeline y las etiquetas "conversational".
- Razonamiento explícito (etiqueta "reasoning"); se desconoce si emplea etiquetas think o un modo de pensamiento separado.
- Tool calling y function calling (etiqueta "tool-calling").
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text).
- Contexto largo (etiqueta "long-context", sin longitud concreta publicada).
- Soporte multilingüe, con inglés como idioma principal declarado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.

## Casos de uso

- Asistente conversacional multimodal: el modelo acepta imágenes y texto, por lo que puede emplearse en interfaces de chat que reciben capturas, documentos escaneados o fotografías junto a preguntas del usuario, manteniendo conversaciones multi-turno.
- Automatización de agentes con tool calling: la etiqueta "tool-calling" permite integrarlo en flujos donde el modelo decide qué función invocar (APIs, bases de datos, calculadoras) y encadena llamadas para resolver tareas.
- Procesamiento de documentos largos: la etiqueta "long-context" lo hace apto para resumir o extraer información de contratos, informes o expedientes extensos, aunque la ventana exacta no está publicada y debe verificarse antes de producción.
- Generación de código asistida: el razonamiento y el tool calling son útiles en asistentes de programación que consultan documentación o ejecutan pruebas mediante herramientas externas.
- Investigación sobre cuantización FP4: al ser una variante NVFP4, sirve para evaluar la degradación de calidad frente al modelo base en tareas de razonamiento y generación, comparando resultados con la versión sin cuantizar.
- Despliegue en infraestructura NVIDIA Blackwell: el formato NVFP4 está orientado a GPUs con soporte nativo de FP4, por lo que encaja en entornos de inferencia de alta densidad donde el ahorro de memoria y el throughput son críticos.
- Evaluación de modelos "uncensored": útil para estudiar el comportamiento de variantes sin filtros de contenido en entornos controlados de investigación, con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (429,0 GB) incluye todos los ficheros publicados y no permite inferir de forma fiable la VRAM necesaria, tal como advierte la propia ficha de Hugging Face.
- GPU recomendadas: no disponible. El formato NVFP4 requiere GPUs NVIDIA con soporte de FP4 (generación Blackwell o posterior); no se confirma compatibilidad con arquitecturas anteriores.
- ¿Cabe en GPU de consumo? No disponible; con un repositorio de 429 GB es improbable que quepa en una única GPU de consumo, pero no hay datos verificados.
- Opciones de despliegue: no disponible. Al ser safetensors en NVFP4, los motores habituales (vLLM, TensorRT-LLM, llama.cpp, Ollama, TGI) no están confirmados como compatibles en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| heabsy/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 | no disponible | no disponible | heabsy-model-license (gated) | Hugging Face, acceso restringido |
| heabsy/DeepSeek-V4.1-Flash-1214-Uncensored (base) | no disponible | no disponible | no disponible | Hugging Face |
| DeepSeek-V4.1 Flash (original) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto, rendimiento ni licencia con alternativas de la misma categoría; la información proporcionada no incluye fichas de modelos comparables.

## Limitaciones y advertencias

- La licencia heabsy-model-license es una licencia propia del autor; no se han detallado sus términos, por lo que el uso comercial requiere revisar el texto completo antes de adoptar el modelo.
- El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la automatización de descargas y la reproducibilidad.
- El ajuste "uncensored" implica que el modelo puede generar contenido que otros modelos rechazarían; esto conlleva riesgos legales, éticos y reputacionales en aplicaciones públicas.
- La cuantización NVFP4 puede degradar la calidad respecto al modelo base en tareas sensibles a la precisión numérica (matemáticas, razonamiento complejo); no hay benchmarks publicados que cuantifiquen esta pérdida.
- No se dispone de datos sobre sesgos, tasas de alucinación ni comportamiento en idiomas distintos del inglés.
- La longitud de contexto real no está publicada; la etiqueta "long-context" no especifica una cifra verificable.
- El formato NVFP4 depende de hardware NVIDIA con soporte FP4; en GPUs sin esa capacidad el modelo puede no ser ejecutable o requerir conversión.
- El repositorio tiene 429,0 GB, lo que exige infraestructura de almacenamiento y descarga considerable.
- No se documentan requisitos de despliegue ni compatibilidad con motores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/heabsy/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4
- Modelo base: https://huggingface.co/heabsy/DeepSeek-V4.1-Flash-1214-Uncensored
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
