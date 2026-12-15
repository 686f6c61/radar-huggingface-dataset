# cutedragon0925/radiant-cxr-v1

## Resumen

Radiant-cxr-v1 es un conjunto de pesos publicado por el usuario cutedragon0925 en Hugging Face, desarrollado como solución de pre-detección de patologías en radiografías de tórax para el equipo RADiant del testnet de Bittensor (netuid 706). El modelo recibe una radiografía de tórax y devuelve cuatro probabilidades independientes: tuberculosis, silicosis, neumonía y fibrosis. Está pensado exclusivamente para investigación y competición, y el propio autor advierte de que no es un dispositivo médico.

Técnicamente no es un modelo entrenado desde cero: reutiliza el backbone DenseNet-121 de torchxrayvision (`densenet121-res224-all`, Apache-2.0) convertido a safetensors, y añade cabezas logísticas ligeras sobre características pooled de 1024 dimensiones combinadas con los 18 logits de patologías del backbone. El repositorio contiene 7.049.682 parámetros totales y ocupa 0,0 GB, lo que confirma que se trata de un artefacto muy compacto orientado a inferencia rápida. El contexto y los idiomas no son aplicables, ya que la entrada es una imagen y la salida son probabilidades.

Su relevancia es acotada: sirve como referencia reproducible de una solución de clasificación multi-etiqueta sobre radiografías con datos públicos (Shenzhen, Montgomery y NIH ChestX-ray14), y como ejemplo de integración de un backbone preentrenado con cabezas calibradas para umbrales F2. No aporta un modelo fundacional nuevo ni pesos de un transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (backbone de torchxrayvision) + cabezas logísticas por etiqueta |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; salida numérica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` y `heads.safetensors`) |

## Arquitectura y entrenamiento

El modelo combina un backbone convolucional DenseNet-121 preentrenado en torchxrayvision (`densenet121-res224-all`) con cabezas logísticas independientes, una por etiqueta. Cada cabeza opera sobre un vector de entrada formado por las características pooled de 1024 dimensiones del backbone concatenadas con los 18 logits de patologías que produce torchxrayvision. Las características se estandarizan con `mu` y `sd` almacenados en `heads.safetensors`, y cada sesgo se desplaza para que la probabilidad 0,5 coincida con el umbral óptimo en F2 calculado out-of-fold. En la versión v1.1 los pesos y sesgos se dividen por una temperatura de 2,5 para reducir la saturación tras el redondeo a tres decimales, sin alterar el ranking ni las decisiones.

Los datos de entrenamiento son públicos: los conjuntos de tuberculosis de Shenzhen y Montgomery County (Jaeger et al., 2014) y NIH ChestX-ray14 (Wang et al., 2017) a 320 px. No se usaron imágenes de silicosis; esa salida es una combinación fija de las salidas Fibrosis, Nodule y Mass del backbone. El preprocesado aplica una ventana por percentiles 0,5/99,5 por imagen y redimensiona a 224 px. La versión v2 (mencionada en la model card) sustituye la cabeza de tuberculosis por una mezcla de una cabeza sobre logits de patología y otra sobre características completas, entrenada solo con Shenzhen y Montgomery.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en cuatro patologías: tuberculosis, silicosis, neumonía y fibrosis.
- Salida de probabilidades independientes por etiqueta, calibradas para umbral F2 en 0,5.
- Preprocesado integrado por ventana de percentiles 0,5/99,5 y entrada fija de 224 px.
- Extracción de características de 1024 dimensiones y 18 logits de patología reutilizables para cabezas adicionales.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de entrada de audio o vídeo.

## Casos de uso

- Investigación en cribado de tuberculosis: el modelo permite reproducir experimentos de clasificación binaria sobre los conjuntos Shenzhen y Montgomery con un AUROC reportado de 0,886 en validación leave-one-hospital-out, útil para comparar metodologías de preprocesado.
- Evaluación de pipelines de clasificación multi-etiqueta: sirve como baseline ligero (7 M de parámetros) frente a modelos más grandes en tareas de radiografía de tórax, con la ventaja de ejecutarse en CPU.
- Competiciones en Bittensor (netuid 706): los pesos están publicados específicamente como solución de minero para el testnet RADiant, por lo que pueden cargarse directamente en el nodo de inferencia del minero.
- Prototipado de cabezas adicionales: al exponer características de 1024 dimensiones y 18 logits, se puede entrenar una cabeza logística nueva sobre un subconjunto etiquetado sin tocar el backbone.
- Docencia y reproducción académica: el repositorio documenta datos, preprocesado y calibración de umbrales, lo que facilita replicar el experimento en un curso de visión por computador médica.
- Auditoría de calibración: la temperatura de 2,5 y el desplazamiento de sesgos permiten estudiar el efecto de la calibración en métricas F2 sin reentrenar el modelo.

## Benchmarks y rendimiento

Resultados de validación publicados por el autor (no son puntuaciones oficiales de RADiant):

| Etiqueta | Validación | AUROC | F2 a 0,5 |
|---|---|---|---|
| Tuberculosis | leave-one-hospital-out (Montgomery 0,912; Shenzhen 0,860) | 0,886 | 0,815 |
| Neumonía | NIH, 5-fold agrupado por paciente | 0,756 | 0,512 |
| Fibrosis | NIH, 5-fold agrupado por paciente | 0,781 | 0,582 |
| Silicosis | sin datos etiquetados; cabeza proxy fija | n/a | n/a |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para 7 M de parámetros más el backbone DenseNet-121; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU; funciona en CPU. Cualquier RTX 3060 o superior ofrece latencia muy baja por imagen.
- Cabe en GPU consumer: sí, en todas las RTX y en GPUs integradas.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| radiant-cxr-v1 | 7,05 M | imagen 224 px | AUROC TB 0,886; neumonía 0,756; fibrosis 0,781 | Apache-2.0 | Hugging Face |
| torchxrayvision `densenet121-res224-all` | ~7 M (DenseNet-121) | imagen 224 px | 18 patologías; referencia del backbone | Apache-2.0 | GitHub / PyTorch Hub |
| CheXNet (DenseNet-121, Stanford) | ~7 M | imagen 224 px | 14 patologías NIH; pesos no oficiales | no disponible | no disponible |

## Limitaciones y advertencias

- No es un dispositivo médico: el autor indica explícitamente que es para investigación y competición.
- La cabeza de silicosis no se entrenó con imágenes etiquetadas; su salida es una combinación fija de Fibrosis, Nodule y Mass y no debe interpretarse como detección real.
- El rendimiento en neumonía (AUROC 0,756, F2 0,512) es moderado y depende del umbral; el umbral 0,5 está calibrado para F2, no para sensibilidad clínica.
- Riesgo de sesgo por los conjuntos de entrenamiento (Shenzhen, Montgomery, NIH), con distribuciones demográficas y de equipos limitadas.
- La validación de tuberculosis es leave-one-hospital-out, pero la de neumonía y fibrosis es 5-fold agrupado por paciente dentro de NIH; no hay validación externa multi-centro para esas etiquetas.
- La temperatura de 2,5 altera la escala de las probabilidades; no deben usarse como probabilidades calibradas en sentido estricto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el aviso del autor limita el uso a investigación y competición.
- No hay información sobre cuantización ni sobre despliegue en entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/cutedragon0925/radiant-cxr-v1
- torchxrayvision (backbone y licencia): https://github.com/mlmed/torchxrayvision
- Conjuntos Shenzhen y Montgomery (Jaeger et al., 2014): no disponible en la información proporcionada
- NIH ChestX-ray14 (Wang et al., 2017): no disponible en la información proporcionada
