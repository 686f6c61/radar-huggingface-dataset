# AMAImedia/Hy4.1-flash-BF16-GGUF

## Resumen

Hy4.1-flash es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Tencent Hunyuan. Acepta entradas de texto e imagen y genera texto, con una ventana de contexto de hasta 1 millón de tokens (1.048.576). Su interés principal reside en la relación entre capacidad y coste de inferencia: de los 220.000 millones de parámetros totales, solo 12.000 millones se activan por token (11.300 millones de texto y 430 millones de visión), lo que permite desplegar un modelo de gran escala con un coste computacional por token reducido.

La ficha corresponde a la publicación `AMAImedia/Hy4.1-flash-BF16-GGUF`, un repositorio de cuantizaciones en formato GGUF derivado de `bartowski/Hy4.1-flash-GGUF` y, en última instancia, del modelo original `tencent/Hy4.1-flash`. El repositorio ocupa 576,8 GB e incluye cuantizaciones BF16 y otras variantes, orientadas a ejecución local y a despliegues con memoria limitada.

Arquitectónicamente combina atención híbrida (atención dispersa IndexPool intercalada con atención de ventana deslizante en proporción 1:3), enrutamiento LatentMoE con 16 de 512 expertos activados por token más un experto compartido, y embeddings de n-gramas (Engram) recuperados mediante búsquedas hash multi-cabecera. Incluye además un draft model integrado de 5 capas (DFly2.1, 0,85B) para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida (IndexPool sparse + sliding-window attention 1:3), LatentMoE y embeddings Engram; encoder de visión SigLIP2-So400m-Patch16-Res512 con proyector MLP |
| Parametros totales | 220B (155,5B backbone + 63,5B Engram + 0,43B ViT + 0,85B DFly2.1) |
| Parametros activos | 12B por token (11,3B texto + 0,43B visión) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGUF (BF16 y otras variantes según repositorio); safetensors en el modelo base |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El backbone de lenguaje tiene 42 capas: una capa densa de feed-forward y 41 capas MoE, con tamaño oculto de 3.072 y vocabulario de 120.832 tokens. Las conexiones residuales utilizan iHC (identity Hyper-Connections) con 4 flujos residuales para el flujo de información entre capas. La atención híbrida intercala atención dispersa (IndexPool) con atención de ventana deslizante en proporción 1:3. En el LatentMoE, los expertos enrutados operan en un espacio latente de menor dimensión; cada token activa 16 de 512 expertos enrutados más un experto compartido.

El modelo incorpora embeddings de n-gramas (Engram) aprendidos para bigramas y trigramas, recuperados mediante búsquedas hash multi-cabecera, lo que añade 63,5B de parámetros no activados por token. La entrada visual se procesa mediante un encoder de visión adaptado de SigLIP2-So400m-Patch16-Res512 (0,43B de parámetros) conectado al backbone a través de un proyector MLP. Para decodificación especulativa se integra un draft model de 5 capas, DFly2.1 (0,85B), que reutiliza la caché KV y los índices dispersos del modelo objetivo para operar en contexto largo a coste constante.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del conjunto de datos ni sobre si se aplicaron técnicas de RLHF o DPO. El modelo se distribuye como instruct y admite el pipeline image-text-to-text.

## Capacidades

