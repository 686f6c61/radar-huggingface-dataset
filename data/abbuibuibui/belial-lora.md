# abbuibuibui/Belial-Lora

## Resumen

Belial-Lora es un LoRA de personaje no oficial para Belial, personaje de la serie *Combatants Will Be Dispatched!*, entrenado sobre el modelo base AutismMix Pony (una variante de SDXL orientada a estilos de anime y Pony Diffusion). Lo publica el usuario de Hugging Face abbuibuibui en enero de 2027 y resuelve la generacion consistente de un personaje concreto dentro de la familia Pony de Stable Diffusion, un caso de uso muy demandado en generacion de imagenes por personaje.

Se trata de un adaptador LoRA, no un modelo completo: se carga sobre el checkpoint AutismMix Pony o AutismMix Confetti con la libreria `diffusers`. El repositorio pesa 3,2 GB y contiene unicamente los pesos de la variante AutismMix Pony; la model card advierte de que los archivos para WAI/Illustrious y MOSS-Image se incorporaran mas adelante en otras carpetas y que estos pesos no deben cargarse sobre Illustrious ni MOSS.

El archivo recomendado es `autism_pony/belial-000006.safetensors` (epoch 6, 456 MB) y la identidad se activa mediante la etiqueta `belial` junto con la descripcion fisica "very long red hair, blonde tips, pink eyes". Es relevante ahora porque demuestra el flujo habitual de fine-tuning de personajes con LoRA en la comunidad SDXL/Pony, con recetas de entrenamiento abiertas y hashes verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL, familia Pony Diffusion / AutismMix Pony |
| Parametros totales | No disponible (adaptador LoRA con rank 64 / alpha 32; 456.494.420 bytes el archivo E6) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos safetensors en FP16/FP32; cuantizacion no documentada) |
| Idiomas soportados | Ingles (en), chino (zh) en la model card |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (carpeta `autism_pony/`), libreria `diffusers` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de difusion trainado sobre AutismMix Pony, una variante SDXL afinada con estilos de anime siguiendo la receta Pony Diffusion. Segun la model card, el entrenamiento se realize sobre 52 imagenes fijas (stills) con una repeticion de 3, 7 epocas, rank 64 y alpha 32, lo que supuso 329 pasos del optimizador. Los subtitulos (captions) se redactaron en prosa en lenguaje natural, sin token de trigger separado para la ropa: la indumentaria se describe directamente en el prompt positivo.

La identidad del personaje se fija con la etiqueta `belial` mas la descripcion fisica "very long red hair, blonde tips, pink eyes". Los prompts con ojos cerrados omiten el color de ojos. Los archivos `belial-000001` a `belial-000006` corresponden a los epochs E1 a E6; el archivo sin numerar `autism_pony/belial.safetensors` es E7 y no es el recomendado. Las imagenes de muestra se generaron con AutismMix Confetti, no con el checkpoint exacto de entrenamiento.

## Capacidades

- Generacion de imagenes de un personaje concreto de anime (Belial) con consistencia de rasgos fisicos: pelo rojo muy largo con puntas rubias y ojos rosa.
- Control de vestuario mediante descripcion en texto (uniforme militar rojo, gorra roja con visera, etc.), sin token de outfit.
- Estilizacion compatible con la estetica Pony (etiquetas de calidad `score_9, score_8_up, score_7_up`).
- Generacion de retratos y figuras de cuerpo completo en distintos encuadres.
- Integracion en pipelines de `diffusers` y ComfyUI/Automatic1111 mediante adaptadores LoRA.
- Soporte de prompts negativos detallados para excluir rasgos de otros personajes.
- No es un modelo de lenguaje: no ofrece razonamiento, codigo, tool calling ni agentes.
- Capacidades multilingues: la model card esta en ingles y chino, pero la generacion de imagenes no depende del idioma del prompt en sentido linguistico.

## Casos de uso

