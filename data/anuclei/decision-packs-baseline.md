# anuclei/decision-packs-baseline

## Resumen

`anuclei/decision-packs-baseline` es un modelo de clasificación de texto en inglés obtenido por ajuste fino de `distilbert-base-uncased` sobre el dataset `anuclei/decision-packs`. Su propósito declarado es servir de línea base reproducible: responde a tres de las cuatro preguntas del dataset (los "packs" `approval-tier`, `paid-on-time` y `totals-add-up`) y devuelve, junto a cada respuesta, una probabilidad calibrada. Lo publica el usuario `anuclei` con licencia Apache 2.0.

El modelo tiene 66.957.317 parámetros (DistilBERT con cabeza de clasificación de 5 clases), un tamaño de repositorio de 0,3 GB y pesos en `safetensors`. No es un modelo generativo ni un extractor de información de facturas: el propio autor lo describe como un ejemplo funcional para la herramienta `decidecheck` y como referencia contra la que comparar otros modelos en tareas de predicción selectiva y calibración.

Su relevancia es metodológica más que de rendimiento: ilustra cómo una métrica de calibración baja puede coexistir con una precisión nula en una tarea concreta, y documenta explícitamente el sobreajuste a plantillas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, `distilbert-base-uncased` con cabeza de clasificación de secuencias) |
| Parametros totales | 66.957.317 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de `distilbert-base-uncased`, 512 tokens según el modelo base; no confirmado en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

Otros datos del repositorio: pipeline `text-classification`, 5 etiquetas (`yes`, `no`, `standard`, `manager`, `director`), 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2027-01-01, compatible con `text-embeddings-inference` y `endpoints_compatible`.

## Arquitectura y entrenamiento

Arquitectura encoder de tipo DistilBERT, la versión destilada de BERT base con 6 capas y embeddings no ligados a la salida; sobre ella se añade una cabeza de clasificación de secuencia con 5 clases (`yes`, `no`, `standard`, `manager`, `director`). El modelo se usa como clasificador de pares pregunta-texto: la pregunta va en la primera secuencia y el texto a evaluar en la segunda.

El ajuste fino se realizó sobre el dataset `anuclei/decision-packs`, que según la model card aportó 60.000 filas de entrenamiento durante 12 épocas. No se documentan en la información disponible técnicas de RLHF, DPO, destilación adicional ni innovaciones como decodificación especulativa o atención lineal. Un detalle operativo relevante: el modelo se entrenó con un espacio alrededor de cada dígito, por lo que el preprocesado debe insertar espacios en torno a los números antes de la tokenización. Asimismo, la pregunta debe introducirse literalmente tal como aparece en `questions.json`, y el softmax debe calcularse únicamente sobre las etiquetas que correspondan a la pregunta.

El resultado del entrenamiento es desigual: aprende las plantillas de `approval-tier` y `paid-on-time` hasta una precisión de 1.000 sobre 600 filas publicadas de cada pack, pero `totals-add-up` queda en el nivel del azar (0,512 de precisión tras 12 épocas).

## Capacidades

- Clasificación de texto en inglés con salida de probabilidad por etiqueta, en el formato pregunta + texto.
- Respuesta a tres preguntas concretas del dataset: tier de aprobación (`approval-tier`), pago puntual (`paid-on-time`) y coherencia de totales (`totals-add-up`).
- Predicción selectiva: al devolver probabilidades, permite aplicar umbrales de confianza y evaluar el error en función de la cobertura.
- Calibración: en las filas de los packs, la probabilidad media coincide con la tasa de acierto (ECE de 0,000 en `approval-tier` y `paid-on-time`, 0,001 en `totals-add-up`).
- Integración con `decidecheck` mediante el script `predict.py`, que genera el CSV consumido por `decidecheck scan`.
- No soporta tool calling, ni razonamiento multi-paso, ni agentes, ni visión, ni audio, ni modo "thinking". Es un clasificador de secuencia, no un modelo generativo.
- Multilingüe: no. Solo inglés.

