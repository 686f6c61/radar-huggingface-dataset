# fastforks/focalnet-base-srf-ms-in1k-fp16

## Resumen

`fastforks/focalnet-base-srf-ms-in1k-fp16` es una conversión a precisión mixta (FP16) del checkpoint `timm/focalnet_base_srf.ms_in1k`, un modelo de visión por computador de la familia FocalNet desarrollada por Microsoft Research. No es un modelo de lenguaje ni un modelo generativo: es un backbone de clasificación de imágenes preentrenado en ImageNet-1k y publicado originalmente en la librería `timm`. La conversión la realiza el proyecto FastForks sin reentrenamiento, manteniendo en FP32 los vectores y los tensores sensibles a la precisión.

El interés práctico de esta ficha es acotado: se trata de una copia optimizada para inferencia en FP16 sobre CUDA, que reduce el tamaño del checkpoint de 352,64 MB a 176,67 MB (aproximadamente la mitad) con salidas idénticas verificadas frente al original en una RTX 5060 Ti. Es relevante únicamente para quienes despliegan el backbone FocalNet-SRF en pipelines de visión con `timm` y quieren ahorrar ancho de banda de descarga y almacenamiento sin cambiar el comportamiento numérico del modelo.

La arquitectura subyacente es FocalNet (Focal Modulation Network), una red neuronal convolucional/transformer híbrida que sustituye la autoatención por modulación focal. El modelo base tiene aproximadamente 89,8 millones de parámetros y está entrenado para clasificación de imágenes en 1.000 clases de ImageNet-1k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FocalNet (Focal Modulation Network), variante `base_srf` con modulación focal por suma de regiones (SRF) |
| Parametros totales | Aproximadamente 89,8 M (modelo base `focalnet_base_srf` de `timm`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen, típicamente 224x224 píxeles) |
| Tipos de cuantizacion | FP16 (precisión mixta: pesos en FP16, vectores y tensores sensibles en FP32); el checkpoint original está en FP32 |
| Idiomas soportados | No aplica (modelo de visión, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del checkpoint | 176,67 MB (FP16) frente a 352,64 MB del original FP32 |
| Modelo base | `timm/focalnet_base_srf.ms_in1k` |
| Libreria | `fastforks` (conversión); el modelo original usa `timm` |
| Fecha de conversion | 2026-12-17 |

## Arquitectura y entrenamiento

FocalNet, presentada por Microsoft Research en el artículo "Focal Modulation Networks" (Yang et al., 2022), es una arquitectura de visión que reemplaza los mecanismos de autoatención de los Vision Transformers por modulación focal. En lugar de calcular matrices de atención densas entre todos los tokens, agrega el contexto espacial mediante una modulación jerárquica: primero agrega información local con convoluciones, después agrega contexto de mayor alcance con operaciones de pooling y finalmente modula las características con una puerta dependiente del contexto. La variante `srf` (sum-reduction focal) usa una estrategia de reducción por suma en la etapa de agregación focal.

El checkpoint `focalnet_base_srf.ms_in1k` está preentrenado y ajustado para clasificación de imágenes en ImageNet-1k (1.000 clases, resolución de entrada estándar de 224x224). La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO, que en cualquier caso no aplican a un modelo discriminativo de visión. La conversión realizada por FastForks no implica reentrenamiento: es una transformación de precisión de los pesos.

La innovación técnica de esta ficha concreta es la conversión a FP16 con preservación selectiva de precisión: los vectores y los tensores identificados como sensibles a la precisión permanecen en FP32, mientras que el resto de pesos se almacenan en FP16. El autor reporta que, en una RTX 5060 Ti, el checkpoint original cargado en CUDA FP16 y esta copia producen tensores de salida idénticos y las mismas salidas doradas en los modos "portable" (404 tensores, 1 llamada dorada) y "kernels" (558 tensores, 2 llamadas doradas).

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (predicción de etiqueta y probabilidades por clase).
- Extracción de características visuales: el backbone puede usarse como extractor de embeddings para tareas aguas abajo (detección, segmentación, recuperación, clasificación con fine-tuning).
- Inferencia en precisión mixta FP16 sobre CUDA con salidas equivalentes al checkpoint FP32 original.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa: es un modelo discriminativo de visión.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de procesamiento de lenguaje.
- No dispone de modo "thinking", audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes en 1.000 categorías de ImageNet con un backbone de ~90 M de parámetros, adecuado para servir como clasificador base o como punto de partida para fine-tuning en dominios específicos.
- Extracción de embeddings para búsqueda visual: las características del backbone pueden alimentar un índice vectorial para recuperación de imágenes por similitud, aprovechando el menor tamaño del checkpoint FP16 para despliegues con almacenamiento limitado.
- Fine-tuning en tareas de visión específicas: al ser un backbone `timm`, puede inicializarse con estos pesos y ajustarse para clasificación médica, industrial o de satélite, con la ventaja de partir de un checkpoint preentrenado en ImageNet-1k.
- Despliegue en entornos con restricciones de ancho de banda: la reducción de 352,64 MB a 176,67 MB facilita la distribución del modelo en contenedores, nodos edge o pipelines de CI que descargan checkpoints con frecuencia.
- Inferencia en GPU de consumo: con ~90 M de parámetros en FP16, el modelo cabe holgadamente en GPUs de consumo (por ejemplo, RTX 5060 Ti, donde el autor validó la conversión) para tareas de clasificación en tiempo real.
- Componente de pipelines de visión más amplios: puede integrarse como cabezal de clasificación o extractor de características en sistemas de análisis de imagen, control de calidad o moderación de contenido, siempre que la tarea se alinee con las clases de ImageNet o se ajuste con fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validación de equivalencia numérica entre el checkpoint original y la copia FP16 (tensores y llamadas doradas idénticos en RTX 5060 Ti), sin métricas de precisión como top-1 o top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP16 ocupa 176,67 MB en disco; en memoria, con activaciones y overhead de runtime, el consumo es del orden de unos pocos cientos de MB para lotes pequeños, aunque no se proporciona una cifra exacta.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; el autor validó en una RTX 5060 Ti. No se especifican requisitos mínimos ni GPU de datacenter.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del modelo (~90 M de parámetros).
- Opciones de despliegue: el modelo original está pensado para `timm`; esta copia se distribuye bajo la librería `fastforks` y está orientada a inferencia CUDA FP16. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión discriminativo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/focalnet-base-srf-ms-in1k-fp16` | ~89,8 M | Imagen 224x224 | Sin métricas publicadas en la ficha; equivalencia numérica con el original | MIT | Hugging Face (fastforks) |
| `timm/focalnet_base_srf.ms_in1k` | ~89,8 M | Imagen 224x224 | Checkpoint original FP32 de referencia | MIT | Hugging Face (timm) |
| Otros backbones de visión de tamaño similar (p. ej. ConvNeXt-Base, Swin-Base) | ~88-89 M | Imagen 224x224 | No disponible en la información proporcionada | MIT / Apache-2.0 según modelo | Hugging Face / timm |

La comparativa se limita al modelo original y a backbones de tamaño equivalente; no se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado en ImageNet-1k, hereda los sesgos de ese dataset en cuanto a representación de clases y dominios visuales; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada es una imagen de tamaño fijo (típicamente 224x224) y la salida se restringe a las 1.000 clases de ImageNet-1k.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; el aviso de copyright del editor original (Microsoft) se incluye en el archivo LICENSE.
- Caveats para producción: la copia FP16 está pensada para inferencia CUDA FP16; para precisión completa debe usarse el checkpoint original. La validación de equivalencia se realizó en una única GPU (RTX 5060 Ti) y en dos modos concretos, por lo que no hay garantía documentada en otras configuraciones. El repositorio tiene 0 descargas y 0 likes, y no se ha publicado pipeline ni idiomas, lo que indica que es una conversión reciente y poco validada por la comunidad.
- El modelo no es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento ni capacidades conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/focalnet-base-srf-ms-in1k-fp16
- Modelo base en `timm`: https://huggingface.co/timm/focalnet_base_srf.ms_in1k
- README del modelo base: https://huggingface.co/timm/focalnet_base_srf.ms_in1k/blob/87411d9055c700232cad58ced841b2fa9f1314b9/README.md
- Checkpoint original: https://huggingface.co/timm/focalnet_base_srf.ms_in1k/resolve/87411d9055c700232cad58ced841b2fa9f1314b9/model.safetensors
- Licencia original (Microsoft FocalNet): https://raw.githubusercontent.com/microsoft/FocalNet/e8514bdcfe1eb6e7e110403e9f2972c67dfed1c3/LICENSE
- Herramientas de conversión FastForks: https://github.com/kleinicke/fastforks/tree/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools
