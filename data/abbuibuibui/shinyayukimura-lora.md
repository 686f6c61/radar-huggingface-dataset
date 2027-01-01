# abbuibuibui/ShinyaYukimura-Lora

## Resumen

Shinya Yukimura (Rikekoi) es un LoRA de personaje no oficial para modelos SDXL de la línea AutismMix Pony, desarrollado por el usuario abbuibuibui. Reproduce al personaje Shinya Yukimura de la serie *Science Fell in Love, So I Tried to Prove It*, con una identidad visual definida por el autor como pelo azul oscuro, gafas y ojos marrones. El repositorio incluye únicamente los pesos de la línea AutismMix Pony, ubicados en la carpeta `autism_pony/`.

El LoRA se entrenó con 58 imágenes fijas, 2 repeticiones y 7 épocas, con rango 64, alpha 32 y 301 pasos de optimizador. El autor recomienda el checkpoint E6 (`autism_pony/yukimura-000006.safetensors`) a fuerza 1.0, con configuraciones de generación de 832×1216, Euler a, 24 pasos, CFG 6 y CLIP skip 2. Es relevante para desarrolladores y artistas que necesitan un adaptador de personaje ligero y reutilizable sobre AutismMix Confetti o AutismMix Pony.

No es un producto oficial: es una obra derivada hecha por un fan y los derechos del personaje y de la obra original permanecen con sus titulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony); adaptador de bajo rango, rank 64 / alpha 32 |
| Parametros totales | No disponible (el fichero recomendado E6 ocupa 456.497.124 bytes) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision completa del adaptador) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (rank 64, alpha 32) aplicado sobre la arquitectura SDXL en su variante AutismMix Pony, una familia de checkpoints derivada de Stable Diffusion XL orientada a ilustración anime. Los pesos se distribuyen como ficheros `.safetensors` independientes por época (`yukimura-000001` a `yukimura-000006`, correspondientes a E1–E6) más un `yukimura.safetensors` sin numerar que corresponde a E7 y que el autor marca explícitamente como no recomendado.

El entrenamiento utilizó 58 imágenes fijas del personaje, con 2 repeticiones por imagen y 7 épocas, acumulando 301 pasos de optimizador. Las captions son prosa en lenguaje natural; no existe un token separado de vestuario, de modo que la ropa debe describirse en el prompt. Para prompts con ojos cerrados se omite el color de ojos. El autor publica el SHA-256 del fichero E6 (`c4976b610face47332b8c5f26d48084dfbd7e78ef0c20f0dca46279be46e2412`) para verificación de integridad.

## Capacidades

- Generación de imágenes de personaje con identidad consistente: pelo azul oscuro, gafas y ojos marrones según la caption de identidad.
- Funciona como adaptador sobre AutismMix Pony y se muestra con renders en AutismMix Confetti.
- Reacciona a triggers de la familia Pony (`score_9, score_8_up, score_7_up, source_anime`) y a la etiqueta `yukimura` como activador del personaje.
- Soporte de prompts en inglés y documentación en inglés y chino (README y README_zh).
- Permite controlar el vestuario mediante descripción textual, sin token dedicado.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo de difusión.

## Casos de uso

- Generación de fan art de personaje: cargar el LoRA a fuerza 1.0 sobre AutismMix Confetti/Pony y usar el trigger `yukimura` junto a la caption de identidad para obtener ilustraciones consistentes del personaje.
- Prototipado de ilustraciones de escena: con 832×1216, Euler a, 24 pasos y CFG 6 se obtienen resultados reproducibles para bocetos de viñetas o portadas.
- Creación de material para ficción comunitaria: banners, avatares y thumbnails de fan fiction con la apariencia del personaje.
- Variaciones de vestuario: al no existir token de ropa, se pueden generar versiones con bata de laboratorio, corbata o ropa casual describiéndola en el prompt.
- Comparación y estudio de LoRAs: el repositorio incluye checkpoints por época (E1–E6 y E7) para analizar sobreajuste y evolución del entrenamiento.
- Integración en pipelines de `diffusers`: el LoRA se carga como adaptador sobre un checkpoint SDXL base compatible con la familia Pony para automatizar galerías de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el LoRA; al aplicarse sobre un SDXL completo, la inferencia requiere el checkpoint base (habitualmente 8–12 GB en fp16 con optimizaciones, 6–8 GB con cuantización de SDXL, dato no confirmado en la información proporcionada).
- GPU recomendadas: no disponible en la documentación; SDXL se ejecuta habitualmente en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100.
- Compatibilidad con GPU de consumo: presumiblemente sí, siempre que quepa el checkpoint SDXL base; el adaptador LoRA E6 pesa unos 456 MB.
- Opciones de despliegue: librería `diffusers` (indicada en la model card); también es habitual usar ComfyUI o Automatic1111/Forge con SDXL, aunque no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| ShinyaYukimura-Lora (este) | LoRA de personaje | AutismMix Pony (SDXL) | creativeml-openrail-m | Hugging Face, repo de 3.2 GB |
| Otros LoRA de personaje Pony | LoRA de personaje | AutismMix Pony (SDXL) | variable | no disponible (no se proporcionan comparables concretos) |
| Checkpoint SDXL base | Modelo completo | SDXL | CreativeML OpenRAIL-M | público |

No se dispone de datos de benchmarks ni de parámetros de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo contiene pesos para la línea AutismMix Pony; el autor advierte de no cargarlos sobre Illustrious ni MOSS. Los ficheros para WAI/Illustrious y MOSS-Image llegarán más adelante según la model card.
- El fichero `autism_pony/yukimura.safetensors` sin numerar corresponde a E7 y el autor lo desaconseja; el recomendado es E6.
- Entrenado con solo 58 imágenes fijas, lo que aumenta el riesgo de sobreajuste y de poca generalización a poses o ángulos no vistos.
- La licencia creativeml-openrail-m impone restricciones de uso (uso comercial permitido con condiciones y cláusulas de uso responsable); conviene revisar el texto completo antes de producción.
- Es una obra derivada no oficial: los derechos del personaje y de la obra original pertenecen a sus titulares, con posibles implicaciones legales para uso comercial.
- Documentación principal en inglés; la versión en chino está en un README separado.
- No hay pipeline declarado, métricas de evaluación ni matriz completa de evaluación: solo una imagen de showcase seleccionada para E6.
- Riesgo de reproducción de sesgos estéticos del dataset de entrenamiento y de estilos del checkpoint base Pony.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/ShinyaYukimura-Lora
- README en chino: ./README_zh.md (referenciado en la model card, ruta relativa del repositorio)
- Carpeta de pesos: `autism_pony/` (en el repositorio de Hugging Face)
- Imagen de showcase E6: `./showcase_autism_pony/15_no_outfit_token.png` (ruta relativa del repositorio)