## Casos de uso

- Línea base de evaluación en experimentos de calibración: sirve para fijar el suelo contra el que medir modelos nuevos que produzcan probabilidades, ya que el autor publica las respuestas fila a fila en `answers/` y las métricas en `results.json`.
- Validación de la herramienta `decidecheck`: el flujo `decidecheck pack rows` → `predict.py` → `decidecheck scan` constituye un ejemplo ejecutable de extremo a extremo para comprobar la cadena de evaluación de un sistema de predicción selectiva con techo de error del 5%.
- Demostración didáctica de calibración y precisión como métricas independientes: el caso `totals-add-up` (0,512 de precisión, 0,511 de probabilidad media, ECE 0,001) ilustra que un modelo calibrado puede ser inútil.
- Auditoría de sobreajuste a plantillas: el modelo permite reproducir el experimento de 14 textos escritos a mano en los que falló 5 de ellos, cuatro con probabilidad igual o superior a 0,999, para documentar el riesgo de extrapolación fuera de la distribución de entrenamiento.
- Referencia en `pipeline` de `transformers` para pruebas de integración de extremo a extremo: el modelo es pequeño (0,3 GB) y compatible con `text-embeddings-inference`, lo que permite usarlo como fixture en pruebas de despliegue de clasificadores.
- Enrutado condicional sobre texto con formato fijo: en un sistema que ya genere frases con el mismo patrón que los packs, el modelo puede etiquetar y devolver probabilidad para decidir si se acepta automáticamente o se deriva a revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre las 600 filas publicadas de cada pack (sin solapamiento de texto con filas de entrenamiento o validación):

| Pack | Aciertos | Accuracy | Probabilidad media | ECE (10 bandas) |
|---|---|---|---|---|
| `approval-tier` | 600 de 600 | 1.000 | 1.000 | 0.000 |
| `paid-on-time` | 600 de 600 | 1.000 | 1.000 | 0.000 |
| `totals-add-up` | 307 de 600 | 0.512 | 0.511 | 0.001 |

Resultados en semillas nunca usadas (9001 a 9003, 1.800 filas por pack):

| Pack | Aciertos | Filas |
|---|---|---|
| `paid-on-time` | 1.800 de 1.800 | 1.800 |
| `approval-tier` | 1.800 de 1.800 | 1.800 |
| `totals-add-up` | 938 de 1.800 | 1.800 |

En `approval-tier`, 1.059 de esas 1.800 filas están además en los ficheros de entrenamiento porque el pack repite filas entre semillas; el modelo acertó las 741 restantes.

Prueba de generalización fuera del formato de los packs (14 textos escritos a mano por el autor, no constituyen un conjunto de test):

| Pregunta | Variación introducida | Aciertos | Errores y probabilidad declarada |
|---|---|---|---|
| `paid-on-time` | Ninguna (redacción del pack) | 1 de 1 | — |
| `paid-on-time` | Fechas como 03/11/2026, frase reescrita | 2 de 2 | — |
| `paid-on-time` | "the 4th of July 2026", frase reescrita | 1 de 2 | 1, con probabilidad 1.000 |
| `paid-on-time` | "two days after the due date", sin segunda fecha | 0 de 1 | 1, con probabilidad 1.000 |
| `paid-on-time` | Redacción del pack con fecha de 2027 | 1 de 2 | 1, con probabilidad 1.000 |
| `approval-tier` | Redacción del pack con límites que no aparecen en el pack | 3 de 3 | — |
| `approval-tier` | Política reformulada con otras palabras | 1 de 3 | 2, con probabilidades 0.999 y 0.826 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `float32`: en torno a 0,27 GB de pesos (66.957.317 parámetros × 4 bytes), más activaciones; el repositorio ocupa 0,3 GB. Cabe con holgura en cualquier GPU de consumo actual.
- En `float16` o `bfloat16` los pesos bajarían a aproximadamente 0,13 GB, aunque la ficha no documenta cuantizaciones disponibles.
- GPU recomendadas: no requiere acelerador dedicado; funciona en CPU y en GPUs de gama baja. Cualquier RTX 4090, A100 o H100 lo ejecuta con una fracción mínima de su memoria.
- Cabe en consumer GPU: sí, en todas las GPU con al menos 2 GB de VRAM, y también en CPU.
- Opciones de despliegue: `transformers` (uso mostrado en la model card), inferencia en CPU vía PyTorch, `text-embeddings-inference` (etiqueta presente en el repositorio) y `endpoints_compatible`. No se mencionan `vLLM`, `llama.cpp`, `Ollama` ni `TGI`, y al ser un encoder de clasificación, `vLLM` y `llama.cpp` no son la vía natural para este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Longitud máxima de entrada: no confirmada en la ficha; el modelo base `distilbert-base-uncased` admite 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anuclei/decision-packs-baseline` | 66.957.317 | No disponible (base DistilBERT: 512) | 1.000 en `approval-tier` y `paid-on-time`; 0.512 en `totals-add-up` sobre filas de los packs; falla 5 de 14 textos escritos a mano | Apache 2.0 | Hugging Face, 0 descargas |
| `distilbert/distilbert-base-uncased` (modelo base) | 66.360.000 aproximadamente | 512 | Clasificador de texto general; sin evaluación en los packs | Apache 2.0 | Ampliamente disponible |
| `bert-base-uncased` | 110.000.000 aproximadamente | 512 | Encoder de referencia en `GLUE` y `SQuAD`; sin evaluación en los packs | Apache 2.0 | Ampliamente disponible |

No se han publicado comparativas directas con modelos de la misma tarea de predicción selectiva en la información disponible. La diferencia de parámetros entre este modelo y `distilbert-base-uncased` corresponde a la cabeza de clasificación de 5 clases añadida durante el ajuste.

## Limitaciones y advertencias

- Aprende la redacción de los packs, no la tarea: en 14 textos escritos a mano fuera de ese patrón falló 5, cuatro de ellos con probabilidad igual o superior a 0,999.
- No aprendió `totals-add-up`: tras 12 épocas su precisión es 0,512, equivalente a responder siempre "sí", aunque sus probabilidades sean coherentes (0,511 de media).
- Una puntuación perfecta en un pack es una puntuación sobre una plantilla: cada pack se construye con unos pocos patrones de frase y el modelo vio 60.000 filas de ellos.
- Las probabilidades son fiables dentro de los packs y no fuera de ellos: en los textos manuales erró con confianza prácticamente total.
- El preprocesado es parte del contrato: requiere la pregunta literal de `questions.json`, un espacio alrededor de cada dígito y restringir el softmax a las etiquetas propias de la pregunta (el modelo puntúa cinco: `yes`, `no`, `standard`, `manager`, `director`).
- Sensibilidad a fechas fuera de rango: los textos del pack cubren de 2024 a 2026; con una fecha de vencimiento 2026-12-30 y pago el 2027-01-03, respondió que el pago fue puntual con probabilidad 1,000.
- No está destinado a la lectura de facturas ni a datos reales, tal como advierte el propio autor.
- Solo inglés: cualquier texto en otro idioma queda fuera de la distribución de entrenamiento.
- Riesgo de alucinación no aplica en sentido generativo (no produce texto libre), pero sí existe el riesgo de falsa seguridad calibrada: probabilidades altas en entradas fuera de plantilla.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no impone restricciones adicionales conocidas.
- Datos de confianza bajos por volumen: 0 descargas y 0 likes en el repositorio en el momento de la consulta; el model card está incompleto al final del apartado "Limits" en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/anuclei/decision-packs-baseline
- Dataset: https://huggingface.co/datasets/anuclei/decision-packs
- Repositorio de la herramienta: https://github.com/anuclei/decidecheck
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
