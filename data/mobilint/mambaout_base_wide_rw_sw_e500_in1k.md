# mobilint/mambaout_base_wide_rw_sw_e500_in1k

## Resumen

`mambaout_base_wide_rw_sw_e500_in1k` es un modelo de clasificación de imágenes publicado por Mobilint en Hugging Face, derivado del checkpoint `timm/mambaout_base_wide_rw.sw_e500_in1k` del repositorio `pytorch-image-models` (timm). Se trata de una conversión del modelo original a formato MXQ (MXQv7) para su ejecución en el runtime `aries-rb` de Mobilint, empaquetado como un único fichero de 101.093.137 bytes (SHA-256 `4077e98a8b2d0aaac0264d80ed45612c2c00ffa9ba4a08863e15634e94b30bea`).

El modelo pertenece a la familia MambaOut, una arquitectura de visión basada en bloques tipo Mamba sin el componente de estado recurrente (SSM) en las etapas finales, diseñada para clasificación de imágenes sobre ImageNet-1k. La variante `base_wide` corresponde a la configuración de mayor anchura dentro de la familia base, y el sufijo `rw_sw_e500_in1k` indica pesos entrenados con receta RW/SW durante 500 épocas sobre ImageNet-1k.

Su relevancia es acotada: no es un modelo de propósito general ni un modelo de lenguaje, sino un artefacto de despliegue para inferencia de clasificación de imágenes en el ecosistema de aceleradores de Mobilint. La model card reporta una precisión top-1 de 0,84884 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,91 % respecto al checkpoint de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MambaOut (familia de visión derivada de Mamba, variante `base_wide`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imágenes, sin contexto textual) |
| Tipos de cuantizacion | no disponible (formato MXQv7; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (fichero único de 101.093.137 bytes); checkpoint original en timm |

## Arquitectura y entrenamiento

La arquitectura MambaOut es una familia de redes de visión que adapta los bloques de Mamba (selective state space models) al dominio de la clasificación de imágenes, eliminando en las etapas finales el módulo SSM y sustituyéndolo por bloques de atención o convolución según la variante. El sufijo `rw_sw` de la nomenclatura timm indica la receta de entrenamiento aplicada (random width / stochastic width, según la convención de la familia), y `e500_in1k` indica 500 épocas de entrenamiento sobre ImageNet-1k.

No se dispone en la información proporcionada de detalles sobre el número exacto de parámetros, la composición del dataset de entrenamiento más allá de ImageNet-1k, ni si se aplicaron técnicas de destilación, aumento de datos específicas o ajuste fino posterior. El checkpoint publicado por Mobilint es una conversión del checkpoint original de timm a MXQv7 para el runtime `aries-rb`, con verificación de release 1.5.1 (run `20261205T111608Z-a29f11a1`, toolchain `2ce0bc8a4676`).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia en modo `single`, `multi`, `global4` y `global8` sobre el runtime `aries-rb` de Mobilint.
- Ejecución en formato MXQv7, orientado a aceleradores de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores Mobilint: el modelo se carga en el runtime `aries-rb` y se ejecuta en modo `single` o `multi` para clasificar lotes de imágenes en 1.000 clases de ImageNet, aprovechando el formato MXQv7 optimizado para el hardware.
- Filtrado previo en pipelines de visión: usar la salida top-1 como etapa de cribado para descartar imágenes irrelevantes antes de pasar a modelos más costosos (detección, segmentación o modelos generativos).
- Etiquetado automático de datasets: clasificar grandes volúmenes de imágenes con la precisión top-1 reportada (0,84884) para preetiquetar conjuntos de datos y reducir el trabajo manual de anotación.
- Benchmarking de hardware: emplear el modelo como carga de referencia para medir throughput y latencia del runtime `aries-rb` en los modos `single`, `multi`, `global4` y `global8`.
- Validación de conversiones MXQ: comparar la precisión del artefacto MXQv7 (0,84884 top-1) frente al checkpoint original de timm para verificar que la conversión conserva la retención declarada del 99,91 %.
- Investigación en arquitecturas de visión: reproducir la evaluación sobre ImageNet-1k con las identidades de datos declaradas (`annotation_sha256` y `sample_list_sha256`) para comparar la familia MambaOut con alternativas ViT o CNN.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,84884 | `imagenet/val/all-50000` | 50.000 |
| ImageNet-1k | retencion top-1 vs. checkpoint original | 99,9058 % | `imagenet/val/all-50000` | 50.000 |

Protocolo declarado: `imagenet/imagenet-top1@1`. Release check 1.5.1, run `20261205T111608Z-a29f11a1`, toolchain `2ce0bc8a4676`. No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, throughput, latencia o precisión en otros datasets).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El fichero de pesos MXQv7 ocupa 101.093.137 bytes (aproximadamente 96,4 MiB), por lo que el peso en memoria es reducido; la VRAM total depende del runtime y del modo de ejecución (`single`, `multi`, `global4`, `global8`).
- GPU recomendadas: no disponible. El modelo está empaquetado para el runtime `aries-rb` de Mobilint, orientado a sus aceleradores; no se documenta compatibilidad con GPU convencionales.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: runtime `aries-rb` de Mobilint en formato MXQv7. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de clasificación de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/mambaout_base_wide_rw_sw_e500_in1k` | no disponible | no aplica (visión) | top-1 0,84884 en ImageNet-1k | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/mambaout_base_wide_rw.sw_e500_in1k` | no disponible | no aplica (visión) | checkpoint de referencia (retención 99,91 %) | Apache-2.0 | Hugging Face, formato timm |
| Otras variantes MambaOut de timm | no disponible | no aplica (visión) | no disponible | Apache-2.0 | Hugging Face, formato timm |

No se dispone en la información proporcionada de datos de parámetros ni de rendimiento de las alternativas para una comparativa cuantitativa completa.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en 1.000 clases de ImageNet-1k; no generaliza a otras tareas ni a vocabularios abiertos.
- No dispone de capacidades de lenguaje, razonamiento, generación ni agentes.
- La precisión reportada (0,84884 top-1) corresponde a ImageNet-1k; el rendimiento en dominios fuera de distribución no está documentado.
- Riesgo de sesgo heredado del dataset ImageNet-1k y de la receta de entrenamiento original de timm; no se documentan análisis de sesgo.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificación errónea en clases ambiguas o imágenes fuera de distribución.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación de avisos; la model card indica que la publicación no otorga derechos adicionales sobre la licencia upstream de timm.
- El artefacto está empaquetado para el runtime `aries-rb` de Mobilint en formato MXQv7; su uso fuera de ese ecosistema requiere conversión desde el checkpoint original de timm.
- No se registraron términos de dataset en el onboarding; el entrenamiento se declara sobre ImageNet-1k según la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria nula.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mambaout_base_wide_rw_sw_e500_in1k
- Checkpoint original en timm: https://huggingface.co/timm/mambaout_base_wide_rw.sw_e500_in1k/tree/a3e1da014362d3e4284af88f2583e19c6dc41edd
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mambaout_base_wide_rw_sw_e500_in1k
