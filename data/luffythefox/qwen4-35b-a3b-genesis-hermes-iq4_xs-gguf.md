# LuffyTheFox/Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS-GGUF

## Resumen

Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS-GGUF es una cuantización GGUF en formato IQ4_XS de un modelo multimodal de tipo Mixture-of-Experts (MoE) derivado de la familia Qwen4, publicada por el usuario LuffyTheFox. El modelo base es AtomicChat/Qwen4-35B-A3B-Hermes-GGUF, que a su vez parte de la arquitectura Qwen4 MoE con capacidades de visión (pipeline image-text-to-text). La nomenclatura "35B-A3B" indica aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, aunque los metadatos del Hub reportan 56.376.690.560 parámetros en los pesos completos, una discrepancia que conviene tener en cuenta.

El rasgo diferencial de esta release es el algoritmo "Genesis", descrito por el autor como una reconstrucción estadística de bloques de pesos corruptos en archivos GGUF y safetensors: aplica factores de escala (α), desplazamientos aditivos (δ) y ajustes del espectro tensorial para reducir la saturación sigmoide y la deriva de la CDF de Wasserstein respecto a tensores pares. El autor afirma que esto mejora la adherencia del modelo al system prompt sin reentrenamiento, mediante "cirugía numérica" sobre los bytes del archivo.

Es relevante ahora porque ofrece una alternativa cuantizada de bajo peso (IQ4_XS) para ejecutar un modelo MoE multimodal de ~35B en GPUs de consumo, con soporte de modo de razonamiento configurable (`reasoning_effort`) y licencia Apache 2.0, lo que facilita su evaluación en entornos de desarrollo e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con componentes SSM (`ssm_conv1d`) y módulos `hc_*` (hybrid/conv), multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); nomenclatura del modelo indica ~35B |
| Parametros activos | ~3B (según nomenclatura "A3B"; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (esta release); el autor recomienda además una variante NVFP4 externa |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con cuantización mixta: Q8_0, F32 en tensores concretos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con atención y bloques híbridos: el registro de reparación menciona tensores `hc_ffn_up`, `hc_attn_down_inject`, `hc_attn_up` y `ssm_conv1d`, lo que sugiere una combinación de capas de atención con módulos de estado espacial (SSM) y proyecciones específicas de tipo "hybrid convolution". El pipeline declarado es `image-text-to-text`, por lo que el modelo procesa entradas de imagen y texto y genera texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La contribución técnica destacable de esta release concreta es el algoritmo Genesis: según el autor, detecta y corrige bloques de pesos saturados, desajustes de escala, deriva de media y bloques de ceros no dispersos, aplicando multiplicadores α (limitados a [0,01, 100]) y desplazamientos δ sobre tensores Q8_0 y F32. El registro de reparación documenta 13 tensores modificados con valores de α entre 0,5168 y 1,2958. No hay evidencia independiente publicada en la información disponible que valide estos efectos.

## Capacidades

- Generación de texto conversacional y multimodal (image-text-to-text).
- Modo de razonamiento controlable mediante `reasoning_effort` con niveles `xhigh`, `high` (por defecto) y `low`, y parámetro `preserve_thinking`.
- Capacidades multilingües declaradas: inglés, chino y multilingüe.
- Soporte de instrucciones de sistema en lenguaje natural, incluidas plantillas específicas proporcionadas por el autor (`System_Prompt_Base.txt`, `System_Prompt_Deep.txt`).
- Compatibilidad con endpoints (`endpoints_compatible`) y etiquetas de harness-adapter, lo que sugiere integración con frameworks de agentes.
- Capacidad de visión (procesamiento de imagen junto a texto).
- No se documenta explícitamente tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente multimodal de escritorio: el modelo puede recibir capturas de pantalla o imágenes junto con preguntas en texto, integrándose en aplicaciones locales que combinen OCR y razonamiento visual.
- Atención al cliente multilingüe: con soporte declarado de inglés, chino y multilingüe, puede gestionar conversaciones multi-turno en entornos de soporte, ajustando el nivel de razonamiento según la complejidad de la consulta.
- Agentes con razonamiento configurable: el parámetro `reasoning_effort` permite usar `low` para respuestas rápidas en tareas rutinarias y `xhigh` para tareas complejas, optimizando coste computacional en pipelines de agentes.
- Evaluación de técnicas de cuantización: esta release sirve como caso de estudio para investigadores que comparan cuantizaciones IQ4_XS frente a otras (por ejemplo, la NVFP4 recomendada por el autor) y analizan el efecto del algoritmo Genesis en la adherencia al system prompt.
- Prototipado en GPU de consumo: con 12 GB de VRAM (RTX 3060) y la configuración recomendada por el autor (offload máximo de pesos MoE a CPU, MoE Expert Cache 4096, seed 42), es viable ejecutar el modelo para experimentación local.
- Generación de descripciones de imagen en flujos de accesibilidad: el pipeline image-text-to-text permite producir descripciones textuales de imágenes para sistemas de lectura de pantalla o catalogación automática.
- Chat de rol y asistentes personalizados: el autor indica que las instrucciones naturales en el system prompt funcionan bien para propósitos de roleplay, lo que lo hace adecuado para asistentes con personalidad configurable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 36,4 GB en total, pero la cuantización IQ4_XS de un modelo de ~35B con expertos MoE permite ejecución parcial en GPU con offload de expertos a CPU. El autor recomienda explícitamente una RTX 3060 de 12 GB con "Number of layers for which to force MoE weights onto CPU" al máximo, GPU offload al máximo y MoE Expert Cache de 4096.
- GPU recomendadas: RTX 3060 12 GB (configuración mínima documentada por el autor); para ejecución completa en GPU se requerirían GPUs de mayor VRAM (A100, H100) aunque no se documentan cifras concretas.
- Cabe en GPU de consumo: sí, al menos con offload parcial de expertos MoE a CPU en tarjetas de 12 GB.
- Opciones de despliegue: llama.cpp / Ollama (formato GGUF), y frameworks compatibles con GGUF; el autor menciona parámetros de muestreo de Unsloth para thinking y non-thinking mode.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS-GGUF (este) | ~35B totales / ~3B activos (metadatos: 56,4B) | no disponible | Apache 2.0 | GGUF IQ4_XS | Multimodal, MoE, con reparación Genesis |
| AtomicChat/Qwen4-35B-A3B-Hermes-GGUF (base) | ~35B / ~3B | no disponible | Apache 2.0 | GGUF | Modelo base sin reparación Genesis |
| Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF | ~35B / ~3B | no disponible | no disponible | GGUF NVFP4 | Variante NVFP4 recomendada por el autor |
| Qwen4-35B-A3B-Genesis-BF16-GGUF | ~35B / ~3B | no disponible | no disponible | GGUF BF16 | Variante de mayor precisión del mismo autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El algoritmo Genesis no cuenta con validación independiente publicada en la información disponible; los beneficios declarados (mejor adherencia al system prompt) son afirmaciones del autor.
- Existe una discrepancia entre la nomenclatura "35B" y los metadatos del Hub (56,4B parámetros), lo que puede afectar a las estimaciones de memoria.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan mitigaciones específicas.
- La longitud de contexto no está especificada, lo que limita la planificación de casos de uso con ventanas largas.
- El soporte multilingüe se declara para inglés, chino y "multilingual", pero no se detallan los idiomas cubiertos ni su calidad; el español no está confirmado.
- El autor advierte que no planea publicar cuantizaciones adicionales de esta release, lo que limita las opciones de precisión disponibles.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base AtomicChat/Qwen4-35B-A3B-Hermes-GGUF.
- El modelo está orientado a un público técnico con conocimiento de configuración de llama.cpp (offload, MoE Expert Cache, seed); su despliegue en producción requiere ajuste manual.
- Los parámetros de muestreo recomendados difieren entre thinking y non-thinking mode, y su soporte varía según el framework de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS-GGUF
- Discusión importante antes de descargar: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS-GGUF/discussions/1
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Hermes-GGUF
- Perfil de AtomicChat: https://huggingface.co/AtomicChat
- Cuantización NVFP4 recomendada: https://huggingface.co/jan1k/Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF
- Variante BF16: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- System Prompt Base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- System Prompt Deep: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Discord del autor: https://discord.gg/SZ5vacTXYf
