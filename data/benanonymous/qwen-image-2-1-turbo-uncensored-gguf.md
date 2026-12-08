# benANONYMOUS/Qwen-Image-2.1-Turbo-Uncensored-GGUF

## Resumen

Qwen-Image-2.1-Turbo-Uncensored-GGUF es una cuantización GGUF del checkpoint Turbo de Qwen-Image-2.1, un modelo de generación de imágenes texto-a-imagen desarrollado por el equipo Qwen de Alibaba. El checkpoint Turbo es una destilación de 8 pasos del modelo base Qwen-Image-2.1, lo que permite generar imágenes de alta calidad con muy pocas iteraciones de muestreo (8 pasos a CFG 1) en lugar de las decenas que requieren los modelos de difusión convencionales. Este repositorio concreto, publicado por el usuario benANONYMOUS, redistribuye los ficheros GGUF de Unsloth con la etiqueta "Uncensored", aunque la model card no documenta ninguna modificación respecto al original.

El modelo emplea una arquitectura de difusión (denoiser transformer) acoplada a un codificador de texto Qwen3-VL-8B y a un VAE propio de la familia Qwen-Image-2.1. El repositorio contiene únicamente el denoiser cuantizado en formato GGUF; para inferencia es necesario descargar por separado el VAE y el text encoder. El tamaño del repositorio es de 64,8 GB e incluye múltiples niveles de cuantización, desde Q2_K (2,47 GB) hasta F16 (14,23 GB).

