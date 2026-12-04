# 1bit-MONSTER/Zamba2-VL-2.7B-GGUF

## Resumen

Zamba2-VL-2.7B-GGUF es la conversión a formato GGUF del modelo multimodal Zamba2-VL-2.7B desarrollado por Zyphra, publicada por el usuario 1bit-MONSTER. El modelo combina el lenguaje Zamba2 de Zyphra con una torre de visión Qwen2.5-VL, lo que permite procesar tanto texto como imágenes en un único modelo de aproximadamente 3.830 millones de parámetros totales.

La relevancia de esta publicación radica en que facilita el despliegue del modelo en entornos con recursos limitados mediante cuantización GGUF, además de incluir una plantilla de chat que replica el comportamiento de imágenes del modelo original. El conversor es propio del proyecto 1bit engine, con validación de embeddings de visión frente a transformers (similitud coseno de 0,99989 en CPU y 0,99944 en Vulkan).

El repositorio incluye dos ficheros: el modelo de lenguaje en cuantización Q8_0 y la torre de visión en F16. La licencia Apache 2.0 se hereda del modelo base, lo que permite uso comercial sin restricciones adicionales. No obstante, la model card advierte de problemas conocidos en la GPU HRX de la versión 1bit OS v2026.49-rc1, tanto para texto como para imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zamba2 (lenguaje) + Qwen2.5-VL (torre de visión) |
| Parametros totales | 3.828.645.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje), F16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Zamba2-VL-2.7B de Zyphra combina un modelo de lenguaje Zamba2 con una torre de visión Qwen2.5-VL. Zamba2 es una arquitectura híbrida que alterna capas de atención con capas de espacio de estados (SSM), si bien la información proporcionada no detalla la proporción exacta ni la configuración de capas. La torre de visión Qwen2.5-VL se encarga de extraer embeddings visuales que se inyectan en el flujo del lenguaje.

La conversión a GGUF ha sido realizada por el proyecto 1bit engine mediante su propio conversor, con soporte para una plantilla de chat que coloca las imágenes de la misma forma que el modelo original de Zyphra. La validación reportada incluye comparación de embeddings de visión contra transformers (coseno por token de 0,99989 en CPU y 0,99944 en Vulkan) y una prueba cualitativa sobre una imagen sintética con formas geométricas y texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Comprensión de imágenes mediante la torre de visión Qwen2.5-VL.
- Descripción de contenido visual: formas, colores, texto y disposición espacial (validado con imagen sintética).
- Procesamiento conjunto de texto e imagen en una misma petición.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Soporte de plantilla de chat integrada para el formateo correcto de imágenes.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Descripción de imágenes en aplicaciones de accesibilidad: el modelo puede recibir una imagen y generar una descripción textual de sus elementos, formas y texto visible, útil para lectores de pantalla o asistentes de accesibilidad.
- Moderación de contenido visual: integrado en pipelines que reciben imágenes de usuario y necesitan una descripción textual previa para clasificación o revisión, aprovechando la torre de visión validada.
- Extracción de información de capturas de pantalla: el modelo responde a preguntas sobre layout y texto en imágenes sintéticas, lo que permite construir asistentes que interpreten interfaces o documentos escaneados.
- Prototipado de asistentes multimodales en local: al estar en formato GGUF y con cuantización Q8_0, puede desplegarse en estaciones de trabajo sin GPU dedicada mediante la ruta de CPU de llama.cpp o el motor 1bit.
- Evaluación de conversores GGUF: el repositorio sirve como referencia para validar la fidelidad de embeddings de visión en conversiones propias, con métricas de similitud coseno publicadas.
- Investigación en arquitecturas híbridas SSM-atención con visión: permite experimentar con Zamba2-VL en entornos de recursos limitados para estudiar el comportamiento de modelos híbridos multimodales.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integración en productos comerciales sin obligaciones de atribución adicionales más allá de las estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas de validación de la conversión: similitud coseno por token de 0,99989 en CPU y 0,99944 en Vulkan para los embeddings de visión frente a transformers, y una prueba cualitativa sobre una imagen sintética (cuadrado rojo, círculo azul y texto "HELLO 42") con respuesta correcta en cuanto a contenido y disposición.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5,4 GB en total (modelo Q8_0 más torre de visión F16); la inferencia requiere espacio para pesos y caché KV, por lo que se recomienda al menos 8 GB de memoria disponible para el conjunto.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona la GPU HRX (propietaria del ecosistema 1bit) con problemas conocidos en la versión v2026.49-rc1.
- GPU de consumidor: el tamaño reducido del modelo (3.830 millones de parámetros en Q8_0) sugiere que puede caber en GPUs de consumidor con 8 GB o más, aunque no se aportan mediciones concretas.
- Opciones de despliegue: motor 1bit (`1bit serve`), llama.cpp (fork de 1bit-MONSTER) con `--jinja` para usar la plantilla de chat integrada, y ruta de CPU (`--device cpu`) para imágenes.
- Limitación conocida: en la GPU HRX de 1bit OS v2026.49-rc1, las peticiones de texto devuelven "Compute error" por un nodo de copia de estado no soportado (engine#3491), y las peticiones de imagen abortan en la torre de visión (engine#3549). El texto funciona en otras rutas; `llama-bench` sigue ejecutándose.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Zamba2-VL-2.7B-GGUF (1bit-MONSTER) | 3.830 M | no disponible | Si (Qwen2.5-VL) | Apache 2.0 | GGUF |
| Zyphra/Zamba2-VL-2.7B (base) | 2.700 M (nominal) | no disponible | Si (Qwen2.5-VL) | Apache 2.0 | safetensors |
| Qwen2.5-VL (familia) | no disponible | no disponible | Si | no disponible | safetensors, GGUF |

La comparativa se limita al modelo base del que deriva y a la familia de la torre de visión, ya que la información proporcionada no incluye datos de rendimiento de alternativas comparables. No se dispone de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La GPU HRX de 1bit OS v2026.49-rc1 no puede servir esta arquitectura: las peticiones de texto devuelven "Compute error" por un nodo de copia de estado no soportado (engine#3491). Existe un fix para la misma clase de nodo (llama.cpp#510) incluido tras rc1, pero no se ha revalidado para Zamba2.
- Las peticiones de imagen abortan en la torre de visión sobre HRX (engine#3549); las imágenes solo funcionan en la ruta de CPU (`--device cpu`).
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni evaluación de seguridad del modelo.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe adecuado.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- El repositorio tiene 0 likes y 1.210 descargas, lo que indica una validación comunitaria limitada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Zyphra/Zamba2-VL-2.7B y de la torre Qwen2.5-VL para confirmar compatibilidad.
- Es una conversión de terceros, no una publicación oficial de Zyphra; la fidelidad depende del conversor de 1bit-MONSTER.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Zamba2-VL-2.7B-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-VL-2.7B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Pull request del conversor (llama.cpp #16): https://github.com/1bit-MONSTER/llama.cpp/pull/16
- Pull request del conversor (llama.cpp #17): https://github.com/1bit-MONSTER/llama.cpp/pull/17
- Issue de error de cómputo en HRX (engine#3491): https://github.com/1bit-MONSTER/engine/issues/3491
- Issue de error en torre de visión (engine#3549): https://github.com/1bit-MONSTER/engine/issues/3549
- Pull request de fix de nodo de copia de estado (llama.cpp#510): https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Familias de modelos 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del proyecto: https://huggingface.co/1bit-MONSTER#start-here
