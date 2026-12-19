# Bayernator/horst-ai

## Resumen

HORST (Horst AI) es un modelo de corrección ortográfica y gramatical del alemán desarrollado por Bayernator. Se trata de un transformer encoder-decoder de tipo seq2seq entrenado completamente desde cero (sin pesos preentrenados ni tokenizador de terceros), con 209 millones de parámetros y un vocabulario SentencePiece propio de 32.000 tokens. Su tarea es recibir una frase en alemán con errores y devolver la versión corregida, cubriendo ortografía, mayúsculas/minúsculas, comas y errores gramaticales sencillos.

El modelo se encuentra en una fase temprana de desarrollo: la versión publicada corresponde a la etapa 1 de entrenamiento, basada en errores sintéticos generados sobre frases limpias de Wikipedia alemana y FineWeb2-HQ. Están planificadas dos etapas adicionales (datos mixtos con textos de hasta 500 palabras y ajuste fino con correcciones reales) que todavía no están incorporadas a los pesos publicados. Su relevancia radica en ser un experimento reproducible de corrección gramatical en alemán entrenado íntegramente desde cero y con licencia Apache-2.0, aunque su autor lo describe explícitamente como un estado intermedio y no como sustituto de un corrector maduro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Transformer-Big), Pre-LayerNorm |
| Parametros totales | 209 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens por entrada en los pesos actuales (posiciones sinusoidales) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | alemán (de) |
| Licencia | Apache-2.0 (provisional, según el autor) |
| Formato de pesos | PyTorch (`horst-ai.pt`, fp16, 418 MB); no hay formato `transformers` |

Detalles adicionales de arquitectura: 6 capas de encoder y 6 de decoder, dimensión oculta 1024, FFN de 4096, 16 cabezas de atención, embeddings compartidos entre encoder, decoder y capa de salida, y vocabulario de 32.000 tokens con SentencePiece entrenado por el autor (`spm.model`).

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder clásico con Pre-LayerNorm y embeddings atados. La entrada es una frase y la salida es la frase corregida, generada mediante beam search. Los textos más largos se segmentan en frases y se agrupan hasta el límite de tokens. El repositorio incluye el código necesario (`model.py`, `evaluate.py`, `prepare.py`, `noise.py`, `special.py`) para cargar y ejecutar el modelo fuera del ecosistema `transformers`.

El entrenamiento de la etapa 1 se realizó en Kaggle con 2 GPU T4, fp16-AMP y DDP, en 2 sesiones, y el modelo publicado corresponde al paso 44.000. Las frases limpias provienen de Wikipedia alemana (`wikimedia/wikipedia`, 20231101.de) y de `epfml/FineWeb2-HQ` (deu_Latn), y se corrompen on-the-fly con errores realistas: erratas por vecindad de teclado, sustitución de umlauts y ß, confusiones tipo das/dass o seid/seit, mayúsculas/minúsculas, errores de coma y terminaciones incorrectas. El entrenamiento se detiene por early stopping cuando la media de dev no mejora durante 4 mediciones consecutivas. Las etapas 2 y 3 (mezcla con ediciones de Wikipedia, Falko-MERLIN y correcciones reales, con `max_len` 1024 y pasajes de hasta 500 palabras) están planificadas pero no incluidas en los pesos publicados.

## Capacidades

- Corrección ortográfica del alemán: erratas, umlauts, ß, mayúsculas/minúsculas.
- Corrección de puntuación, en particular comas.
- Corrección de errores gramaticales sencillos y confusiones léxicas frecuentes (das/dass, seid/seit).
- Generación seq2seq frase a frase con beam search (beam configurable, por defecto 5 en el ejemplo de uso).
- Procesamiento de textos largos mediante segmentación en frases y agrupación hasta el límite de 256 tokens.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.
- Capacidad multilingüe limitada al alemán.

## Casos de uso

- Corrección de textos académicos o administrativos en alemán: el modelo puede procesar documentos frase a frase y devolver versiones con ortografía, comas y mayúsculas corregidas, útil como primera pasada antes de revisión humana.
- Preprocesado de corpus para entrenamiento de modelos: normalizar errores ortográficos y de puntuación en textos scrapeados de fuentes web antes de construir datasets limpios.
- Asistencia en la escritura para hablantes no nativos: corregir confusiones típicas (das/dass, seid/seit) y errores de mayúsculas en borradores, aunque con la cautela de que el recall en errores reales de aprendices es bajo (0,169 en Falko-MERLIN).
- Integración en pipelines de publicación de contenidos: como paso automático de control de calidad en CMS o plataformas de blogging en alemán, con umbral de confianza para derivar a revisión humana.
- Evaluación comparativa de correctores: el modelo sirve como baseline reproducible (entrenado desde cero, licencia Apache-2.0) frente a herramientas como LanguageTool en tareas de corrección ortográfica alemana.
- Investigación en corrección gramatical desde cero: por su código abierto y su pipeline de generación de errores sintéticos (`noise.py`, `special.py`), es un punto de partida para experimentos sobre datos sintéticos frente a datos reales.
- Corrección por lotes en entornos sin GPU: los pesos fp16 de 418 MB permiten ejecución en CPU con PyTorch, adecuada para volúmenes moderados de texto en servidores sin acelerador.

## Benchmarks y rendimiento

Los resultados publicados corresponden a una muestra de los primeros 200 ejemplos de cada conjunto, medidos durante el entrenamiento con decodificación greedy (beam 1) y métrica F0.5 a nivel de edición con un scorer propio similar a M2/MaxMatch (no el ERRANT oficial). Los valores fluctúan aproximadamente ±0,02 entre pasos cercanos (paso 40.000: 0,397 / 0,617; paso 48.000: 0,390 / 0,635).

| Datos | Ejemplos | Precision | Recall | F0.5 |
|---|---|---|---|---|
| german-ortho, bench-dev (hard benchmark) | 200 | 0,680 | 0,740 | ca. 0,69 |
| Falko-MERLIN, dev | 200 | 0,620 | 0,169 | ca. 0,40 |
| LanguageTool 6.6 (bench-dev, misma métrica) | 200 | 0,647 | 0,630 | 0,644 |

El modelo supera a LanguageTool 6.6 en el benchmark propio `german-ortho` (F0.5 0,69 frente a 0,644), pero con recall muy bajo en Falko-MERLIN porque la etapa 1 no ha visto errores reales de aprendices. El autor advierte que la comparación con la literatura es solo aproximada y que falta una evaluación completa sobre dev/test.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (pesos de 418 MB más overhead de activaciones y beam search); en CPU es viable con memoria RAM convencional.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó con 2× T4 en Kaggle.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo GTX 1650, RTX 3060, RTX 4090) con amplio margen.
- Opciones de despliegue: PyTorch directo con el código del repositorio (`evaluate.py`, `model.py`); no hay soporte nativo de vLLM, llama.cpp, Ollama ni TGI al no existir formato `transformers` ni GGUF. Existe una demo en Gradio Space con ZeroGPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HORST (Bayernator/horst-ai) | 209 M | 256 tokens | Seq2seq desde cero, errores sintéticos (etapa 1) | Apache-2.0 (provisional) | Pesos PyTorch en HF, demo Gradio |
| LanguageTool 6.6 | no disponible (basado en reglas y modelos propios) | no aplica | Corrector basado en reglas y modelos | LGPL / comercial | Software y servidor público |
| Modelos seq2seq de corrección alemana basados en mBART/T5 | cientos de millones a miles de millones | 512-1024 tokens típicos | Fine-tuning de modelos preentrenados | variable | variable |

En la información disponible solo se compara directamente con LanguageTool 6.6 sobre el benchmark `german-ortho` (F0.5 0,69 frente a 0,644). No se dispone de datos de otros correctores neuronales alemanes para una comparativa cuantitativa.

## Limitaciones y advertencias

- Estado intermedio: el autor indica explícitamente que el modelo publicado es la etapa 1 y no un sustituto de un corrector maduro; las etapas 2 y 3 están pendientes.
- Recall bajo en errores reales: 0,169 en Falko-MERLIN, porque no ha visto errores de aprendices durante el entrenamiento; corrige de forma conservadora.
- Ventana de contexto corta: 256 tokens por entrada en los pesos actuales; los textos largos requieren segmentación externa en frases.
- Evaluación limitada: métricas calculadas sobre solo 200 ejemplos por conjunto, con un scorer propio no oficial (aproximación a MaxMatch), lo que impide comparaciones estrictas con la literatura.
- Licencia provisional: Apache-2.0 marcada como provisional por el autor, con posible cambio en el futuro; conviene verificar antes de uso comercial.
- Uso exclusivamente en alemán; no hay soporte multilingüe.
- Riesgo de alucinación y de sobrecorrección en frases ya correctas, al no haberse entrenado con correcciones reales.
- Dependencia de código propio: no hay integración con `transformers`, por lo que el despliegue requiere el repositorio del autor.
- Sesgos heredados de los corpus de entrenamiento (Wikipedia y FineWeb2-HQ) en cuanto a registro y variedad lingüística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bayernator/horst-ai
- Perfil del autor: https://huggingface.co/Bayernator
- Dataset `Bayernator/german-spelling-data`: https://huggingface.co/datasets/Bayernator/german-spelling-data
- Dataset `Bayernator/german-ortho`: https://huggingface.co/datasets/Bayernator/german-ortho
- Dataset `wikimedia/wikipedia`: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset `epfml/FineWeb2-HQ`: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Repositorio de pares de errores de Wikipedia (Boyd 2018): https://github.com/adrianeboyd/boyd-wnut2018
- Demo Gradio Space: mencionada en la model card, sin URL concreta disponible en la información proporcionada.
