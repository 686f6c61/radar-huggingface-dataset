# makoomaky/prh-text-109m-g

## Resumen

`prh-text-109m-g` es un codificador de texto BERT de 108,9 M de parámetros publicado por el autor independiente makoomaky (Alexander Sukhochev). Se trata de un reentrenamiento desde cero del codificador de texto de 109 M descrito por Balestriero y LeCun en el artículo arXiv:2610.39302, orientado a generar representaciones vectoriales (embeddings) de frases y descripciones textuales para tareas de recuperación y alineamiento texto-imagen.

La variante "G" se caracteriza por muestrear de forma independiente las leyendas asociadas a cada fila del conjunto de datos antes de aplicar recorte (cropping) y enmascaramiento, de modo que las ocho vistas de una misma fila pueden contener leyendas distintas. El entrenamiento combina una pérdida de acuerdo entre vistas con una regularización local SIGReg (λ = 0,01).

Es relevante porque publica pesos completos en FP32, checkpoints intermedios de diez épocas distintas, sumas de verificación SHA-256 y resultados de evaluación reproductibles sobre WIT-1024 y STS-B, con licencia Apache 2.0, lo que facilita la replicación y la auditoría de un experimento independiente sobre el conjunto Recap-DataComp-1B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, `is_decoder = False`), sin capa pooler |
| Parametros totales | 108.891.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de la model card usa `max_length=64`) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (tokenizador BERT uncased, alfabeto latino basado en WordPiece) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), configuración y tokenizador de Transformers |

## Arquitectura y entrenamiento

El modelo es un BERT encoder estándar de 108,9 M de parámetros con dimensión de representación de 768, entrenado desde cero sin capa pooler y con `is_decoder = False`. Reutiliza sin modificar el tokenizador Google BERT uncased (Apache 2.0). La representación por defecto es el token CLS; para la evaluación WIT se emplea la media enmascarada (masked mean). El repositorio incluye el checkpoint de la época 90 en FP32 en la raíz y checkpoints adicionales en `epochs/NN/` para las épocas 1, 2, 3, 5, 10, 24, 25, 49, 50 y 75, todos con la misma configuración y tokenizador.

El entrenamiento se realizó durante 439.380 actualizaciones sobre 899.850.240 presentaciones de filas del pool Recap-DataComp-1B (UCSC-VLAA), con repetición posible de filas. Cada fila completa se procesa con ocho vistas que muestrean leyendas independientemente con reemplazo antes de aplicar cropping y masking; dos leyendas por fila fueron generadas por un modelo de visión-lenguaje. La función de pérdida suma acuerdo entre vistas y regularización local SIGReg con λ = 0,01. No se documenta el uso de RLHF, DPO ni ajuste por instrucciones, coherente con que el pipeline sea `feature-extraction`.

## Capacidades

- Extracción de embeddings de texto a nivel de frase y de token (salida `last_hidden_state` de dimensión 768).
- Representación por defecto mediante token CLS; también se valida la media enmascarada.
- Recuperación y alineamiento texto-imagen (evaluado mediante 10-NN mutuo frente a DINOv2-B congelado).
- Evaluación de similitud semántica de frases (STS-B test, Spearman ρ).
- Inferencia en CPU verificada con PyTorch 2.11 y Transformers 5.27.1.
- Compatibilidad declarada con Text Embeddings Inference y con endpoints compatibles.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni modo "thinking".

## Casos de uso

- Búsqueda semántica en catálogos de productos o imágenes: el codificador convierte leyendas y consultas en vectores de 768 dimensiones que permiten recuperación por vecino más cercano en índices como FAISS, aprovechando la compatibilidad con Text Embeddings Inference para servirlo como microservicio.
- Extracción de características para pipeline de visión-lenguaje: las representaciones de texto alineadas con un codificador visual congelado (DINOv2-B) sirven como rama textual en tareas de recuperación y clasificación cero-shot.
- Deduplicación y clustering de leyendas web: procesar millones de descripciones de Recap-DataComp-1B y agrupar por similitud coseno para detectar duplicados o cuasi-duplicados antes de reentrenar modelos.
- Investigación en representaciones autoconsistentes: la publicación de diez checkpoints intermedios y del script de entrenamiento permite estudiar la evolución de las representaciones durante el entrenamiento y reproducir los experimentos de SIGReg.
- Evaluación de similitud de frases: el resultado de STS-B (Spearman ρ = 0,6394 con pooling nativo) lo hace utilizable como referencia base en comparativas de encoders pequeños en CPU.
- Filtrado de datos para entrenamiento: puntuar la relevancia de leyendas respecto a consultas mediante similitud coseno para construir subconjuntos curados.
- Servicio de embeddings en infraestructura sin GPU: al validarse en CPU con PyTorch 2.11, puede desplegarse para cargas moderadas donde no exista acelerador disponible.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| WIT-1024, mejor par de capas | 10-NN mutuo frente a DINOv2-B congelado | 0,17725 |
| WIT-1024, dos últimas capas | 10-NN mutuo frente a DINOv2-B congelado | 0,16133 |
| WIT-1024 | CKA lineal máximo | 0,50090 |
| STS-B test, pooling nativo | Spearman ρ (similitud coseno centrada) | 0,6394 |
| STS-B test, media enmascarada | Spearman ρ (similitud coseno centrada) | 0,5848 |

