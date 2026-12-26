# AMAImediacom/Muse-Glimmer-1.5-30B-Uncensored-FP16-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FP16-MLX-4bit es una cuantización en 4 bits para MLX del modelo Muse-Glimmer-1.5-30B en su variante "Uncensored", publicada por AMAImediacom (Ilia Bolotnikov) el 22 de diciembre de 2026. Se trata de un empaquetado derivado de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que a su vez parte del modelo base meta-models/Muse-Glimmer-1.5-30B. El repositorio ocupa 19,8 GB y se distribuye en cuatro shards de safetensors, con pesos no cuantizados, escalas y sesgos almacenados en FP16 y pesos cuantizados en grupos afines de 4 bits.

La relevancia de esta versión radica en que permite ejecutar un modelo de clase 30B en Apple Silicon (M1 Max y posteriores) mediante MLX y Metal, reduciendo el huella de memoria sin salir del ecosistema FP16. El autor la presenta como parte de su plataforma NOESIS de doblaje multilingüe, aunque la model card no documenta detalles de arquitectura interna, datos de entrenamiento ni evaluaciones de calidad más allá de un smoke test mencionado en el nombre de uno de los ficheros (MUSE_MLX_SMOKE_20261221.md).

El modelo está etiquetado con la arquitectura MuseGlimmerForConditionalGeneration, lo que sugiere una arquitectura condicional multimodal o de traducción, pero no se proporcionan confirmaciones técnicas adicionales. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration (según config.json; tipo exacto no documentado) |
| Parametros totales | 30B nominales según el nombre del modelo; no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group_size=64, almacenamiento afín (U32/U8); pesos no cuantizados, escalas y sesgos en FP16 |
| Idiomas soportados | ingllés (en) según la model card |
| Licencia | no disponible (existe fichero LICENSE en el repo, contenido no especificado) |
| Formato de pesos | safetensors (4 shards) en formato MLX, dtype float16 |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como MuseGlimmerForConditionalGeneration y describe el proceso de cuantización: los pesos no cuantizados, las escalas y los sesgos se conservan en FP16 (1854 tensores F16 en las cabeceras de safetensors) y los pesos cuantizados se almacenan como grupos afines de 4 bits con group_size=64 (418 tensores U32). La desquantización se realiza al vuelo en el runtime de MLX, lo que según el autor preserva la calidad casi original manteniendo un uso bajo de memoria.

No se documentan datos de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones. Tampoco se describe la arquitectura interna (transformer, MoE, SSM o híbrida) ni se especifica la context window. El autor indica que la versión fue preparada para macOS en Apple Silicon (M1 Max y otros chips M-series) mediante MLX y Metal, y que el modelo se puede cargar directamente con `mlx_lm.load` o, para modelos de habla/TTS, con `mlx_audio`.

## Capacidades

- Generación de texto y modelos causales o de traducción (la card indica que `mlx_lm` sirve para modelos causales y de traducción).
- Posible soporte de modelos condicionales (la arquitectura MuseGlimmerForConditionalGeneration sugiere como mínimo generación condicional; no documentado en detalle).
- Posible soporte de speech/TTS mediante `mlx_audio` (mencionado por la card, no confirmado).
- Idioma: inglés únicamente según la metadata.
- La etiqueta "Uncensored" indica que la versión upstream elimina o relaja restricciones de contenido, pero no se documenta cómo.
- Soporte de tool calling, agentes, thinking mode o vision: no disponible.

## Casos de uso

