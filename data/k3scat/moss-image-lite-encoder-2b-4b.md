# k3scat/MOSS-Image-Lite-Encoder-2B-4B

## Resumen

MOSS-Image Lite Encoder es un conjunto de codificadores de texto (text encoders) de menor tamaño que sustituyen al codificador de 9B original del modelo de generación de imágenes MOSS-Image. Lo desarrolla el usuario k3scat como proyecto no oficial, no afiliado a OpenMOSS, y se distribuye bajo licencia Apache-2.0. La versión 2.0 incluye variantes de 2B (en cuantización int8 y w4a8), 4B (w4a8) y una experimental de 0.8B (int8).

El problema que resuelve es reducir los requisitos de memoria y cómputo del pipeline de MOSS-Image: el codificador de 9B original se reemplaza por modelos derivados de Qwen3.5 (0.8B, 2B y 4B) afinados para reproducir la salida del 9B, más un conector que adapta la salida al formato que espera MOSS-Image. Según los resultados publicados, en prompts generales el 2B y el 4B igualan al 9B (94,7 % y 93,8 % frente a 94,8 % de coincidencia con el prompt), con picos de memoria en GPU de 7,3–8,4 GB en lugar de los requisitos del 9B.

Es relevante porque permite ejecutar MOSS-Image en GPUs de consumo (se cita una RTX 3080 de 10 GB con unos 2,5 segundos por imagen) mediante el nodo ComfyUI-MOSS-Lite. Solo soporta inglés y chino, y está pensado exclusivamente como text encoder para MOSS-Image, no como modelo de lenguaje general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5) con conector de salida para MOSS-Image |
| Parametros totales | 0.8B, 2B y 4B segun variante |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 y w4a8 (pesos 4 bits, activaciones 8 bits) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Variantes y tamaños de archivo:

| Archivo | Tamano | Pico de memoria GPU | Uso recomendado |
|---|---|---|---|
| `moss_lite_encoder_2b_int8.safetensors` | 2.6 GB | 7.8 GB | Uso general; punto de partida |
| `moss_lite_encoder_2b_w4a8.safetensors` | 2.0 GB | 7.3 GB | Menor consumo de memoria |
| `moss_lite_encoder_4b_w4a8.safetensors` | 3.5 GB | 8.4 GB | Elementos raros y texto en chino |
| `moss_lite_encoder_0.8b_int8.safetensors` | 1.1 GB | 0.3 GB menos que el 2B 4-bit | Experimentos o equipos muy limitados |

Los picos de memoria corresponden a ComfyUI completo a 1024×1024 y 4 pasos, medidos en una RTX 5090 limitada a 10 GB. En una RTX 3080 de 10 GB real, el 0.8B consumió 6,5 GB frente a 6,8 GB del 2B 4-bit, con unos 2,5 segundos por imagen en ambos casos.

## Arquitectura y entrenamiento

Cada codificador es un Qwen3.5 (base 0.8B, 2B o 4B) entrenado para reproducir la salida del codificador de 9B original de MOSS-Image, junto con un conector que convierte esa salida al formato que espera el modelo de difusión. No se trata de un modelo de lenguaje general, sino de un componente de destilación funcional orientado a la codificación de prompts para generación de imágenes.

El conjunto de entrenamiento de la versión 2.0 contiene 192.296 prompts: el 41 % en chino y el 38 % menciona un personaje. Muchos prompts fueron escritos por Claude, en parte a partir de fuentes como danbooru-multitier-captions, FLUX-Reason-6M, DiffusionDB, Open Image Preferences, MONET, Midjourney v6 recap y otros datasets de prompts; los nombres de personajes provienen de Danbooru, Wikidata y el MOSS-Image Character Catalog. Los prompts de entrenamiento no se han publicado. No se detalla si hubo RLHF o DPO; la información disponible indica solo el entrenamiento supervisado para imitar la salida del 9B.

