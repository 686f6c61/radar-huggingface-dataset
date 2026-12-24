# djelia/sani-norm

## Resumen

Sani-Norm es un modelo de 39,6 millones de parámetros desarrollado por djelia, orientado a la extracción de características y a la normalización ortográfica de texto en bambara (bamanankan), una lengua de África Occidental. Emplea una arquitectura propia registrada bajo el identificador `sani_norm` dentro de la librería `transformers` (requiere `trust_remote_code`), con un tokenizador de nivel de bytes que gestiona cambios de código (code-switching) entre bambara y francés.

El modelo resuelve un problema concreto: la ausencia de ortografía estandarizada en bambara, donde coexisten variantes gráficas, errores de escritura y mezcla de texto francés en contextos reales (redes sociales, prensa, foros). Al normalizar y corregir la escritura, Sani-Norm actúa como paso previo para pipelines de clasificación, traducción, síntesis de voz o búsqueda en un idioma con recursos escasos.

Resulta relevante ahora porque los modelos multilingües convencionales apenas cubren el bambara y degradan su rendimiento cuando los textos presentan variación ortográfica. Sani-Norm se ofrece con licencia Apache 2.0 y acceso restringido (gated) en Hugging Face, con el asset de pesos ocupando 0,2 GB en formato `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `sani_norm` (código propio, `custom_code`, sobre la librería transformers) |
| Parametros totales | 39.626.997 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantizable con herramientas estándar) |
| Idiomas soportados | bambara (`bm`, bamanankan) y francés (`fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Sani-Norm declara el tipo de modelo `sani_norm`, lo que implica que la arquitectura no corresponde a un nombre estándar (llama, mistral, bert o qwen) y requiere código personalizado en el repositorio. Las etiquetas indican un enfoque de tokenización a nivel de bytes combinado con procesamiento de normalización de texto: es la configuración habitual cuando se busca robustez ante grafías no estandarizadas, caracteres fuera del vocabulario y mezcla de idiomas. La tarea declarada en el pipeline es `text-generation`, aunque las tags también incluyen `feature-extraction` y `text-normalization`.

Al tratarse de un modelo de 39,6 millones de parámetros, encaja en la categoría de modelos compactos (escala similar a los transformer pequeño de tipo 100-200M con vocabulario reducido o a arquitecturas encoder-decoder ligeras). El Hub no detalla el número de tokens de entrenamiento, la composición del corpus, ni si se empleó ajuste por RLHF, DPO o post-entrenamiento supervisado. Tampoco se documentan innovaciones técnicas más allá del propio tipo `sani_norm` y del tokenizador a nivel de bytes. Toda esta información debe marcarse como no disponible.

## Capacidades

- Normalización y corrección ortográfica de texto en bambara (bamanankan).
- Extracción de características (`feature-extraction`) para clasificación, embeddings o reranking sobre texto normalizado.
- Manejo de code-switching bambara-francés gracias a la tokenización a nivel de bytes y a la cobertura de ambos idiomas.
- Procesamiento robusto de texto informal: variantes gráficas, errores tipográficos y caracteres fuera de vocabulario.
- Generación de texto a nivel básico, según el pipeline declarado (`text-generation`).
- Funcionamiento como componente preprocesador que mejora la calidad de entrada de otros modelos (traducción, ASR, TTS, búsqueda).
- No dispone de tool calling, modo de razonamiento tipo think, capacidades multimodales ni agentes multi-paso (no documentado).

## Casos de uso

- **Preprocesado de pipelines de traducción bambara-francés**: situar Sani-Norm delante de un traductor neural permite reducir el ruido ortográfico de entrada, lo que mejora la alineación de vocabulario y la fidelidad de la salida, un problema crítico en lenguas con recursos escasos.
- **Clasificación de contenido en redes sociales**: normalizar publicaciones multilingües (bambara con francés intercalado) antes de pasar a un clasificador de sentimiento o de tópicos evita que un mismo mensaje se trate como un entidad distinta según su grafía.
- **Construcción de corpus y limpieza de datos**: depurar corpus a gran escala en bambara que recogen variantes ortográficas, duplicados y mezclas de idioma, generando un texto canónico para entrenar modelos posteriores.
- **Búsqueda y recuperación sobre prensa local**: aplicar la normalización como paso previo a la indexación para que una consulta escrita con una variante ortográfica encuentre documentos escritos con otra, algo que en bambara ocurre con frecuencia por falta de ortografía estandarizada.
- **Preprocesado para sistemas de síntesis de voz y ASR**: convertir transcripciones a una grafía canónica antes de entrenar modelos acústicos o de preparar texto para TTS, reduciendo el desajuste entre grafía y pronunciación.
- **Extracción de características para embeddings específicos de bambara**: usar el modelo como codificador para representaciones densas sobre las que entrenar clasificadores ligeros de bajo coste, adecuados para despliegue en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria estimada para inferencia: con 39,6 millones de parámetros en `fp32` (peso bruto de 158 MB) y `fp16` (79 MB), el modelo cabe holgadamente en GPUs con 1-2 GB de VRAM. En CPU es ejecutable con latencias por decena de milisegundos por frase.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4060 o RTX 4090 (por exceso) más que suficiente; tampoco requiere A100 ni H100 salvo en escenarios de batcheado masivo.
- Cabe en GPU de consumo y en portátiles con memoria unificada; también corre en CPU (adecuado para servidores de bajo coste).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía principal. El código personalizado impide usar directamente vLLM, llama.cpp, Ollama o TGI sin adaptar el modelo a arquitecturas estándar (no disponible el soporte oficial en estas herramientas).
- Latencia y throughput estimados: no disponibles en la documentación del Hub.

## Comparativa con modelos similares

No se han localizado en la información disponible modelos comparables directamente dirigidos a normalización de bambara con licencia abierta. El modelo guarda relación con herramientas multilingües ligeras de normalización y con encoders de baja capacidad, pero no hay descripción de alternativas concretas.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sani-Norm (`djelia/sani-norm`) | 39,6 M | no disponible | bm, fr | Apache 2.0 | Gated en HF |
| Alternativas de normalización específicas de bambara | no disponible | no disponible | no disponible | no disponible | no disponible |
| Encoders multilingües pequeños (p. ej. mBERT, XLM-R small) | 100-200 M | 512 | cientos (bambara muy marginal) | varias | abiertas |

## Limitaciones y advertencias

- El acceso está restringido (`gated`): es necesario aceptar las condiciones en Hugging Face para descargar los pesos.
- El código personalizado (`trust_remote_code`) expone el proceso de inferencia al código del repositorio; conviene auditar el `modeling_*.py` y `tokenization_*.py` antes de integrarlo en producción.
- La cobertura se limita a bambara y francés; fuera de ese par de idiomas el rendimiento es desconocido.
- Al ser un modelo orientado a normalización, puede reescribir variantes legítimas como errores, con riesgo de "sobre-normalización" en nombres propios o neologismos.
- Puede alucinar texto en tareas de generación libre al ser de tamaño muy reducido; no está pensado para diálogo generalista.
- No hay información sobre sesgos, composición del corpus de entrenamiento ni evaluación de robustez frente a variantes regionales del bambara.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, siempre que se respeten las condiciones de atribución del proyecto.
- El tamaño del repositorio (0,2 GB) incluye el modelo y su código; conviene comprobar los archivos exactos tras aceptar las condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/djelia/sani-norm
- Autor (perfil del proyecto): https://huggingface.co/djelia
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.
