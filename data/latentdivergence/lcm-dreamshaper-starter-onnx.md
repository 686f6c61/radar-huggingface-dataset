# latentdivergence/lcm-dreamshaper-starter-onnx

## Resumen

`lcm-dreamshaper-starter-onnx` es una exportación ONNX cuantizada a int8 de LCM_Dreamshaper_v7, un modelo de generación de imágenes texto-a-imagen basado en Latent Consistency Models (LCM) destilado sobre DreamShaper 7, que a su vez es un fine-tune de Stable Diffusion 1.5. Lo publica el usuario `latentdivergence` como parte de Latent Studio, una aplicación que ejecuta el modelo íntegramente en el dispositivo (CPU) en teléfonos Android, sin necesidad de NPU dedicada.

El modelo resuelve el problema del tamaño y la latencia en inferencia móvil: frente a la build completa int8 de la que deriva (1,69 GB de primera descarga), esta variante reduce la primera descarga a 1,10 GB mediante una cuantización más agresiva del codificador de texto (de 493 MB a 135 MB) y almacenando los pesos del decodificador VAE en fp16 (de 198 MB a 99 MB). El UNet, el codificador VAE y el tokenizador se mantienen byte a byte idénticos a la build completa.

Al ser un modelo LCM, genera imágenes aceptables en 4-8 pasos de muestreo, lo que lo hace adecuado para ejecución en CPU. La arquitectura subyacente es la de Stable Diffusion 1.5 (UNet con atención cruzada, autoencoder VAE y codificador de texto CLIP), con el añadido del condicionamiento de guía propio de LCM. La licencia declarada es MIT para la destilación LCM, aunque los pesos subyacentes arrastran las restricciones de uso de CreativeML OpenRAIL-M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + VAE + CLIP text encoder) con destilación Latent Consistency Model |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de texto de 77 tokens, típico de CLIP) |
| Tipos de cuantización | int8 weight-only (MatMulNBits, simétrico, bloque 32, cómputo fp32) en text encoder; fp16 almacenado y cast a fp32 en VAE decoder; UNet en int8 (heredado de la build completa) |
| Idiomas soportados | no disponible (el prompt de texto depende del tokenizador CLIP, predominantemente inglés) |
| Licencia | MIT (destilación LCM); los pesos subyacentes están sujetos a CreativeML OpenRAIL-M |
| Formato de pesos | ONNX (model.onnx + model_int8.onnx.data) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de un pipeline de difusión latente clásico: un UNet que opera sobre latentes de 512×512, un decodificador VAE que reconstruye la imagen y un codificador de texto CLIP que produce los `encoder_hidden_states`. La particularidad es la destilación LCM, que reduce el número de pasos de muestreo necesarios a 4-8 (frente a las decenas de un modelo de difusión estándar) mediante consistencia latente. El UNet recibe además un `timestep_cond` con el embedding de guía LCM.

No hubo reentrenamiento ni merging en esta build: es un trabajo derivado de `latentdivergence/lcm-dreamshaper-int8-onnx` (commit 3175a0f). Los cambios son exclusivamente de cuantización y empaquetado. En el codificador de texto, cada MatMul de pesos se convirtió a `MatMulNBits` int8 simétrico con bloque 32 y cómputo fp32, y la tabla de embeddings de tokens pasó a filas int8 con una escala fp32 por fila; las activaciones se mantienen en fp32 porque las activaciones outlier de CLIP no sobreviven a una cuantización dinámica. En el decodificador VAE se almacenan los pesos en fp16 y se castean a fp32 al cargar la sesión, ejecutando el grafo fp32. El UNet, el codificador VAE y el tokenizador son idénticos byte a byte a la build completa. El codificador VAE (137 MB, para image-to-image) se descarga aparte la primera vez que se necesita.

## Capacidades

- Generación de imágenes texto-a-imagen en 4-8 pasos de muestreo (receta de la app: 512×512, 6 pasos LCM, guidance 2).
- Inferencia completa en CPU sobre Android, sin NPU.
- Soporte de image-to-image mediante el codificador VAE descargable por separado.
- Control de composición mediante semilla fija y condicionamiento de guía LCM.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo.
- Capacidad multilingüe limitada por el tokenizador CLIP; no se declaran idiomas soportados.
- Filtro de contenido integrado en la app (ver sección de limitaciones).

## Casos de uso

