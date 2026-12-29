# cyttic/exp45-vit-pinkas-ft-k3p-p3-high

## Resumen

`exp45-vit-pinkas-ft-k3p-p3-high` es un modelo de reconocimiento óptico de caracteres sobre texto manuscrito histórico (CTR, *connected text recognition* o *handwritten text recognition*), desarrollado por el usuario `cyttic` y publicado en Hugging Face bajo licencia MIT. Se trata de un ajuste fino (*finetune*) de un modelo previo, `cyttic/exp45-vit-pinkas-pre-k3p-p3`, consistente en una arquitectura ViT para lectura CTC sobre líneas manuscritas del corpus Pinkas.

El modelo resuelve la transcripción automática de líneas manuscritas del corpus Pinkas (registros históricos de las comunidades judías centroeuropeas, compilados por Rabaev, Kurar Barakat y El-Sana en el conjunto de datos publicados en Zenodo en 2019). El run concreto, designado `ft_k3p_P3_high_s42`, emplea semilla 42 y 83 líneas reales de 3 páginas de adaptación del dominio Pinkas, con aumento de datos activado en tiempo de entrenamiento.

Es relevante porque aborda un problema de nicho con muy pocos ejemplos de adaptación (83 líneas), empleando un esquema de fine-tuning sobre arquitectura ViT con decodificación CTC y consiguiendo un CER del 21,70 % y un WER del 64,57 % en el conjunto de desarrollo de 3 páginas y 108 líneas. Los resultados alcanzados, aunque modestos en valor absoluto, documentan la viabilidad de la adaptación de dominio con supervisiones mínimas en corpus manuscritos históricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabecera de decodificación CTC para lectura de líneas manuscritas |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles en la metadata del Hub; el dominio es texto histórico en hebreo/ídish/alenán (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura basada en Vision Transformer (ViT) adaptada a lectura de texto manuscrito de líneas completas, con una cabeza de salida CTC (*Connectionist Temporal Classification*) que permite alineación implícita entre la imagen de la línea y la secuencia de caracteres, evitando la necesidad de segmentación previa a nivel de carácter. La arquitectura procede de un modelo base previo, `cyttic/exp45-vit-pinkas-pre-k3p-p3`, sobre el que se aplica un ajuste fino.

El proceso de adaptación se ejecuta con la semilla 42 y un conjunto de solo 83 líneas reales del dominio Pinkas procedentes de 3 páginas. Durante el entrenamiento se aplica aumento de datos a través del módulo `exp42_pinkas/pinkas_augment.py`. No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset base ni el uso de técnicas de alineación por refuerzo (RLHF/DPO, que no son habituales en OCR). Tampoco se especifica si la decodificación es greedy o con beam search; en la evaluación sobre el conjunto de desarrollo, la model card menciona explícitamente que la decodificación es greedy.

## Capacidades

- Reconocimiento de texto manuscrito en líneas completas (line-level handwritten text recognition) sobre imágenes de página escaneada.
- Transcripción con alineación CTC a nivel de secuencia, sin segmentación explícita entre palabras.
- Adaptación a dominio con supervisiones mínimas (83 líneas etiquetadas).
- Manejo de contraste de imagen preprocesado: el conjunto de desarrollo se evalúa con *contrast-stretched* aplicado a las páginas.
- Capacidad de fine-tuning sobre una arquitectura base del mismo autor (`exp45-vit-pinkas-pre-k3p-p3`).
- No hay evidencia de soporte de tool calling, agentes, decodificación especulativa ni modos de razonamiento extendido; la naturaleza del modelo es de visión-OCR puro.
- No hay constancia de capacidades multilingües generales; el modelo se ha entrenado sobre el corpus Pinkas.

## Casos de uso

- Digitalización de registros históricos manuscritos: el modelo puede transcribir líneas de libros comunitarios (Pinkas) de archivos judíos centroeuropeos, permitiendo indexación y búsqueda sobre textos que hasta ahora solo eran consultables como imagen.
- Proyectos de humanidades digitales con presupuesto limitado de etiquetado: la adaptación en solo 83 líneas demuestra que es posible especializar un modelo base ViT-CTC a un nuevo corpus histórico con un esfuerzo de anotación mínimo, lo cual reduce drásticamente el coste de digitalización.
- Investigación en reconocimiento de escritura histórica: el modelo sirve como línea base reproducida (semilla fija 42, código de aumento documentado) para comparar estrategias de adaptación de dominio (representaciones *pre-trained* frente a *fine-tuned*), dado que el autor publica también el modelo previo `exp45-vit-pinkas-pre-k3p-p3`.
- Punto de partida para *fine-tuning* adicional sobre colecciones de archivo locales: las técnicas de aumento del autor (`exp42_pinkas/pinkas_augment.py`) permiten replicar el pipeline y adaptarlo a otros libros manuscritos similares al Pinkas.
- Preprocesado de pipelines de archivo: la salida por línea con alineación CTC facilita la construcción de capas de texto de bajo nivel para alimentar motores de búsqueda o bases de datos documentales.
- Evaluación y auditoría de métricas de OCR histórico: el repositorio incluye `dev_predictions.tsv`, `results.json` y el *train log*, lo que permite reproducir la curva de entrenamiento y auditar la diferencia entre CER (21,70 %) y WER (64,57 %) como indicador del error de segmentación implícito en CTC.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2170 |
| WER (Word Error Rate) | 0,6457 |
| Conjunto de evaluacion | 3 paginas / 108 lineas |
| Decodificacion | greedy |
| Preprocesado | contrast-stretched |

No se han publicado resultados de benchmarks en la informacion disponible más allá de los indicados (no hay MMLU, HumanEval, GSM8K ni comparativas con modelos similares).

## Requisitos de hardware

- No se ha publicado información específica de VRAM recomendada en la model card; con 88,5 millones de parámetros, el modelo es pequeño en el contexto de modelos de visión: la inferencia en `float32` ocupa aproximadamente 0,35 GB de pesos y en `float16`/`bfloat16` en torno a 0,18 GB.
- Tamaño del repositorio en el Hub: 0,4 GB (coherente con pesos `safetensors` de 88,5 M de parámetros a 32 bits y ficheros auxiliares).
- Es un modelo apto para GPU de consumo (por ejemplo, NVIDIA RTX 3060/4060/4090) dado su reducido tamaño; en CPU la inferencia será más lenta pero factible para lotes pequeños.
- Opciones de despliegue: no se han documentado en la información proporcionada. Al estar en formato `safetensors` y publicarse con el código de aumento, lo natural es usar frameworks de visión en Python (PyTorch) cargando el checkpoint; no se ha confirmado compatibilidad con `vLLM` (orientado a decodificación autoregresiva), `llama.cpp` ni `Ollama`. Para despliegue en producción con inferencia por lotes, deberá integrarse a través de un *pipeline* de visión propio.
- No se dispone de datos de latencia ni de throughput publicados.

## Comparativa con modelos similares

No se ha identificado en la información proporcionada una comparativa cuantitativa con modelos de OCR manuscrito comparables (por ejemplo, family de TrOCR, Kraken o Calamari). La única referencia interna es el modelo pre-entrenado del mismo autor:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp45-vit-pinkas-ft-k3p-p3-high` (este) | 88,5 M | no disponible | CER 0,2170 / WER 0,6457 en dev (3 páginas) | MIT | Hugging Face (`cyttic`) |
| `cyttic/exp45-vit-pinkas-pre-k3p-p3` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (`cyttic`) |
| Otros modelos OCR manuscrito | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El conjunto de evaluación es muy pequeño (3 páginas, 108 líneas), por lo que las métricas (CER 21,70 % y WER 64,57 %) tienen un intervalo de confianza amplio y no deben extrapolarse sin validación adicional sobre un conjunto de *test* independiente.
- El WER es sustancialmente inferior al CER (0,6457 frente a 0,2170), lo que indica que una fracción importante de los errores de carácter provoca la ruptura o fusión de palabras; conviene revisar la segmentación antes de usar las salidas en producción.
- El modelo se ha entrenado sobre el dominio muy específico del corpus Pinkas (escritura manuscrita histórica en libros comunitarios), por lo que su rendimiento fuera de este dominio (manuscritos impresos, escritura moderna, latina, árabe, etc.) no está garantizado y probablemente sea deficiente.
- La adaptación se ha realizado con sólo 83 líneas, por lo que el modelo probablemente padezca un sesgo fuerte hacia el vocabulario y los estilos de esas páginas concretas.
- Riesgo de alucinación: como modelo CTC sin modelado de lenguaje explícito, las salidas pueden incluir secuencias plausibles pero incorrectas, especialmente en zonas de baja legibilidad o ruido.
- La licencia MIT permite uso comercial sin restricciones aparentes, pero el corpus de origen (Pinkas Dataset, Zenodo 2019) está bajo CC-BY-4.0, lo que implica obligaciones de atribución sobre los datos originales; conviene verificar el cumplimiento si los derivados se distribuyen.
- No hay datos de idiomas soportados; cualquier afirmación sobre cobertura multilingüe debe validarse con pruebas específicas.
- El repositorio principal del modelo (`exp45-vit-pinkas-ft-k3p-p3-high`) tiene 0 descargas y 0 likes, lo que sugiere ausencia de validación por parte de la comunidad; conviene replicar el pipeline de evaluación antes de confiar en él en un entorno productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-k3p-p3-high
- Modelo base (referencia interna): https://huggingface.co/cyttic/exp45-vit-pinkas-pre-k3p-p3
- Dataset de referencia (Pinkas), citado en la model card: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
