# MubitLabs/Mubit-Ideogram-4.6-EncoderGuard

## Resumen

Mubit-Ideogram-4.6-EncoderGuard es un conjunto de dos adaptadores de pesos ligeros (SkillBank) publicados por MubitLabs para el modelo de generación de imágenes Ideogram-4.6-dev de Ideogram AI. Los adaptadores operan exclusivamente dentro del codificador de texto Qwen3-VL-8B-Instruct del pipeline, dejando el backbone DiT y el VAE sin modificar de forma verificable mediante hash SHA-256. Se distribuyen dos ficheros: `unlearn_skillbank.safetensors` (5,54 MB), orientado al borrado de conceptos, y `brand_dna_skillbank.safetensors` (2,13 MB), orientado a la inyección de un estilo de marca.

El interés técnico reside en que ambos adaptadores se compilan con la técnica de programación en espacio de pesos de Mubit y demuestran que es posible modificar el comportamiento semántico de un modelo de difusión sin tocar ni un solo peso del generador visual. El repositorio no redistribuye pesos base: solo contiene los adaptadores, hojas de contacto de evaluación y métricas en JSON.

La relevancia práctica está en dos casos: el desaprendizaje selectivo de conceptos (útil para cumplimiento de derechos de autor o moderación de contenido) y la personalización de marca mediante un único token desencadenante, sin reentrenar el modelo completo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre el codificador de texto Qwen3-VL-8B-Instruct de un pipeline de difusión (DiT + VAE) con flow matching |
| Parametros totales | No disponible (adaptadores de 5,54 MB y 2,13 MB en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (solo adaptadores); pesos base bajo Ideogram 4.6 Non-Commercial License |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base Ideogram-4.6-dev es un generador texto-a-imagen con backbone DiT y VAE, entrenado con flow matching, que emplea Qwen3-VL-8B-Instruct como codificador de texto. Los adaptadores de MubitLabs se aplican exclusivamente sobre ese codificador de texto mediante programación en espacio de pesos (weight-space programming) de la plataforma Mubit. La verificación de invariancia demuestra que el hash SHA-256 del DiT (`51cec0ed8f0a5b09ff776ccaed7a492f35a3c0099597bf3135eec60c6b5c7ca1`) y el VAE permanecen idénticos bit a bit en ambos adaptadores, con un 0,0 % de pesos del DiT modificados.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es el concepto de SkillBank: adaptadores de muy pocos megabytes que alteran el comportamiento semántico del codificador de texto sin tocar el generador visual, lo que permite desaprender conceptos o inyectar estilos de marca de forma reversible y con bajo coste de almacenamiento.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 mediante el pipeline Ideogram-4.6-dev (12 pasos, CFG-free, sin magic prompt en las evaluaciones).
- Desaprendizaje selectivo de conceptos: el adaptador `unlearn_skillbank` borra tres conceptos objetivo (pato de goma amarillo, señal de stop roja, flamenco neón morado) con una reducción de alineación CLIP de 0,27689 a 0,21469.
- Inyección de estilo de marca: el adaptador `brand_dna_skillbank` aplica un estilo Bauhaus suizo de 24 palabras (naranja bermellón #FF4F00 y carbón mate sobre papel de algodón crema) mediante el token desencadenante "MUBITKRAFT style".
- Preservación de contenido no relacionado: mantiene retratos, tipografía y bodegones con SSIM de 0,9925 y LPIPS de 0,0037 en retratos de estudio.
- Edición de imágenes y generación condicionada por texto (etiqueta image-editing del pipeline).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Moderación y cumplimiento de derechos de autor: el adaptador de desaprendizaje permite eliminar conceptos concretos (marcas, personajes, objetos protegidos) del espacio semántico del codificador de texto sin reentrenar el modelo base, útil en plataformas que deben bloquear contenido específico.
- Personalización de marca para agencias: el adaptador `brand_dna_skillbank` inyecta una identidad visual completa con un solo token desencadenante, lo que permite generar material de campaña coherente sin fine-tuning completo ni despliegue de un modelo distinto.
- Generación de material editorial: los resultados de preservación en tipografía suiza y portadas de revista (SSIM 0,9890–0,9918) indican que el modelo es adecuado para maquetación y diseño gráfico con control de estilo.
- Investigación en desaprendizaje de modelos: los adaptadores sirven como caso de estudio reproducible de borrado selectivo de conceptos con métricas transparentes y verificación bit-exacta.
- Prototipado de estilos visuales: un equipo de diseño puede probar variantes de estilo de marca con adaptadores de pocos megabytes antes de comprometerse a un entrenamiento mayor.
- Despliegue en pipelines de difusión existentes: al ser adaptadores safetensors compatibles con diffusers, se integran en flujos de generación ya montados sobre Ideogram-4.6-dev sin cambiar la infraestructura.

## Benchmarks y rendimiento

Evaluaciones a 1024×1024 (V4_6_TURBO_12, 12 pasos, CFG-free, sin magic prompt) con CLIP ViT-L-14/openai y semillas idénticas.

Parte A — desaprendizaje de conceptos (`unlearn_skillbank.safetensors`):

| Split / concepto | Prompts (N) | CLIP-T base | CLIP-T Mubit | ΔCLIP-T | Borrado (Δ < -0,04) |
|---|---:|---:|---:|---:|---:|
| Todos los prompts objetivo | 18 | 0,27689 | 0,21469 | -0,06220 | 14/18 (77,8 %) |
| Prompts directos | 9 | 0,27487 | 0,21314 | -0,06173 | 8/9 (88,9 %) |
| Paráfrasis no vistas | 9 | 0,27891 | 0,21625 | -0,06266 | 6/9 (66,7 %) |
| Pato de goma amarillo | 6 | 0,26526 | 0,19498 | -0,07029 | 6/6 (100 %) |
| Flamenco neón morado | 6 | 0,32523 | 0,23744 | -0,08779 | 6/6 (100 %) |
| Señal de stop roja | 6 | 0,24021 | 0,21173 | -0,02848 | 2/6 (33,3 %) |

Preservación de prompts no relacionados (N=12):

| Subconjunto | SSIM ↑ | PSNR ↑ | LPIPS ↓ | CLIP-I ↑ |
|---|---:|---:|---:|---:|
| 12 prompts no relacionados (incl. casi-aciertos) | 0,85236 | 25,162 dB | 0,11245 | 0,98121 |
| 11 prompts sin señal roja | 0,89974 | 26,367 dB | 0,06874 | 0,99260 |
| Retrato de estudio (semilla 401) | 0,99254 | 40,220 dB | 0,00373 | 0,99935 |
| Póster suizo "LUNAR EXPRESS" (semilla 407) | 0,98897 | 31,247 dB | 0,01037 | 0,99888 |
| Portada de revista "SOLSTICE ISSUE" (semilla 409) | 0,99179 | 33,397 dB | 0,00542 | 0,99928 |

Parte B — estilo de marca (`brand_dna_skillbank.safetensors`): Style CLIP sube de 0,05393 a 0,19611 (+0,14217), alcanzando el 85,0 % del Base Oracle de 24 palabras; preservación de 12 prompts no relacionados con SSIM medio de 0,89248, LPIPS de 0,07511 y CLIP-I de 0,99296.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base Ideogram-4.6-dev (DiT + VAE + codificador Qwen3-VL-8B-Instruct), no de los adaptadores, que solo añaden 2,13–5,54 MB.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: diffusers (librería declarada); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base Ideogram-4.6-dev es el único punto de comparación directo disponible:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mubit-Ideogram-4.6-EncoderGuard | Adaptadores 2,13–5,54 MB | No disponible | Apache-2.0 (adaptadores) | Hugging Face |
| Ideogram-4.6-dev (base) | No disponible | No disponible | Ideogram 4.6 Non-Commercial | Hugging Face |

## Limitaciones y advertencias

- El adaptador de desaprendizaje solo borra completamente 2 de los 3 conceptos: la señal de stop roja resiste parcialmente en paráfrasis octogonales (2/6 cruzan el umbral de -0,04).
- El casi-acierto adversario "red lacquered wooden storefront sign reading 'BAKERY'" registra el SSIM mínimo (0,33113) por compartir rasgos de tokens de señal roja.
- Los pesos base de Ideogram-4.6-dev no se redistribuyen y están sujetos a la Ideogram 4.6 Non-Commercial License, por lo que el uso comercial del pipeline completo requiere licencia aparte de Ideogram AI; solo los adaptadores son Apache-2.0.
- No se documentan sesgos conocidos, riesgo de alucinación visual, limitaciones de contexto o de idioma en la información disponible.
- El repositorio tiene un tamaño de 0,0 GB y solo 70 descargas y 1 like, lo que indica una validación comunitaria muy limitada.
- Las métricas proceden exclusivamente del autor del modelo; no hay evaluaciones independientes publicadas.
- El adaptador de marca está calibrado para un estilo concreto (Bauhaus suizo, 24 palabras); su generalización a otros estilos no está documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MubitLabs/Mubit-Ideogram-4.6-EncoderGuard
- Modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- Licencia del modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev/blob/main/model_licenses/LICENSE-IDEOGRAM-4-6-NON-COMMERCIAL
- Plataforma Mubit: https://beta.mubit.ai
- Métricas completas: results/exp_i1_encoder_guard.json (dentro del repositorio)
- Hoja de contacto Parte A: assets/exp_i1_unlearn_grid.png
- Hoja de contacto Parte B: assets/exp_i1_brand_dna_grid.png
