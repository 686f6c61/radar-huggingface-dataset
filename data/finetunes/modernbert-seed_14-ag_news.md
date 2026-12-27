# finetunes/modernbert-seed_14-ag_news

## Resumen
`modernbert-seed_14-ag_news` es un ajuste fino del codificador `answerdotai/ModernBERT-base` de Answer.AI sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias en inglés clasificadas en cuatro categorías (mundo, deportes, negocios y ciencia y tecnología). El modelo tiene 149.607.940 parámetros y se distribuye en formato safetensors con licencia Apache 2.0.

Forma parte de una serie de 20 ejecuciones con la misma arquitectura base, los mismos datos y los mismos hiperparámetros, variando únicamente la semilla de ajuste fino (en este caso, la semilla 14). El propósito principal no es el despliegue en producción, sino el estudio de la variabilidad entre semillas: el repositorio incluye los logits (`eval_logits.npy`) y las representaciones de la última capa lineal (`eval_embeddings.npy`) para cada ejemplo del conjunto de prueba.

Con un 0,9508 de precisión y un 0,9507 de F1 macro en el split de test, sirve como referencia reproducible y como ejemplo de buenas prácticas: versiones fijadas de los paquetes, commits de los repositorios, hardware documentado y código de entrenamiento completo incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (codificador basado en transformer con atención lineal) |
| Parametros totales | 149.607.940 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens durante el ajuste fino (truncando); contexto nativo de ModernBERT-base no especificado en la información disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento
El modelo se basa en ModernBERT, un codificador transformer con atención lineal y soporte para secuencias largas, en su variante base. A diferencia de los decodificadores generativos, produce representaciones bidireccionales adecuadas para tareas de clasificación y razonamiento sobre texto.

El ajuste fino se realizó sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), entrenando en el split `train` y evaluando en `test`, con una longitud máxima de 128 tokens, 2 épocas, tamaño de lote 32 sin acumulación, optimizador AdamW con tasa de aprendizaje 5e-05, weight decay 0,01, planificación lineal con un 6 % de warmup y precisión bf16. No se aplicó selección de modelo: se publica el estado tras la última época. El entrenamiento completo duró 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, Python 3.13.18, `transformers` 5.27.1 y `torch` 2.16.0. La semilla de ajuste fino fue 14 (inicialización de la cabeza clasificadora, dropout y orden de los datos), y se habilitaron algoritmos deterministas.

## Capacidades
- Clasificación de texto en inglés en cuatro clases de noticias: mundo, deportes, negocios y ciencia y tecnología.
- Generación de logits y embeddings de la última capa lineal (incluidos en el repositorio) para análisis de variabilidad y estudios de incertidumbre.
- Reproducibilidad documentada: versiones exactas de dependencias, commits de modelo, datos y repositorio, y hardware de entrenamiento.
- No incluye capacidades de generación de texto, razonamiento generativo, código, matemáticas, visión, audio ni tool calling, al ser un codificador especializado en clasificación.
- Soporte multilingüe limitado al inglés.
- Compatible con el pipeline `text-classification` de `transformers` y con Text Embeddings Inference.

## Casos de uso
- Monitorización de medios: clasificar titulares y resúmenes de noticias en las cuatro categorías de AG News para alimentar paneles de seguimiento sectorial, aprovechando la velocidad de un codificador de 150 millones de parámetros.
- Filtrado de contenidos: enrutar automáticamente piezas informativas a secciones concretas de un portal o boletín según su temática.
- Estudio de reproducibilidad en investigación: servir como una de las 20 ejecuciones de referencia para medir la varianza entre semillas en tareas de clasificación, usando los logits y embeddings publicados.
- Análisis de calibración y confianza: utilizar los logits por ejemplo del conjunto de prueba para evaluar técnicas de calibración o detección de predicciones poco fiables.
- Prototipado rápido de clasificadores de noticias: punto de partida con licencia Apache 2.0 para ajustes posteriores sobre dominios periodísticos propios.
- Docencia y formación técnica: ejemplo completo de flujo reproducible (código, `uv.lock`, versiones fijadas) para enseñar prácticas de experimentación en aprendizaje profundo.
- Evaluación de infraestructura de inferencia: modelo ligero y rápido adecuado para comparar rendimiento de servidores de inferencia o pipelines de Text Embeddings Inference.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (split `test` de `fancyzhx/ag_news`):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9508 |
| Macro F1 | 0,9507 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 0,6 y 1,2 GB en fp16/bf16 (149,6 millones de parámetros); el repositorio ocupa 0,6 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; se entrenó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs con 2 GB o más; también puede ejecutarse en CPU para inferencia básica.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference; no se especifican compatibilidades con vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles; el entrenamiento completo de 2 épocas sobre AG News tomó 5,4 minutos en RTX 5070 Ti, lo que sugiere alta velocidad de inferencia en batching, aunque no hay cifras reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/modernbert-seed_14-ag_news` | 149,6 M | 128 tokens (ajuste) | 0,9508 | Apache 2.0 | Hugging Face |
| `answerdotai/ModernBERT-base` | ~149 M | Variable | No disponible (modelo base sin ajuste en AG News) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie `finetunes` (semillas 0-19) | 149,6 M | 128 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La información disponible no permite comparar con otros modelos ajustados a AG News (como DistilBERT o RoBERTa-base); se indica como no disponible.

## Limitaciones y advertencias
- Sesgos: al entrenarse solo con el conjunto AG News, hereda los sesgos y el desequilibrio de ese corpus; las cuatro categorías son fijas y puede fallar con temáticas distintas.
- Riesgo de alucinación: bajo en el sentido generativo, ya que no produce texto libre; sus errores se manifiestan como clasificaciones incorrectas.
- Idioma: únicamente inglés; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Contexto: las secuencias se truncan a 128 tokens, por lo que noticias largas pueden perder información relevante.
- Uso comercial: la licencia Apache 2.0 permite uso comercial sin restricciones significativas, pero conviene verificar las condiciones del modelo base (`ModernBERT-base`, Apache 2.0) y del conjunto de datos.
- Variabilidad entre semillas: al ser una de 20 ejecuciones, el rendimiento puede variar ligeramente respecto a otras semillas; se recomienda no interpretar diferencias pequeñas como significativas.
- Determinismo: la igualdad bit a bit solo se espera con la misma GPU y el mismo stack de software; el orden de los logits guardados se restauró a orden del split de test invirtiendo un `LengthGroupedSampler` sembrado, lo que debe tenerse en cuenta al reutilizar los archivos.
- Sin selección de modelo: se publica la última época, sin búsqueda de hiperparámetros ni validación, por lo que no está optimizado para producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_14-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Conjunto de datos: https://huggingface.co/datasets/fancyzhx/ag_news
