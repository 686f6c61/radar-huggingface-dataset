# fastforks/tiny-vit-11m-224-dist-in22k-ft-in1k-fp16

## Resumen

`fastforks/tiny-vit-11m-224-dist-in22k-ft-in1k-fp16` es una version en precision float16 del clasificador de imagenes `timm/tiny_vit_11m_224.dist_in22k_ft_in1k`, convertida por el proyecto fastforks sin reentrenamiento alguno. No se trata de un modelo nuevo ni de un fine-tuning: es una reempaquetado de pesos que reduce el tamano del checkpoint de 44,1 MB a 24,2 MB manteniendo la semantica numerica del original dentro de las tolerancias verificadas por el autor de la conversion.

El modelo subyacente es un TinyViT de 11 millones de parametros con entrada de 224x224 pixeles, preentrenado con destilacion sobre ImageNet-22k y afinado posteriormente sobre ImageNet-1k. Es, por tanto, un clasificador de imagenes puro (no genera texto ni soporta instrucciones) orientado a tareas de vision por computador con restricciones severas de memoria y latencia.

La relevancia de esta ficha es practica: el checkpoint permite ejecutar un clasificador ViT compacto en GPUs de consumo con un peso en disco reducido a la mitad, y el autor documenta de forma exhaustiva que la conversion fp16 es determinista y que las capas sensibles a la precision (normalizacion, embeddings, convoluciones locales y cabecera) se mantienen en float32. Es un artefacto de infraestructura mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer jerarquico (TinyViT) con atencion local/global y convoluciones locales |
| Parametros totales | aproximadamente 11 M (segun el nombre del checkpoint base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | float16 (checkpoint publicado); el original esta en float32 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16 mixto: 50 de 269 tensores en fp16, el resto en fp32) |

## Arquitectura y entrenamiento

TinyViT es una familia de vision transformers jerarquicos disenada para ser eficiente en recursos. La variante de 11 M de parametros procesa imagenes de 224x224 mediante una etapa de patch embedding seguida de cuatro stages con resoluciones decrecientes, combinando bloques de atencion con convoluciones locales (`local_conv`) y operaciones de downsample entre etapas. Esta hibridacion reduce el coste cuadratico de la atencion global en las etapas de alta resolucion.

El entrenamiento del checkpoint base sigue el esquema de destilacion de timm: preentrenamiento sobre ImageNet-22k con destilacion desde un modelo profesor y posterior fine-tuning sobre ImageNet-1k (`dist_in22k_ft_in1k`). No se dispone del numero exacto de tokens ni de la composicion detallada del dataset en la informacion proporcionada; no hay indicios de RLHF ni DPO, al tratarse de un clasificador supervisado.

