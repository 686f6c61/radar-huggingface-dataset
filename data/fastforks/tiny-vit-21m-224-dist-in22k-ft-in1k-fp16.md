# fastforks/tiny-vit-21m-224-dist-in22k-ft-in1k-fp16

## Resumen

`fastforks/tiny-vit-21m-224-dist-in22k-ft-in1k-fp16` es una conversion a float16 del checkpoint `timm/tiny_vit_21m_224.dist_in22k_ft_in1k`, un modelo TinyViT de clasificacion de imagenes publicado originalmente por el equipo de timm (Ross Wightman y colaboradores). No es un modelo nuevo ni ha sido reentrenado: es el mismo conjunto de pesos del checkpoint original, con parte de los tensores convertidos de float32 a float16 para reducir el tamano del fichero y acelerar la inferencia en CUDA. El autor de la conversion es el proyecto fastforks, no los autores originales del modelo.

El modelo subyacente es un TinyViT con 21 millones de parametros, entrada de 224x224 pixeles y un cabezal de clasificacion sobre 1000 clases (ImageNet-1k). El checkpoint original fue preentrenado con destilacion sobre ImageNet-22k y posteriormente ajustado fino sobre ImageNet-1k. Es un modelo pensado para clasificacion de imagenes de bajo coste computacional, no para generacion de texto ni tareas generativas.

La relevancia de esta ficha es practica: el fichero pesa 45,9 MB frente a los 84,9 MB del original, y la conversion mantiene la fidelidad numerica dentro de los margenes declarados por el autor (error maximo en logits de 0,01049 frente a un limite de 0,031 en modo kernels). Es util para despliegues en los que el ahorro de memoria y de ancho de banda importa, siempre que se use el runner de fastforks o se acepte la perdida de precision asociada al float16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyViT (vision transformer jerarquico con convoluciones locales) |
| Parametros totales | 21 M (aproximado, segun el nombre del checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224) |
| Tipos de cuantizacion | float16 parcial (50 de 269 tensores en float16; el resto se mantiene en float32) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin salida de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un TinyViT, una familia de vision transformers jerarquicos que combina atencion con convoluciones locales en las etapas iniciales para reducir el coste computacional manteniendo capacidad representacional. El checkpoint concreto tiene 21 M de parametros y procesa entradas de 224x224. El sufijo `dist_in22k_ft_in1k` indica que fue preentrenado con destilacion sobre ImageNet-22k y despues ajustado fino sobre ImageNet-1k, un regimen habitual en la familia timm para obtener clasificadores compactos con buena precision.

Esta publicacion no entrena ni modifica la arquitectura: solo convierte a float16 los tensores que no sufren perdida apreciable. Segun la model card, 50 de los 269 tensores flotantes pasan a float16; se mantienen en float32 las estadisticas de normalizacion, los embeddings de posicion y de tokens, los tensores de dimension 0 y 1, las matrices que float16 alteraria de forma notable (valores absolutos superiores a 65504 o error relativo mayor que 1e-3) y los tensores bajo `head.`, `patch_embed.`, `stages.0.`, las convoluciones locales de las etapas 1 a 3 y los downsampling de las etapas 1 a 3. Los nombres de claves, las formas y los tensores enteros no cambian.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales a partir de las activaciones intermedias (uso como backbone).
- Inferencia en float16 sobre CUDA con el runner de fastforks, o carga estandar con `load_state_dict` (que convierte los tensores float16 al dtype del modelo).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion.

## Casos de uso

