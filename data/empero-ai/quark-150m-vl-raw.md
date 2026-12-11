# empero-ai/Quark-150M-VL-Raw

## Resumen

Quark-150M-VL-Raw es un checkpoint experimental de visión-lenguaje (VLM) de aproximadamente 261,4 millones de parámetros desarrollado por empero-ai. Se construye injertando una torre visual SigLIP2-Base-384 (Apache 2.0, 384×384, patch de 16) sobre el modelo de lenguaje Quark-150M-1M-RL mediante un proyector MLP con pixel-shuffle espacial 2×2. El resultado es un modelo capaz de procesar una imagen y generar texto sobre ella, con un backbone lingüístico que conserva su ventana de contexto de 1.048.576 tokens.

El modelo pertenece a la serie Quark-150M-VL y corresponde a la etapa 2 de entrenamiento (SFT multimodal de imagen única). Su propósito declarado es verificar que el backbone híbrido local/global de Quark admite torres visuales injertadas sin cambios en la arquitectura del LLM y sin M-RoPE, como paso previo al entrenamiento de un ViT propio. Es, por tanto, un artefacto de investigación, no un modelo listo para producción.

La relevancia actual radica en su tamaño reducido (261M parámetros, 0,5 GB de repo) y su licencia Apache 2.0, que lo hacen accesible para experimentación en hardware modesto y para estudiar técnicas de acoplamiento visión-lenguaje en backbones de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (backbone Quark: 12 capas locales SWA-256 + conv-4, 4 capas globales GQA) con torre visual SigLIP2-Base-384 y proyector MLP pixel-shuffle 2×2 |
| Parametros totales | 261.384.320 (165,3M LLM + 93,2M ViT + 2,95M proyector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 en el ejemplo de uso) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone lingüístico es Quark-150M-1M-RL, un transformer de 16 capas que combina 12 capas de atención local con ventana deslizante de 256 tokens más convolución de kernel 4, y 4 capas de atención global con GQA. Incorpora YaRN para extender el contexto hasta 1M de tokens. Sobre él se injerta la torre visual google/siglip2-base-patch16-384, que procesa imágenes de 384×384 con parches de 16 píxeles. Un proyector con pixel-shuffle espacial 2×2 reduce la secuencia visual a 144 tokens por imagen mediante RMSNorm(3072) → Linear → GELU → Linear.

El entrenamiento corresponde a una etapa 2 de SFT multimodal de imagen única. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en esta etapa. La innovación técnica destacable es precisamente la integración: el backbone acepta la torre visual sin modificar la arquitectura del LLM y sin M-RoPE, usando tokens especiales de visión `[IMAGE]` (32772), `[/IMAGE]` (32773) y `<|image_pad|>` (32774) dentro del vocabulario existente de 32896 entradas.

## Capacidades

- Generación de texto condicionada por imagen única (image-text-to-text).
- OCR sintético de cadenas de 4 a 6 caracteres con precisión del 100% en la evaluación del autor.
- Razonamiento visual básico: color, forma, conteo de 1 a 5 y relaciones espaciales.
- Respuesta a preguntas sobre imágenes (VQAv2, TextVQA, ChartQA, DocVQA) con rendimiento limitado.
- Capacidad de texto puro preservada (sanity check de texto intacto según la model card).
- Soporte de contexto largo heredado del backbone (1M tokens), aunque esta etapa está orientada a imagen única.
- No se documenta soporte de tool calling, function calling, agentes, audio ni modo thinking.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Investigación en acoplamiento visión-lenguaje: sirve para estudiar cómo un backbone de contexto largo acepta una torre visual sin cambios arquitectónicos, comparando con la ablación a 224 px que el autor incluye en su evaluación.
- Prototipado de OCR ligero: con 261M parámetros y OCR sintético al 100%, es adecuado para experimentos de lectura de cadenas cortas en entornos de recursos limitados.
- Pruebas de concepto de VQA en hardware de consumo: su tamaño permite ejecutar inferencia en una GPU consumer para validar pipelines antes de escalar a modelos mayores.
- Evaluación de razonamiento espacial y conteo: útil como banco de pruebas controlado para medir capacidades visuales básicas (formas, colores, relaciones espaciales) con resultados documentados.
- Base para fine-tuning posterior: al ser un checkpoint de etapa 2 con licencia Apache 2.0, puede servir como punto de partida para SFT específicos de dominio (por ejemplo, la serie continúa con VL-Base y OCR-SFT).
- Docencia y divulgación: su reducido tamaño y su model card detallada lo hacen idóneo para explicar arquitecturas VLM y proyectores pixel-shuffle en cursos o talleres.
- Comparación de estrategias de merging visual: permite contrastar el enfoque pixel-shuffle 2×2 frente a otras técnicas de proyección en experimentos académicos.