La relevancia de esta ficha radica en que permite ejecutar un modelo de generación de imágenes de última generación en hardware de consumo, con la advertencia de que la licencia qwen-research restringe el uso comercial y de que la etiqueta "Uncensored" del repositorio no está respaldada por documentación técnica alguna en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (denoiser transformer) con text encoder Qwen3-VL-8B y VAE propio |
| Parametros totales | 7.115.124.736 (7,1 mil millones, dato de safetensors del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_XL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q6_K_XL, Q8_0, F16 |
| Idiomas soportados | en, zh |
| Licencia | qwen-research (license: other) |
| Formato de pesos | GGUF (denoiser); VAE en safetensors bf16; text encoder en GGUF |
| Pasos de muestreo | 8 pasos a CFG 1 (schedule `sample_sigmas` incluido en model_index.json) |
| Tamano del repositorio | 64,8 GB |
| Metodologia de cuantizacion | Unsloth Dynamic 2.0 (upcast por tensor segun escaneo de sensibilidad) |

## Arquitectura y entrenamiento

El modelo es un denoiser de difusión basado en transformer, destilado del Qwen-Image-2.1 original para operar en 8 pasos de muestreo con CFG 1. La destilación Turbo reduce drásticamente el coste computacional de inferencia frente al modelo base, manteniendo el mismo text encoder (Qwen3-VL-8B-Instruct) y el mismo VAE que Qwen-Image-2.1. La cuantización GGUF de Unsloth emplea la metodología Dynamic 2.0, que realiza un escaneo de sensibilidad por tensor y eleva la precisión de las capas críticas, de modo que cada fichero mantiene una disposición por tensor coherente con el fichero equivalente de la familia Qwen-Image-2.1-GGUF.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la model card proporcionada. La etiqueta "Uncensored" del repositorio no viene acompañada de documentación que describa un fine-tuning de desalineación o eliminación de filtros; la model card únicamente describe la cuantización del checkpoint Turbo oficial. Cualquier afirmación sobre un entrenamiento sin censura carece de respaldo técnico en la información disponible.

## Capacidades

- Generación de imágenes texto-a-imagen de alta calidad en 8 pasos de muestreo con CFG 1.
- Soporte de prompts en inglés y chino (idiomas declarados en la model card).
- Generación de escenas fotorrealistas, iluminación cinematográfica y detalles macro (los ejemplos de la model card incluyen un puesto de ramen con neones en un callejón lluvioso de Tokio y una macrofotografía de una abeja sobre un girasol).
- Integración con ComfyUI (ComfyUI-GGUF), stable-diffusion.cpp y Unsloth Desktop.
- Ejecución en hardware de consumo gracias a las cuantizaciones de 2 a 8 bits.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento, al tratarse de un modelo de generación de imágenes.

## Casos de uso

- Generación de ilustraciones para blogs y documentación técnica: con la cuantización Q4_K_M (4,20 GB) se pueden producir imágenes de 1024x1024 en 8 pasos, lo que permite iterar rápidamente sobre bocetos en una GPU de consumo.
- Creación de assets para videojuegos indie: el modelo puede generar fondos, texturas conceptuales y escenas de ambiente en inglés o chino, integrándose en un pipeline de ComfyUI para producción por lotes.
- Prototipado de interfaces y mockups: útil para generar imágenes de relleno realistas en wireframes y presentaciones sin depender de bancos de imágenes.
- Generación de contenido para redes sociales: la velocidad de 8 pasos permite producir variaciones de una misma escena con distintos seeds y prompts en cuestión de segundos en una RTX 4090.
- Investigación en cuantización de modelos de difusión: el repositorio incluye métricas LPIPS por fichero, lo que lo convierte en un banco de pruebas para estudiar la degradación de calidad según el nivel de cuantización.
- Despliegue en entornos con recursos limitados: las variantes Q2_K (2,47 GB) y Q3_K_XL (3,61 GB) permiten ejecutar el modelo en GPUs con 4-6 GB de VRAM, aunque con deriva visible respecto a bf16.
- Educación y demostraciones: al ser un modelo de 7,1 mil millones de parámetros en formato GGUF, se puede ejecutar en portátiles con GPU discreta para talleres y demos sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card proporciona métricas LPIPS (AlexNet, menor es mejor) frente al transformer Turbo en bf16, con el mismo text encoder, VAE, prompts y seeds, a 1024x1024, 8 pasos y CFG 1. La media se calcula con intervalo de confianza bootstrap del 95% sobre 8 prompts x 2 seeds; la columna held-out usa 8 prompts adicionales x 2 seeds. Dos ejecuciones en bf16 con las mismas seeds dan 0,000 (suelo de variabilidad entre ejecuciones).

| Fichero | Tamano (GB) | LPIPS | LPIPS (held-out) |
|---|---|---|---|
| Q2_K | 2,47 | 0,374 [0,300; 0,453] | 0,351 [0,297; 0,403] |
| Q3_K_S | 2,72 | 0,303 [0,229; 0,381] | 0,280 [0,225; 0,334] |
| Q3_K_M | 3,17 | 0,261 [0,189; 0,342] | 0,250 [0,193; 0,323] |
| Q3_K_XL | 3,61 | 0,237 [0,148; 0,333] | 0,208 [0,165; 0,256] |
| Q4_K_S | 3,91 | 0,201 [0,126; 0,279] | 0,186 [0,138; 0,244] |
| Q4_K_M | 4,20 | 0,153 [0,097; 0,215] | 0,141 [0,105; 0,182] |
| Q5_K_S | 4,50 | 0,103 [0,064; 0,145] | 0,083 [0,062; 0,110] |
| Q5_K_M | 5,39 | 0,074 [0,037; 0,117] | 0,087 [0,049; 0,133] |
| Q6_K | 6,27 | 0,055 [0,028; 0,089] | 0,076 [0,038; 0,121] |
| Q6_K_XL | 6,72 | 0,050 [0,024; 0,083] | 0,069 [0,034; 0,115] |
| Q8_0 | 7,64 | 0,036 [0,017; 0,059] | 0,030 [0,016; 0,047] |
| F16 | 14,23 | 0,012 [0,005; 0,019] | 0,016 [0,008; 0,025] |

Recomendación del autor de la cuantización: Q4_K_M (4,20 GB) para la mayoría de GPUs; Q8_0 (7,64 GB) para máxima fidelidad a bf16; Q3_K_XL en lugar de Q3_K_M, Q3_K_S o Q2_K cuando sea necesario bajar de 4 GB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) al tratarse de un modelo de generación de imágenes.

