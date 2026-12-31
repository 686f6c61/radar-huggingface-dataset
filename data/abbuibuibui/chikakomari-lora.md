# abbuibuibui/ChikaKomari-Lora

## Resumen

ChikaKomari-Lora es un LoRA de personaje no oficial para Chika Komari, personaje de *Makeine: Too Many Losing Heroines!*, entrenado sobre AutismMix Pony (una variante de SDXL orientada a ilustración anime). Lo publica el usuario abbuibuibui en Hugging Face bajo la licencia CreativeML OpenRAIL-M, con etiquetas de diffusers, sdxl, lora y pony.

El repositorio contiene únicamente la estirpe AutismMix Pony, con los pesos en la carpeta `autism_pony/`. El archivo recomendado es `autism_pony/komari-000006.safetensors` (epoch 6, 456.492.940 bytes, SHA-256 `ca45a40c1ce9f93f21873f89c98c555905f54a8516cd038192b3e765dd034251`), que debe usarse a peso 1.0. El archivo sin numerar `autism_pony/komari.safetensors` corresponde a E7 y no es el recomendado.

Es relevante ahora como ejemplo de adaptación ligera de personaje sobre SDXL/Pony: un entrenamiento pequeño (58 imágenes fijas, 7 epochs, 322 pasos de optimizador, rango 64 / alpha 32) que produce un LoRA de menos de 0,5 GB para un modelo base de difusión. El repositorio ocupa 3,2 GB en total, principalmente por las imágenes de muestra y las distintas épocas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL, estirpe AutismMix Pony |
| Parametros totales | No disponible (LoRA con rango 64 y alpha 32; el número de parámetros no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión de imágenes) |
| Tipos de cuantizacion | No disponible (pesos safetensors; se puede cargar en fp16/fp32 según el pipeline de diffusers) |
| Idiomas soportados | en, zh (según etiquetas del repositorio; aplica a prompts e instrucciones de la model card) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (archivos LoRA en `autism_pony/`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de personaje para SDXL, pensado para cargarse sobre AutismMix Pony (y renderizado en las muestras con AutismMix Confetti). No es un modelo autónomo: necesita el checkpoint base SDXL/Pony correspondiente, y el autor advierte explícitamente de que no se carguen estos archivos sobre Illustrious ni sobre MOSS. El entrenamiento empleó 58 imágenes fijas, con 2 repeticiones, 7 epochs, rango 64 y alpha 32, lo que supone 322 pasos de optimizador. La identidad del personaje en las leyendas (captions) se describe como "short brown hair, yellow eyes".

Las captions están escritas en prosa en lenguaje natural y no incluyen un token separado para la ropa: la vestimenta se describe directamente en el prompt. En prompts con ojos cerrados se omite el color de ojos. No se indica si hubo regularización, técnicas de anclaje ni otros detalles del dataset.

## Capacidades

- Generación de imágenes de personaje (Chika Komari) sobre SDXL/Pony mediante LoRA.
- Fidelidad a rasgos de identidad: pelo corto castaño y ojos amarillos, según la descripción del propio autor.
- Control de atributos mediante prompt en lenguaje natural: ropa, expresión, iluminación y composición (por ejemplo, "red jacket", "night", "eyes closed").
- Soporte de prompts negativos específicos para reducir rasgos de otros personajes y estilos Pony/furry no deseados.
- Compatibilidad con el ecosistema diffusers (librería declarada) y con checkpoints de la familia AutismMix Pony.
- No dispone de capacidades de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Ilustración de fan art: generar retratos y escenas del personaje con un checkpoint AutismMix a 832×1216, Euler a, 24 pasos, CFG 6 y CLIP skip 2, que es la receta que el autor usa para sus muestras.
- Generación de variaciones de vestuario: al no existir token de ropa, se pueden pedir conjuntos concretos por prompt (por ejemplo, chaqueta roja) manteniendo la identidad del personaje.
- Creación de material para ficción de fans: escenas nocturnas, exteriores y expresiones variadas (ojos cerrados) con prompts descriptivos.
- Prototipado de personajes para proyectos derivados: usar el LoRA como referencia base de rasgos antes de diseñar un personaje propio.
- Integración en flujos de trabajo con diffusers: cargar el adaptador en un pipeline SDXL programático para lotes controlados de imágenes.
- Experimentación con entrenamiento de LoRA: el repositorio documenta hiperparámetros completos (58 imágenes, 7 epochs, rango 64/alpha 32, 322 pasos), lo que sirve como referencia para reproducir un pipeline similar en personajes de anime.

## Benchmarks y rendimiento

"No se han publicado resultados de benchmarks en la informacion disponible."

El autor incluye únicamente cuatro imágenes de muestra del epoch E6 (rostro calmado, chaqueta roja, noche y ojos cerrados en exterior), generadas a 832×1216 con Euler a, 24 pasos, CFG 6 y CLIP skip 2, y señala que no constituyen una matriz de evaluación completa.

## Requisitos de hardware

- El LoRA recomendado ocupa unos 456 MB, por lo que debe sumarse a la VRAM del checkpoint base SDXL/Pony, que es el verdadero cuello de botella.
- No se publican medidas de VRAM ni de latencia para este adaptador en concreto.
- GPU de referencia para la familia SDXL: tarjetas con al menos 12-16 GB de VRAM para inferencia cómoda en fp16; tarjetas profesionales como A100 o H100 para lotes y entrenamiento.
- En GPUs de consumo (RTX 4090, 4080, 3090) SDXL cabe sin problemas; en tarjetas de 8 GB puede requerir descarga de texto y VAE o cuantización del checkpoint base.
- Despliegue mediante diffusers, stable-diffusion-webui/ComfyUI (con soporte LoRA SDXL/Pony) u otros frontales que permitan cargar adaptadores safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChikaKomari-Lora (este) | LoRA de personaje | AutismMix Pony (SDXL) | Archivo E6 de ~456 MB; repo de 3,2 GB | CreativeML OpenRAIL-M | Hugging Face |
| LoRAs de personaje de la comunidad Pony en Civitai y HF | LoRA de personaje | SDXL / Pony | Típicamente 100-500 MB | Variables (frecuentemente OpenRAIL-M) | Públicos, pero sin modelos concretos verificados en la información disponible |
| Checkpoints base AutismMix Pony / Confetti | Checkpoint completo | SDXL | Varios GB | CreativeML OpenRAIL-M | Públicos |
| Otros adaptadores del autor para Illustrious y MOSS | LoRA de personaje | Illustrious / MOSS | Pendientes de publicación según la model card | No disponible | Anunciados, aún no presentes |

No se dispone de datos de rendimiento comparativo; no hay benchmarks publicados en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado no oficial de fans; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Los pesos solo son compatibles con la estirpe AutismMix Pony. El autor advierte de que no se carguen sobre Illustrious ni MOSS; los archivos para esas familias aún no están publicados.
- El archivo `autism_pony/komari.safetensors` corresponde a E7 y no es el recomendado; hay que usar `komari-000006.safetensors` a peso 1.0.
- No hay token independiente para la ropa: la vestimenta debe describirse en el prompt, lo que puede reducir la fidelidad en conjuntos concretos.
- El entrenamiento es pequeño (58 imágenes) y las muestras publicadas son solo cuatro, por lo que el comportamiento fuera de esos encuadres no está evaluado.
- La licencia CreativeML OpenRAIL-M incluye restricciones de uso (uso responsable) y obligaciones de compartir la licencia en derivados; conviene revisar los términos antes de uso comercial.
- Riesgo de mezcla de rasgos de otros personajes si no se emplean los prompts negativos que el autor recomienda.
- Idiomas declarados: inglés y chino; los prompts en otros idiomas no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/ChikaKomari-Lora
- README en chino del repositorio: https://huggingface.co/abbuibuibui/ChikaKomari-Lora/blob/main/README_zh.md
- Peso recomendado (E6): https://huggingface.co/abbuibuibui/ChikaKomari-Lora/blob/main/autism_pony/komari-000006.safetensors
- Carpeta de pesos AutismMix Pony: https://huggingface.co/abbuibuibui/ChikaKomari-Lora/tree/main/autism_pony
- Imágenes de muestra (showcase_autism_pony): https://huggingface.co/abbuibuibui/ChikaKomari-Lora/tree/main/showcase_autism_pony
