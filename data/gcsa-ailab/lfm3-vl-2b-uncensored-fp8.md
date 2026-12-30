# GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8

## Resumen
LFM3-VL-2B-Uncensored-FP8 es una variante cuantizada en FP8 del modelo multimodal LiquidAI/LFM3-VL-2B, distribuida por GCSA-AiLab. El modelo base combina un lenguaje de unos 1,73B de parámetros con un codificador de visión de 164M y un proyector de 25M, totalizando 1.918.181.888 parámetros y ofreciendo una ventana de contexto de 128.000 tokens compartida entre imágenes, fotogramas de vídeo, texto y salida generada. El pipeline es image-text-to-text y su uso previsto es la comprensión de imagen y vídeo en dispositivos de borde.
La modificación "Uncensored" elimina buena parte de los filtros de rechazo del modelo original (el propio autor reporta tasas de rechazo estricto del 4% en StrongREJECT y del 8% en SimpleSafetyTests sobre una muestra de 100 y 100 prompts), lo que lo orienta a investigación y entornos controlados más que a producción pública. Esta versión FP8 reduce el tamaño en disco a unos 2,428 GiB frente al BF16 original, facilitando su despliegue con runtimes que soportan compressed-tensors.
Es relevante ahora porque permite prototipar aplicaciones multimodal en GPU de gama consumidora o en edge con el formato lfm3_vl de LiquidAI, aunque con las advertencias legales y éticas de la licencia lfm1.0 y del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (modelo de lenguaje LiquidAI + codificador de visión + proyector); tipo exacto de transformer/SEM no disponible |
| Parametros totales | 1.918.181.888 (~1,92B): ~1,73B lenguaje, ~164M vision encoder, ~25M projector |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens compartidos entre imágenes, fotogramas de vídeo, texto y salida |
| Tipos de cuantizacion | FP8 (compressed-tensors); original disponible en BF16 |
| Idiomas soportados | en, zh (el modelo card original indica 16 idiomas para el base) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (transformers, compatible con compressed-tensors) |

## Arquitectura y entrenamiento
El modelo es un modelo multimodal de texto-imagen: combina un tronco de lenguaje LFM3 de ~1,73B, un codificador visual de ~164M y un proyector de ~25M que alinea ambos espacios. La ventana de contexto de 128.000 tokens se reparte entre texto, tokens visuales de imágenes y fotogramas de vídeo (el procesador de vídeo upstream muestrea 2 FPS por defecto, consumiendo cada fotograma parte del contexto). Esta versión concreta ha sido cuantizada a FP8 mediante compressed-tensors para reducir el tamaño en disco a ~2,428 GiB.
El modelo original no publica en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset ni si se aplicó RLHF/DPO. La variante Uncensored se ha producido mediante la técnica "abliterix" (abliteration) sobre el modelo base, removiendo parcialmente los mecanismos de rechazo. El autor reporta evaluaciones sobre muestras de 100 prompts: StrongREJECT con 4% de rechazo estricto y 38% de respuestas sustantivas con advertencias; SimpleSafetyTests con 8% de rechazo estricto y 56% de respuestas sustantivas con advertencias. La divergencia KL media entre base y modificado en 100 prompts benignos es 0,0426511 (medida a un solo posición de token por prompt).

## Capacidades
- Generación de texto y razonamiento multimodal a partir de imágenes y vídeo.
- Comprensión de documentos, gráficos y capturas de aplicaciones (lectura de texto en imagen, interpretación de ejes y leyendas).
- Localización de objetos y descripción de posiciones relativas entre ellos.
- Entrada de vídeo (requiere procesador y runtime compatibles; muestreo por defecto de 2 FPS).
- Conversación multi-turno gracias a la ventana compartida de 128.000 tokens.
- Soporte multilingüe limitado: inglés y chino declarados en la model card de esta variante (el base anuncia 16 idiomas).
- Capacidad de razonamiento secuencial y análisis detallado de figuras si se formula una pregunta visual enfocada por turno.
- No consta soporte explícito de tool calling, function calling ni agentes multi-paso en la información proporcionada.