- Generación de texto a partir de entradas de texto e imagen.
- Procesamiento multimodal: acepta imágenes y texto combinados como entrada.
- Razonamiento en contexto larga gracias a la ventana de 1M de tokens.
- Desarrollo frontend, según los apartados destacados de la model card (Frontend development).
- Computer use: interacción con entornos informáticos según la model card.
- "Everyday knowledge work": tareas de conocimiento general destacadas por el autor.
- Capacidades multilingües limitadas a inglés (en) y chino (zh).
- Modo instruct y compatibilidad con endpoints.
- Decodificación especulativa mediante el draft model DFly2.1 integrado.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente y asistentes conversacionales de contexto largo: la ventana de 1M de tokens permite mantener historiales extensos y documentos de referencia sin truncado, con un coste por token contenido gracias a los 12B de parámetros activos.
- Análisis de documentos con imágenes: el encoder SigLIP2 permite procesar capturas, diagramas y páginas escaneadas junto con texto, útil para extracción de información en flujos documentales.
- Desarrollo frontend asistido: la model card destaca mejoras en frontend development, por lo que puede integrarse en herramientas de generación de componentes y código de interfaz.
- Automatización de "computer use": el modelo puede actuar en entornos donde se requiera interpretar pantallas y decidir acciones, según el apartado de la model card dedicado a computer use.
- Tareas de conocimiento general ("everyday knowledge work"): redacción, resumen y transformación de información en inglés y chino.
- Despliegue local y en hardware heterogéneo: la disponibilidad de cuantizaciones GGUF (incluida BF16) permite ejecución en entornos con memoria limitada mediante frameworks que consumen GGUF.
- Decodificación especulativa en contexto largo: DFly2.1 reutiliza la caché KV del modelo objetivo y mantiene un coste constante, adecuado para aplicaciones de baja latencia con prompts muy largos.
- Doblaje y automatización multilingüe: el repositorio se publica en el marco de la plataforma NOESIS de automatización de doblaje, aunque los idiomas del modelo se limitan a en y zh.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 576,8 GB e incluye variantes GGUF y BF16; la model card no detalla presupuestos de VRAM por cuantización.
- GPU recomendadas: no disponible en la información proporcionada para el modelo en producción. El autor del repositorio cuantizado menciona el uso de H200/Blackwell alquiladas para cuantizaciones de clase 9B o superior.
- Cabe en GPU de consumo: no disponible. El repositorio indica que las cuantizaciones de clase 0,6–35B pueden trabajar en RAM en una máquina con RTX 3060 Laptop de 6 GB, 64 GB de DDR5 e i7-12700H; para 9B en adelante se requieren GPU alquiladas.
- Opciones de despliegue: Transformers, vLLM, SGLang y API compatible con OpenAI, según la model card. El formato GGUF permite además su uso con frameworks que lo consumen.
- Latencia y throughput: no disponible en la información proporcionada. La decodificación especulativa con DFly2.1 se describe como de coste constante en contexto largo, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash (Tencent Hunyuan) | 220B | 12B | 1M | tencent-hy-license | Hugging Face, ModelScope, AtomGit |
| Hy4 (modelo previo de la familia) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona a Hy4 como predecesor directo de Hy4.1 Flash y enumera tres cambios arquitectónicos, pero no incluye una comparativa de parámetros, contexto ni rendimiento con modelos de otros desarrolladores. No se dispone de datos para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia tencent-hy-license (marcada como "other"): es necesario revisar las condiciones de uso comercial en el enlace de licencia antes de desplegar en producción.
- Idiomas soportados limitados a inglés y chino; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinación: no se documentan tasas ni técnicas de mitigación en la información disponible.
- Sesgos conocidos: no disponible.
- No se detallan los datos de entrenamiento ni técnicas de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de comportamiento.
- Las cuantizaciones GGUF pueden degradar la calidad frente a los pesos BF16; las variantes de cuantización no están detalladas en la información disponible.
- El repositorio es una derivación de terceros (AMAImedia sobre bartowski), no la publicación oficial de Tencent; conviene contrastar los pesos con el modelo base original.
- El repositorio pesa 576,8 GB, lo que implica requisitos de almacenamiento y tiempos de descarga considerables.
- Las capacidades de tool calling, agentes y decodificación especulativa no están cuantificadas en la información disponible.
- Las etiquetas de la model card no documentan el uso de etiquetas think ni de modo de razonamiento extendido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Hy4.1-flash-BF16-GGUF
- Modelo base original: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio GGUF base: https://huggingface.co/bartowski/Hy4.1-flash-GGUF
- Repositorio GGUF alternativo: https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Organización AMAImedia: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