La innovacion tecnica de este artefacto concreto es la conversion selectiva a float16: fastforks mantiene en float32 las estadisticas de normalizacion, los embeddings de posicion y de tokens, los tensores 0-d y 1-d, y todas las matrices cuyo redondeo a fp16 introduciria un error relativo superior a 1e-3 o desbordaria el rango (|x| > 65504). Tambien preserva en fp32 la cabecera (`head.`), el patch embedding, los `local_conv` y los `downsample`, que el runner de fastforks pliega y reempaqueta para kernels. El script de conversion es determinista y los nombres y formas de las claves no cambian.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k (etiquetas heredadas del checkpoint base).
- Extraccion de caracteristicas visuales a partir de los tensores intermedios del backbone.
- Inferencia en precision mixta fp16/fp32 sobre CUDA con el runner de fastforks, o carga estandar mediante `load_state_dict` en cualquier framework compatible con safetensors.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no procesa lenguaje).
- Sin modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion de imagenes en el borde (edge): el checkpoint de 24,2 MB cabe en memoria de dispositivos embebidos con GPU integrada y permite etiquetar imagenes de 224x224 con latencia de milisegundos, adecuado para filtrado previo en pipelines de camaras.
- Preprocesado en pipelines de vision documental: usar el modelo como primer filtro para descartar imagenes no relevantes (por ejemplo, separar fotos de documentos de fotos de producto) antes de pasar a modelos mas costosos.
- Etiquetado automatico de datasets: clasificar grandes volumenes de imagenes con un ViT de 11 M reduce el coste frente a modelos de cientos de millones de parametros, a costa de menor precision en clases finas.
- Control de calidad en manufactura: detectar categorias visuales simples (piezas correctas frente a defectuosas) en lineas de produccion donde el modelo se ejecuta en una GPU de consumo junto al resto del sistema.
- Prototipado rapido de features visuales: extraer embeddings intermedios para alimentar clasificadores lineales o sistemas de recuperacion de imagenes en entornos con presupuesto de memoria limitado.
- Demo y validacion de infraestructura: verificar que un stack de inferencia (fastforks, CUDA, torch) carga correctamente pesos fp16 y produce logits dentro de las tolerancias documentadas (error medio 0,0058, maximo 0,0183 en modo portable).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la verificacion de fidelidad de la conversion: los logits del checkpoint fp16 son identicos a los del original float32 en modos portable y kernels, con errores medios de 0,005807 y 0,006319 y maximos de 0,01833 y 0,02031 respectivamente, dentro de los limites de 0,0095 y 0,031. No se aportan cifras de exactitud top-1 o top-5 sobre ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16, incluyendo activaciones de una imagen de 224x224.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y fp16; el autor verifico la conversion en una RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU y dispositivos con poca memoria.
- Opciones de despliegue: runner de fastforks en modo portable o kernels; carga estandar con safetensors y `load_state_dict` en PyTorch; exportacion a otros formatos no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fastforks/tiny-vit-11m-224-dist-in22k-ft-in1k-fp16 | ~11 M | 224x224 | Apache-2.0 | safetensors fp16 mixto | Version fp16 del checkpoint de timm |
| timm/tiny_vit_11m_224.dist_in22k_ft_in1k | ~11 M | 224x224 | Apache-2.0 | safetensors fp32 | Modelo base original, 44,1 MB |
| Otros TinyViT de timm (5M, 21M) | 5 M / 21 M | 224x224 | Apache-2.0 | safetensors | Variantes de la misma familia con distinto equilibrio precision/coste |

No se dispone de datos de rendimiento comparativo (top-1, top-5, throughput) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un clasificador de imagenes, no un modelo de lenguaje: no acepta instrucciones, no genera texto y no tiene capacidades de razonamiento.
- La conversion fp16 no ha sido reentrenada; cualquier deriva numerica respecto al original esta acotada por las tolerancias documentadas, pero no se garantiza en hardware distinto al verificado.
- El modelo base esta entrenado sobre ImageNet y hereda sus sesgos de clase y de representacion; puede fallar en dominios visuales alejados de la distribucion de entrenamiento.
- Riesgo de clasificacion erronea en clases visualmente similares o en imagenes con condiciones de iluminacion, resolucion o encuadre distintas a las de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero los derechos de autor del modelo subyacente permanecen con los autores originales; el aviso `NOTICE` describe el cambio realizado por fastforks.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el checkpoint base esta fijado a un commit concreto (`47df2afc...`); conviene verificar la integridad SHA-256 antes de usarlo en produccion.
- No hay garantia de soporte de la libreria `fastforks` fuera de los modos y versiones verificados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/tiny-vit-11m-224-dist-in22k-ft-in1k-fp16
- Modelo base: https://huggingface.co/timm/tiny_vit_11m_224.dist_in22k_ft_in1k
- Commit del modelo base: https://huggingface.co/timm/tiny_vit_11m_224.dist_in22k_ft_in1k/tree/47df2afc2abd1405d5917a6ceabf9b921ca3d5ad
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Commit del script de conversion: `858bf2383` (referenciado en la model card)
