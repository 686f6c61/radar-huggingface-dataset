# mobilint/maxxvitv2_nano_rw_256_sw_in1k

## Resumen

`maxxvitv2_nano_rw_256_sw_in1k` es una conversión y empaquetado del checkpoint `timm/maxxvitv2_nano_rw_256.sw_in1k` publicado por Mobilint en su formato propietario MXQ (MXQv7) para su plataforma de aceleración Aries-RB. Se trata de un clasificador de imágenes basado en la arquitectura MaxViT v2 en su variante "nano", entrenada sobre ImageNet-1K con resolución de 256 píxeles y ventana deslizante (sliding window). El modelo original procede de la librería `pytorch-image-models` (timm) de Hugging Face y el autor lo redistribuye compilado para inferencia en hardware específico.

El modelo resuelve el problema de clasificación de imágenes en 1.000 categorías de ImageNet con un coste computacional reducido, lo que lo hace adecuado para despliegues en dispositivos o aceleradores de borde. La ficha publica un resultado verificado de 0,83062 de top-1 accuracy sobre las 50.000 muestras de validación de ImageNet, obtenido con la release check 1.5.1 de la herramienta de Mobilint, con una retención del 99,96 % respecto al modelo de referencia.

Es relevante ahora porque muestra el patrón de publicación de modelos compilados para aceleradores propietarios (formato MXQ) frente a los pesos estándar de PyTorch o safetensors, un formato cada vez más común en el ecosistema de IA en el borde. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la información disponible sobre la arquitectura interna es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaxViT v2 (variante nano, ventana deslizante, 256 px) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes, sin idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el checkpoint original de timm está en formato PyTorch |
| Tamano del repositorio | 0,1 GB (fichero MXQ de 54.271.111 bytes) |
| Resolución de entrada | 256 × 256 píxeles |
| Dataset de entrenamiento | ImageNet-1K |
| Modos soportados | single, multi, global4, global8 |
| SHA-256 | 911e898207c9b6f5858c658e60de6ad65dfe73271f0d47ab75dc3568ec5349ac |

## Arquitectura y entrenamiento

El modelo pertenece a la familia MaxViT v2, una arquitectura de visión que combina atención local por ventanas con atención global en un esquema de bloques jerárquicos. La variante `nano_rw_256_sw_in1k` indica un tamaño "nano", resolución de 256 píxeles y entrenamiento con sliding window sobre ImageNet-1K. El checkpoint original proviene de `pytorch-image-models` (timm) de Hugging Face, según indica la propia model card al enlazar el repositorio de timm y el commit concreto del checkpoint.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset (más allá de ImageNet-1K), el uso de RLHF/DPO (no aplica a un clasificador de imágenes) ni innovaciones técnicas específicas del entrenamiento. La model card solo documenta la procedencia, la licencia y el resultado de la release check de Mobilint, que reporta una top-1 accuracy de 0,83062 sobre 50.000 muestras de validación de ImageNet con el protocolo `imagenet/imagenet-top1@1` y una retención del 99,9567 % respecto al modelo de referencia.

## Capacidades

- Clasificación de imágenes en las 1.000 categorías de ImageNet-1K.
- Inferencia sobre imágenes de 256 × 256 píxeles.
- Ejecución en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint (Aries-RB).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (es un modelo de visión sin componente de lenguaje).
- No dispone de modo "thinking", audio ni otras capacidades especiales.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo compilado en MXQ está pensado para ejecutarse en el acelerador Aries-RB de Mobilint, con un fichero de 54 MB que cabe en memoria reducida y permite clasificar imágenes localmente sin depender de la nube.
- Filtrado y etiquetado automático de imágenes en pipelines de datos: con una top-1 accuracy de 0,83 sobre ImageNet-1K, puede usarse para preetiquetar grandes volúmenes de imágenes antes de una revisión humana o de un entrenamiento posterior.
- Moderación de contenido visual básica: clasificar imágenes entrantes en categorías de ImageNet para detectar contenido no deseado en plataformas con requisitos de latencia baja.
- Sistemas de visión embebidos en robótica o IoT: al ser una variante "nano" con resolución 256 px, encaja en dispositivos con presupuesto computacional limitado que necesitan reconocimiento de objetos genérico.
- Benchmarking de aceleradores: el modelo sirve como referencia reproducible (release check 1.5.1, run `20261205T111608Z-9221c916`, toolchain `2ce0bc8a4676`) para validar el rendimiento de la toolchain de Mobilint frente al checkpoint original de timm.
- Investigación en compresión y despliegue: permite comparar la precisión del modelo compilado (retención del 99,9567 %) frente al checkpoint de timm para estudiar el impacto de la compilación y del formato MXQ en la exactitud.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1K (val, 50.000 muestras) | Top-1 accuracy | 0,83062 | Release check 1.5.1, run `20261205T111608Z-9221c916`, toolchain `2ce0bc8a4676` |
| Retención respecto al modelo de referencia | Top-1 accuracy | 99,9567 % | Calculado por Mobilint en la release check |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, ImageNet-Real, ObjectNet o throughput) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El fichero MXQ ocupa 54.271.111 bytes (aproximadamente 54 MB), por lo que el peso en memoria es reducido, pero no se especifica el consumo adicional de activaciones ni el runtime.
- GPU recomendadas: el modelo está compilado para el acelerador Aries-RB de Mobilint; no se indica compatibilidad con GPU convencionales (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible. Al estar en formato MXQ y depender del runtime de Mobilint, no se puede asumir ejecución directa en GPU de consumo sin conversión.
- Opciones de despliegue: runtime de Mobilint para Aries-RB (modos `single`, `multi`, `global4`, `global8`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/maxxvitv2_nano_rw_256_sw_in1k` | no disponible | Imagen 256 × 256 | Top-1 ImageNet 0,83062 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `timm/maxxvitv2_nano_rw_256.sw_in1k` (origen) | no disponible | Imagen 256 × 256 | No disponible en la información | Apache-2.0 | Hugging Face (checkpoint de referencia) |
| Otras variantes MaxViT v2 de timm | no disponible | Imagen 256 × 256 | No disponible en la información | Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de datos suficientes para comparar con alternativas de la misma categoría (por ejemplo, ConvNeXt nano, EfficientNet o ViT pequeños) en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al estar entrenado sobre ImageNet-1K, hereda los sesgos de etiquetado y de representación de ese dataset, aunque la model card no lo documenta explícitamente.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de distribución; la top-1 reportada es 0,83062, lo que implica un 16,9 % de errores top-1 en ImageNet.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); la entrada está fijada a 256 × 256 píxeles.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial. La model card advierte de que la licencia del código de timm (Apache-2.0) sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registraron términos del dataset en el onboarding.
- Caveat para producción: el formato MXQv7 y el runtime de Mobilint son propietarios; la ejecución está ligada al acelerador Aries-RB y a la toolchain de Mobilint (release 1.5.1, toolchain `2ce0bc8a4676`). La reproducibilidad del resultado de 0,83062 depende de esa toolchain concreta. El repositorio tiene 0 descargas y 0 likes, lo que indica una adopción nula en el momento de la consulta.
- El modelo no es un modelo de lenguaje: no debe evaluarse con criterios de contexto, idiomas o generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/maxxvitv2_nano_rw_256_sw_in1k
- Checkpoint original de timm: https://huggingface.co/timm/maxxvitv2_nano_rw_256.sw_in1k/blob/16bbc42150aeecc750385f9144d3a6d8f5f8f060/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxxvitv2_nano_rw_256_sw_in1k
