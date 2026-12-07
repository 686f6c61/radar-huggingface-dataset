# Lucasgitguy-co/lfm3-vl-2b-heretic

## Resumen

LFM3-VL 2B Heretic es un ajuste fino del modelo vision-lenguaje LFM3-VL-2B de LiquidAI, publicado por el usuario independiente Lucasgitguy-co. Se trata de una variante "heretic", un tipo de ajuste orientado a reducir los rechazos y el comportamiento excesivamente cauteloso del modelo base, manteniendo la arquitectura original. El checkpoint se distribuye en formato Safetensors BF16 e incluye el modelo de lenguaje, el codificador de visión, el proyector y el código personalizado necesario para su carga.

El modelo resuelve tareas de image-text-to-text (entrada de imagen y texto, salida de texto) y conserva el pipeline conversacional del original. Con 1.918.181.888 parámetros totales y un tamaño de repositorio de 3,9 GB, es un modelo compacto apto para despliegues con requisitos moderados de memoria. La relevancia actual radica en que ofrece una alternativa con menos restricciones conversacionales sobre una base multimodal pequeña, aunque con la advertencia de que la documentación técnica sobre entrenamiento y evaluación es escasa.

Cabe señalar que la model card no documenta el procedimiento de entrenamiento, los datos utilizados ni resultados de benchmarks. La información disponible se limita a la configuración del repositorio, los archivos incluidos y las referencias al modelo base. Esto condiciona cualquier evaluación rigurosa de su calidad real frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3VlForConditionalGeneration (vision-lenguaje, transformer multimodal con codificador de vision y proyector) |
| Parametros totales | 1.918.181.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF dinamico y MLX 4-bit en repositorios derivados |
| Idiomas soportados | en |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (BF16); GGUF y MLX en variantes separadas |

## Arquitectura y entrenamiento

El modelo emplea la clase `Lfm3VlForConditionalGeneration`, que combina un modelo de lenguaje con un codificador de visión y un proyector que alinea las representaciones visuales con el espacio del lenguaje. Requiere Transformers 5.21.0 o compatible y el uso de `trust_remote_code=True`, ya que incluye código de modelo personalizado en el repositorio. Los pesos están en BF16 y el repositorio incluye tokenizer, configuración del processor y plantilla de chat.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. El ajuste "heretic" se asocia típicamente a la reducción de comportamientos de rechazo, pero la model card no detalla la metodología concreta empleada. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen y texto).
- Comprensión de imágenes y respuesta conversacional en formato image-text-to-text.
- Conversación multi-turno según la plantilla de chat incluida.
- Capacidades de razonamiento y descripción visual derivadas del modelo base LFM3-VL-2B.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Modo thinking, visión o audio especial: no disponible; solo se confirma entrada de imagen y texto.

## Casos de uso

- Descripción automática de imágenes: el modelo puede generar descripciones textuales de fotografías o capturas, útil para accesibilidad o catalogación de contenido visual.
- Moderación de contenido con menor tasa de rechazo: al ser una variante "heretic", puede emplearse en escenarios donde se requiere analizar imágenes sensibles sin respuestas evasivas, siempre con supervisión humana.
- Asistencia en tareas de documentación técnica: interpretación de diagramas o capturas de pantalla para generar explicaciones en inglés.
- Prototipado de aplicaciones multimodales: su tamaño compacto (1,9 mil millones de parámetros) permite iterar rápidamente en entornos de desarrollo con GPU de gama media.
- Extracción de información de imágenes en pipelines de datos: lectura de gráficos o tablas en imágenes para convertirlos en texto estructurado, sujeto a validación posterior.
- Investigación sobre alineación y comportamiento de rechazo: comparación del modelo heretic frente al original para estudiar cómo cambia la tasa de negativas ante peticiones.
- Despliegue en local con cuantización: las variantes GGUF y MLX 4-bit permiten ejecución en equipos de consumo para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los datos de entrenamiento, el procedimiento y los resultados de evaluación no están documentados en los artefactos inspeccionados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,8 GB solo para pesos, más memoria para activaciones y caché KV; se recomienda al menos 8 GB de VRAM para un uso cómodo.
- VRAM estimada en cuantización GGUF o MLX 4-bit: del orden de 1,5 a 2,5 GB para pesos, según la variante.
- GPU recomendadas: A100 o H100 para despliegues de producción en BF16; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU de consumo: sí, especialmente con las variantes GGUF y MLX 4-bit; en BF16 requiere tarjetas con 8 GB o más.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; llama.cpp u Ollama mediante el repositorio GGUF; MLX para Apple Silicon; vLLM y TGI no confirmados para esta arquitectura personalizada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL 2B Heretic | 1.918.181.888 | no disponible | LFM Open License v1.0 | Hugging Face (Safetensors, GGUF, MLX) |
| LiquidAI/LFM3-VL-2B (base) | no disponible en la informacion | no disponible | LFM Open License v1.0 | Hugging Face |
| Otros modelos vision-lenguaje de ~2B | no disponible | no disponible | variable | no disponible |

La comparación con alternativas de la misma categoría no puede completarse con datos verificables a partir de la información proporcionada. El modelo base de LiquidAI es la referencia directa, pero no se dispone de sus especificaciones detalladas ni de resultados comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo base entrenado principalmente en inglés, es probable que herede sesgos culturales y lingüísticos de este.
- Riesgo de alucinación: presente como en cualquier modelo generativo; la variante "heretic" puede aumentar la probabilidad de respuestas no filtradas, lo que exige validación en producción.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto no está especificada.
- Restricciones de licencia: la LFM Open License v1.0 impone limitaciones de uso comercial que se aplican también a los derivados; este modelo no es Apache-2.0. Es necesario revisar los términos antes de un uso comercial.
- Código personalizado: la carga con `trust_remote_code=True` ejecuta código Python del repositorio, lo que supone un riesgo de seguridad que debe evaluarse.
- Falta de documentación: no hay información sobre datos de entrenamiento, evaluación ni metodología del ajuste, lo que dificulta la reproducibilidad y la confianza en su calidad.
- Autor independiente: el modelo no está respaldado por LiquidAI; la responsabilidad del ajuste recae en el publicador.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Lucasgitguy-co/lfm3-vl-2b-heretic)
- [Modelo base LiquidAI/LFM3-VL-2B](https://huggingface.co/LiquidAI/LFM3-VL-2B)
- [Variante GGUF](https://huggingface.co/Lucasgitguy-co/lfm3-vl-2b-heretic-gguf)
- [Variante MLX 4-bit](https://huggingface.co/Lucasgitguy-co/lfm3-vl-2b-heretic-mlx-4bit)
- [Coleccion LFM vision-language](https://huggingface.co/collections/Lucasgitguy-co/lfm-vision-language-6aef2dcb0a92787c93414433)
- [Herramienta lvw-calibrate](https://github.com/Gitguy268/lvw-calibrate)
