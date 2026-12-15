# mobilint/cs3sedarknet_x_c2ns_in1k

## Resumen

`cs3sedarknet_x_c2ns_in1k` es un modelo de clasificación de imágenes publicado por Mobilint en Hugging Face, derivado del checkpoint `cs3sedarknet_x.c2ns_in1k` de la librería `timm` (pytorch-image-models). Se trata de una red convolucional de la familia CSPNet/CS3SE-Darknet, entrenada sobre ImageNet-1k (1000 clases) y distribuida en formato MXQv7 para su ejecución en la plataforma Aries-RB de Mobilint.

El modelo no es un modelo generativo ni un LLM: es un clasificador de imagen puro con una única salida top-1. Su relevancia radica en que Mobilint publica el artefacto ya compilado y verificado (release check 1.5.1) con una precisión top-1 de 0,8217 sobre las 50 000 muestras de validación de ImageNet, lo que permite desplegarlo directamente en el runtime de la compañía sin recompilar desde PyTorch.

La licencia declarada es Apache-2.0, tanto para el código de `timm` como para la model card del checkpoint original. El repositorio ocupa 0,0 GB según Hugging Face y el artefacto MXQ pesa 39 438 195 bytes (aproximadamente 37,6 MiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de la familia CSPNet / CS3SE-Darknet (categoría declarada: `cspnet`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (artefacto propio de Mobilint); origen en PyTorch/timm |

## Arquitectura y entrenamiento

El modelo pertenece a la familia CSPNet (Cross Stage Partial Network) en su variante CS3SE-Darknet, una red convolucional con bloques de tipo Darknet, conexiones parciales entre etapas y módulos de atención de tipo Squeeze-and-Excitation (SE) combinados con el bloque CS3. El sufijo `_x` indica el escalado más grande de la familia en `timm`, y `c2ns_in1k` señala el protocolo de entrenamiento (configuración de aumento de datos y regularización de `timm`) sobre ImageNet-1k.

No se dispone de datos sobre el número de tokens o épocas, la composición exacta del dataset más allá de ImageNet-1k, ni sobre si se aplicó destilación, recorte de canales u otras técnicas de compresión. El artefacto se ha compilado con el esquema de inferencia `all` de la toolchain de Mobilint (hash `2ce0bc8a4676`) y admite cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`, orientados a distintos niveles de paralelismo o agregación en el acelerador Aries-RB.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k con una única etiqueta top-1.
- Inferencia sobre el runtime Aries-RB de Mobilint en los modos `single`, `multi`, `global4` y `global8`.
- Ejecución compilada en formato MXQv7, sin necesidad de reconvertir desde PyTorch.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde (edge): el artefacto MXQ de 37,6 MiB se puede cargar en el runtime Aries-RB para etiquetar fotogramas o imágenes en dispositivos con acelerador dedicado, sin dependencia de PyTorch en producción.
- Filtrado previo en pipelines de visión: usar la salida top-1 como etapa de criba (por ejemplo, descartar imágenes que no pertenezcan a una clase de interés) antes de pasar a un modelo más costoso.
- Etiquetado automático de datasets: generar pseudo-etiquetas ImageNet-1k sobre grandes volúmenes de imágenes para preentrenar o aumentar datasets propios.
- Monitorización de contenido en servidores: clasificar imágenes subidas por usuarios en categorías genéricas de ImageNet como primera capa de moderación.
- Benchmarking de hardware: el modelo sirve como referencia reproducible (top-1 0,8217 sobre 50 000 muestras) para medir latencia y throughput de un acelerador Aries-RB o comparar modos `single`/`multi`/`global4`/`global8`.
- Investigación en eficiencia de CNN: punto de partida para estudiar el impacto de la compilación MXQ frente al checkpoint original de `timm` (retención de precisión declarada: 99,41 %).
- Clasificación en entornos con requisitos de licencia permisiva: al ser Apache-2.0, se puede integrar en productos comerciales sin obligaciones copyleft.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,8217 | `imagenet/val/all-50000` | 50 000 |
| ImageNet-1k | Retencion de top-1 tras compilacion | 99,4144 % | `imagenet/val/all-50000` | 50 000 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQ pesa 39 438 195 bytes (unos 37,6 MiB), por lo que el peso en memoria es reducido, pero no se especifica el consumo real del runtime.
- GPU recomendadas: el modelo está compilado para la plataforma Aries-RB de Mobilint; no se indica compatibilidad con GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: no disponible; el formato MXQv7 es específico de Mobilint y no se documenta soporte en CUDA genérico.
- Opciones de despliegue: runtime de Mobilint (Aries-RB) con los modos `single`, `multi`, `global4` y `global8`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/cs3sedarknet_x_c2ns_in1k` | no disponible | no aplica | 0,8217 | apache-2.0 | Hugging Face (formato MXQv7) |
| `timm/cs3sedarknet_x.c2ns_in1k` (origen) | no disponible | no aplica | no disponible en la informacion proporcionada | apache-2.0 | Hugging Face (checkpoint PyTorch) |
| Otras variantes CS3SE-Darknet de `timm` | no disponible | no aplica | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría (por ejemplo, otras CNN de `timm` como ResNet o EfficientNet) más allá de la referencia al checkpoint original.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imagen: no genera texto ni responde instrucciones; cualquier uso fuera de esa tarea no está soportado.
- Riesgo de sesgo heredado de ImageNet-1k: las 1000 clases y la distribución del dataset condicionan los errores del modelo en dominios fuera de distribución.
- Riesgo de alucinación en el sentido de falsos positivos: como todo clasificador top-1, siempre asigna una de las 1000 etiquetas aunque la imagen no pertenezca a ninguna.
- La precisión declarada (0,8217) corresponde al artefacto compilado en el release check 1.5.1; no se documenta el rendimiento del checkpoint original de `timm` en esta ficha.
- Dependencia del runtime Aries-RB: el formato MXQv7 no es portable a otros frameworks sin herramientas de conversión de Mobilint.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; el autor advierte que la publicación no concede derechos adicionales sobre el código de `timm`.
- No se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) durante el onboarding, lo que puede afectar a usos comerciales que requieran revisar las condiciones de ImageNet.
- No hay información sobre latencia, throughput ni consumo energético, por lo que no se puede evaluar su idoneidad en tiempo real sin medirlo en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/cs3sedarknet_x_c2ns_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/cs3sedarknet_x.c2ns_in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/cs3sedarknet_x_c2ns_in1k
- Licencia de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