- Ilustracion de fan art de personajes: cargar el LoRA E6 a escala 1.0 sobre AutismMix Pony y generar ilustraciones consistentes de Belial sin reentrenar, usando la etiqueta `belial` y la descripcion fisica como disparador.
- Generacion de assets para proyectos derivados: crear variaciones de vestuario (uniforme, ropa casual) describiendo la prenda en el prompt, util para equipos que producen contenido derivado no oficial.
- Prototipado rapido de diseno de personaje: iterar poses y encuadres con resolucion 832x1216, Euler a, 24 pasos y CFG 6 como receta de partida validada por el autor.
- Fichas y galerias de personajes para wikis o comunidades: producir imagenes de referencia bajo una misma linea de estilo Pony con coherencia visual entre tomas.
- Integracion en pipelines ComfyUI o Automatic1111: usar el archivo E6 como nodo LoRA en flujos de trabajo batch para generar lotes de imagenes con semillas distintas.
- Evaluacion de tecnicas de fine-tuning: servir como referencia reproducible (seed, rank 64/alpha 32, 52 imagenes, 7 epocas, 329 pasos) para estudiar el efecto del numero de epochs en un LoRA de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una imagen de muestra generada con la receta E6 @ 1.0 (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) y el hash SHA-256 del archivo `belial-000006.safetensors`: `f98c47ab8d3537d947ea75fc341bf01b4702f93eb42f7fa20aea019e06a4b95a`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del checkpoint base SDXL sobre el que se cargue el LoRA (familia AutismMix Pony) y de la resolucion. Referencia orientativa no documentada: SDXL completo en FP16 suele requerir del orden de 8-12 GB de VRAM.
- GPU recomendadas: no especificadas por el autor.
- Compatibilidad con GPU de consumo: no documentada; el LoRA en si pesa 456 MB, de modo que el cuello de botella es el modelo base SDXL.
- Opciones de despliegue: `diffusers` (libreria declarada), con uso habitual en ComfyUI y Automatic1111; no se documentan vLLM, Ollama, TGI ni llama.cpp (no aplican a un LoRA de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Belial-Lora (abbuibuibui) | LoRA de personaje | AutismMix Pony (SDXL) | rank 64 / alpha 32; archivo E6 de 456 MB | No aplica | CreativeML OpenRAIL-M | Hugging Face, repo de 3,2 GB, 0 descargas |
| AutismMix Pony / Confetti | Checkpoint SDXL | SDXL | No disponible | No aplica | CreativeML OpenRAIL-M | Requerido como base para este LoRA |
| Otros LoRA de personaje Pony | LoRA de personaje | AutismMix Pony / Pony Diffusion | No disponible | No aplica | CreativeML OpenRAIL-M en la mayoria | No disponible (no hay datos de comparacion) |

## Limitaciones y advertencias

- Es un derivado hecho por fans y no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus propietarios.
- Los pesos del repositorio son solo de la linea AutismMix Pony: no deben cargarse sobre Illustrious ni sobre MOSS. Los archivos para WAI/Illustrious y MOSS-Image se anuncian como futuros y no estan disponibles.
- El archivo sin numerar `autism_pony/belial.safetensors` es E7 y no es el recomendado; usar en su lugar `belial-000006.safetensors` (E6).
- La unica imagen de muestra es una evaluacion minima: no hay matriz de evaluacion completa, por lo que la robustez del LoRA ante prompts fuera de la receta no esta verificada.
- Posible contaminacion de rasgos: el prompt negativo del autor excluye explicitamente rasgos de otros personajes de la serie (ojos amarillos, pelo blanco, cuernos negros, piel oscura, heterocromia, etc.), senal de que el entrenamiento puede mezclar atributos sin un negativo cuidado.
- Riesgo de alucinacion o artefactos: no evaluado; no hay datos de calidad en poses extremas, manos o composiciones complejas.
- Restricciones de licencia: CreativeML OpenRAIL-M incluye restricciones de uso (uso responsable, prohibiciones de contenidos ilicitos); el uso comercial esta permitido sujeto a esas condiciones, pero al tratarse de un personaje con derechos de terceros, conviene revisar la situacion legal antes de explotarlo comercialmente.
- Datos de adopcion nulos en el momento de la ficha: 0 descargas y 0 likes, lo que limita la evidencia comunitaria de calidad.
- La model card esta en ingles y chino; no hay documentacion en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/Belial-Lora
- README en chino: https://huggingface.co/abbuibuibui/Belial-Lora/blob/main/README_zh.md
- Carpeta de pesos AutismMix Pony: https://huggingface.co/abbuibuibui/Belial-Lora/tree/main/autism_pony
- Imagenes de muestra: https://huggingface.co/abbuibuibui/Belial-Lora/tree/main/showcase_autism_pony
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