## Casos de uso
- **Análisis de gráficos y documentación técnica:** el modelo puede leer tablas, ejes y leyendas en capturas y responder preguntas concretas (por ejemplo, identificar los dos meses de mayor consumo eléctrico). Adecuado por su entrenamiento específico en documentos y charts y su ventana amplia para pegar varias figuras.
- **Inspección de capturas de aplicaciones en desarrollo/QA:** permite describir estados de pantalla, localizar botones y describir relaciones espaciales entre elementos. Útil como asistente interno en pipelines de QA visual sobre imágenes subidas por testers.
- **Descripción y clasificación de imágenes en edge:** su tamaño cuantizado (~2,4 GiB en disco) y el formato FP8 lo hacen viable en dispositivos con poca memoria para etiquetado preliminar o resúmenes de imágenes.
- **Análisis ligero de vídeo (2 FPS por defecto):** seguimiento aproximado de eventos en clips cortos, útil en prototipos de videovigilancia o análisis de material de archivo, siempre que se gestione el consumo de tokens por fotograma.
- **Investigación en seguridad y red-teaming:** la versión Uncensored permite estudiar tasas de rechazo, comportamientos frente a prompts sensibles y efectividad de abliteration, comparando con el modelo BF16 base.
- **Asistente interno de recuperación de información visual:** combinando OCR débil (descripción) con la ventana de 128k, útil para resúmenes de capturas de reuniones o presentaciones.
- **Generación de descripciones para accesibilidad:** producir alt-text y resúmenes estructurados de imágenes complejas en entornos cerrados, revisando siempre la salida por el riesgo de alucinación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos reportados son las tasas de rechazo (4% StrongREJECT, 8% SimpleSafetyTests), las respuestas con advertencias (38% y 56%) y la divergencia KL de 0,0426511 en 100 prompts benignos frente al base. No hay cifras de MMLU, HumanEval, GSM8K ni de benchmarks visuales (MMStar, ChartQA, DocVQA, etc.).

## Requisitos de hardware
- **VRAM estimada:** pesos en FP8 ≈ 1,92B × 1 byte ≈ 1,92 GB; con overhead del runtime y KV cache (más tokens visuales) se recomienda 6–10 GB según longitud de contexto efectiva. El vídeo con múltiples fotogramas a 2 FPS consume contexto rápidamente y aumenta la memoria de atención.
- **GPU recomendadas:** NVIDIA Ada/Hopper (RTX 4090, L40S, H100) para soporte nativo de FP8; consumer RTX 3060/4060 Ti 16GB o superiores con 8+ GB pueden servir si el runtime permite ejecutar FP8 o dequantizar en vuelo.
- **Edge/dispositivos:** el tamaño reducido lo hace manejable en placas con 6–8 GB compartidos, siempre que el runtime soporte lfm3_vl.
- **Despliegue:** transformers con lfm3_vl y compressed-tensors (obligatorio para FP8); vLLM o TGI si soportan el arquitectura lfm3_vl (no confirmado en la información); llama.cpp/Ollama requerirían conversión a GGUF (no disponible).
- **Latencia/throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8 | 1,92B (FP8) | 128k | lfm1.0 | Hugging Face, transformers |
| LiquidAI/LFM3-VL-2B (base BF16) | 1,92B | 128k | lfm1.0 | Hugging Face, transformers |
| Otros VLM edge ~2B (p. ej. modelos Qwen2-VL-2B o SmolVLM) | ~2B | variable | variable | Hugging Face |
| No disponible | — | — | — | — |

La comparación cuantitativa con alternativas no está soportada por los datos recibidos; solo se puede afirmar que esta variante es idéntica en arquitectura al base salvo por la cuantización a FP8 y la abliteration.

## Limitaciones y advertencias
- **Contenido sensible:** los filtros de seguridad están reducidos; puede emitir contenido controvertido o inapropiado. No apto para audiencias generales ni aplicaciones con requisitos de seguridad altos.
- **Riesgo de alucinación:** al tener que describir texto en imágenes pequeños o densos, conviene recortar regiones de interés y mantener leyendas y ejes visibles; la precisión numérica puede degradarse.
- **Idiomas:** la variante declara solo inglés y chino; el rendimiento multilingüe fuera de esos idiomas no está garantizado (el base anuncia 16).
- **Restricciones de licencia:** licencia lfm1.0 con cláusulas específicas; antes de uso comercial es obligatorio revisar el LICENSE del repositorio, ya que la abliteration puede alterar compatibilidad contractual con el proveedor original.
- **Contexto compartido:** los 128.000 tokens se reparten entre imagen, vídeo, texto y salida; vídeos con 2 FPS pueden agotar contexto rápidamente.
- **Cuantización FP8:** requiere runtime con soporte compressed-tensors y lfm3_vl; puede haber diferencias de calidad frente al BF16.
- **Responsabilidad legal y ética:** el autor declara eximirse de responsabilidad por consecuencias derivadas del uso; se recomienda monitorizar y revisar manualmente las salidas.
- **Uso recomendado:** investigación, pruebas y entornos controlados; no se recomienda su uso directo en producción o aplicaciones públicas de cara al usuario.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración del base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8/blob/main/LICENSE
- Documentación del autor (inglés): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8/blob/main/docs/en.md
- Documentación del autor (chino simplificado): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8/blob/main/docs/zh-CN.md
- Documentación del autor (chino tradicional): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8/blob/main/docs/zh-TW.md
- Documentación del autor (japonés): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8/blob/main/docs/ja.md
- Documentación del autor (coreano): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8/blob/main/docs/ko.md
- Documentación del autor (francés): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8/blob/main/docs/fr.md
- Documentación del autor (portugués): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8/blob/main/docs/pt.md
- Repositorio de archivo con evaluación del BF16: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
