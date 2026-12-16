# mobilint/xception65p_ra3_in1k

## Resumen

`xception65p_ra3_in1k` es un modelo de clasificación de imágenes de tipo Xception (variante Xception65 con ajuste de hiperparámetros "p") publicado por Mobilint bajo el identificador `mobilint/xception65p_ra3_in1k`. No es un modelo entrenado desde cero por Mobilint: es una conversión y empaquetado del checkpoint original de `timm` (`xception65p.ra3_in1k`), entrenado sobre ImageNet-1k con la receta "RA3" (RandAugment de timm) y empaquetado en el formato propietario MXQv7 para su despliegue en el runtime `aries-rb` de Mobilint.

El modelo resuelve la tarea clásica de clasificación de imagen a 1.000 clases de ImageNet. Su relevancia es de infraestructura más que algorítmica: sirve como artefacto de referencia para validar el compilador y el runtime de Mobilint, con métricas de retención de precisión respecto al checkpoint original (99,80 % de retención de top-1) y modos de ejecución soportados (`single`, `multi`, `global4`, `global8`).

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB declarado por Hugging Face (el fichero MXQ real ocupa 45.327.286 bytes, unos 43,2 MiB). La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Xception (variante Xception65p, red convolucional con convoluciones separables en profundidad) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en formato MXQv7; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (modelo de visión; sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto `aries-rb/`, 45.327.286 bytes, SHA-256 `9102a9aef2d17c853942e5d4ea34431997f80e5e4f768e0efaf0a521dcf84b04`); el checkpoint upstream de timm está en formato PyTorch |

## Arquitectura y entrenamiento

La arquitectura es Xception, una red convolucional que sustituye las convoluciones estándar por convoluciones separables en profundidad (*depthwise separable convolutions*), lo que reduce el coste computacional manteniendo la capacidad representacional. La variante "65p" corresponde al modelo Xception65 de la familia timm con ajuste de hiperparámetros "p" (configuración de canales y profundidad de la red). El sufijo `ra3` indica que el entrenamiento se realizó con la receta RandAugment de timm, y `in1k` que el dataset de entrenamiento es ImageNet-1k (1.000 clases).

No se dispone de información sobre el número exacto de tokens de entrenamiento (no aplica, es visión), la composición detallada del dataset más allá de ImageNet-1k, ni si hubo etapas de ajuste fino adicionales. La model card no documenta innovaciones técnicas propias de Mobilint más allá del empaquetado en MXQv7 y la compilación con su toolchain (`2ce0bc8a4676`, release 1.5.1) para el runtime `aries-rb`, con modos de ejecución `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet.
- Inferencia en el runtime `aries-rb` de Mobilint con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (es un modelo puramente visual).
- No dispone de modo de razonamiento (*thinking*) ni de capacidades de audio.

## Casos de uso

- Validación de pipelines de compilación: el modelo se usa como caso de prueba de referencia para verificar que el toolchain de Mobilint produce artefactos MXQv7 con retención de precisión aceptable (99,80 % de top-1 respecto al original) antes de desplegar modelos propios en el runtime `aries-rb`.
- Clasificación de imágenes en dispositivos con acelerador Mobilint: al estar empaquetado en MXQv7 con modos `single`/`multi`/`global4`/`global8`, permite ajustar el equilibrio entre latencia y rendimiento según el hardware objetivo.
- Benchmarking de precisión en ImageNet: con top-1 de 0,82972 sobre las 50.000 muestras de validación, sirve como línea base reproducible para comparar cuantizaciones y compilaciones alternativas.
- Prototipado de clasificadores de imagen en entornos de investigación: al ser un checkpoint Apache-2.0 derivado de timm, se puede integrar en experimentos de visión por computador sin restricciones de licencia comercial.
- Filtrado y etiquetado automático de imágenes en pipelines de datos: el modelo puede preetiquetar imágenes con las 1.000 clases de ImageNet antes de un ajuste fino específico del dominio.
- Referencia de compatibilidad con timm: permite comparar el comportamiento del checkpoint original de timm frente a la versión compilada en MXQv7 para detectar regresiones numéricas en la conversión.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet, 50.000 muestras) | 0,82972 |
| Retencion de top-1 respecto al checkpoint original | 99,8003 % |
| Protocolo de evaluacion | `imagenet/imagenet-top1@1` |
| Release check | 1.5.1, run `20261205T111608Z-127e8078`, toolchain `2ce0bc8a4676` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 45.327.286 bytes (unos 43,2 MiB), por lo que el peso en memoria es reducido.
- GPU recomendadas: no disponible; el modelo está orientado al runtime `aries-rb` de Mobilint, no a GPUs de propósito general.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: runtime `aries-rb` de Mobilint con modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM y no aplican a este modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mobilint/xception65p_ra3_in1k` | Xception65p | no disponible | no aplica | 0,82972 | Apache-2.0 | Hugging Face (MXQv7) |
| `timm/xception65p.ra3_in1k` | Xception65p | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (PyTorch) |
| Otras variantes Xception de timm (p. ej. `xception71`) | Xception | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face |

La comparativa se limita al checkpoint upstream de timm, del que este modelo es una conversión. No se dispone de datos de benchmarks de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica imágenes en las 1.000 clases de ImageNet; no generaliza a clases fuera de ese conjunto sin ajuste fino.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución; no se documentan calibraciones ni umbrales de confianza.
- Sesgos conocidos: no se documentan análisis de sesgo; al entrenarse sobre ImageNet-1k hereda los sesgos de ese dataset.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de timm sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registró un análisis de términos del dataset de entrenamiento (ImageNet-1k), lo que puede ser relevante para uso comercial.
- El formato MXQv7 es propietario de Mobilint y requiere el runtime `aries-rb`; no es directamente cargable en frameworks estándar como PyTorch o ONNX Runtime sin conversión.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño declarado por Hugging Face (0,0 GB) no coincide con el tamaño real del artefacto (43,2 MiB), lo que sugiere que el empaquetado o la metadata pueden no estar completamente asentados.
- No se documenta soporte para GPUs de consumo ni para runtimes de propósito general, lo que limita su portabilidad fuera del ecosistema Mobilint.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/xception65p_ra3_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/xception65p.ra3_in1k/tree/54a09f46eaec261eff961f598e9410041f32cbbf
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/xception65p_ra3_in1k
