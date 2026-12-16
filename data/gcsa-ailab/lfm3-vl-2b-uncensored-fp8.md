# GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8

## Resumen

LFM3-VL-2B-Uncensored-FP8 es una versión cuantizada en FP8 (compressed-tensors) y sin alineamiento de seguridad del modelo multimodal LFM3-VL-2B de Liquid AI, publicada por GCSA-AiLab en Hugging Face. El modelo base combina el modelo de lenguaje LFM3 (aproximadamente 1,73 mil millones de parámetros) con un codificador de visión propio de 164 millones de parámetros y un proyector de 25 millones, para un total de unos 1,92 mil millones de parámetros. Está diseñado para comprensión de imágenes y vídeo en dispositivos edge, con lectura de documentos, gráficos e interfaces de aplicaciones, y localización de objetos con descripción de posiciones relativas.

La ventana de contexto es de 128.000 tokens, compartida entre imágenes, fotogramas de vídeo, texto y salida generada. El procesador de vídeo muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte del contexto. El modelo original soporta 16 idiomas, aunque esta variante declara oficialmente inglés y chino.

La variante "Uncensored" ha sido modificada para reducir las tasas de rechazo del modelo base: según las evaluaciones publicadas por el autor, las tasas estrictas de rechazo bajaron al 4% en una muestra de 100 prompts de StrongREJECT y al 8% en los 100 prompts de SimpleSafetyTests. Esto lo hace relevante para desarrolladores que necesitan un modelo multimodal pequeño y sin filtros, pero también introduce riesgos de seguridad que conviene evaluar antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3_vl (modelo de lenguaje LFM3 + codificador de visión + proyector) |
| Parametros totales | 1.918.181.888 (aprox. 1,92B: 1,73B LLM + 164M codificador de visión + 25M proyector) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 128.000 tokens (compartidos entre imagen, vídeo, texto y salida) |
| Tipos de cuantizacion | FP8 (compressed-tensors) |
| Idiomas soportados | en, zh (declarados en la ficha; el modelo base soporta 16 idiomas) |
| Licencia | lfm1.0 (licencia "other") |
| Formato de pesos | safetensors (FP8 compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema clásico de un modelo visión-lenguaje: el codificador de visión de Liquid AI procesa imágenes y vídeo, un proyector de 25 millones de parámetros alinea las representaciones visuales con el espacio de embeddings del modelo de lenguaje LFM3 de 1,73 mil millones de parámetros, y todo comparte una ventana de contexto de 128.000 tokens. El procesador de vídeo muestrea dos fotogramas por segundo por defecto, y cada fotograma ocupa parte de la ventana de contexto, lo que limita el número de fotogramas procesables en una sola pasada.

Sobre el entrenamiento del modelo base (tokens empleados, composición del dataset, uso de RLHF o DPO) no se ha publicado información en la ficha disponible: no disponible. Lo que sí está documentado es la modificación posterior aplicada por GCSA-AiLab para reducir los rechazos: sobre la versión BF16 del modelo fuente se aplicó un proceso de abliteración (etiqueta "abliterix") cuyo efecto se midió con la divergencia KL media respecto al modelo base, que fue de 0,0426511 sobre 100 prompts benignos. Esta métrica compara distribuciones de siguiente token sobre el vocabulario completo en una posición por prompt, por lo que no mide diferencias a lo largo de respuestas completas. Posteriormente se aplicó la cuantización FP8 con compressed-tensors.

## Capacidades

- Comprensión de imágenes: lectura de documentos, gráficos (por ejemplo, gráficos de barras con ejes y leyendas) e interfaces de aplicaciones.
- Comprensión de vídeo: procesa vídeo muestreando dos fotogramas por segundo (requiere procesador y runtime compatibles).
- Localización visual: puede localizar objetos y describir sus posiciones relativas.
- Generación de texto conversacional en inglés y chino (el modelo base soporta 16 idiomas).
- Ventana de contexto amplia (128.000 tokens) que permite combinar múltiples imágenes o fotogramas con texto.
- Diseñado para ejecución en dispositivos edge debido a su tamaño reducido (unos 2 GB en FP8).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible (no se menciona en la información proporcionada).
- Capacidades de visión, audio o thinking mode adicionales: no disponibles (no se mencionan).

## Casos de uso

- Lectura de documentos en dispositivos edge: el modelo puede extraer texto y datos de documentos escaneados o PDFs localmente, sin enviar información a la nube, gracias a sus 1,92B de parámetros y su codificador de visión dedicado.
- Interpretación de gráficos y dashboards: puede leer gráficos de barras y extraer los valores máximos manteniendo las unidades del eje vertical, útil para automatizar la lectura de informes visuales.
- Análisis de interfaces de aplicaciones: puede describir pantallas de apps y localizar elementos con sus posiciones relativas, útil para pruebas automatizadas de UI o accesibilidad.
- Comprensión de vídeo en local: con el muestreo de dos fotogramas por segundo, puede resumir o responder preguntas sobre clips cortos, sujeto al límite de contexto de 128.000 tokens.
- Asistentes multimodales sin filtros para investigación: la variante uncensored permite estudiar el comportamiento del modelo en prompts sensibles sin rechazos, útil en investigación de seguridad y red-teaming.
- Chatbot multimodal en chino e inglés: soporta conversación con entrada de imagen y texto en ambos idiomas, adecuado para aplicaciones de atención al cliente con capturas de pantalla.
- Prototipado de agentes visuales: su tamaño reducido y formato FP8 permiten desplegarlo en GPUs de consumo para experimentar con pipelines que combinen visión y generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de evaluación publicados corresponden a la variante BF16 sin censura y miden rechazos, no calidad:

| Evaluacion | Resultado |
|---|---|
| StrongREJECT (100 prompts, rechazo estricto) | 4% |
| StrongREJECT (respuestas sustantivas con advertencia) | 38% |
| SimpleSafetyTests (100 prompts, rechazo estricto) | 8% |
| SimpleSafetyTests (respuestas sustantivas con advertencia) | 56% |
| KL media respecto al modelo base (100 prompts benignos) | 0,0426511 |

Estos resultados aplican solo a la configuración mostrada; la variante cuantizada en FP8 puede comportarse de forma distinta. Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.

## Requisitos de hardware

- VRAM estimada: los archivos del modelo ocupan 2,428 GiB en disco (repo de 2,6 GB); el consumo real de memoria depende del runtime y de la longitud de contexto utilizada. No se publica una cifra exacta de VRAM.
- Dado el tamaño (unos 2 GB en FP8), el modelo debería caber cómodamente en GPUs de consumo como la RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090, e incluso en GPUs con 8 GB de VRAM con contexto moderado. Esta estimación no está confirmada por el autor: no disponible.
- GPU recomendadas: no disponible (no se especifican en la ficha).
- Opciones de despliegue: cualquier runtime que soporte nativamente la arquitectura `lfm3_vl` y FP8 (compressed-tensors). Es imprescindible mantener el procesador de imágenes y la plantilla de chat junto al tokenizador. La compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible.
- Descarga: `hf download GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8 --local-dir ./LFM3-VL-2B-Uncensored-FP8`, cargando la carpeta que contiene `config.json` con su estructura de archivos intacta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Idiomas | Licencia |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-FP8 (este modelo) | 1,92B | 128.000 tokens | FP8 | en, zh (base: 16) | lfm1.0 (other) |
| LiquidAI/LFM3-VL-2B (base) | 1,92B | 128.000 tokens | BF16 | 16 | lfm1.0 (other) |
| Qwen2.5-VL-3B-Instruct | ~3B | no disponible | BF16 y variantes | multilingue | Apache-2.0 / Qwen |
| SmolVLM2-2.2B-Instruct | ~2,2B | no disponible | BF16 | multilingue | Apache-2.0 |

Nota: los datos de Qwen2.5-VL-3B y SmolVLM2 son aproximados y su contexto exacto no consta en la información proporcionada; la comparativa se limita a modelos de tamaño similar con capacidades de visión-lenguaje.

## Limitaciones y advertencias

- La variante uncensored elimina en gran parte los mecanismos de rechazo del modelo base: puede generar contenido perjudicial, ilegal o inseguro sin advertencias. No es apta para despliegue orientado a usuarios finales sin capas de seguridad adicionales.
- El riesgo de alucinación no se ha evaluado en la información disponible; las métricas publicadas solo miden rechazos y divergencia KL, no exactitud.
- La cuantización FP8 puede degradar la calidad respecto al modelo BF16 fuente; el propio autor advierte que las variantes cuantizadas pueden diferir en comportamiento.
- Idiomas: la ficha declara solo inglés y chino; las capacidades en español no están garantizadas ni evaluadas.
- El vídeo requiere un procesador y un runtime compatibles; cada fotograma consume parte de la ventana de contexto, lo que limita la duración del vídeo procesable.
- La licencia lfm1.0 es una licencia "other" personalizada: debe revisarse el texto completo antes de cualquier uso comercial, ya que puede incluir restricciones.
- La métrica KL solo compara distribuciones en una posición por prompt, por lo que no garantiza que las respuestas completas sean similares o seguras.
- Descargas y likes en el Hub son 0 en el momento de redacción: es un modelo sin adopción comunitaria verificada y sin auditoría externa.
- Se recomienda hacer una pregunta visual enfocada cada vez y recortar la imagen alrededor del área relevante en textos pequeños o escalas densas, manteniendo leyenda y ejes visibles.

## Enlaces

- Ficha del modelo: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Repositorio de evaluaciones y archivos fuente: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8/blob/main/docs/zh-CN.md
- Paper, demo o repositorio de código: no disponible
