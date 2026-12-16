# cfahlgren1/Idol-Turbo-MLX-8bit

## Resumen

Idol-Turbo-MLX-8bit es una conversión cuantizada a 8 bits del denoiser del modelo Idol (Speri Labs), con el experto de alto ruido del adaptador Idol Turbo fusionado en los pesos, empaquetada en formato MLX para ejecutarse en Apple Silicon a través de mlx-serve. No es un modelo de lenguaje: es un modelo de generación de imágenes a 3D, concretamente un denoiser de difusión que produce Gaussian splats (3DGS) a partir de una única fotografía.

El problema que resuelve es de latencia y despliegue local: el Idol base necesita 50 pasos de denoising (unos 3 minutos en un M3 Max), mientras que esta variante con Turbo fusionado genera el splat en 5 pasos, unos 15 segundos en el mismo hardware. Al estar cuantizado a 8 bits, el denoiser ocupa 447 MB, lo que permite ejecutar el pipeline completo en un portátil con chip de Apple.

Es relevante porque demuestra un flujo de trabajo reproducible de fusión de LoRA y cuantización determinista sobre MLX, y porque expone el modelo mediante una API HTTP local (endpoint `/v1/3d/generations`) que devuelve GLB con la extensión `KHR_gaussian_splatting`, convertible a `.ply` estándar para visores 3DGS. El repositorio solo contiene el denoiser; el resto del pipeline (decoders, eliminador de fondo, codificadores de imagen) proviene de otro paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser de difusion para image-to-3D con Gaussian splatting (3DGS); pesos derivados de Idol con el experto de alto ruido de Idol Turbo fusionado |
| Parametros totales | no disponible (el fichero de pesos ocupa 447 MB en 8 bits) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de imagen, no de texto) |
| Tipos de cuantizacion | 8 bits affine, group size 64 en capas Linear en bloque; resto de capas segun el pack de 8 bits publicado |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); salida en GLB con `KHR_gaussian_splatting` y conversion a `.ply` |

## Arquitectura y entrenamiento

El modelo es un denoiser de difusion que, dado un codificador de imagen y decoders auxiliares, genera una representacion 3D en forma de Gaussian splat. El paquete distribuido aqui contiene unicamente `denoiser.safetensors` (447 MB), que sustituye al denoiser del pack `ddalcu/Idol-MLX-Serve-8bit`; el resto del pipeline (decoders, eliminador de fondo, codificadores de imagen) se toma de ese pack. El modelo base es `speridlabs/idol` y el adaptador es `speridlabs/idol-turbo`, ambos Apache-2.0.

La construccion es determinista y esta documentada en la model card: primero se fusiona el experto LoRA de alto ruido ("slow") en el denoiser a precision completa mediante `W' = W + (128 / 32) · B · A` en cada una de las 112 capas adaptadas; despues se cuantiza con el mismo esquema que el pack de 8 bits publicado (capas Linear en bloque a affine 8 bits con group size 64). Los tests de `idol-mlx` verifican que el cuantizador reproduce exactamente el pack publicado y que reconstruir el fichero desde las revisiones registradas en `idol-mlx.json` produce tensores identicos (los bytes pueden diferir entre versiones de `mlx` por el layout). No se dispone de datos sobre el numero de tokens, composicion del dataset ni uso de RLHF/DPO, ya que no aplica a este tipo de modelo.

## Capacidades

