# cogniflex/litmus-text-lite-en

## Resumen

Litmus Text Lite (English) es un clasificador binario de texto orientado a la detección de contenido generado por IA en inglés, desarrollado por el equipo Cogniflex. Se construye sobre un encoder RoBERTa-base de 125 millones de parámetros (124.843.010 pesos) al que se añade una cabeza de clasificación de dos capas, y se publica bajo licencia Apache 2.0 en formato safetensors. Su función es estimar la probabilidad de que un fragmento de texto en inglés haya sido producido por un modelo de lenguaje, devolviendo la clase 0 para texto humano y la clase 1 para texto de IA.

La versión 2.0 del modelo, publicada en diciembre de 2026, supone un salto sustancial frente a la v1.0: el AUROC pasa de 0,7859 a 0,9976 sobre el benchmark principal `cogniflex/litmus-text-en-bench` (split core), y el TPR a 1 % de FPR sube del 8,62 % al 97,06 %. En la comparativa declarada por el autor, supera a detectores como fakespot, desklib, rasbt o binoculars en la misma métrica.

El modelo resulta relevante para equipos que necesitan filtrar o auditar contenido generado por IA en pipelines de datos, moderación de plataformas o verificación editorial en inglés, con la ventaja de una latencia reducida en CPU (p50 de 332 ms y p95 de 618 ms con dos hilos) y un tamaño de checkpoint de 250 MB en fp16, lo que permite desplegarlo en infraestructura sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder RoBERTa-base con cabeza de clasificación MLP (Dropout → Linear(hidden, 256) → ReLU → Dropout → Linear(256, 2)) sobre el token [CLS] |
| Parámetros totales | 124.843.010 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado a `max_length=512`) |
| Tipos de cuantización | No disponible (pesos en fp16; no se documentan variantes GGUF, int8 o int4) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 250 MB en fp16; repositorio de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/roberta-base` y le añade una cabeza clasificadora de dos capas lineales con dropout de 0,3 y activación ReLU, aplicada sobre la representación del primer token. La salida son dos logits por instancia (humano / IA). El preprocesado incluye el aplanado de espacios en blanco (`" ".join(text.split())`) antes de la tokenización, una decisión que en el entrenamiento elimina un atajo que el modelo original aprendía a partir de saltos de línea ausentes en los corpus humanos.

El entrenamiento de la v2.0 se realizó sobre 123.139 filas con etiquetas balanceadas por fuente y cross-entropy con ponderación de clases. El texto humano procede de fuentes anteriores a 2022 (RAID, correos AESLC, ELI5, reseñas de Amazon, la mitad humana de `rasbt/human-vs-ai-50k`, MAGE, CNN/DailyMail, arXiv, PG-19, Wikipedia, WritingPrompts y FineWeb de 2019 y 2021). El texto de IA proviene de RAID (solo ataques clean, paraphrase y synonym), MAGE, `rasbt/human-vs-ai-50k` (sin las filas de Kimi, reservado como generador de benchmark) y 3.137 generaciones de OpenRouter repetidas tres veces, producidas por modelos como deepseek-v4-flash, gemma-4-31b-it, gpt-6-luna, qwen3.8-flash, mistral-small-2603, claude-haiku-5.5, gemini-3.1-flash-lite, glm-5.3-flash y minimax-m3.1-flash. El 45 % de los prompts solicitaba estilo humano o casual, y se eliminaron el Markdown y los preámbulos de asistente.

La mitad de las muestras se recortó aleatoriamente a un rango de 40 a 320 palabras. Los splits se separaron mediante MD5 del identificador del documento fuente, y el texto humano adicional anterior a 2022 se deduplicó contra el benchmark con shingles de 8-gramos. El entrenamiento se ejecutó en fp16 sobre dos GPUs Kaggle T4 durante dos épocas, con learning rate 2e-5, batch size 32, 6 % de warmup, 512 tokens de longitud y 6.000 filas de validación. El mejor AUROC de validación fue 0,992 y la temperatura calibrada resultante fue 1,934.

## Capacidades

- Clasificación binaria de texto en inglés en la tarea de detección de contenido generado por IA (humano frente a IA), con salida de probabilidad calibrable mediante temperatura.
- Procesamiento de documentos de hasta 512 tokens por fragmento, adecuado para párrafos, correos, reseñas y entradas de blog de longitud media.
- Latencia reducida en CPU, optimizada para entornos de solo CPU con dos hilos.
- No soporta generación de texto, razonamiento multi-paso ni tool calling: es exclusivamente un clasificador.
- No dispone de capacidades multilingües: el sufijo `-en` restringe su uso a inglés, y el autor indica que futuros modelos podrían usar otros códigos de idioma o `-multi`.
- No tiene modo de pensamiento ni salida estructurada más allá de los dos logits.

## Casos de uso

- Filtrado de corpus para entrenamiento de LLMs: el modelo puede aplicarse a grandes volúmenes de texto rasparado en inglés para eliminar contenido sintético antes de construir datasets de preentrenamiento, aprovechando su latencia en CPU (332 ms p50 con dos hilos) y la ejecución por lotes.
- Moderación de plataformas de contenido generado por usuarios: foros, redes sociales o secciones de comentarios pueden puntuar cada envío con la probabilidad de IA y activar revisión humana cuando supere un umbral configurable (por ejemplo, el punto de operación con 1 % de FPR).
- Auditoría editorial y verificación de originalidad: medios digitales y editoriales pueden utilizarlo para marcar propuestas o artículos sospechosos de generar con IA antes de publicarlos, combinándolo con revisión humana.
- Detección de trabajos académicos generados por IA: instituciones educativas pueden integrar el clasificador en sistemas de entrega para señalar ensayos o respuestas sospechosas, usando la probabilidad como señal complementaria a otras comprobaciones.
- Análisis de reseñas y opiniones en comercio electrónico: permitiría estimar qué proporción de las reseñas de productos en inglés proviene de generadores automáticos y separar análisis de sentimiento fiable de tráfico sintético.
- Custodia de pipelines de generación aumentada (RAG): antes de indexar documentos externos en un almacén vectorial, se puede filtrar el contenido sintetizado para reducir el riesgo de contaminación y circularidad de respuestas.
- Benchmarking interno de generadores: equipos que entrenan sus propios modelos pueden instalar el detector como referencia para medir hasta qué punto sus salidas son distinguibles del texto humano.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `core` del benchmark `cogniflex/litmus-text-en-bench` (no verificados):

| Métrica | Valor |
|---|---|
| AUROC | 0,9976 (0,9975729170729942) |
| TPR@1 % FPR | 0,9706 (0,9705561613958561) |

Comparativa entre detectores, según la model card (mismas métricas, umbral 0,5):

| Detector | AUROC | TPR a 1 % FPR |
|---|---:|---:|
| litmus-text-lite-en v2.0 | 0,9976 | 97,06 % |
| litmus-text-en v1.0 (DeBERTa-v3-base) | 0,9982 | 98,36 % |
| litmus-text-lite-en v1.0 | 0,7859 | 8,62 % |
| tropa | 0,9843 | 78,08 % |
| fakespot | 0,9407 | 68,27 % |
| desklib | 0,9239 | 59,00 % |
| superannotate | 0,9255 | 18,21 % |
| rasbt | 0,8880 | 55,51 % |
| fastdetect\* | 0,7838 | 22,79 % |
| binoculars\* | 0,7177 | 8,40 % |
| hello_simpleai | 0,6802 | 3,82 % |

Notas del autor: el benchmark completo tiene 11.576 filas; el split core empareja 3.858 documentos humanos con 917 textos de IA generados sobre los mismos títulos en 15 géneros, incluyendo 429 generaciones retenidas de proveedores no vistos (x-ai/grok-4.3 y moonshotai/kimi-k2.6) y modelos más grandes de proveedores vistos (openai/gpt-5.4-mini y anthropic/claude-sonnet-5). Otros slices cubren 142 ediciones ligeras, 800 controles pre-2022 (ensayos ASAP y 20 Newsgroups), 1.650 generaciones RAID antiguas, SemEval, MAGE fuera de distribución, rasbt y TextSight.

## Requisitos de hardware

- VRAM en fp16: aproximadamente 500 MB de pesos más activaciones; con batch pequeño cabe holgadamente en cualquier GPU con 2 GB o más. En CPU se ejecuta directamente sin requisito de VRAM.
- GPU recomendadas: no es un modelo que exija GPU; cualquier RTX 3060 o superior lo ejecuta con margen amplio. En entornos de servidor no se necesita A100/H100.
- CPU: latencia documentada por el autor de 332 ms p50 y 618 ms p95 con dos hilos y fp16.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna; también en Raspberry Pi de gama alta o instancias de CPU en la nube.
- Opciones de despliegue: el autor publica un script de carga manual con `transformers` y `safetensors` (clase `RoBERTaDetector`); el modelo puede servirse con TGI o mediante cualquier wrapper de Hugging Face `pipeline("text-classification")`. No se documentan variantes GGUF ni integración nativa en llama.cpp u Ollama.
- Repositorio: 0,5 GB en el Hub; checkpoint fp16 de 250 MB.

## Comparativa con modelos similares

| Modelo | Encoder / tamaño | AUROC | TPR@1 % FPR | Latencia CPU (p50/p95) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| cogniflex/litmus-text-lite-en v2.0 | RoBERTa-base, 125 M | 0,9976 | 97,06 % | 332 / 618 ms | Apache 2.0 | Hugging Face |
| cogniflex/litmus-text-en v1.0 | DeBERTa-v3-base, 184 M | 0,9982 | 98,36 % | 533 / 902 ms | Apache 2.0 | Hugging Face |
| fakespot | No disponible | 0,9407 | 68,27 % | No disponible | No disponible | Hugging Face |
| desklib | No disponible | 0,9239 | 59,00 % | No disponible | No disponible | Hugging Face |
| tropa | No disponible | 0,9843 | 78,08 % | No disponible | No disponible | Hugging Face |

La elección entre las dos variantes de Cogniflex se reduce a un compromiso entre precisión y latencia: Lite pierde 0,0006 de AUROC y 1,3 puntos de TPR@1 % FPR a cambio de reducir el tiempo de inferencia en CPU un 38 % aproximadamente. Frente a los detectores públicos comparados (fakespot, desklib, rasbt, superannotate), Lite v2.0 mejora el TPR@1 % FPR entre 38 y 79 puntos.

## Limitaciones y advertencias

- Detector optimizado solo para inglés; el uso sobre otros idiomas no está evaluado y probablemente degrade drásticamente.
- Ventana máxima de 512 tokens: documentos largos deben truncarse o dividirse, lo que puede afectar la detección en piezas con muy poco contexto.
- Riesgo de falsos positivos sobre texto humano que imite estilos habituales de LLM (por ejemplo, textos formales con estructuras repetitivas) y falsos negativos frente a generadores nuevos no representados en entrenamiento. La model card muestra explícitamente cómo la v1.0 generalizó mal a proveedores no vistos.
- El autor declara que 3.137 generaciones de OpenRouter se repitieron tres veces y que Kimi se excluyó por ser generador de benchmark retenido; futuras versiones de modelos generadores podrían romper la detección.
- Las métricas están declaradas por el autor con el campo `verified: false`; no hay verificación externa publicada en la información disponible.
- No se documentan sesgos del encoder subyacente ni evaluaciones de equidad; conviene no usar la salida como única evidencia en decisiones sancionadoras en educación o medios.
- Uso comercial permitido por la licencia Apache 2.0, con la obligación habitual de conservar avisos de copyright y licencia; el modelo base RoBERTa también es Apache 2.0 según los metadatos de Hugging Face.
- No hay datos publicados de calibración fuera del benchmark, ni curvas de rendimiento por longitud de texto o por género más detalladas que las resúmenes del autor.

## Enlaces

- [Modelo en Hugging Face: cogniflex/litmus-text-lite-en](https://huggingface.co/cogniflex/litmus-text-lite-en)
- [Variante más precisa: cogniflex/litmus-text-en](https://huggingface.co/cogniflex/litmus-text-en)
- [Detector de imágenes de la familia: cogniflex/sepia-image](https://huggingface.co/cogniflex/sepia-image)
- [Dataset de generaciones: cogniflex/litmus-text-en-generations](https://huggingface.co/datasets/cogniflex/litmus-text-en-generations)
- [Benchmark: cogniflex/litmus-text-en-bench](https://huggingface.co/datasets/cogniflex/litmus-text-en-bench)
- [Modelo base: FacebookAI/roberta-base](https://huggingface.co/FacebookAI/roberta-base)
