# abbuibuibui/AmagamiYuna-Lora

## Resumen

AmagamiYuna-Lora es un LoRA de personaje no oficial para Amagami Yuna, personaje de la serie *Tying the Knot with an Amagami Sister*, entrenado sobre el modelo base AutismMix Pony (una variante de Stable Diffusion XL afinada para la etiqueta Pony). Lo publica el usuario abbuibuibui en Hugging Face el 26 de diciembre de 2026 bajo licencia CreativeML OpenRAIL-M. El repositorio almacena exclusivamente la rama AutismMix Pony en la carpeta `autism_pony/`, con pesos en formato safetensors y un tamaño total de 3,2 GB.

El modelo resuelve un problema muy concreto: reproducir de forma consistente la identidad visual del personaje (mechones color salmón, mechones laterales en bucle y ojos rojo rosado) dentro de un pipeline de generación de imagen con SDXL/Pony. Su relevancia es acotada al ámbito de la generación de personajes de fans; no es un modelo de lenguaje ni un modelo de propósito general. La ficha cubre únicamente los datos disponibles en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion XL / Pony, librería diffusers |
| Parametros totales | no disponible (peso del fichero E6: 456560148 bytes; rango 64 / alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusión de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 y alpha 32 sobre AutismMix Pony, una variante de SDXL. El entrenamiento se realizó con 69 imágenes fijas (stills), 2 repeticiones, 7 épocas, alcanzando 343 pasos de optimizador. Las leyendas de entrenamiento (captions) son prosa en lenguaje natural, sin token específico de vestuario: la ropa se describe en el prompt. La identidad del personaje se ancla al token `yuna_amagami` y a la descripción capilar "salmon-pink locks, looped sidelocks, reddish-pink eyes". No se documenta uso de RLHF, DPO ni procesos de alineación adicionales.

El repositorio incluye checkpoints numerados E1 a E6 (`yuna_amagami-000001` a `yuna_amagami-000006`) y un fichero sin numerar `autism_pony/yuna_amagami.safetensors` que corresponde a E7 y que el autor desaconseja. El fichero recomendado es E6 (`autism_pony/yuna_amagami-000006.safetensors`), con SHA-256 `494ab81dc37750816d3cb6ac58f984a93433d527e2a1e5cbb9fadc51849d167e`. Las imágenes de muestra se generaron en AutismMix Confetti; las instrucciones dadas advierten de no cargar estos ficheros sobre Illustrious ni MOSS.

## Capacidades

- Generación de imágenes de personaje con identidad fija (Amagami Yuna) sobre AutismMix Pony / SDXL.
- Control de vestuario y escenario mediante descripción textual en el prompt (por ejemplo, blazer verde de colegio, classroom).
- Reproducción de rasgos faciales y peinado específicos: mechones color salmón, mechones laterales en bucle, ojos rojo rosado.
- Soporte de prompts en inglés y chino (idiomas declarados: en, zh).
- Funcionamiento por etiquetas de calidad Pony (`score_9, score_8_up, score_7_up, source_anime`) y prompt negativo con etiquetas de exclusión.
- No dispone de capacidades de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Generación de ilustraciones de fans del personaje: aplicar el LoRA sobre AutismMix Pony con el token `yuna_amagami` para obtener ilustraciones consistentes con la identidad visual del personaje.
- Creación de fondos de pantalla y avatares: con resolución 832×1216, Euler a, 24 pasos, CFG 6 y CLIP skip 2, el autor obtiene el resultado esperado (por ejemplo, blazer verde de colegio).
- Variaciones de vestuario y escena: describir en el prompt ropa y localización alternativas (classroom, standing indoors) sin cambios en el token de vestuario.
- Prototipado rápidos para proyectos de fan art: usar el checkpoints intermedios E1–E6 para explorar niveles de refuerzo de la identidad.
- Series ilustradas homogéneas: mantener la misma receta y el mismo checkpoint para que los personajes secundarios (regidos por prompts negativos) no aparezcan en la escena.
- Experimentación para investigadores de LoRA: comparación de checkpoints (E1 a E7) y de la escala del LoRA @ 1.0 sobre un mismo modelo base, con ficheros y hash públicos.
- Integración en pipelines de difusión locales: cargar el safetensors con la librería diffusers sobre AutismMix Pony.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base SDXL/Pony sobre el que se aplique (no se documenta).
- GPU recomendadas: no disponible.
- Comportamiento en GPU consumer: no disponible.
- Opciones de despliegue: diffusers (declarado en la librería); no se documentan otras.
- Latencia y throughput: no disponible.
- Tamaño del fichero LoRA E6: 456560148 bytes; tamaño total del repositorio: 3,2 GB.

## Comparativa con modelos similares

No disponible: no se han proporcionado alternativas de la misma categoría (LoRA de personaje sobre Pony/AutismMix) en la información suministrada.

## Limitaciones y advertencias

- Es un derivado no oficial de fans; los derechos del personaje y de la obra original pertenecen a sus titulares.
- El repositorio contiene actualmente solo la rama AutismMix Pony (`autism_pony/`); el autor advierte de que estos ficheros NO deben cargarse en Illustrious ni en MOSS.
- El fichero sin numerar `autism_pony/yuna_amagami.safetensors` corresponde a E7 y el autor indica que no es el recomendado (recomienda E6 @ 1.0).
- La evaluación publicada es una sola imagen de muestra, no una matriz completa; el propio autor lo señala.
- Leyendas de entrenamiento en prosa sin token de vestuario: la precisión de la ropa depende de la descripción textual del prompt.
- Licencia CreativeML OpenRAIL-M: incorpora restricciones de uso (uso responsable) y requiere conservar avisos de atribución; verificar términos antes de uso comercial.
- Sesgos y riesgo de artefactos: no disponible.
- Cobertura lingüística limitada a en y zh; no se documenta soporte en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/AmagamiYuna-Lora
- README en chino (referenciado en la model card): https://huggingface.co/abbuibuibui/AmagamiYuna-Lora/blob/main/README_zh.md
- Pesos E6 recomendados: https://huggingface.co/abbuibuibui/AmagamiYuna-Lora/blob/main/autism_pony/yuna_amagami-000006.safetensors
- Muestra de E6 (blazer verde): https://huggingface.co/abbuibuibui/AmagamiYuna-Lora/blob/main/showcase_autism_pony/08_green_blazer.png