## Capacidades

- Codificación de prompts de texto en inglés y chino para el pipeline de generación de imágenes MOSS-Image.
- Reproducción de la salida del codificador de 9B original, lo que permite intercambiarlo sin cambiar el resto del pipeline.
- Reconocimiento de personajes populares con nombre (98,7 % en el 9B, 97,8 % en el 2B, 97,0 % en el 4B en el test de 231 personajes).
- Manejo de prompts generales con una tasa de coincidencia imagen-prompt del 94,7 % (2B) y 93,8 % (4B) frente al 94,8 % del 9B.
- Generación de carteles, cómics y gráficos con texto largo (70,8 % en el 2B, 71,3 % en el 4B, 74,5 % en el 9B).
- Integración con ComfyUI mediante el nodo Load MOSS Lite Encoder del proyecto ComfyUI-MOSS-Lite.
- Soporte de edición de imágenes solo a través del LoRA Moss-Image-Edit, su formato y un VAE conectado (probado únicamente en dos ediciones con un 2B anterior).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente propias; su función es exclusivamente la codificación de texto.

## Casos de uso

- Generación de imágenes en equipos de consumo con ComfyUI: el 2B int8 permite ejecutar MOSS-Image en una GPU de 10 GB (pico de 7,8 GB) con unos 2,5 segundos por imagen en una RTX 3080, sustituyendo al codificador de 9B.
- Despliegue en entornos con memoria muy limitada: la variante 2B w4a8 reduce el archivo a 2,0 GB y el pico a 7,3 GB, adecuada para GPUs de 8–10 GB o para compartir VRAM con otros nodos de ComfyUI.
- Prompts con personajes populares: el 2B alcanza el 97,8 % de coincidencia en el test de 231 personajes, por lo que sirve para flujos de fan art y generación de personajes con nombre, escribiendo el nombre en inglés o romaji junto con la serie.
- Prompts en chino y carteles con texto: el 4B w4a8 es la opción recomendada para elementos raros y texto en chino, con un 71,3 % en el test de carteles, cómics y texto largo.
- Prototipado y experimentación rápida: la variante 0.8B int8 (1,1 GB) permite iterar sobre workflows de ComfyUI en hardware modesto, aunque con menor fidelidad en elementos raros (65,5 % en raros vistos en entrenamiento, 47,0 % en no vistos).
- Sustitución directa del codificador de 9B en pipelines existentes: al reproducir la salida del 9B y usar el mismo formato esperado por MOSS-Image, basta con colocar el archivo en `ComfyUI/models/text_encoders/` y cargarlo con el nodo Load MOSS Lite Encoder.
- Edición de imágenes (experimental): mediante el LoRA Moss-Image-Edit y un VAE conectado, aunque solo se ha probado en dos ediciones con un 2B anterior y no se garantiza su comportamiento.

## Benchmarks y rendimiento

Porcentaje de imágenes que coinciden con su prompt:

| Test | Original 9B | Lite 4B | Lite 2B | Lite 0.8B |
|---|---:|---:|---:|---:|
| Prompts generales (284) | 94.8% | 93.8% | 94.7% | 93.7% |
| Personajes populares (231) | 98.7% | 97.0% | 97.8% | 94.4% |
| Carteles, comics, graficos, texto largo (136) | 74.5% | 71.3% | 70.8% | no probado |
| Cosas raras, en los prompts de entrenamiento (200) | 87.0% | 86.0% | 80.2% | 65.5% |
| Cosas raras, nunca en entrenamiento (100) | 81.7% | 73.0% | 62.0% | 47.0% |

En las tres primeras filas, el 4B y el 2B no muestran una diferencia clara respecto al 9B. En las dos últimas, el 2B queda claramente por detrás y el 4B solo en la última. El 0.8B solo mantiene el nivel en prompts generales. El 2B 4-bit se comparó únicamente a ojo en 20 prompts, donde pareció igual de bueno que el 8-bit.