- Inferencia local en Mac: un desarrollador puede cargar el modelo con `mlx_lm` en un M1 Max o superior para generar texto sin conexión, aprovechando la cuantización 4-bit para reducir el uso de memoria.
- Traducción o generación causal en inglés: la card menciona `mlx_lm` para modelos causales y de traducción, por lo que encaja en escenarios de traducción o generación textual en inglés en equipos locales.
- Prototipado de pipeline de doblaje o locución: dado el contexto del autor (NOESIS, doblaje multilingüe) y la mención a `mlx_audio`, puede usarse como núcleo para experimentos de speech/TTS que requieran un modelo grande local, aunque no se documenta la integración exacta.
- Evaluación comparativa en Apple Silicon: el fichero MUSE_MLX_SMOKE_20261221.md sugiere que el autor realizó una prueba de humo; investigadores pueden reproducir un benchmark local para validar la fidelidad frente al modelo en FP16/BF16.
- Experimentos de investigación sobre versiones "uncensored": al ser una variante sin restricciones declaradas, puede utilizarse en estudios sobre sesgos, seguridad y comportamiento de modelos sin alineamiento, siempre con las cautelas legales correspondientes.
- Despliegue sin dependencias CUDA: al estar empaquetado para MLX/Metal, permite pruebas en entornos donde no hay GPU NVIDIA, evitando la conversión a GGUF o a BF16 MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 19,8 GB; la model card indica "Folder size: 18G".
- Al ser MLX 4-bit, el modelo está pensado para Apple Silicon (M1 y posteriores); el autor cita explícitamente M1 Max y "otros chips M-series" como objetivo.
- La VRAM o memoria unificada mínima no está documentada; por el tamaño del repo, se necesita un Mac con al menos 24 GB de memoria unificada, y presumiblemente 32-64 GB para mayor margen.
- GPU NVIDIA compatibles: no aplica directamente, al ser un paquete MLX; no se proporcionan datos de VRAM para ese caso.
- Opciones de despliegue: `mlx_lm.load` / `generate`, o `mlx_audio` para modelos de speech/TTS. No hay versión GGUF en este repo.
- Latencia y throughput estimados: no disponibles.
- El autor menciona que cuantizaciones de 9B+ requieren alquilar H200/Blackwell en su flujo de trabajo; no es un requisito de este modelo MLX en sí, pero sí indica que el proceso de cuantización aguas arriba se hizo con hardware externo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMAImediacom/Muse-Glimmer-1.5-30B-Uncensored-FP16-MLX-4bit | 30B nominales | no disponible | no disponible | no disponible | MLX / Apple Silicon |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B nominales | no disponible | no disponible | no disponible | Hugging Face (formato no especificado) |
| meta-models/Muse-Glimmer-1.5-30B | 30B nominales | no disponible | no disponible | no disponible | Hugging Face |

No se conocen modelos comparables adicionales con datos suficientes en la información disponible.

## Limitaciones y advertencias

- La model card no publica datos de entrenamiento, contexto, benchmarks ni arquitectura interna; la evaluación técnica se limita al proceso de cuantización.
- Licencia no disponible: aunque existe un fichero LICENSE, no se especifica si permite uso comercial; hay que consultarlo antes de usar en producción.
- Idioma declarado: solo inglés; no se garantiza soporte multilingüe.
- La etiqueta "Uncensored" implica que la versión upstream elimina o relaja alineamiento; puede generar contenido sensible o no apropiado y suscitar problemas legales o éticos en aplicaciones públicas.
- Riesgo de alucinación: no cuantificado; los modelos sin benchmarks publicados no permiten estimar su fiabilidad.
- El modelo depende de MLX y Metal, por lo que no es portable directamente a CUDA o a servidores Linux sin conversión adicional.
- El autor menciona que "9B+ y búsquedas" requieren hardware externo; no es una limitación del modelo en inferencia sobre Apple Silicon, pero sí del flujo de cuantización upstream.
- La model card incluye banners de donaciones y publicidad; el material debe tratarse como información promocional y no como documentación técnica verificada.

## Enlaces

- Hugging Face: https://huggingface.co/AMAImediacom/Muse-Glimmer-1.5-30B-Uncensored-FP16-MLX-4bit
- Repositorio upstream Uncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Organización AMAImedia: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Donaciones: https://boosty.to/amaimediacom, https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6, https://www.donationalerts.com/r/djbionicl
