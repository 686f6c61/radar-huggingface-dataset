# luvette/Unlimited-SVG-MLX

## Resumen

Unlimited-SVG-MLX es un port nativo a Apple MLX de baidu/Unlimited-SVG, un modelo de imagen a SVG vectorial editable desarrollado originalmente por Baidu. Convierte una imagen rasterizada (diagramas, graficos, ilustraciones) en codigo SVG estructurado y editable, resolviendo el problema de la vectorizacion automatica de alta fidelidad sin depender de herramientas de trazado heuristico. Es relevante porque permite ejecutar el modelo en Macs con Apple Silicon sin PyTorch, con cuantizacion 4-bit del decodificador.

La arquitectura combina un codificador visual DeepEncoder (SAM-ViT-B + CLIP-L) que produce 273 tokens visuales proyectados, y un decodificador DeepSeek-V2 de tipo sparse-MoE que genera el SVG token a token. El modelo tiene 3.336 millones de parametros totales y un tamano de repositorio de 12,8 GB. El port mantiene los pesos en bf16 y ofrece una variante con el decodificador cuantizado a 4-bit (afin, group size 64) que reduce el decodificador de 10,9 GB a aproximadamente 3,2 GB.

Este port es una contribucion de la comunidad (luvette), no un lanzamiento oficial de Baidu. Los pesos y la arquitectura son de Baidu bajo licencia MIT; el repositorio solo anade el codigo de carga y cuantizacion para MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepEncoder (SAM-ViT-B + CLIP-L) + decodificador DeepSeek-V2 sparse-MoE |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16; 4-bit MLX (afin, group size 64) solo en decodificador y LM head |
| Idiomas soportados | en |
| Licencia | MIT (© 2026 Baidu) |
| Formato de pesos | safetensors (MLX nativo, NHWC en convoluciones) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de baidu/Unlimited-SVG: un codificador visual DeepEncoder compuesto por SAM-ViT-B y CLIP-L, con 12 bloques SAM y 24 bloques CLIP, que produce 273 tokens visuales proyectados. Estos tokens alimentan un decodificador DeepSeek-V2 de tipo sparse-MoE con 12 capas, que genera el SVG de forma autorregresiva. El port MLX replica fielmente esta arquitectura con pesos en el layout oficial (convoluciones NHWC, capas `nn.Linear` de MLX).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada. El port no modifica el modelo original: solo anade codigo de carga y cuantizacion. La verificacion numerica reportada por el autor indica paridad con el checkpoint oficial (similitud coseno 1.0 en todas las etapas intermedias, argmax identico en los logits finales). La cuantizacion 4-bit del decodificador mantiene la estructura y el layout del SVG, con ligeros desplazamientos de color y posibles errores en texto fino.

## Capacidades

- Generacion de SVG editable a partir de imagenes rasterizadas (image-to-image).
- Reproduccion del layout de la imagen de entrada en el SVG generado.
- Soporte de diagramas, graficos, tarjetas e ilustraciones como entrada.
- Generacion de trazados vectoriales, formas, colores y etiquetas de texto.
- Decodificacion greedy (temperature=0) adecuada para diagramas y graficos; temperature 0,5-0,8 para fotografias.
- Ejecucion nativa en Apple Silicon mediante MLX, sin PyTorch.
- Interfaz de linea de comandos (`unlimited-svg`) y API de Python.
- No se documenta soporte de tool calling, agentes ni vision mas alla de la entrada de imagen.

## Casos de uso

