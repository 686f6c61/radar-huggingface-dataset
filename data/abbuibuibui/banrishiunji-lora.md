# abbuibuibui/BanriShiunji-Lora

## Resumen

Banri Shiunji LoRA es una adaptación de bajo rango (LoRA) de tipo personaje para modelos de difusión SDXL, publicada por el usuario abbuibuibui para representar a Banri Shiunji, personaje de la obra *The Shiunji Family Children*. Se entrenó sobre la línea AutismMix Pony, una variante de SDXL orientada a ilustración anime, y las imágenes de muestra se generaron con AutismMix Confetti. No es un producto oficial, sino un derivado hecho por un aficionado.

El repositorio ocupa 3.2 GB e incluye varios checkpoints intermedios (E1–E6) más un archivo sin numerar que corresponde a E7. El autor recomienda explícitamente el checkpoint E6 (`autism_pony/banri-000006.safetensors`) a peso 1.0. Los archivos de esta versión no deben cargarse sobre Illustrious ni MOSS, según advierte la propia model card.

Su relevancia es limitada: se trata de un LoRA de personaje de nicho, con 0 descargas y 0 likes en el momento de la consulta, y con soporte declarado únicamente para inglés y chino en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony) |
| Parametros totales | no disponible (LoRA con rank 64 / alpha 32; tamano del archivo E6: 456 500 836 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (metadatos; las captions son prosa en ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (directorio `autism_pony/`, uso con diffusers) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango bajo (rank 64, alpha 32) acoplado a un modelo base SDXL dentro de la familia AutismMix Pony. No incorpora innovaciones de arquitectura propias: la contribución es el ajuste fino sobre un personaje concreto. Las captions emplean prosa en lenguaje natural y describen la identidad visual con los rasgos "short orange hair, purple eyes"; no existe un token de vestuario separado, por lo que la ropa debe describirse en el prompt.

El conjunto de entrenamiento consta de 55 imágenes fijas con repeticiones 3, 7 épocas y 371 pasos de optimizador. El autor publica los checkpoints intermedios E1–E6 y un archivo sin numerar (`banri.safetensors`) que corresponde a E7 y que no recomienda. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo habitual en LoRA de difusión.

## Capacidades

- Generación de imágenes de estilo anime con la identidad del personaje Banri Shiunji (pelo naranja corto, ojos morados) sobre modelos SDXL de la línea AutismMix Pony.
- Control de composición, plano y escena mediante prompts de texto al estilo de SDXL/Pony (`score_9`, `score_8_up`, etc.).
- Descripción de vestuario y accesorios en el prompt, sin token dedicado para ropa.
- Soporte de prompts negativos para excluir rasgos de otros personajes o estilos no deseados (`source_pony`, `source_furry`, etc.).
- Capacidades multilingües limitadas a inglés y chino según los metadatos; las captions de entrenamiento están en inglés.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo de difusión de imágenes.

## Casos de uso

- Ilustración de fan art de personaje: generar retratos o escenas de Banri Shiunji con prompts que describan ropa y pose, usando el checkpoint E6 a peso 1.0 como recomienda el autor.
- Creación de hojas de personaje consistentes: al fijar los rasgos de identidad en las captions, el LoRA permite mantener coherencia facial y de pelo entre distintas escenas del mismo personaje.
- Prototipado visual para proyectos derivados (fanzines, cómics amateur): generar bocetos rápidos en 832×1216 con Euler a, 24 pasos y CFG 6, la receta documentada.
- Variaciones de vestuario: como no hay token de ropa, se pueden explorar conjuntos distintos describiéndolos en el prompt (por ejemplo, "black sleeveless turtleneck") sin cambiar el checkpoint.
- Pruebas de integración en pipelines de diffusers: el formato safetensors y la librería `diffusers` permiten cargarlo programáticamente para experimentos de generación por lotes.
- Comparación de checkpoints E1–E6: el repositorio conserva seis iteraciones, útil para estudiar cómo evoluciona el ajuste con el número de pasos de optimizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta imágenes de muestra (tres escenas seleccionadas de E6) generadas a 832×1216, Euler a, 24 pasos, CFG 6 y CLIP skip 2, sin matriz de evaluación completa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El archivo E6 pesa unos 456 MB, pero la inferencia requiere cargar además el modelo base SDXL, cuyo consumo de VRAM no se documenta en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (depende del modelo base SDXL sobre el que se aplique el LoRA, no especificado en el repositorio).
- Opciones de despliegue: `diffusers` (librería declarada); otras opciones como ComfyUI, llama.cpp, vLLM, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Banri Shiunji LoRA (este) | LoRA SDXL, linea AutismMix Pony | rank 64 / alpha 32; archivo de 456 MB | no aplica | creativeml-openrail-m | Hugging Face, 0 descargas |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el autor advierte de que estos archivos solo son válidos para la línea AutismMix Pony; no deben cargarse sobre Illustrious ni MOSS.
- Checkpoints no recomendados: E7 (`banri.safetensors`, sin numerar) y los intermedios E1–E5 no son la versión recomendada; el uso previsto es E6 a peso 1.0.
- Sin token de vestuario: la ropa depende exclusivamente de la descripción textual del prompt, lo que puede reducir la consistencia en conjuntos complejos.
- Datos de entrenamiento muy pequeños (55 imágenes), lo que puede limitar la generalización a poses, ángulos o estilos no vistos.
- Riesgo de alucinación visual y deriva de identidad en prompts fuera de distribución; la model card no documenta evaluación sistemática, solo tres imágenes seleccionadas.
- Licencia CreativeML OpenRAIL-M: impone restricciones de uso (entre ellas, prohibiciones de uso dañino e ilegal propias de las licencias OpenRAIL); conviene revisar los términos antes de un uso comercial.
- Obra derivada no oficial: los derechos del personaje y de la obra original pertenecen a sus titulares.
- Sesgos conocidos: no se documentan sesgos específicos, pero al tratarse de un LoRA de personaje anime entrenado con un conjunto pequeño, los sesgos del modelo base SDXL/AutismMix Pony y de las captions se heredan.
- Idiomas: solo inglés y chino según los metadatos; el prompt debe escribirse preferentemente en inglés para alinearse con las captions.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abbuibuibui/BanriShiunji-Lora
- README en chino: `./README_zh.md` (referenciado dentro del repositorio)
- Directorio de pesos: `./autism_pony/` (checkpoint recomendado: `autism_pony/banri-000006.safetensors`)
- Imágenes de muestra: `./showcase_autism_pony/` (02_looking_aside.png, 04_upper_turtleneck.png, 06_sitting_turtleneck.png)
- No se encontraron otros enlaces (papers, blogs, demos o repositorios adicionales) en la información disponible.
