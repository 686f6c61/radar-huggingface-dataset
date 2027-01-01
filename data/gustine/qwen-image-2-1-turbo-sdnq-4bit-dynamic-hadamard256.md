# gustine/Qwen-Image-2.1-Turbo-SDNQ-4bit-dynamic-hadamard256

## Resumen

Qwen-Image-2.1-Turbo-SDNQ-4bit-dynamic-hadamard256 es una version cuantizada del modelo de generacion de imagen Qwen-Image-2.1-Turbo, publicada por el usuario gustine. La cuantizacion se ha realizado con SDNQ, aplicando cuantizacion dinamica UINT4 con rotacion de Hadamard y un tamano de grupo de 256. El objetivo es reducir el peso en memoria del modelo base sin reentrenarlo, manteniendo la calidad de generacion y edicion de imagen.

El modelo se distribuye en formato diffusers/safetensors, con un repositorio de 11,5 GB, y se integra en el pipeline `QwenImage21Pipeline` de Diffusers. Incluye una VAE alternativa, la texture fix VAE de Ollin Boer Bohan, orientada a evitar artefactos de tipo tablero de ajedrez en la salida. El uso previsto es image-to-image y generacion de imagenes con 8 pasos de inferencia, y su licencia es qwen-research, heredada del modelo base.

La relevancia actual radica en que permite ejecutar un modelo de difusion de gran tamano con pesos de 4 bits y sin un recuento de parametros verificado, lo que reduce los requisitos de VRAM frente a la version de precision completa, a costa de depender de SDNQ 0.2.0 o superior, Triton y Diffusers desde el repositorio Git.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion Qwen-Image-2.1-Turbo, cuantizado con SDNQ y rotacion de Hadamard (grupo de 256) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UINT4 dinamica (4-bit), con bloque dinamico y rotacion de Hadamard de grupo 256; los tags del repositorio tambien indican 8-bit |
| Idiomas soportados | no disponible |
| Licencia | other / qwen-research (enlace a LICENSE del modelo base) |
| Formato de pesos | safetensors (biblioteca diffusers) |

## Arquitectura y entrenamiento

El modelo no define una arquitectura nueva: es una cuantizacion del modelo base Qwen-Image-2.1-Turbo, que es un modelo de difusion para generacion y edicion de imagen con pipeline `QwenImage21Pipeline`. La cuantizacion SDNQ opera sobre los pesos mediante cuantizacion dinamica en UINT4 y rotacion de Hadamard con grupo de 256, una tecnica que redistribuye las magnitudes de los pesos antes de cuantizar para reducir el error de cuantizacion. El repositorio incluye la texture fix VAE de Ollin Boer Bohan para corregir artefactos de tablero de ajedrez.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni otras innovaciones de entrenamiento del modelo base, ya que la model card solo documenta el proceso de cuantizacion y el uso. El autor indica que la inferencia requiere Torch, Diffusers desde Git, SDNQ 0.2.0 o superior y Triton, y que la generacion se realiza en 8 pasos.

## Capacidades

- Generacion de imagenes a partir de texto y edicion image-to-image mediante el pipeline `QwenImage21Pipeline`.
- Inferencia rapida en 8 pasos, segun la model card.
- Correccion de artefactos de tablero de ajedrez mediante la texture fix VAE incluida.
- Integracion directa con Diffusers y SDNQ.
- Soporte de cuantizacion dinamica 4-bit para reducir huella de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingue, vision, audio ni modo de razonamiento, ya que es un modelo de imagen y la informacion disponible no las menciona.

## Casos de uso

- Edicion de imagenes image-to-image en un pipeline de difusion: el modelo acepta una imagen de entrada y la transforma segun una instruccion, lo que sirve para retoque o variaciones sobre una imagen existente.
- Generacion de imagenes en produccion con presupuesto de VRAM limitado: la cuantizacion UINT4 reduce el peso frente al modelo base y permite desplegar el pipeline en GPUs con menos memoria.
- Prototipado rapido con 8 pasos de inferencia: adecuado para iterar prompts y evaluar resultados con baja latencia en entornos de desarrollo.
- Restauracion y correccion de texturas: la VAE incluida mitiga artefactos de tablero de ajedrez, util en imagenes con superficies lisas o gradientes.
- Investigacion en cuantizacion de modelos de difusion: sirve para comparar la calidad de salida de SDNQ 4-bit frente al modelo base en tareas de generacion y edicion.
- Pipelines de creacion de contenido visual en entornos con Diffusers: el formato safetensors y la integracion con `QwenImage21Pipeline` facilitan su carga en scripts de generacion automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 11,5 GB, pero el recuento de parametros no esta verificado y no se debe inferir VRAM a partir del tamano del repo.
- GPU recomendadas: no disponible; dependeran del modelo base y de la precision efectiva de cuantizacion.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Diffusers (desde Git) con SDNQ 0.2.0 o superior y Triton, segun la model card.
- Latencia y throughput estimados: no disponible; la model card solo indica 8 pasos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Turbo-SDNQ-4bit-dynamic-hadamard256 | no disponible | no disponible | no disponible | qwen-research | Hugging Face, diffusers |
| Qwen/Qwen-Image-2.1-Turbo (modelo base) | no disponible | no disponible | no disponible | qwen-research (LICENSE del base) | Hugging Face |
| Otros modelos de difusion comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks ni de parametros que permitan una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no aplica como texto, pero la generacion de imagen puede producir detalles incorrectos o artefactos; la texture fix VAE incluida busca reducir los artefactos de tablero de ajedrez.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: licencia qwen-research, heredada del modelo base; no es una licencia permisiva para uso comercial sin revisar los terminos del LICENSE de Qwen.
- Caveats de produccion: requiere SDNQ 0.2.0 o superior, Diffusers desde Git y Triton; la cuantizacion UINT4 puede degradar la calidad frente al modelo base; el recuento de parametros no esta verificado y no debe usarse para estimar VRAM.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2027-01-01), por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gustine/Qwen-Image-2.1-Turbo-SDNQ-4bit-dynamic-hadamard256
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo/blob/main/LICENSE
- SDNQ: https://github.com/Disty0/sdnq
- Texture fix VAE: https://huggingface.co/madebyollin/texture-fix-vae-for-qwen-image-2.1
- Resultados de busqueda web: no relevantes (las busquedas sobre "Gustine" devuelven una artista, una localidad de California y una pagina de desambiguacion, sin relacion con el modelo).