- Vectorizacion de diagramas tecnicos: convertir capturas de diagramas de arquitectura o flujo en SVG editables para documentacion, aprovechando la fidelidad de layout verificada.
- Conversion de graficos y charts: transformar graficos rasterizados en SVG escalables para publicaciones web, con decodificacion greedy para preservar estructura.
- Preparacion de assets para diseno: generar SVG editables a partir de bocetos o imagenes de referencia en flujos de trabajo de diseno en Mac.
- Digitalizacion de tarjetas e infografias: reproducir banners, formas y etiquetas de texto en formato vectorial para su posterior edicion.
- Prototipado en local sin GPU dedicada: ejecutar el modelo en un Mac con 16 GB de memoria unificada para iterar sobre conversiones sin infraestructura cloud.
- Integracion en pipelines de documentacion: usar la CLI `unlimited-svg` para automatizar la conversion de imagenes a SVG en repositorios o sitios estaticos.
- Experimentacion con cuantizacion 4-bit: evaluar el equilibrio entre velocidad (64,9 tok/s) y fidelidad en la generacion de SVG para cargas de trabajo interactivas.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M4, 16 GB, macOS 15.8, mlx 0.32.5, sobre una tarjeta sintetica de 1024×1024, decodificacion greedy, 200 tokens, mediana de 3 ejecuciones:

| Variante | Generacion | Memoria pico (carga) | Memoria pico (generando) | SVG completo |
|---|---|---|---|---|
| bf16 | 49,2 tok/s | 6,2 GB | 8,2 GB | 263 tokens, 5,3 s, valido |
| 4-bit decodificador | 64,9 tok/s (+32 %) | 5,8 GB | 7,8 GB | 257 tokens, 4,0 s, valido |

Una version anterior con la torre de vision tambien cuantizada alcanzo 69,8 tok/s y 5,6 GB de pico, pero producia trazos finos visiblemente rotos y no se publico. La mayor parte de la memoria corresponde a las torres SAM + CLIP (aproximadamente 4 GB) y a los buffers de prefill en fp32.

## Requisitos de hardware

- Memoria unificada: minimo 16 GB en Apple Silicon; pico de 7,8 GB generando con 4-bit.
- GPU: Apple Silicon (M4 probado); no compatible con GPU NVIDIA ni AMD mediante MLX.
- Cabe en Mac consumer con Apple Silicon y 16 GB o mas de memoria unificada.
- Despliegue: paquete `unlimited_svg_mlx` (MLX >= 0.29, mlx-lm >= 0.29), CLI `unlimited-svg`, Python 3.13.
- Throughput: 64,9 tok/s con 4-bit y 49,2 tok/s con bf16 en M4 de 16 GB.
- En otras plataformas debe usarse el modelo oficial en PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-MLX | 3.336 M | no disponible | Imagen a SVG, MLX 4-bit | MIT | Hugging Face (port comunidad) |
| baidu/Unlimited-SVG | no disponible | no disponible | Imagen a SVG, PyTorch | MIT | Hugging Face (oficial) |
| Alternativas de vectorizacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de imagen a SVG en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se implementa inferencia de vista unica y sin recorte (`candidate_resolutions` 1024); la ruta de tiling y resolucion dinamica del modelo original no esta portada, y las imagenes muy anchas o altas se rellenan a cuadrado.
- Se usa decodificacion greedy en todo el flujo; no hay sampler entrenado ni generacion por lotes.
- La decodificacion 4-bit es sensible a entradas distintas del benchmark; conviene revisar las salidas antes de publicarlas.
- La cuantizacion 4-bit provoca desplazamientos de color (`#1f53db` a `#1e57d9`) y puede malinterpretar texto fino (`"SVG"` a `"SIG"`); la similitud de secuencia a nivel de caracter con bf16 es de aproximadamente 0,46.
- Cuantizar la torre de vision degrada visiblemente los trazos finos largos, por lo que no se publica esa variante.
- MLX es exclusivo de Apple Silicon; en otras plataformas debe usarse el modelo oficial en PyTorch.
- Solo soporta ingles (`en`).
- Es un port de la comunidad, no un lanzamiento oficial de Baidu; los pesos y la arquitectura son de Baidu bajo MIT.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni restricciones adicionales de uso comercial mas alla de la licencia MIT.

## Enlaces

- Hugging Face (port MLX): https://huggingface.co/luvette/Unlimited-SVG-MLX
- Modelo original: https://huggingface.co/baidu/Unlimited-SVG
- Codigo original: https://github.com/baidu/Unlimited-SVG
- Codigo del port: https://github.com/luvette/unlimited-svg-mlx
- MLX: https://github.com/ml-explore/mlx
- Licencia: https://huggingface.co/baidu/Unlimited-SVG/blob/main/LICENSE