## Benchmarks y rendimiento

| Benchmark | Ablación 224px (49 tok/img) | Quark-150M-VL-Raw (este repo) | Quark-150M-VL-Base (etapa 3) |
|---|---|---|---|
| Sintético: color + forma (25) | 100,0% | 100,0% | 100,0% |
| Sintético: conteo 1–5 (25) | 92,0% | 100,0% | 100,0% |
| Sintético: relaciones espaciales (25) | 80,0% | 100,0% | 100,0% |
| Sintético: OCR 4–6 caracteres (25) | 0,0% | 100,0% | 92,0% |
| VQAv2 held-out (40) | 22,5% | 47,5% | 50,0% |
| TextVQA held-out (40) | 7,5% | 25,0% | 12,5% |
| ChartQA held-out (40) | 7,5% | 10,0% | 25,0% |
| DocVQA held-out (40) | 0,0% | 10,0% | 0,0% |
| Sanity texto puro | Intacto | Intacto | Intacto |

Los conjuntos de evaluación son reducidos (25 o 40 ejemplos), por lo que los porcentajes tienen alta varianza y deben interpretarse como indicativos, no como comparaciones robustas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16 los 261,4M parámetros ocupan aproximadamente 0,52 GB de pesos; con activaciones y procesador de imagen, cabe holgadamente en GPUs con 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM; incluso podría ejecutarse en CPU para pruebas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el ejemplo oficial usa `AutoModel`, `AutoTokenizer` y `AutoImageProcessor`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el uso de código personalizado complica su integración en estos motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quark-150M-VL-Raw | 261,4M | 1.048.576 | VLM imagen única, backbone híbrido local/global | Apache 2.0 | Hugging Face |
| Quark-150M-VL-Base | no disponible | 1.048.576 | VLM multi-imagen y contexto largo (etapa 3) | Apache 2.0 | Hugging Face |
| Quark-150M-OCR-SFT | no disponible | 1.048.576 | OCR AnyRes con 5 tiles adaptativos | Apache 2.0 | Hugging Face |
| SigLIP2-Base-384 | 93,2M (solo ViT) | no aplica | Torre visual pura | Apache 2.0 | Hugging Face (Google) |

No se dispone de datos de benchmarks comparables con otros VLM de tamaño similar en la información proporcionada, por lo que la comparación cuantitativa con alternativas externas no está disponible.

## Limitaciones y advertencias

- Artefacto de investigación experimental: el autor declara explícitamente que no ha sido evaluado para seguridad ni para uso en producción.
- Riesgo de alucinación: como todo modelo generativo pequeño, puede producir descripciones o respuestas incorrectas, especialmente en DocVQA (10%) y ChartQA (10%).
- Rendimiento limitado en tareas visuales reales: VQAv2 al 47,5%, TextVQA al 25% y DocVQA al 10% sobre conjuntos de 40 ejemplos indican capacidad frágil fuera de dominios sintéticos.
- Solo imagen única: esta etapa no soporta multi-imagen ni razonamiento sobre múltiples imágenes (eso corresponde a VL-Base).
- Idioma: únicamente inglés; no se documenta soporte de castellano ni de otros idiomas.
- Evaluaciones con muestras muy pequeñas (25-40 ejemplos), lo que reduce la fiabilidad estadística de los resultados.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica revisar el código antes de ejecutarlo y dificulta el despliegue en motores estándar.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja producción por falta de evaluación de seguridad.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/Quark-150M-VL-Raw
- Modelo base lingüístico: https://huggingface.co/empero-ai/Quark-150M-1M-RL
- Torre visual: https://huggingface.co/google/siglip2-base-patch16-384
- Quark-150M-VL-Base (etapa 3): https://huggingface.co/empero-ai/Quark-150M-VL-Base
- Quark-150M-OCR-SFT: https://huggingface.co/empero-ai/Quark-150M-OCR-SFT
- Quark-150M-OCR-RL: https://huggingface.co/empero-ai/Quark-150M-OCR-RL
