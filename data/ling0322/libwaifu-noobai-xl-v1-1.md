# ling0322/libwaifu-noobai-xl-v1.1

## Resumen

libwaifu-noobai-xl-v1.1 es una conversión de formato del modelo de difusión NoobAI-XL v1.1 (Laxhar/noobai-XL-1.1) al contenedor que consume la herramienta libwaifu, desarrollada por ling0322. No se trata de un modelo nuevo: los pesos son los originales, empaquetados como un manifiesto YAML más cuatro ficheros safetensors, con el U-Net y ambos codificadores de texto en float16 y el VAE en mayor precisión porque desborda float16. El objetivo es permitir que libwaifu genere imágenes directamente a partir de este checkpoint sin pasos de conversión manuales.

El modelo subyacente es un Stable Diffusion XL afinado a partir de Illustrious XL y entrenado sobre Danbooru y e621, por lo que se promptea con etiquetas estilo Danbooru en lugar de frases en lenguaje natural. Está orientado a ilustración de personajes y contenido para adultos (etiqueta not-for-all-audiences), con una convención de prompt muy estructurada: sujeto, personaje, serie, artistas, etiquetas especiales y etiquetas generales.

La relevancia de este repositorio es logística más que algorítmica: fija una versión concreta (v1.1, predicción epsilon), documenta el particionado de pesos entre tensores y ofrece un manifiesto legible y editable. La licencia es fair-ai-public-license-1.0-sd, que prohíbe el uso comercial y exige que los modelos derivados permanezcan abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (U-Net + doble codificador de texto CLIP + VAE) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; ventana de tokens CLIP de 77 tokens por bloque) |
| Tipos de cuantizacion | pesos en float16 (U-Net y codificadores de texto); VAE en mayor precision que float16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (prompts basados en etiquetas Danbooru, predominantemente en ingles) |
| Licencia | fair-ai-public-license-1.0-sd (prohibe uso comercial) |
| Formato de pesos | safetensors (4 shards) + manifiesto YAML + tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura corresponde a SDXL: un U-Net con bloques de atención y residuales, dos codificadores de texto CLIP (uno de ellos con mayor capacidad) y un autoencoder variacional para el espacio latente. El repositorio no modifica la arquitectura, solo el contenedor: los tensores se reparten en cuatro ficheros de 1,88, 1,88, 1,87 y 0,99 GiB, con el corte siempre entre tensores y nunca dentro de uno, de modo que cada shard es un safetensors válido por sí mismo y la imagen generada es idéntica byte a byte a la del modelo sin dividir.

El entrenamiento original parte de Illustrious XL y se realiza sobre Danbooru y e621, con prompting por etiquetas. Esta versión concreta es la release de predicción epsilon; NoobAI publica también una variante de predicción v, que es una parametrización distinta del mismo schedule y no está incluida aquí, ya que el sampler Euler de libwaifu lee epsilon. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de imágenes texto-a-imagen con resolución nativa SDXL; el manifiesto sugiere la resolución que el autor marca como mejor.
- Generación imagen-a-imagen: el repositorio incluye ambas mitades del autoencoder, por lo que puede partir de una imagen además de un prompt.
- Prompting por etiquetas Danbooru/e621 con orden recomendado: sujeto, personaje, serie, artistas, etiquetas especiales, etiquetas generales y otras etiquetas.
- Control fino mediante prompt negativo, con una lista proporcionada por el autor que excluye contenido NSFW, baja calidad, firmas, manos defectuosas y rasgos antropomórficos.
- Sampler recomendado: Euler a.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente; es un modelo puramente generativo visual.
- Capacidades multilingües: no documentadas; el vocabulario efectivo son etiquetas en inglés.

## Casos de uso

