# adwasdasdas/Moss-image-nsfw-uncensored-lora-GGUF

## Resumen

MOSS-Image NSFW Uncensored LoRA GGUF es un adaptador LoRA de rango 16 y alpha 16, convertido al formato GGUF en precisión F16, que se aplica en tiempo de inferencia sobre el modelo base de difusión axiomofmind/Moss-Image-SFT-GGUF. Lo publica el usuario adwasdasdas como conversión independiente de los LoRA de fotografía adulta del repositorio axiomofmind/Moss-image-nsfw-uncensored-lora, con el objetivo de mantener la intensidad del adaptador ajustable sin necesidad de fusionar pesos para cada cuantización o escala del modelo base.

El repositorio contiene únicamente el adaptador: no incluye el transformador de difusión base, el codificador de texto Qwen3.5-9B, el tokenizer ni el VAE, que deben obtenerse por separado. Está pensado para usarse con una compilación de stable-diffusion.cpp que soporte la arquitectura MOSS, y su frase de activación es `moss_xvstyle`, que debe colocarse al inicio del prompt.

Se trata de un adaptador de contenido para adultos, marcado como no apto para todas las audiencias, con licencia Apache 2.0. Su relevancia es acotada: cubre un nicho muy específico (generación de imágenes fotorrealistas de temática adulta sobre el ecosistema MOSS en GGUF) y no aporta capacidades de razonamiento, código ni texto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformador de difusión MOSS; rank 16, alpha 16 |
| Parametros totales | 37.158.912 (según safetensors del repo); el adaptador GGUF contiene 504 tensores LoRA en F16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a difusión; el codificador de texto es Qwen3.5-9B) |
| Tipos de cuantizacion | F16 (único formato publicado para el adaptador); el modelo base admite Q8_0 y Q4_K_S entre otras |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros F16 de 70,9 MiB cada uno) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 con 504 tensores en F16, aplicable en tiempo de ejecución sobre el transformador de difusión MOSS cuantizado. Se distribuyen dos checkpoints: `MOSS-Image-NSFW-Uncensored-LoRA-F16.gguf`, que preserva el checkpoint original de 2.000 pasos entrenado sobre 221 imágenes (escala recomendada 0,7), y `MOSS-Image-NSFW-Uncensored-LoRA-Alternative-1750-F16.gguf`, que corresponde al checkpoint de 1.750 pasos de una ejecución enfocada sobre 130 imágenes (escalas sugeridas 0,7, 0,8 o 0,9, con 0,8 como punto de partida). Ambos ficheros tienen el mismo tamaño (70,9 MiB) y sumas SHA-256 distintas.

El entrenamiento se realizó sobre el modelo base axiomofmind/Moss-Image-SFT-GGUF, un transformador de difusión que emplea un codificador de texto Qwen3.5-9B y un VAE compatible con MOSS/FLUX.2. La model card no detalla la composición del dataset más allá del número de imágenes (221 y 130) ni especifica si hubo etapas de RLHF o DPO, algo que no aplica de forma estándar a un LoRA de difusión. La innovación práctica del repositorio es la conversión a GGUF en F16 con aplicación en tiempo de ejecución, lo que permite variar la escala del adaptador sin regenerar modelos fusionados para cada cuantización del base.

## Capacidades

- Generación de imágenes fotorrealistas de temática adulta sobre el modelo base MOSS, con estética de fotografía editorial y boudoir según los prompts de ejemplo.
- Aplicación de adaptador en tiempo de ejecución con intensidad ajustable mediante la etiqueta `<lora:nombre:escala>`.
- Control de la composición mediante prompts descriptivos en inglés y la frase de activación `moss_xvstyle` al inicio.
- Compatibilidad con el pipeline de stable-diffusion.cpp: muestreo Euler, scheduler discrete, flow shift 5, CFG 3, 30 pasos y resolución 1024×1024 en la validación.
- Aplicación verificada de los 504 tensores LoRA sobre el base Q8_0 (registro `504 / 504` en todas las ejecuciones del adaptador).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un adaptador de generación de imagen.
- Capacidades multilingües: no disponible; los ejemplos y la validación usan prompts en inglés.

## Casos de uso

