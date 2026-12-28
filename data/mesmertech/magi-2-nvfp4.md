# mesmertech/MAGI-2-NVFP4

## Resumen

MAGI-2-NVFP4 es una cuantización en formato NVFP4 del transformer de difusión audio-video MAGI-2 de Sand AI, publicada de forma no oficial por el usuario mesmertech en Hugging Face. El checkpoint empaqueta el modelo completo de 482 000 millones de parámetros con todas las matrices BF16 cuantizadas, incluidas las tres dimensiones de los bancos de expertos de sus 36 capas de mezcla de expertos (MoE), mientras que los tensores FP32 conservan sus valores originales.

El objetivo es reducir el espacio de almacenamiento y los requisitos de memoria de un modelo de generación de vídeo y audio de gran escala: el repositorio cuantizado ocupa 220 GB frente a los aproximadamente 965 GB adicionales que requiere una reconstrucción completa en BF16. Se distribuye como un pipeline de text-to-video que también cubre generación de imagen a vídeo y de audio, pensado para cargarse a través de una extensión experimental de ComfyUI que descomprime los pesos al vuelo y ejecuta las multiplicaciones de matrices en BF16.

Su relevancia ahora es limitada y condicionada: la subida está marcada como trabajo en curso (WIP), la validación de extremo a extremo está pendiente, la licencia es solo para uso no comercial y la cuantización es con pérdida. Es, por tanto, un artefacto para experimentación técnica con modelos de vídeo de escala frontera en hardware de gama alta, no una opción lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion audio-video con mezcla de expertos (MoE); 36 capas MoE; backbone base de Sand AI MAGI-2 |
| Parametros totales | 482 000 millones (482B) en el checkpoint completo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 de 4 bits con escalas FP8 E4M3FN por bloque de 16 valores y escala FP32 por matriz o experto); reconstrucción opcional a BF16 mediante script |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (uso no comercial; uso comercial requiere licencia escrita de Sand AI) |
| Formato de pesos | safetensors cuantizados con tensores `.comfy_quant` (JSON con `format: nvfp4`), `.weight`, `.weight_scale` y `.weight_scale_2`; repo de 220 GB |

## Arquitectura y entrenamiento

MAGI-2 es un transformer de difusión multimodal orientado a generación conjunta de vídeo y audio, con 36 capas de mezcla de expertos. Este repositorio no contiene el modelo entrenado desde cero, sino una conversión de cuantización del checkpoint de Sand AI (`sand-ai/MAGI-2`, revisión `43a3c128df8df62625dde2742306ce401c3cef34`). Todas las matrices BF16 han sido cuantizadas a NVFP4, incluidos los bancos tridimensionales de expertos de las capas MoE; los tensores FP32 mantienen sus valores originales.

El detalle técnico reside en el empaquetado: cada byte de `.weight` almacena dos valores E2M1 (las columnas de entrada pares ocupan el nibble alto), `.weight_scale` guarda una escala FP8 E4M3FN por cada 16 valores de entrada en el orden en bloques de cuBLAS y de forma independiente por experto, y `.weight_scale_2` aporta una escala FP32 por matriz o experto. El valor decodificado es el producto de ambos factores. La infraestructura de inferencia exige un cargador compatible: el repositorio recomienda la extensión experimental ComfyUI-MAGI2Wrapper con formato `nvfp4`, que descomprime al vuelo y hace las matmuls en BF16. No se han publicado datos sobre el dataset de entrenamiento, el cómputo ni si hubo etapas de ajuste por RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto a vídeo (text-to-video), pipeline principal del repositorio.
- Generación de imagen a vídeo (image-to-video).
- Generación de audio junto con el vídeo (audio-generation), por la naturaleza del checkpoint de difusión audio-video.
- Flujo de trabajo combinado audio-video mediante los workflows de ejemplo de ComfyUI.
- Cuantización NVFP4 completa con escalas por bloque de 16 valores y por matriz.
- Reconstrucción opcional a BF16/FP32 mediante el script `restore_bf16.py`, con soporte de CUDA o CPU, restauración parcial por shard y reanudación.
- No se documentan capacidades de razonamiento, código, tool calling ni agentes; no disponible.

## Casos de uso