## Requisitos de hardware

- VRAM estimada para el denoiser: 2,5 GB (Q2_K) a 14,3 GB (F16). A esta cifra hay que sumar el VAE en bf16 y el text encoder Qwen3-VL-8B (recomendado en Q4_K_XL, aproximadamente 5 GB adicionales).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o F16 con margen; RTX 3090/4080 (16-24 GB) para Q6_K_XL; RTX 4060 Ti (16 GB) para Q5_K_M; RTX 3060 (12 GB) para Q4_K_M con text encoder en Q4.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 6-8 GB (con deriva visible) hasta Q8_0 en GPUs de 12-16 GB.
- Opciones de despliegue: Unsloth Desktop (aplica automáticamente el schedule de 8 pasos), ComfyUI con ComfyUI-GGUF, stable-diffusion.cpp.
- Latencia y throughput: no disponibles en la información proporcionada. El modelo está diseñado para 8 pasos, lo que reduce el coste frente a los 20-50 pasos habituales en modelos de difusión, pero no se aportan cifras de tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Turbo (este, GGUF) | 7,1 mil millones | No disponible | qwen-research | GGUF | 8 pasos, CFG 1, en/zh |
| Qwen-Image-2.1 (base) | No disponible | No disponible | qwen-research | safetensors | Modelo completo, más pasos de muestreo |
| Qwen-Image-2.1-GGUF (Unsloth) | No disponible | No disponible | qwen-research | GGUF | Misma familia, sin destilación Turbo |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información sobre otros modelos de generación de imágenes comparables (por ejemplo, de familias como Stable Diffusion o Flux) en la documentación proporcionada, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La etiqueta "Uncensored" del repositorio no está respaldada por documentación técnica: la model card solo describe la cuantización del checkpoint Turbo oficial, sin detallar ningún proceso de eliminación de filtros o desalineación. No se debe asumir que el modelo genera contenido sin restricciones.
- Licencia qwen-research: restringe el uso comercial. Es imprescindible revisar los términos en el enlace de licencia del modelo base antes de cualquier despliegue en producción.
- El repositorio contiene únicamente el denoiser en GGUF; es necesario descargar el VAE y el text encoder por separado, lo que incrementa el consumo de VRAM y disco respecto a lo que sugiere el tamaño del fichero GGUF.
- Las cuantizaciones de 2 y 3 bits presentan deriva visible respecto a bf16 a 8 pasos (LPIPS de 0,374 en Q2_K frente a 0,012 en F16); no son adecuadas para producción de alta calidad.
- El modelo solo declara soporte para inglés y chino; el rendimiento con prompts en castellano no está documentado.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar detalles incoherentes, anatomías incorrectas o texto ilegible en las imágenes.
- Sesgos conocidos: no documentados en la model card, pero heredados del dataset de entrenamiento del modelo base, no disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día (2026-12-08); no hay evidencia de validación por parte de la comunidad.
- El autor del repositorio (benANONYMOUS) no es el desarrollador original (Qwen) ni el autor de la cuantización (Unsloth); se trata de una redistribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Modelo Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo/blob/main/LICENSE
- Guía de ejecución de Unsloth: https://unsloth.ai/docs/models/qwen-image-2.1
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen-Image-2.1-Turbo-GGUF
- Metodología Unsloth Dynamic 2.0: https://docs.unsloth.ai/basics/unsloth-dynamic-2.0-ggufs
- VAE y text encoder (FP8): https://huggingface.co/unsloth/Qwen-Image-2.1-FP8
- Text encoder Qwen3-VL-8B-Instruct GGUF: https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct-GGUF
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Discord de Unsloth: https://discord.gg/unsloth
- model_index.json del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo/blob/main/model_index.json