La selección de capas se hizo sobre WIT y se empleó la época final fija. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible, dado que el modelo es un codificador y no genera texto. Tampoco se reportan comparativas frente a otros encoders de texto.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 435 MB solo para pesos (108,9 M × 4 bytes), más activaciones que dependen de la longitud de secuencia y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o inferiores, y también en CPU.
- Opciones de despliegue: Transformers con PyTorch, Text Embeddings Inference (TEI) y endpoints compatibles, según las etiquetas del repositorio. Con llama.cpp u Ollama no se documenta soporte.
- Latencia y throughput estimados: no disponibles; solo se confirma ejecución en CPU en el ejemplo de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `prh-text-109m-g` | 108,9 M | No disponible | Embeddings de texto, alineamiento visión-lenguaje | Apache 2.0 | Hugging Face, checkpoints en 10 épocas |
| `prh-text-109m-n` (mismo autor) | 108,9 M (según descripción) | No disponible | Variante del mismo experimento | Apache 2.0 | Hugging Face |
| `prh-text-109m-b` (mismo autor) | 108,9 M (según descripción) | No disponible | Variante del mismo experimento | Apache 2.0 | Hugging Face |
| Codificador de texto de 109 M de Balestriero y LeCun (arXiv:2610.39302) | ~109 M | No disponible | Referencia original del experimento | No disponible | No disponible vía enlaces proporcionados |

Los modelos de comparación disponibles en la información son variantes del mismo experimento (N y B), por lo que la diferencia principal reside en la estrategia de muestreo de leyendas y en el número de actualizaciones de entrenamiento. No se reportan métricas comparativas frente a esos checkpoints.

## Limitaciones y advertencias

- Las leyendas web empleadas durante el entrenamiento pueden contener errores, información sensible y sesgos sociales; el propio autor advierte de ello.
- El modelo no ha sido evaluado para usos de alto riesgo; no debe desplegarse en decisiones sensibles sin una auditoría adicional.
- Las métricas de WIT miden estructura de vecindad compartida y no rendimiento directo en recuperación general o tareas downstream, que requieren evaluación separada.
- La selección de capas se realizó sobre WIT, por lo que los resultados de esa evaluación pueden estar optimizados hacia esa métrica.
- El modelo es solo un codificador: no genera texto, no soporta tool calling ni agentes y no incluye pooler ni cabecera de tarea.
- No se documentan idiomas soportados ni cobertura multilingüe; el tokenizador es BERT uncased de vocabulario inglés.
- La longitud máxima de secuencia no se especifica; el ejemplo emplea `max_length=64`, por lo que secuencias largas pueden requerir validación propia.
- El repositorio pesa 4,8 GB debido a los diez checkpoints en FP32; el despliegue en producción solo necesita el checkpoint de la raíz.
- La licencia Apache 2.0 cubre los pesos; el tokenizador de Google BERT y las leyendas de UCSC-VLAA tienen sus propias atribuciones (Apache 2.0 y CC BY 4.0 respectivamente).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makoomaky/prh-text-109m-g
- Variante N: https://huggingface.co/makoomaky/prh-text-109m-n
- Variante B: https://huggingface.co/makoomaky/prh-text-109m-b
- Código y resultados: https://github.com/alex27594/prh-text-109m
- Script de entrenamiento: https://github.com/alex27594/prh-text-109m/tree/main/training
- Artículo de referencia (Balestriero y LeCun): https://arxiv.org/abs/2610.39302
- Dataset Recap-DataComp-1B: https://huggingface.co/datasets/UCSC-VLAA/Recap-DataComp-1B/tree/457c44d98651bcfdfb3cc8695f5e60a0d2705e78
- Tokenizador Google BERT uncased: https://huggingface.co/google-bert/bert-base-uncased/tree/86b5e0934494bd15c9632b12f734a8a67f723594
- Licencia Apache 2.0: https://creativecommons.org/licenses/by/4.0/ (atribución de leyendas; la licencia del modelo es Apache 2.0 en el repositorio)
- ORCID del autor: https://orcid.org/0009-0009-5254-3465
- OpenReview del autor: https://openreview.net/profile?id=%7EAlexander_Sukhochev1
- LinkedIn del autor: https://www.linkedin.com/in/alexander-sukhochev-46a74a154/
