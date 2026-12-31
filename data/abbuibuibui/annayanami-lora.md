# abbuibuibui/AnnaYanami-Lora

## Resumen

AnnaYanami-Lora es un LoRA de personaje no oficial para Anna Yanami, personaje de *Makeine: Too Many Losing Heroines!*, desarrollado por el usuario abbuibuibui. El adaptador está entrenado sobre la línea AutismMix Pony de Stable Diffusion XL (SDXL) y se distribuye en formato diffusers, con los pesos bajo el directorio `autism_pony/`. No es un modelo de lenguaje ni un modelo multimodal, sino un adaptador de difusión para generación de imágenes.

El repositorio publica siete checkpoints (E1 a E6 numerados como `anna-000001` a `anna-000006`, más el archivo sin numerar `anna.safetensors` que corresponde a E7). El autor recomienda explícitamente E6 (`anna-000006.safetensors`) con fuerza 1.0, con un tamaño de archivo de 456.494.660 bytes. El entrenamiento se realizó con 60 imágenes estáticas, 2 repeticiones, 7 épocas, rango 64 y alpha 32, lo que supone 322 pasos de optimizador.

Es relevante ahora porque muestra un flujo de trabajo de LoRA de personaje con prompts en lenguaje natural en lugar de tokens de vestuario, así como la necesidad de documentar la línea base (AutismMix Pony) para no cargar los pesos en modelos incompatibles como Illustrious o MOSS, tal como advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre SDXL, linea base AutismMix Pony (UNet de difusion) |
| Parametros totales | No disponible como cifra total; LoRA con rango 64 y alpha 32 (adaptador de baja escala) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagenes) |
| Tipos de cuantizacion | No disponible; pesos en precision de difusion (safetensors) |
| Idiomas soportados | en, zh (etiquetas de la model card) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (biblioteca diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 32 sobre la arquitectura UNet de SDXL en su variante Pony (AutismMix Pony). El autor indica que las imágenes de muestra se renderizaron sobre AutismMix Confetti y que la identidad de los captions se define como `long blue hair, hair ornament, blue eyes`. Los captions se escriben como prosa en lenguaje natural, sin token de vestuario independiente: la ropa se describe en el prompt, y los prompts con ojos cerrados omiten el color de ojos.

El entrenamiento utilizó 60 capturas estáticas, con 2 repeticiones, 7 épocas y 322 pasos de optimizador. La receta de inferencia documentada es 832×1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2.

## Capacidades

- Generacion de imagenes de personaje: renderiza a Anna Yanami con los rasgos de identidad definidos (pelo azul largo, adorno de pelo, ojos azules).
- Control fino mediante prompts: el prompt de disparo incluye etiquetas de calidad de Pony (`score_9, score_8_up, score_7_up, source_anime`) y términos de composicion como plano de cuerpo entero, uniforme escolar, de pie o mirando al espectador.
- Prompt negativo tipico de Pony: excluye `source_pony`, `source_furry`, monocromo, escala de grises, personajes adicionales y rasgos de otros personajes.
- Compatibilidad con diffusers y con el ecosistema de SDXL/Pony.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agentes, al tratarse de un modelo de difusion.

## Casos de uso

- Generacion de fan art de personaje: permite obtener variaciones de Anna Yanami de forma consistente con E6 a fuerza 1.0, útil para ilustraciones de cuerpo entero con composicion controlada mediante prompt.
- Creacion de imagenes de referencia de personaje para proyectos derivados: al fijar identidad con tokens estables (`anna`, `long blue hair, hair ornament, blue eyes`), sirve para mantener coherencia visual entre escenas.
- Edicion de vestuario por prompt: como no existe token de vestuario, cualquier cambio de ropa se realiza describiendo la prenda en el prompt, lo que simplifica la gestion de variantes.
- Integracion en pipelines de generacion con diffusers: el repositorio indica `library_name: diffusers`, lo que facilita cargar el LoRA junto con AutismMix Pony en entornos de script o servicio.
- Prototipado de LoRA de personaje: la receta (60 imágenes, rank 64/alpha 32, 322 pasos) sirve como referencia reproducible para experimentos similares.
- Documentacion multilingue: la model card dispone de versión en inglés y `README_zh.md` en chino, útil para equipos bilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; al ser un LoRA sobre SDXL, el requisito depende de la VRAM necesaria para el modelo base AutismMix Pony en SDXL (no especificada en la ficha).
- GPU recomendadas: no disponible; no se indican GPU concretas.
- Capacidad en GPU de consumo: no disponible; no se confirma.
- Opciones de despliegue: diffusers (indicado en la metadata). Otras opciones como ComfyUI, A1111 o Forge no se citan en la información disponible.
- Latencia y throughput: no disponible. Solo se documenta la receta de muestreo (832×1216, Euler a, 24 pasos, CFG 6, CLIP skip 2), sin tiempos medidos.
- Nota crítica de compatibilidad: los pesos son solo para la línea AutismMix Pony. No cargar en Illustrious ni en MOSS.

## Comparativa con modelos similares

No disponemos de datos de modelos comparables (otros LoRA de personaje o adaptadores SDXL) en la información proporcionada, por lo que la comparativa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnnaYanami-Lora (abbuibuibui) | rango 64 / alpha 32 | no aplica | no disponible | creativeml-openrail-m | Hugging Face, 0 descargas |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un personaje de anime, los sesgos de estilo y representación del modelo base Pony no están documentados.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí riesgo de artefactos y desviaciones de identidad en prompts fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: etiquetas en inglés y chino; la receta y captions están en inglés.
- Restricciones de licencia: CreativeML OpenRAIL-M, que impone restricciones de uso declaradas en la licencia; revisar antes de uso comercial.
- Caveat de producción: el archivo sin numerar `anna.safetensors` es E7 y no es el recomendado; usar E6 (`anna-000006.safetensors`) a 1.0. Verificar el SHA-256 de E6: `07da5aefa1cd5989c2fd5114f04a979e3ea0a02c5a47ef7676929f520d1fe53e`.
- Los pesos actuales solo sirven para AutismMix Pony; los archivos para WAI/Illustrious y MOSS se mencionan como futuros pero no están incluidos.
- Se trata de un derivado no oficial: los derechos del personaje y de la obra original pertenecen a sus titulares.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/AnnaYanami-Lora
- README en chino referenciado en la model card: `./README_zh.md` (relativo al repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
