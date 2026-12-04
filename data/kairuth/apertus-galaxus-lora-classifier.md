# KaiRuth/apertus-galaxus-lora-classifier

## Resumen

Apertus Galaxus LoRA Classifier es un adaptador LoRA de tipo PEFT construido sobre el modelo multimodal suizo `swiss-ai/Apertus-v1.5-8B`, desarrollado por el equipo ShipHappens durante el hackathon Hack Apertus x Galaxus celebrado en Zúrich en noviembre de 2026. No es un modelo generativo: se trata de un clasificador de imágenes de producto de comercio electrónico que etiqueta cada imagen según seis dimensiones independientes (sujeto, fondo, perspectiva, presencia de personas, clasificación de texto y idioma del texto).

El adaptador modifica las primeras 24 capas del decodificador de Apertus v1.5 8B (rango 32, aproximadamente 60 millones de pesos entrenables) y se combina con seis cabezas MLP que leen estados agrupados de la representación interna del modelo. El pipeline completo incluye además un DINOv2-large afinado para la dimensión de perspectiva a 448 píxeles, que se promedia con la salida del LoRA para mejorar el resultado final.

Es relevante porque demuestra un caso práctico de reutilización de un modelo de lenguaje multimodal como extractor de características para una tarea de clasificación estructurada de múltiples etiquetas, con un coste de entrenamiento muy bajo (100 minutos en una H200) y resultados competitivos (0,808 de macro F1 en holdout, 0,852 en la submission final del hackathon). El repositorio contiene únicamente pesos, sin datos de la competición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el decodificador de Apertus v1.5 8B, con seis cabezas MLP de clasificación y un DINOv2-large auxiliar para perspectiva |
| Parametros totales | Modelo base: no disponible en la informacion proporcionada. Adaptador LoRA: aproximadamente 60 M de pesos entrenables (rango 32, primeras 24 capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el uso es de una pasada por imagen, sin generacion de texto) |
| Tipos de cuantizacion | No disponible (pesos entregados en safetensors sin indicacion de cuantizacion) |
| Idiomas soportados | No disponible (la dimension `text_language` clasifica el idioma del texto en la imagen entre 7 clases, pero no se especifican cuales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), `heads.pt` (cabezas MLP y estadisticas de estandarizacion), `dino_perspective_448/best.pt` (DINOv2-large afinado) |

## Arquitectura y entrenamiento

El clasificador aprovecha la capacidad multimodal de Apertus v1.5 8B, que convierte una imagen en tokens discretos y los procesa con sus capas de lenguaje. El adaptador LoRA se aplica únicamente a las primeras 24 capas del decodificador; tras esa profundidad, seis cabezas MLP leen cuatro estados agrupados: el último token, la media sobre los tokens de imagen y la diferencia de esa media entre las mitades izquierda/derecha y superior/inferior de la imagen. Todo el proceso requiere una sola pasada hacia delante por imagen, sin generación de texto. El tokenizador de imagen se ejecuta en float32, tal como exige el código fuente de Apertus.

El entrenamiento se realizó sobre las etiquetas humanas de `train.csv` de la competición (11.276 imágenes), reservando 600 imágenes de productos completos como holdout. Se ejecutaron 1.767 pasos con lotes de 16 imágenes (2,27 épocas) en 100 minutos sobre una Nvidia H200, con área de imagen de 512 x 512 píxeles. Adaptador y cabezas se entrenaron conjuntamente desde cero con entropía cruzada ponderada por clase, aumento de datos mediante espejo horizontal (con intercambio de etiquetas izquierda/derecha en perspectiva) y repetición de clases raras a tamaños ligeramente distintos.

## Capacidades

- Clasificación de imágenes de producto en seis dimensiones: sujeto (13 clases), fondo (3), perspectiva (10), presencia de individuos (2), clasificación de texto (6) e idioma del texto (7).
- Extracción de características visuales a partir de un modelo de lenguaje multimodal (Apertus v1.5 8B) reutilizado como encoder.
- Clasificación multi-etiqueta estructurada en una sola pasada por imagen, sin generación autoregresiva.
- Pipeline híbrido con DINOv2-large para la dimensión de perspectiva, promediando probabilidades con peso configurable.
- Salida de probabilidades por clase e imagen, además de un fichero de submission en formato de competición.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador puro.
- Capacidades multilingües limitadas a la clasificación del idioma del texto presente en la imagen.

## Casos de uso