- Generación de clips de vídeo a partir de descripciones textuales: el pipeline text-to-video permite crear secuencias sin material de partida, usando el checkpoint NVFP4 para reducir el espacio de almacenamiento y los requisitos de memoria frente al BF16 original.
- Animación de imágenes fijas: el workflow de image-to-video convierte ilustraciones, fotografías o conceptos en secuencias animadas, adecuado para prototipado visual y contenido editorial.
- Creación de audio sincronizado con vídeo: la naturaleza audio-video del transformer facilita generar escenas con sonido sin tratar la pista de audio como un proceso independiente.
- Prototipado de investigación en modelos de difusión multi-MoE: el checkpoint permite experimentar con un modelo de 482B en un entorno cuantizado de 220 GB, más manejable que la reconstrucción BF16 de aproximadamente 965 GB.
- Integración en flujos de ComfyUI para artistas técnicos: los workflows de ejemplo (t2v e i2v) permiten encadenar el modelo con otros nodos de composición, preprocesado o postprocesado dentro de una interfaz visual.
- Evaluación de cuantización: comparar la calidad de salida del checkpoint NVFP4 frente al modelo BF16 base para medir el impacto de la pérdida de precisión en tareas de vídeo y audio.
- Demostraciones y material didáctico sobre compresión de modelos MoE de gran escala, empleando el script de reconstrucción para inspeccionar los tensores originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint pesa 220 GB en disco y requiere descompresión a BF16 durante la inferencia, con lo que la memoria necesaria se aproxima a la del modelo BF16 completo.
- Repositorio: 220 GB en disco; la reconstrucción BF16 completa necesita alrededor de 965 GB adicionales.
- GPUs recomendadas: no disponible; por el tamaño de 482B no cabe en ninguna GPU de consumo.
- GPU de consumo: descartado; no cabe en tarjetas como RTX 4090 en ninguna configuración documentada.
- Opciones de despliegue: ComfyUI con la extensión experimental ComfyUI-MAGI2Wrapper (streaming desde SSD local, `--format nvfp4`) y script `restore_bf16.py` para reconstruir a BF16. No se documentan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| MAGI-2-NVFP4 (este repo) | 482B | NVFP4 cuantizado, 220 GB | no disponible | MAGI Model Community License v1.0 | no comercial, subida WIP, validación pendiente |
| sand-ai/MAGI-2 (base) | 482B | BF16 original (aprox. 965 GB) | no disponible | MAGI Model Community License v1.0 | oficial, referencia upstream |
| Otros modelos de difusión audio-video | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso no comercial únicamente: la licencia MAGI Model Community License v1.0 prohíbe el uso por parte de organizaciones con ánimo de lucro y la inferencia alojada para terceros, incluso gratuita; cualquier uso comercial requiere licencia escrita de Sand AI (opensource@sand.ai).
- La sección V.2 prohíbe usar el modelo o sus salidas para desarrollar o mejorar otros modelos de IA sin autorización previa por escrito, salvo derivados no comerciales basados en los pesos de MAGI-2.
- Cuantización con pérdida: los propios autores advierten de que puede afectar a la calidad de la salida.
- Subida en curso (WIP): pueden faltar shards o el índice; no se recomienda descargar hasta que la subida termine.
- Validación de extremo a extremo pendiente: no existe confirmación de que el flujo con ComfyUI-MAGI2Wrapper funcione completamente.
- Modificación no oficial: el checkpoint no está respaldado por Sand AI; las referencias a Sand AI identifican la fuente y no implican aprobación.
- Compatibilidad limitada: el ComfyUI estándar y el cargador original de MAGI-2 no admiten este formato empaquetado; se necesita la extensión experimental.
- Requisitos de almacenamiento elevados: 220 GB para el checkpoint más alrededor de 965 GB si se reconstruye a BF16.
- Sesgos conocidos, idiomas soportados, riesgo de alucinación y límites de contexto: no disponibles en la información proporcionada.
- Redistribución permitida solo según la sección IV, manteniendo la licencia, el aviso y la atribución, identificando modificaciones e informando a los receptores de las mismas restricciones.

## Enlaces

- Hugging Face: https://huggingface.co/mesmertech/MAGI-2-NVFP4
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Repositorio upstream MAGI-2: https://github.com/SandAI-org/MAGI-2
- Extensión de ComfyUI: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Workflow texto a vídeo: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/t2v.json
- Workflow imagen a vídeo: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/i2v.json
