# juliusbangert/bonsai-image-4b-mapped

## Resumen

Bonsai Image 4b mapped es una redistribución de los pesos de Bonsai Image 4B, un modelo de texto a imagen de 4.000 millones de parámetros construido sobre el transformer FLUX.2 [klein] 4B de Black Forest Labs y cuantizado a 1 bit por Prism ML. El autor de esta variante, juliusbangert, no modifica los valores de los tensores: reorganiza el diseño en disco para que cada tensor empiece en un límite de página de 16 KB, de modo que los ficheros puedan cargarse mediante memory mapping y sus tensores se entreguen a la GPU sin copia intermedia. Esa disposición está pensada para dispositivos Apple Silicon con MLX.

El repositorio empaqueta cuatro piezas: el transformer de imagen en 1 bit (966 MB), el codificador de texto Qwen3-4B recortado a sus primeros 27 bloques y cuantizado a 4 bits (1,75 GB), el tokenizador sin modificar y el decodificador de taef2 convertido a float16. El recorte del codificador es posible porque el modelo de imagen solo lee los estados ocultos tras los bloques 9, 18 y 27, de manera que los bloques posteriores no influyen en la generación.

La relevancia de esta ficha es doble: documenta una técnica de empaquetado orientada a memoria mapeada y sirve de advertencia sobre compatibilidad, ya que los ficheros no son un reemplazo directo del repositorio original. Requieren un runtime MLX con soporte de multiplicación de matrices cuantizadas a 1 bit, además de un cargador que entienda los tensores q/k/v fusionados y el codificador recortado. La licencia es Apache 2.0, salvo el decodificador, que es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión FLUX.2 [klein] 4B con cuantización 1-bit affine (grupo 128) y codificador de texto Qwen3-4B |
| Parámetros totales | 4.000 millones (transformer de imagen); codificador de texto Qwen3-4B recortado a 27 de 36 bloques |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 1-bit affine con escalas y sesgos en bfloat16 (transformer); 4-bit con grupo 64 (codificador de texto); float16 (decodificador) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (decodificador taef2 bajo MIT) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El transformer de imagen sigue la arquitectura FLUX.2 [klein] 4B, con cinco bloques de doble flujo (double-stream) en los que las proyecciones q, k y v se almacenan fusionadas como `to_qkv` y `add_qkv_proj`, concatenando sus bytes en el eje primero en orden q, k, v. Los pesos están cuantizados a 1 bit con escalas y sesgos en bfloat16 y grupo de 128. El codificador de texto es Qwen3-4B en su versión de 4 bits con grupo 64, conservando los bloques 0 a 26, el embedding de tokens y la normalización final; se añade la tabla de frecuencias rotatorias `rotary_emb.inv_freq`. El decodificador de taef2, un autoencoder ligero para latentes de FLUX.2, se convierte a float16 y se guarda solo con los tensores `decoder.`.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica de esta variante es exclusivamente de empaquetado: cada tensor se alinea a una frontera de 16 KB mediante tensores `__pad_N` de tipo U8, lo que permite el memory mapping y evita la copia de tensores a la GPU. Los valores numéricos son idénticos a los del repositorio original, salvo el redondeo a float16 del decodificador.

## Capacidades

- Generación de imágenes a partir de descripciones textuales, mediante el pipeline text-to-image.
- Codificación de texto multilingüe heredada de Qwen3-4B, aunque no se especifican los idiomas soportados.
- Carga mediante memory mapping en Apple Silicon, con entrega directa de tensores a la GPU sin copia.
- Inferencia con cuantización de 1 bit en el transformer, lo que reduce el peso en disco a 966 MB.
- Decodificación de latentes de FLUX.2 con el autoencoder taef2 en float16.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio, al tratarse de un modelo de generación de imágenes.

## Casos de uso

- Generación de imágenes en local en equipos Apple Silicon: el diseño alineado a páginas de 16 KB permite cargar los pesos con memory mapping y reducir la presión sobre la memoria unificada durante la inferencia.
- Prototipado de pipelines de texto a imagen con MLX: al ocupar el transformer menos de 1 GB en disco, resulta viable iterar sobre prompts y configuraciones en un portátil con memoria unificada.
- Investigación sobre cuantización extrema: sirve como base para estudiar la calidad de la generación con pesos de 1 bit en un transformer de difusión de 4.000 millones de parámetros.
- Despliegue en entornos con memoria limitada: la combinación de transformer en 1 bit y codificador en 4 bits recortado reduce el peso total del repositorio a 2,7 GB, adecuado para dispositivos con poca RAM.
- Evaluación de decodificadores ligeros: el decodificador taef2 en float16 permite comparar la calidad de reconstrucción frente a autoencoders completos en flujos de trabajo con FLUX.2.
- Reproducción de experimentos con el runtime MLX de Prism ML: útil para validar la compatibilidad de la cuantización 1-bit en un fork concreto de MLX antes de integrarlo en un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,7 GB en disco, con transformer de 966 MB y codificador de 1,75 GB.
- GPU recomendadas: no disponible; el modelo está orientado a Apple Silicon con MLX y memoria unificada.
- Compatibilidad con GPU de consumo: no confirmada; el runtime requerido es un fork de MLX con soporte de multiplicación 1-bit, no disponible en MLX estándar.
- Opciones de despliegue: MLX con el fork PrismML-Eng/mlx (commit `b9effaf65ecce0e99a2fb23c8962d34eff95b625`, dos commits sobre MLX v0.31.1). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai Image 4b mapped | 4.000 M (imagen) + Qwen3-4B recortado | no disponible | 1-bit transformer, 4-bit codificador | Apache 2.0 (MIT el decodificador) | Hugging Face, requiere MLX con fork de Prism ML |
| prism-ml/bonsai-image-binary-4B-mlx-1bit | 4.000 M (imagen) + Qwen3-4B | no disponible | 1-bit transformer, 4-bit codificador | Apache 2.0 | Hugging Face, repositorio original |
| FLUX.2 [klein] 4B (Black Forest Labs) | 4.000 M | no disponible | pesos completos | no disponible en la información | Hugging Face, modelo base |
| madebyollin/taef2 | no disponible (autoencoder ligero) | no disponible | float32 original | MIT | Hugging Face, solo decodificador en esta variante |

## Limitaciones y advertencias

- Los ficheros no son un reemplazo directo del repositorio original: los tensores q/k/v están fusionados y el codificador está recortado, por lo que se necesita un cargador que espere esa disposición.
- El transformer no carga en runtimes sin multiplicación de matrices cuantizadas a 1 bit, incluido MLX estándar; es obligatorio el fork de Prism ML.
- El codificador de texto requiere el `config.json` original con `num_hidden_layers` fijado a 27.
- El decodificador se ha convertido a float16, lo que introduce un redondeo respecto a los valores originales en float32.
- Los tensores de relleno `__pad_N` deben ignorarse en la carga; un cargador que no los filtre puede fallar.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma para este modelo.
- No se especifican restricciones adicionales de uso comercial más allá de la licencia Apache 2.0 y la MIT del decodificador.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/juliusbangert/bonsai-image-4b-mapped
- Modelo base (Bonsai Image 4B en 1 bit): https://huggingface.co/prism-ml/bonsai-image-binary-4B-mlx-1bit
- Decodificador taef2: https://huggingface.co/madebyollin/taef2
- Modelo original FLUX.2 [klein] 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Codificador de texto Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Runtime MLX con soporte 1-bit: https://github.com/PrismML-Eng/mlx
- MLX: https://github.com/ml-explore/mlx