## Requisitos de hardware

- VRAM estimada para inferencia (ComfyUI completo, 1024×1024, 4 pasos): 7,8 GB con 2B int8, 7,3 GB con 2B w4a8, 8,4 GB con 4B w4a8 y 0,3 GB menos que el 2B 4-bit con 0.8B int8.
- GPU recomendadas: RTX 5090 (medición de referencia limitada a 10 GB) y RTX 3080 de 10 GB (6,5 GB con 0.8B, 6,8 GB con 2B 4-bit).
- Cabe en GPU de consumo: sí, en GPUs de 10 GB o más con el 2B; el 4B requiere aproximadamente 8,4 GB de pico.
- Opciones de despliegue: nodo ComfyUI-MOSS-Lite dentro de ComfyUI; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 2,5 segundos por imagen en una RTX 3080 de 10 GB con el 0.8B o el 2B 4-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (prompts generales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image encoder 9B (original) | 9B | no disponible | 94.8% | Apache-2.0 (segun MOSS-Image) | Hugging Face (OpenMOSS-Team/MOSS-Image-SFT) |
| MOSS-Image Lite Encoder 2B | 2B | no disponible | 94.7% | Apache-2.0 | Hugging Face (k3scat) |
| MOSS-Image Lite Encoder 4B | 4B | no disponible | 93.8% | Apache-2.0 | Hugging Face (k3scat) |
| MOSS-Image Lite Encoder 0.8B | 0.8B | no disponible | 93.7% | Apache-2.0 | Hugging Face (k3scat) |

La comparativa se limita a las variantes del propio proyecto y al codificador original de 9B, ya que no se dispone de datos de otros codificadores de texto comparables en la información proporcionada.

## Limitaciones y advertencias

- Los elementos raros pueden salir como otra cosa: describir su aspecto o usar el 4B; el 2B cae al 62,0 % en elementos raros no vistos en entrenamiento.
- El texto largo dentro de imágenes se escribe mal con frecuencia, también con el 9B.
- Los personajes que MOSS-Image no conoce (por ejemplo, muy recientes) no funcionan con ningún codificador.
- Los nombres de personajes en chino suelen fallar, también con el 9B; se recomienda escribirlos en inglés o romaji junto con la serie.
- La variante 0.8B es experimental: falla más en elementos raros y personajes.
- La edición de imágenes requiere el LoRA Moss-Image-Edit, su formato y un VAE conectado, y solo se ha probado en dos ediciones con un 2B anterior.
- Proyecto no oficial, no afiliado a OpenMOSS; requiere el nodo ComfyUI-MOSS-Lite y el modelo MOSS-Image.
- Los prompts de entrenamiento no se publican, lo que limita la reproducibilidad del ajuste.
- Solo soporta inglés y chino; no hay datos sobre sesgos ni sobre riesgo de alucinación en el sentido habitual, al ser un codificador de prompts y no un modelo generativo de texto.
- Licencia Apache-2.0, compatible con uso comercial, pero las obligaciones de atribución de los datasets de origen (CC BY 4.0, MIT, etc.) deben revisarse si se redistribuye el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/k3scat/MOSS-Image-Lite-Encoder-2B-4B
- Repositorio del nodo ComfyUI: https://github.com/k3scat/ComfyUI-MOSS-Lite
- README en chino: https://github.com/k3scat/ComfyUI-MOSS-Lite/blob/main/README.zh-CN.md
- Instalación y workflow de ejemplo: https://github.com/k3scat/ComfyUI-MOSS-Lite#install
- Metodología de resultados: https://github.com/k3scat/ComfyUI-MOSS-Lite#results
- Modelo MOSS-Image: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- LoRA de edición: https://huggingface.co/Comfy-Org/MOSS-Image/tree/main/loras
- Qwen3.5 2B: https://huggingface.co/Qwen/Qwen3.5-2B