- Generacion de 3D Gaussian splats a partir de una sola imagen (pipeline image-to-3D).
- Inferencia en 5 pasos de denoising con `guidance_scale` 0, ya que el guidance esta incorporado en los pesos de Turbo.
- Dos modos de entrada: `"real"` para fotografias y `"synthetic"` para renders e imagenes generadas por IA (recorta mas ajustado alrededor del objeto).
- Control del numero de gaussianas de salida (por ejemplo, 262144) y de la semilla.
- Salida en GLB con extension `KHR_gaussian_splatting`, convertible a `.ply` estandar mediante `idol_mlx.Splat.from_glb`.
- Ejecucion local en Apple Silicon a traves de mlx-serve, con API HTTP (`/v1/3d/generations`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Reconstruccion 3D de producto para comercio electronico: a partir de una foto de catalogo se genera un splat en unos 15 segundos en un M3 Max, suficiente para previsualizaciones interactivas en web sin pipeline de fotogrametria.
- Prototipado rapido de assets 3D en estudio de videojuegos: el modo `"synthetic"` recorta ajustado sobre renders, lo que permite iterar sobre conceptos generados por IA y convertirlos a `.ply` para visores 3DGS.
- Escaneo de objetos en movilidad: al caber en un portatil Apple Silicon y ejecutarse con mlx-serve en local, se puede capturar una foto con el movil y obtener el splat sin subir datos a la nube.
- Integracion en pipelines de e-commerce o catalogos: la API HTTP local con parametros `steps`, `seed`, `num_gaussians` y `mode` permite automatizar lotes de imagenes a GLB desde scripts.
- Visualizacion aumentada y experiencias web: el GLB con `KHR_gaussian_splatting` se carga directamente en visores compatibles, y la conversion a `.ply` cubre los visores 3DGS mas extendidos.
- Investigacion en generacion 3D: el build determinista y la posibilidad de reconstruir el fichero desde `idol-mlx.json` facilitan la reproducibilidad de experimentos de fusion de LoRA y cuantizacion en MLX.
- Demos educativas de difusion para 3D: el salto de 50 a 5 pasos hace viable mostrar el pipeline completo en tiempo real durante una charla o tutorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la latencia: aproximadamente 15 segundos en un M3 Max con 5 pasos, frente a unos 3 minutos del modelo base con 50 pasos.

## Requisitos de hardware

- VRAM/unified memory: el denoiser cuantizado ocupa 447 MB; el pack completo de 8 bits (decoders, eliminador de fondo, codificadores) se descarga aparte desde `ddalcu/Idol-MLX-Serve-8bit`, cuyo tamano no se detalla en la informacion disponible.
- Hardware objetivo: Apple Silicon (MLX). El dato de latencia proporcionado corresponde a un M3 Max (unos 15 s por splat con 5 pasos).
- GPU consumer: no aplica en el sentido habitual; requiere chip de Apple. No hay datos de ejecucion en GPU NVIDIA/AMD.
- Despliegue: mlx-serve (instalable via Homebrew) expone la API HTTP; `idol-mlx` (via `uvx`) actua como cliente que descarga el modelo y ejecuta el pipeline; conversion a `.ply` con `idol_mlx`.
- Throughput estimado: no disponible mas alla de la latencia indicada (un splat cada ~15 s en M3 Max).

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Idol-Turbo-MLX-8bit (este) | Denoiser image-to-3D 3DGS, MLX 8 bits | 5 | ~15 s en M3 Max | Apache-2.0 | Hugging Face, via idol-mlx / mlx-serve |
| Idol (speridlabs/idol) | Modelo base image-to-3D 3DGS | 50 | ~3 min en M3 Max | Apache-2.0 | Hugging Face |
| Idol Turbo (speridlabs/idol-turbo) | Adaptador LoRA de alto ruido sobre Idol | 5 (receta de dos expertos) | no disponible | Apache-2.0 | Hugging Face |
| ddalcu/Idol-MLX-Serve-8bit | Pack completo MLX 8 bits de Idol | 50 | no disponible | no disponible en la informacion | Hugging Face |

Nota: este fichero no es un modelo independiente, sino el denoiser de reemplazo para el pack de mlx-serve; la comparativa con modelos de otra familia (por ejemplo, otros image-to-3D) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo contiene el denoiser: sin el resto del pack (`ddalcu/Idol-MLX-Serve-8bit`) el modelo no funciona.
- Usar unicamente el experto "slow" durante los 5 pasos es la ruta "simple" documentada de Idol Turbo; los colores salen algo mas oscuros que con la receta completa de dos expertos o con el modelo base de 50 pasos.
- Para mlx-serve es un Idol normal: ejecuta Turbo sin soporte de adaptadores, por lo que no se puede alternar entre expertos.
- Requiere fijar `"geometry": "splat"` en la peticion; sin ello mlx-serve devuelve una malla normal en lugar de un Gaussian splat.
- Requiere `steps` 5 y `guidance_scale` 0; otros valores no estan documentados para estos pesos.
- El modo de entrada debe coincidir con el tipo de imagen (`"real"` para fotos, `"synthetic"` para renders/IA); usar el modo equivocado degrada el encuadre.
- Los bytes del fichero pueden diferir entre versiones de `mlx` aunque los tensores sean identicos; la verificacion debe hacerse por tensores, no por hash de bytes.
- Es un proyecto no oficial y no afiliado a Speri Labs.
- Riesgo de alucinacion geometrica: no hay datos publicados sobre fidelidad de reconstruccion, sesgos del dataset de entrenamiento ni comportamiento con objetos fuera de distribucion.
- Descargas y likes muy bajos en el momento de la consulta (0 descargas, 2 likes), lo que implica poca validacion comunitaria.
- Licencia Apache-2.0 en este fichero y en los modelos base, pero la licencia del pack complementario no se detalla en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cfahlgren1/Idol-Turbo-MLX-8bit
- Modelo base Idol: https://huggingface.co/speridlabs/idol
- Adaptador Idol Turbo: https://huggingface.co/speridlabs/idol-turbo
- Pack MLX 8 bits de mlx-serve: https://huggingface.co/ddalcu/Idol-MLX-Serve-8bit
- Cliente idol-mlx: https://github.com/cfahlgren1/idol-mlx
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