- Clasificacion de imagenes en produccion con presupuesto de memoria ajustado: el fichero de 45,9 MB cabe en cualquier GPU consumer y permite servir un clasificador de 1000 clases con latencia baja.
- Preprocesado y filtrado de datasets visuales: etiquetar grandes volumenes de imagenes antes de un pipeline de entrenamiento o de curacion de datos.
- Backbone para tareas de vision de bajo coste: congelar el modelo y anadir un cabezal lineal para clasificacion binaria o multietiqueta en dominios especificos.
- Moderacion de contenido basica: deteccion de categorias visuales gruesas en flujos de subida de imagenes, como paso previo a un modelo mayor.
- Prototipado rapido en entornos con poca VRAM: validar una idea de producto de vision antes de invertir en un modelo de mayor tamano.
- Despliegue en dispositivos o nodos de inferencia con restricciones de ancho de banda: el ahorro de tamano frente al checkpoint float32 reduce el tiempo de carga y el trafico de red.
- Evaluacion comparativa de conversiones float16: usar este checkpoint como referencia para medir el impacto de la cuantizacion en la precision de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye verificaciones de fidelidad numerica de la conversion, no metricas de precision sobre ImageNet ni sobre otras tareas:

| Modo | Error medio / maximo en logits (este fichero) | Error medio / maximo en logits (original) | Salida este fichero vs original | Resultado |
|---|---|---|---|---|
| portable | 0,00266 / 0,008663 (limite 0,0095 / 0,031) | 0,00266 / 0,008663 (limite 0,0095 / 0,031) | identica | PASS |
| kernels | 0,003033 / 0,01049 (limite 0,0095 / 0,031) | 0,003033 / 0,01049 (limite 0,0095 / 0,031) | identica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en float16; el fichero de pesos ocupa 45,9 MB y el resto es activacion y overhead del runtime.
- GPU recomendadas: cualquier GPU con soporte CUDA y float16, desde una RTX 3060 hasta una H100; el modelo no necesita GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el runner de fastforks (modo portable o kernels), carga estandar de safetensors con PyTorch, y exportacion a otros runtimes si se convierte el checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La verificacion del autor se realizo en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fastforks/tiny-vit-21m-224-dist-in22k-ft-in1k-fp16 | 21 M | 224x224 | Apache-2.0 | safetensors (float16 parcial) | Conversion de este fichero |
| timm/tiny_vit_21m_224.dist_in22k_ft_in1k | 21 M | 224x224 | Apache-2.0 | safetensors (float32) | Checkpoint original, 84,9 MB |
| Otros TinyViT de timm (por ejemplo, variantes de 11 M) | 11 M | 224x224 | Apache-2.0 | safetensors | Alternativas de menor tamano de la misma familia; datos de rendimiento no disponibles en esta ficha |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias de precision entre estas variantes.

## Limitaciones y advertencias

- La conversion no ha sido realizada por los autores originales del modelo; fastforks declara no estar afiliado a ellos.
- Solo 50 de 269 tensores estan en float16; el resto sigue en float32, por lo que el ahorro de memoria es parcial y el modelo no es un checkpoint float16 completo.
- La fidelidad numerica esta verificada con el runner de fastforks; con otros runners, la carga estandar convierte los tensores float16 al dtype del modelo y el comportamiento puede diferir.
- Es un clasificador de 1000 clases de ImageNet-1k: no genera texto, no responde a instrucciones y no admite tool calling ni agentes.
- Riesgo de sesgo heredado del dataset de entrenamiento (ImageNet-22k e ImageNet-1k): las predicciones pueden reflejar desequilibrios de clase y sesgos culturales del corpus original.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion; no hay calibracion publicada.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor del modelo original siguen siendo de sus autores; el aviso NOTICE del repositorio describe el cambio realizado.
- No hay informacion sobre idiomas porque el modelo no produce salida textual.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano declarado de 0.0 GB pese a que el fichero pesa 45,9 MB; conviene verificar la integridad con el SHA-256 indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/tiny-vit-21m-224-dist-in22k-ft-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/tiny_vit_21m_224.dist_in22k_ft_in1k
- Revision concreta del modelo base: https://huggingface.co/timm/tiny_vit_21m_224.dist_in22k_ft_in1k/tree/bcd5d68c5650bf4d65a0a1262f28b699a4d1c35f
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: `tools/convert_fp16.py` del repositorio de fastforks (commit `858bf2383`)
- Referencia de licencia citada por el autor: https://huggingface.co/timm/tiny_vit_11m_224.dist_in22k_ft_in1k
