# chenjiashuo/T2exture-Stereo-L

## Resumen

T²exture Stereo-L es un método de investigación para la interpolación de textura térmica en vídeo estéreo de onda larga (LWIR, *long-wave infrared*), desarrollado por Jiashuo Chen, Cheng Dai, Yanan Hu y Fanglin Bao (los dos primeros con contribución igualitaria). El modelo estima texturas térmicas intermedias a partir de mediciones activas dispersas (dos anclas que delimitan el intervalo temporal) y observaciones pasivas (imágenes térmicas adquiridas entre ambas anclas). La propuesta se enmarca en el campo de la imagen térmica y la interpolación de fotogramas de vídeo, con un preprint asociado en arXiv (2608.02192).

El repositorio de Hugging Face es únicamente descriptivo: **no incluye checkpoints ni código de inferencia**. La implementación monocular original sí está publicada en el repositorio de código del autor, y el benchmark estéreo se distribuye como dataset independiente. La salida del modelo son nueve estimaciones intermedias de textura por vista a resolución 640 × 480 píxeles, que representan textura térmica relativa y no temperatura absoluta.

Su relevancia radica en el problema que aborda: reconstruir la evolución de la textura térmica entre dos capturas activas usando únicamente observaciones pasivas intermedias, lo que reduce la necesidad de mediciones activas costosas en aplicaciones de visión térmica. Al no publicarse pesos, su uso práctico queda limitado a la reproducción del método a partir del código y del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el método se construye sobre AMT, Li et al., CVPR 2023; arquitectura concreta de Stereo-L no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de imagen térmica) |
| Licencia | No disponible |
| Formato de pesos | No disponible (los checkpoints no están incluidos en el repositorio) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de Stereo-L, salvo que se construye sobre AMT (Li et al., CVPR 2023), un método de interpolación de fotogramas de vídeo. El planteamiento del modelo es estéreo: procesa dos vistas y produce nueve estimaciones intermedias de textura por vista a 640 × 480 píxeles. La entrada combina dos anclas (imágenes de textura condicionadas por la fuente en los extremos del intervalo) y observaciones pasivas (imágenes térmicas captadas entre las mediciones activas), que describen cómo cambia la escena entre anclas.

No se proporcionan datos sobre el número de tokens o muestras de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (poco habituales en este tipo de modelos de visión). Tampoco se describen innovaciones técnicas concretas más allá del esquema de anclas activas más observaciones pasivas. La evaluación se realiza sobre un benchmark simulado con texturas de referencia para ambas vistas y sobre un estudio indoor controlado con observaciones emparejadas de seis objetos, midiendo entropía, desviación estándar y suma de correlaciones de diferencias.

## Capacidades

- Estimación de textura térmica intermedia en vídeo estéreo LWIR a partir de anclas activas y observaciones pasivas.
- Generación de nueve estimaciones intermedias por vista a 640 × 480 píxeles.
- Procesamiento de dos vistas (estéreo) de forma conjunta.
- Interpolación temporal de textura térmica condicionada por la fuente.
- Evaluación cuantitativa mediante métricas de entropía, desviación estándar y suma de correlaciones de diferencias.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo (no aplican a este tipo de modelo).

## Casos de uso

- **Visión térmica de bajo coste en inspección industrial**: el modelo permitiría reconstruir la evolución de la textura térmica entre dos capturas activas usando solo observaciones pasivas intermedias, reduciendo el número de mediciones activas necesarias en líneas de producción.
- **Vigilancia y monitorización con cámaras LWIR**: en escenarios donde las cámaras térmicas captan a baja cadencia, Stereo-L podría interpolar la textura térmica entre fotogramas activos para obtener una secuencia más densa a 640 × 480.
- **Investigación en percepción térmica estéreo**: el benchmark simulado y el estudio indoor con seis objetos permiten reproducir y comparar métodos de interpolación de textura térmica en condiciones controladas.
- **Robótica con sensores térmicos estéreo**: la salida estéreo por vista facilitaría la estimación de cambios de textura térmica en escenas dinámicas, siempre que se asuma que la salida es textura relativa y no temperatura absoluta.
- **Prototipado académico de métodos de interpolación**: al estar construido sobre AMT y publicarse el código monocular y el evaluador independiente, sirve como base para experimentar con variantes estéreo en investigación.
- **Evaluación reproducible de benchmarks térmicos**: el evaluador independiente del repositorio de código calcula las tres métricas reportadas a partir de predicciones guardadas y anclas de textura, lo que permite validar resultados de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un benchmark simulado y un estudio indoor controlado con seis objetos, y describe las tres métricas empleadas (entropía, desviación estándar y suma de correlaciones de diferencias), pero no incluye valores numéricos de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican pesos ni código de inferencia de Stereo-L).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible para Stereo-L; la implementación monocular original está en el repositorio de código del autor (PyTorch).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| T²exture Stereo-L | Interpolación de textura térmica estéreo LWIR | No disponible | No aplica | Sin cifras publicadas | No disponible | Solo descripción y benchmark; sin checkpoints |
| AMT (Li et al., CVPR 2023) | Interpolación de fotogramas de vídeo (base de Stereo-L) | No disponible | No aplica | No disponible en esta ficha | No disponible | Código público en GitHub |
| T²exture monocular (implementación original) | Interpolación de textura térmica monocular | No disponible | No aplica | No disponible en esta ficha | No disponible | Código público en GitHub |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- **Sin checkpoints ni código de inferencia**: el repositorio de Hugging Face solo contiene descripción y referencias de evaluación; no es posible ejecutar Stereo-L directamente desde él.
- **Salida relativa**: el resultado representa textura térmica relativa y es inadecuado para medir temperatura absoluta.
- **Sensibilidad a condiciones de escena**: el rendimiento puede variar con la iluminación, la respuesta de la superficie y el movimiento de la escena.
- **Licencia no especificada**: no se indica licencia, por lo que el uso comercial queda sin marco claro.
- **Ausencia de métricas numéricas**: no se publican valores de benchmarks que permitan evaluar el rendimiento de forma objetiva.
- **Alcance de investigación**: se trata de un preprint (arXiv:2608.02192) con contribución igualitaria de dos autores, sin pipeline de Hugging Face ni idiomas declarados.
- **Dependencia de anclas activas**: el método requiere dos mediciones activas que delimiten el intervalo, lo que condiciona su aplicabilidad en escenarios sin acceso a capturas activas.

## Enlaces

- Hugging Face: https://huggingface.co/chenjiashuo/T2exture-Stereo-L
- Preprint (arXiv): https://arxiv.org/abs/2608.02192
- Código (implementación monocular y evaluador): https://github.com/dccc2025/T2exture
- Benchmark estéreo (dataset): https://huggingface.co/datasets/chenjiashuo/T2exture-Stereo
- Repositorio AMT (trabajo relacionado): https://github.com/MCG-NKU/AMT
- Dataset overview y ejemplos: https://github.com/JiashuoCHEN/TT-dataset