- Generación de fotografía editorial para adultos: el adaptador se aplica sobre MOSS-Image-SFT con prompts descriptivos y escala 0,7-0,8 para producir imágenes de estudio con iluminación lateral y composición boudoir, como en el ejemplo de la model card.
- Producción de contenido para plataformas legales para adultos: permite generar lotes de imágenes con una semilla fija (por ejemplo, seed 42) y variar el prompt manteniendo el estilo aprendido por el LoRA.
- Exploración artística de estética fotorrealista: al ser un adaptador separable, se puede subir o bajar su intensidad (0,7, 0,8, 0,9) para graduar el efecto sin reentrenar ni fusionar pesos.
- Integración en pipelines locales con stable-diffusion.cpp: el formato GGUF y la aplicación en tiempo de ejecución permiten desplegar el adaptador junto a base Q8_0 o Q4_K_S en entornos sin GPU de gran VRAM.
- Comparación de checkpoints: los dos ficheros publicados (2.000 pasos sobre 221 imágenes y 1.750 pasos sobre 130 imágenes) permiten evaluar qué checkpoint se ajusta mejor a un estilo concreto usando los wrappers de PowerShell y Bash incluidos en `examples/`.
- Investigación sobre adaptadores de bajo rango en difusión: el repositorio documenta la validación controlada con siete prompts, misma semilla y mismos parámetros, lo que sirve como referencia reproducible para estudiar el efecto de un LoRA en la salida del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente una validación cualitativa con siete prompts adultas explícitas comparando el base Q8_0 sin adaptador frente a los dos checkpoints del LoRA, con parámetros fijos (1024×1024, 30 pasos, CFG 3, Euler/discrete, flow shift 5, seed 42) y confirmación de que se aplicaron los 504 tensores LoRA en todas las ejecuciones. No hay métricas numéricas como FID, CLIP score ni comparaciones cuantitativas.

## Requisitos de hardware

- El adaptador en sí ocupa 70,9 MiB por fichero, por lo que su VRAM adicional es despreciable frente al modelo base.
- El coste real lo determina el base MOSS-Image-SFT-GGUF (transformador de difusión) más el codificador de texto Qwen3.5-9B y el VAE; la VRAM estimada para inferencia no está publicada en la información disponible.
- GPU recomendadas: no disponible en la model card; la validación se hizo con stable-diffusion.cpp, que permite ejecución en CPU y GPU según la compilación.
- Cabe en GPU consumer: no confirmado; el uso de cuantizaciones Q8_0 y Q4_K_S del base sugiere que está pensado para entornos con VRAM limitada, pero no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: stable-diffusion.cpp con soporte MOSS (validado), mediante `sd-cli.exe` y los wrappers de `examples/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image NSFW Uncensored LoRA GGUF (este) | LoRA GGUF F16 sobre MOSS | 37.158.912 (adaptador) | no aplica | Apache 2.0 | Hugging Face, 0 descargas |
| axiomofmind/Moss-image-nsfw-uncensored-lora | LoRA original (formato no GGUF) | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| axiomofmind/Moss-Image-SFT-GGUF | Modelo base de difusión en GGUF | no disponible | no aplica | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Contenido para adultos: el adaptador puede generar imagery sexual explícita y está marcado como no apto para todas las audiencias; solo debe usarse en jurisdicciones donde sea legal y con sujetos adultos ficticios.
- Prohibiciones explícitas del autor: no usar con menores ni sujetos de edad ambigua, abuso, explotación, coerción, imagery no consentida ni representaciones sexualizadas de personas reales identificables sin consentimiento explícito.
- No es un modelo autónomo: sin el transformador base MOSS, el codificador Qwen3.5-9B, el tokenizer y el VAE no genera nada; el repositorio solo contiene el adaptador.
- Dependencia de stable-diffusion.cpp con soporte MOSS: requiere una compilación específica; otras herramientas (ComfyUI, A1111, diffusers) no están validadas en la información disponible.
- Guiado limitado: para el checkpoint de 1.750 pasos solo se probó CFG 3; otros ajustes de guidance no fueron testeados en esta conversión GGUF.
- Riesgo de alucinación visual y artefactos anatómicos propio de los modelos de difusión; no hay métricas publicadas que cuantifiquen la fidelidad.
- Idiomas: no se documenta soporte multilingüe; los prompts de ejemplo y la validación están en inglés.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial del contenido generado puede estar sujeto a la legislación sobre contenido adulto y a las condiciones del modelo base, no detalladas aquí.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria independiente; la única evidencia de calidad es la validación cualitativa del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/adwasdasdas/Moss-image-nsfw-uncensored-lora-GGUF
- Modelo base: https://huggingface.co/axiomofmind/Moss-Image-SFT-GGUF
- LoRA original: https://huggingface.co/axiomofmind/Moss-image-nsfw-uncensored-lora
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
