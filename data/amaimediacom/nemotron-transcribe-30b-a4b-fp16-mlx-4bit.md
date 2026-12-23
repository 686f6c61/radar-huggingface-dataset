# AMAImediacom/Nemotron-Transcribe-30B-A4B-FP16-MLX-4bit

## Resumen

Nemotron-Transcribe-30B-A4B-FP16-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo NVIDIA-Nemotron-3.5-Transcribe-30B-A4B, un modelo de lenguaje y voz orientado a transcripción (speech-language model) desarrollado originalmente por NVIDIA. La conversión la publica AMAImediacom (Ilia Bolotnikov) como parte de la plataforma NOESIS de automatización de doblaje multilingüe, y está pensada para inferencia local en Apple Silicon mediante MLX y Metal.

El paquete conserva los pesos no cuantizados, escalas y sesgos en FP16, mientras que los pesos cuantizados usan almacenamiento afín con group_size=64 y 4 bits, empaquetados en tensores U32 con escalas y sesgos FP16. El repositorio ocupa 19,1 GB repartidos en cuatro shards de safetensors. La arquitectura declarada es `Nemotron3_5TranscribeForConditionalGeneration`, con configuración de cuantización afín de 4 bits.

Es relevante porque permite ejecutar un modelo de transcripción de la familia Nemotron 3.5 en equipos macOS con chips de la serie M sin necesidad de GPU dedicada, aunque se trata de una conversión independiente y no oficial, con licencia y metadatos incompletos en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Nemotron3_5TranscribeForConditionalGeneration` (transformer para transcripción de voz) |
| Parametros totales | No disponible (el nombre indica 30B-A4B, pero el recuento no está verificado) |
| Parametros activos | No disponible (el sufijo A4B sugiere arquitectura MoE con 4B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afín, group_size=64; pesos no cuantizados en FP16; 117 tensores residuales en F32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la ficha; se remite al archivo LICENSE incluido y a la model card upstream |
| Formato de pesos | Safetensors (4 shards), con cuantización MLX; tensores cuantizados empaquetados en U32 |

## Arquitectura y entrenamiento

La arquitectura declarada en la model card es `Nemotron3_5TranscribeForConditionalGeneration`, una clase específica para transcripción de voz dentro de la familia Nemotron 3.5 de NVIDIA. El nombre del repositorio (30B-A4B) apunta a un modelo de mezcla de expertos con aproximadamente 30.000 millones de parámetros totales y 4.000 millones activos, aunque la información proporcionada no confirma esta estructura ni detalla el número de expertos, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta publicación es la conversión a MLX: los pesos cuantizados usan almacenamiento afín con group_size=64 y 4 bits, empaquetados en tensores U32 con escalas y sesgos en FP16, con dequantización al vuelo en MLX. Los tensores no cuantizados se mantienen en FP16 (1623 tensores F16), con 117 tensores F32 residuales correspondientes a cabezas y componentes auxiliares. El `config.json` declara `dtype: bfloat16` y `torch_dtype: bfloat16` como metadatos heredados del modelo upstream, aunque el almacenamiento real medido en las cabeceras de safetensors es FP16.

## Capacidades

- Transcripción de voz a texto (speech-to-text) mediante la arquitectura `Nemotron3_5TranscribeForConditionalGeneration`.
- Procesamiento de audio y voz, con procesador asociado (`processor_config.json`) y plantilla de chat (`chat_template.jinja`).
- Generación condicional de texto a partir de entrada de audio.
- Capacidades multilingües: el proyecto NOESIS se describe como plataforma de doblaje multilingüe, pero no se detallan los idiomas concretos soportados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Visión, audio generativo u otras modalidades: no disponible.

## Casos de uso

- Transcripción local en macOS: cargar el paquete directamente con `mlx_lm` o `mlx_audio` en un Mac con chip M1 Max o superior para transcribir audio sin enviar datos a la nube, aprovechando la cuantización de 4 bits para reducir el consumo de memoria.
- Doblaje y localización de vídeo: integrar el modelo en la plataforma NOESIS de automatización de doblaje multilingüe para generar transcripciones de guiones y pistas de audio antes de la fase de traducción y síntesis.
- Generación de subtítulos y actas: procesar grabaciones de reuniones o clases en local para obtener texto con bajo coste operativo, dado que el modelo se ejecuta en hardware de consumo Apple Silicon.
- Investigación en modelos de voz: servir como base cuantizada para experimentos de transcripción y comparación de calidad frente al modelo upstream en BF16.
- Prototipado de asistentes de voz: usar el modelo como componente de reconocimiento de voz en pipelines de agentes conversacionales que corren íntegramente en el portátil del desarrollador.
- Evaluación de cuantización: analizar el impacto de la cuantización 4-bit afín (group_size=64) frente al modelo original de NVIDIA en métricas de transcripción, gracias a que la conversión mantiene los pesos no cuantizados en FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 19,1 GB en disco (18 GB en la carpeta local); la inferencia requiere cargar los cuatro shards, por lo que se necesita al menos ~20 GB de memoria unificada disponible, más overhead de activaciones y caché.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (M1 Max y chips M-series superiores, según la model card); no se mencionan GPU NVIDIA para esta conversión concreta.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta con 32 GB o más de memoria unificada; no está pensado para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX / Metal en macOS mediante `mlx_lm`, `mlx_audio` o el cargador MLX correspondiente a la arquitectura de voz; no se requiere GGUF ni una segunda copia del modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Transcribe-30B-A4B-FP16-MLX-4bit (esta ficha) | No verificado (nombre indica 30B-A4B) | No disponible | Safetensors MLX 4-bit | No disponible | Hugging Face, conversión independiente |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | No disponible | No disponible | Safetensors upstream (BF16) | Según LICENSE upstream | Hugging Face, oficial de NVIDIA |
| Otros modelos de transcripción de voz | No disponible | No disponible | No disponible | No disponible | No disponible |

La única alternativa directamente comparable que aparece en la información es el modelo upstream de NVIDIA, del que esta publicación es una conversión no oficial. No se dispone de datos de benchmarks ni de especificaciones de otros modelos de transcripción para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Conversión no oficial: la model card indica explícitamente que es una conversión independiente de AMAImedia y no un lanzamiento upstream de NVIDIA; los autores originales retienen todos los derechos sobre los pesos y la arquitectura.
- Licencia no disponible en la ficha de Hugging Face: debe consultarse el archivo LICENSE incluido y la model card upstream antes de cualquier uso comercial.
- Metadatos inconsistentes: `config.json` declara `dtype: bfloat16` y `torch_dtype: bfloat16`, mientras que el almacenamiento real es FP16; conviene verificar la carga en el runtime MLX.
- Tensores residuales en F32: quedan 117 tensores F32 (cabezas y componentes auxiliares) que no están cuantizados, lo que puede afectar ligeramente al consumo de memoria.
- Riesgo de alucinación en transcripción: no se han publicado evaluaciones de calidad (WER u otras métricas) para esta cuantización 4-bit, por lo que no hay garantía de que la precisión sea equivalente a la del modelo original.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe concreta más allá de la descripción del proyecto NOESIS.
- Contexto y límites de audio no disponibles: se desconoce la duración máxima de audio procesable por ventana.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes de uso en producción.
- La model card incluye avisos de donaciones y detalles del hardware del autor; no constituyen información técnica del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/Nemotron-Transcribe-30B-A4B-FP16-MLX-4bit
- Modelo upstream de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Organización AMAImedia: https://www.amaimedia.com
- X (Twitter) del autor: https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram del autor: https://t.me/AMAImediacom
