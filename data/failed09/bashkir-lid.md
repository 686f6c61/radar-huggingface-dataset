# failed09/bashkir-lid

## Resumen

Bashkir LID (Binary BA vs NON_BA) es un clasificador binario de identificación de idioma publicado por el usuario failed09 en Hugging Face. Su función es determinar si un fragmento de texto está escrito en bashkir (código `ba`) o no (`non_ba`), actuando como una puerta de filtrado ligera para la construcción de corpus y el triaje de textos procedentes de OCR. Está pensado para ejecutarse en CPU local sin dependencias pesadas, lo que lo hace adecuado para pipelines de limpieza de datos a gran escala donde el coste por inferencia debe ser mínimo.

A diferencia de los detectores multilingües basados en transformers, este modelo no es una red neuronal profunda: es un clasificador lineal (SGDClassifier con pérdida logarítmica) sobre características TF-IDF de doble canal (n-gramas de caracteres y de palabras), exportado a ONNX. El repositorio distribuye únicamente los artefactos de inferencia (`model.onnx`, `vectorizer.json`, `lid.py`), no los datos de entrenamiento ni el pipeline original en joblib. La licencia es Apache-2.0 y el tamaño del repositorio es prácticamente nulo (0.0 GB), lo que confirma la naturaleza compacta del artefacto.

El modelo es relevante en el contexto del procesamiento de lenguas túrquicas de bajos recursos: el bashkir comparte alfabeto y buena parte del léxico con el tártaro, lo que dificulta su separación con detectores genéricos. El autor declara un entrenamiento con negativos duros procedentes de lenguas túrquicas hermanas, ruso y texto técnico ruidoso, prestando atención específica a la distinción bashkir/tártaro. La versión publicada es la v3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador lineal (SGDClassifier con log-loss) sobre TF-IDF de doble canal, exportado a ONNX (opset 17) |
| Parámetros totales | No disponible (el repositorio no publica recuento de parámetros; el modelo es lineal sobre 240.000 características) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificador de fragmentos; sin ventana declarada) |
| Tipos de cuantización | No disponible (el artefacto se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | `ba` (bashkir) como clase positiva; el resto de lenguas se agrupa en `non_ba`. Metadatos de idioma: `ba`, `ru` |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) más `vectorizer.json` con los vocabularios de características |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal de dos canales. Por un lado extrae n-gramas de caracteres con `char_wb` en el rango 2–5; por otro, n-gramas de palabras en el rango 1–2. Ambas representaciones se unen mediante una unión de características y se vectorizan con TF-IDF, generando un espacio de 240.000 características. Sobre ese espacio se entrena un `SGDClassifier` con pérdida logarítmica, cuya salida se normaliza con una sigmoide y se exporta a un grafo ONNX de una sola pasada. El preprocesado (minúsculas Unicode y construcción de las características dispersas) lo implementa el adaptador `lid.py`, que recibe tensores dispersos con identificadores y recuentos de caracteres y palabras.

El entrenamiento se realizó con textos en bashkir y con negativos duros procedentes de lenguas túrquicas hermanas, ruso y texto técnico o ruidoso, con especial énfasis en la separación bashkir/tártaro. Los textos de entrenamiento y el pipeline original en joblib no se distribuyen en el repositorio. El grafo ONNX no requiere operadores personalizados ni la instalación de Transformers. No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Identificación binaria de idioma: decide entre `ba` y `non_ba` para un fragmento de texto.
- Salida de etiqueta y probabilidad: devuelve la clase y la probabilidad asociada a `ba`.
- Inferencia en CPU: el grafo ONNX se ejecuta en ONNX Runtime sin GPU y sin dependencias de Transformers.
- Procesamiento por lotes: el adaptador `lid.py` gestiona el preprocesado, el batching y la validación de sumas de comprobación.
- Filtrado de corpus: pensado para descartar texto no bashkir en la construcción de corpus.
- Triaje de OCR: útil para separar fragmentos legibles de ruido técnico antes de un procesamiento posterior.
- Distinción reforzada frente al tártaro: el entrenamiento con negativos duros busca reducir la confusión entre bashkir y tártaro.
- Umbral operativo configurable: permite ajustar el punto de corte entre 0,35, 0,40 y 0,50 según el compromiso entre exhaustividad y falsos positivos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Construcción de corpus en bashkir: el modelo actúa como puerta de paso para descartar texto no bashkir antes de incorporarlo a un corpus de entrenamiento, reduciendo el ruido con un coste de inferencia muy bajo en CPU.
- Limpieza de datos web rastreados: en un pipeline de crawling se puede aplicar el clasificador a cada documento o párrafo para retener solo los que superan el umbral de 0,50, minimizando la aceptación de texto no bashkir.
- Triaje de resultados de OCR: tras digitalizar documentos, el modelo separa fragmentos con texto bashkir legible de ruido técnico, artefactos y cadenas vacías, que el pipeline debe gestionar con reglas explícitas.
- Filtrado previo a un detector multilingüe: como etapa barata antes de invocar el modelo multiclase del mismo autor (que distingue `ba`, `tt`, `ru` y `other`), reduciendo el volumen de texto que llega al clasificador más costoso.
- Aplicaciones locales sin GPU: herramientas de escritorio o servicios embebidos que necesitan decidir si un texto es bashkir pueden ejecutar el ONNX en CPU sin instalar un stack de aprendizaje profundo.
- Control de calidad en pipelines de anotación: aplicar el umbral de 0,35–0,40 junto con diccionarios y reglas de calidad para conservar más texto bashkir válido en fases de alta exhaustividad, con revisión humana posterior.
- Enrutamiento de contenido en aplicaciones multilingües: decidir si un texto debe enviarse a un procesador específico de bashkir o a un flujo genérico para el resto de lenguas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, sobre un benchmark de 4.000 frases con etiquetas débiles y sobre conjuntos de estrés:

| Evaluación | Resultado |
|---|---|
| Precisión binaria (benchmark de 4.000 frases, etiquetas débiles) | 93,25% |
| Retención de bashkir a umbral 0,50 | 730/1.000 (73,0%) |
| Rechazo de no bashkir a umbral 0,50 | 3.000/3.000 (0,0% de falsa aceptación) |
| Suite adversarial manual (tártaro, kazajo, chuvasio, ruso con inserciones de bashkir, código y ruido) | 26/26 |
| Conjunto de estrés independiente de 100 ejemplos | 97/100 |

Puntos operativos medidos, según `META.json`:

| Umbral de probabilidad `ba` | Exhaustividad `ba` | Falsa aceptación `non_ba` |
|---:|---:|---:|
| 0,50 | 73,0% (730/1.000) | 0/3.000 |
| 0,40 | 78,3% (783/1.000) | 2/3.000 |
| 0,35 | 80,8% (808/1.000) | 4/3.000 |

Ejemplos de predicción publicados en la model card:

| Texto | Predicción | Probabilidad `ba` |
|---|---|---:|
| `Мин башҡорт телен яратам.` | `ba` | 0,998 |
| `Бары бала бара.` | `ba` | 0,927 |
| `Сегодня хорошая погода.` | `non_ba` | 0,044 |
| `SELECT id FROM users WHERE active = TRUE;` | `non_ba` | 0,011 |

No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, aunque no es necesario; el artefacto es de tamaño despreciable (repositorio de 0,0 GB).
- Opciones de despliegue: ONNX Runtime (dependencia declarada), con el adaptador `lid.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un clasificador lineal.
- Latencia y throughput: no disponibles de forma numérica; el autor describe la clasificación como de una sola pasada y rápida, adecuada para inferencia local en CPU.
- Dependencias de instalación: `huggingface_hub`, `onnxruntime` y `numpy`.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bashkir LID (Binary BA vs NON_BA) | Clasificador lineal TF-IDF + ONNX | `ba` vs `non_ba` | No disponible | Apache-2.0 | Hugging Face (`failed09/bashkir-lid`) |
| Bashkir Multiclass LID | Clasificador multiclase (mismo autor) | `ba`, `tt`, `ru`, `other` | No disponible | No disponible en la información proporcionada | Hugging Face (`failed09/bashkir-lid-multiclass`) |
| Detectores de idioma multilingües genéricos | Modelos basados en transformers o en n-gramas | Decenas de idiomas | Variable | Variable | Disponibles en Hugging Face |

La comparación con detectores multilingües genéricos no puede cuantificarse porque la información proporcionada no incluye resultados de esos modelos sobre bashkir ni sobre la distinción bashkir/tártaro. El modelo multiclase del mismo autor es la alternativa natural cuando se necesita la etiqueta de la lengua rechazada en lugar de una simple decisión de paso/rechazo.

## Limitaciones y advertencias

- Decisión exclusivamente binaria: no identifica qué lengua no bashkir se ha detectado; solo devuelve `ba` o `non_ba`.
- Benchmark con etiquetas débiles: la evaluación no procede de un conjunto Gold revisado por expertos, por lo que las cifras deben interpretarse con cautela.
- Las probabilidades son puntuaciones del modelo, no probabilidades humanas calibradas.
- El umbral estricto de 0,50 implica falsos rechazos de bashkir válido, especialmente en frases cortas o similares al tártaro; el propio autor lo advierte.
- Ambigüedad con tártaro y otras lenguas túrquicas, cadenas cortas, nombres propios, artefactos de OCR y texto mezclado de idiomas.
- Las cadenas vacías, los fragmentos de OCR y el ruido técnico deben gestionarse con reglas explícitas del pipeline.
- Para construcción de corpus con alta exhaustividad se recomienda combinarlo con el LID multiclase, diccionarios, reglas de calidad y revisión humana.
- No se distribuyen los textos de entrenamiento ni el pipeline original en joblib, lo que limita la reproducibilidad completa del entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar el aviso de licencia y las sumas de comprobación del release.
- No es un detector multilingüe general y no debe usarse como tal.
- El modelo tiene un volumen de descargas muy bajo (12) y ningún like, por lo que su validación por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/failed09/bashkir-lid
- Modelo multiclase relacionado: https://huggingface.co/failed09/bashkir-lid-multiclass
- Metadatos y resultados de validación: `META.json` en el repositorio del modelo
- Sumas de comprobación del release: `SHA256SUMS` en el repositorio del modelo