- Ilustración de personajes originales: el modelo responde a la secuencia `1girl/1boy/1other, <character>, <series>, <artists>, <general tags>`, lo que permite fijar un personaje y un estilo de artista concreto de forma reproducible.
- Integración en el flujo de trabajo de libwaifu: con `waifu draw -m sdxl:noob` se descarga y ejecuta el modelo sin gestión manual de ficheros, adecuado para usuarios que ya trabajan con esta herramienta.
- Despliegue autocontenido: el manifiesto YAML y los cuatro safetensors viven en un solo directorio, lo que simplifica el empaquetado en entornos sin acceso a repositorios remotos.
- Prototipado de pipelines de imagen a imagen: al incluir el encoder y el decoder del VAE, se puede partir de un boceto o una foto y refinarla con el prompt adecuado.
- Investigación sobre prompting por etiquetas: la estructura fija de etiquetas y el prompt negativo publicado permiten reproducir experimentos de sensibilidad a etiquetas de artista y de personaje.
- Generación de variaciones de estilo: combinando etiquetas de artistas y de series se obtienen variaciones controladas sin reentrenar el modelo.
- Verificación e integridad de pesos: al ser shards safetensors independientes, se pueden leer y comprobar por separado con torch o numpy, útil en auditorías de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 14,2 GB de repositorio; los cuatro shards suman aproximadamente 6,62 GiB de pesos más el tokenizer de 2,1 MiB.
- VRAM estimada para inferencia: no disponible de forma explícita; en float16 un SDXL completo requiere del orden de 8-10 GB, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño de los pesos en float16 sugiere que encaja en tarjetas de gama alta con suficiente VRAM, pero no se aporta una lista verificada.
- Opciones de despliegue: la herramienta libwaifu (comando `waifu draw`), con descarga previa mediante `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a modelos de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| libwaifu-noobai-xl-v1.1 | no disponible (SDXL) | no aplica | safetensors + YAML | fair-ai-public-license-1.0-sd | Conversion para libwaifu, prediccion epsilon |
| Laxhar/noobai-XL-1.1 | no disponible (SDXL) | no aplica | safetensors (checkpoint original) | fair-ai-public-license-1.0-sd | Modelo fuente; incluye variantes epsilon y v |
| Illustrious XL | no disponible (SDXL) | no aplica | safetensors | no disponible en esta informacion | Base de entrenamiento de NoobAI |

No se dispone de datos de rendimiento comparado en la información proporcionada; la comparación se limita a formato, licencia y procedencia.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio está etiquetado como not-for-all-audiences y el prompt negativo por defecto excluye NSFW, lo que indica que el modelo puede generar contenido explícito si no se filtra.
- Licencia restrictiva: fair-ai-public-license-1.0-sd prohíbe el uso comercial y obliga a que los modelos derivados y el trabajo subyacente permanezcan abiertos; no es MIT como libwaifu.
- Prompting no conversacional: espera etiquetas Danbooru/e621, no frases; el rendimiento con lenguaje natural no está documentado.
- Predicción epsilon únicamente: no debe usarse con samplers que esperen predicción v; mezclar parametrizaciones produce resultados incorrectos.
- Dependencia del manifiesto: los ficheros deben mantenerse en el mismo directorio, ya que el YAML referencia a sus vecinos por nombre de fichero y no sigue rutas externas.
- Sesgos: al entrenarse sobre Danbooru y e621, hereda los sesgos de representación y estilo de esas comunidades; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación visual: no aplica en el sentido textual, pero pueden aparecer manos deformadas, firmas o artefactos, motivo por el que el autor incluye esas etiquetas en el prompt negativo.
- Idiomas: no se documenta soporte multilingüe; el vocabulario efectivo son etiquetas en inglés.
- Sin datos de benchmarks ni de requisitos de hardware verificados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ling0322/libwaifu-noobai-xl-v1.1
- Modelo fuente: https://huggingface.co/Laxhar/noobai-XL-1.1
- Herramienta libwaifu: https://github.com/ling0322/libwaifu
- Licencia fair-ai-public-license-1.0-sd: https://freedevproject.org/faipl-1.0-sd/