- Generación de imágenes offline en móvil: la app ejecuta el pipeline entero en CPU del teléfono, sin conexión, gracias a la cuantización int8 y a los 4-8 pasos de muestreo LCM.
- Prototipado rápido de prompts en dispositivos de gama media: la primera descarga de 1,10 GB y la ausencia de requisito de NPU permiten probar en hardware asequible.
- Aplicaciones de edición image-to-image en el dispositivo: el codificador VAE (137 MB) se descarga bajo demanda y permite transformar una foto local sin enviarla a un servidor.
- Demos y talleres de difusión en entornos con recursos limitados: el tamaño reducido y el formato ONNX facilitan distribuir el modelo en portátiles sin GPU.
- Integración en apps Android mediante ONNX Runtime 1.20 o superior: el modelo expone entradas y salidas compatibles con el pipeline `text-to-image` estándar.
- Generación de imágenes con control de semilla para pruebas reproducibles: la receta fija semillas y pasos, lo que permite comparar composiciones entre ejecuciones.

## Benchmarks y rendimiento

Los datos publicados comparan esta build con la build completa `lcm-dreamshaper-int8-onnx`, no con otros modelos de difusión.

| Métrica | Build completa | Starter |
|---|---|---|
| Estados ocultos del text encoder, coseno vs fp32 (33 textos) | 1 | ≥ 0,997 por token, ≥ 0,9997 pooled |
| CLIP score (ViT-B/32, media de 18 prompts) | 34,66 | 34,88 |
| Decodificación VAE de los mismos latentes | fp32 | salida de 8 bits idéntica (PSNR ∞) |
| Similitud de imagen CLIP vs build completa (media / mínima) | – | 0,976 / 0,864 |
| PSNR de decodificador TAESD vs VAE (rechazado) | – | 28 dB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) porque no aplican a un modelo de difusión.

## Requisitos de hardware

- Inferencia en CPU de teléfono Android; el modelo está diseñado explícitamente para ejecutarse sin NPU.
- Primera descarga de 1,10 GB; el codificador VAE añade 137 MB cuando se usa image-to-image.
- No se especifican requisitos de VRAM ni GPU; el pipeline objetivo es CPU.
- Despliegue mediante ONNX Runtime 1.20 o superior (necesario para `com.microsoft.MatMulNBits` de 8 bits).
- No se indican latencia ni throughput concretos en la información disponible.
- Compatible con el pipeline `text-to-image` de la librería `onnx`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a difusión).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lcm-dreamshaper-starter-onnx | no disponible | 77 tokens de texto | CLIP score 34,88 (18 prompts) | MIT + OpenRAIL-M subyacente | Hugging Face, ONNX |
| lcm-dreamshaper-int8-onnx | no disponible | 77 tokens de texto | CLIP score 34,66 (18 prompts) | MIT + OpenRAIL-M subyacente | Hugging Face, ONNX |
| SimianLuo/LCM_Dreamshaper_v7 | no disponible | 77 tokens de texto | no disponible en esta ficha | MIT (destilación) | Hugging Face, diffusers |

La comparativa con modelos de difusión de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los pesos subyacentes derivan de DreamShaper 7, un fine-tune de Stable Diffusion 1.5 bajo CreativeML OpenRAIL-M; las restricciones de uso de su Anexo A se aplican y viajan con los pesos, sin que la redistribución pueda eliminarlas.
- La cuantización int8 del codificador de texto altera ligeramente el condicionamiento: con solo 6 pasos, la composición de una semilla puede cambiar en algunos prompts (similitud CLIP mínima de 0,864 frente a la build completa).
- El filtro de contenido de la app aplica un factor de 1,2 a las puntuaciones de esta build (con tope en 1 y umbrales sin cambios) porque genera imágenes ligeramente distintas de la build completa; esto la hace más estricta en conjunto, pero cambia qué imágenes se retienen.
- No se declaran idiomas soportados; el tokenizador CLIP está orientado predominantemente al inglés.
- Riesgo de alucinación visual y de adherencia imperfecta al prompt inherente a los modelos de difusión de 512×512 y pocos pasos.
- No apto para tareas de texto, razonamiento, código o agentes: es exclusivamente un modelo de generación de imágenes.
- El uso comercial está condicionado por las restricciones de OpenRAIL-M pese a la etiqueta MIT de la destilación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentdivergence/lcm-dreamshaper-starter-onnx
- Build completa de la que deriva: https://huggingface.co/latentdivergence/lcm-dreamshaper-int8-onnx
- Modelo base LCM: https://huggingface.co/SimianLuo/LCM_Dreamshaper_v7