- Catalogación automática de imágenes de producto en un e-commerce: el modelo asigna simultáneamente sujeto, fondo y perspectiva a cada foto, lo que permite generar metadatos estructurados para filtros de búsqueda y navegación sin intervención manual.
- Moderación y control de calidad de fichas de producto: detectar imágenes con fondo inadecuado, perspectiva incorrecta o presencia de personas no deseadas antes de publicarlas en la tienda.
- Enrutamiento de imágenes para pipelines de edición: usar la etiqueta de perspectiva y fondo para decidir qué plantilla de recorte, recolocación o generación de fondos aplicar.
- Detección de texto e idioma en imágenes de producto: identificar si una foto contiene texto (etiquetas, envases, carteles) y en qué idioma, útil para localización de catálogos entre mercados.
- Etiquetado previo para anotación humana: preclasificar lotes grandes de imágenes y priorizar la revisión manual solo en clases de baja confianza, reduciendo coste de anotación.
- Experimentación académica o de hackathon: servir como base para fine-tuning rápido de clasificadores visuales sobre Apertus, dado el bajo coste de entrenamiento (100 minutos en una H200) y la licencia permisiva.
- Integración en un servicio de ingesta de catálogo: con 8,7 imágenes por segundo en H200 y 2,8 en L40S, puede procesar lotes medianos en pipelines batch nocturnos.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado |
|---|---|---|
| Holdout (600 imagenes) | Macro F1 medio (6 dimensiones) | 0,808 |
| Kaggle public leaderboard (dev), modelo solo | Macro F1 medio | 0,833 |
| Kaggle public, perspectiva promediada con DINOv2 (peso 3), submission final | Macro F1 medio | 0,852 |

Desglose por dimensión en holdout:

| Dimension | Macro F1 |
|---|---|
| Sujeto | 0,774 |
| Fondo | 0,893 |
| Perspectiva | 0,736 |
| Individuos | 0,966 |
| Clasificacion de texto | 0,680 |
| Idioma del texto | 0,799 |

Rendimiento de inferencia (lotes de 32 imágenes):

| GPU | Imagenes por segundo | Memoria pico |
|---|---|---|
| Nvidia H200 | 8,7 | No medida por separado del entrenamiento |
| Nvidia L40S | 2,8 | 29 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo generativo.

## Requisitos de hardware

- VRAM estimada: 29 GB de memoria pico en L40S con lotes de 32 imágenes; en H200 no se midió por separado del entrenamiento.
- GPU recomendadas: Nvidia H200 (8,7 img/s) y Nvidia L40S (2,8 img/s) son las únicas con datos publicados. Cualquier GPU con al menos 29 GB de VRAM debería poder ejecutar el pipeline en lotes de 32.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB) con el lote indicado, aunque podría intentarse con lotes menores o cuantización, no documentada por el autor.
- Opciones de despliegue: el autor proporciona scripts Python (`src/lora_classifier.py`, `src/dino_finetune.py`, `src/blend.py`) con un entorno fijado mediante `src/setup_env.sh`, que instala el fork de transformers de swiss-ai y PEFT. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requiere acceso al modelo base `swiss-ai/Apertus-v1.5-8B` en Hugging Face y una GPU.
- Throughput: 8,7 imágenes por segundo en H200 y 2,8 en L40S con lotes de 32; latencia por imagen no publicada de forma explícita.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Apertus Galaxus LoRA Classifier | LoRA + cabezas sobre LLM multimodal | ~60 M entrenables (base 8B) | No aplica (una pasada por imagen) | Macro F1 0,808 holdout / 0,852 Kaggle | Apache 2.0 | Hugging Face |
| CLIP / SigLIP como clasificador zero-shot | Vision-language contrastivo | Variable (tipicamente 100-400 M) | No aplica | No disponible en la informacion proporcionada | Varía (MIT, Apache 2.0, etc.) | Hugging Face |
| ResNet / EfficientNet afinado | CNN de clasificacion | 10-100 M | No aplica | No disponible en la informacion proporcionada | Varía | Hugging Face / torchvision |

No se dispone de datos comparativos publicados por el autor frente a alternativas; la comparación anterior es meramente cualitativa y no incluye cifras de rendimiento de los modelos alternativos en esta tarea concreta.

## Limitaciones y advertencias

- Entrenado exclusivamente con 11.276 imágenes de un catálogo concreto (Galaxus) y seis dimensiones fijas; la generalización a otros dominios, idiomas o esquemas de etiquetado no está validada.
- El rendimiento es desigual: la clasificación de texto (0,680) y la perspectiva (0,736) son las dimensiones más débiles, mientras que individuos (0,966) y fondo (0,893) son sólidas.
- Riesgo de alucinación en el sentido de asignar etiquetas plausibles pero incorrectas cuando la imagen es ambigua o está fuera de distribución; no hay mecanismo de abstención documentado.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso, pese a estar construido sobre un LLM.
- El repositorio contiene solo pesos; no incluye imágenes, etiquetas ni datos de la competición, por lo que no se puede reproducir el entrenamiento sin el dataset original.
- Requiere el fork de transformers de swiss-ai y acceso al modelo base Apertus v1.5 8B, lo que añade una dependencia externa y posibles fricciones de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `swiss-ai/Apertus-v1.5-8B` antes de explotarlo en producción.
- Sin datos de sesgo publicados; al estar entrenado en un catálogo suizo de comercio electrónico, puede heredar sesgos de representación de productos e idiomas de ese contexto.
- El rendimiento de inferencia solo está medido en H200 y L40S; no hay datos para GPUs de consumo ni para despliegues con cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KaiRuth/apertus-galaxus-lora-classifier
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Repositorio de código del hackathon: https://github.com/Kai360-dot/galaxus-hackathon-challenge
- Fichero del clasificador LoRA: `src/lora_classifier.py` (dentro del repositorio)
- Fichero de fine-tuning DINOv2: `src/dino_finetune.py` (dentro del repositorio)
- Fichero de mezcla de probabilidades: `src/blend.py` (dentro del repositorio)
