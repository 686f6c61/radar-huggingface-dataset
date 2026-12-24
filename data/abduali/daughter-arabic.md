# Abduali/daughter-arabic

## Resumen

Daughter Arabic (ابنة الشعر العربي) es una adaptación independiente al árabe del muestreador de poesía "Daughter" descrito en el informe EIM-1 de OpenAI. Se trata de un modelo de lenguaje a nivel de carácter, extremadamente pequeño, que continúa una línea inicial de poesía árabe generando texto carácter a carácter. Lo publica el usuario Abduali en Hugging Face bajo el identificador `Abduali/daughter-arabic`.

El modelo reutiliza la arquitectura original del muestreador de OpenAI, pero remapea el vocabulario para incluir 40 identificadores árabes (incluido el símbolo desconocido), conservando los 491.520 parámetros aprendidos en la inicialización y los 638.976 valores float32 almacenados en total. Se entrenó sobre el archivo de poesía clásica del corpus Tarab de Mo El-Haj, con 40.467 poemas de entrenamiento y 696 de validación.

Su relevancia es acotada y experimental: no es un modelo de propósito general, sino una pieza de investigación sobre comportamiento de agentes y generación creativa a nivel de carácter. No impone restricciones de métrica ni rima, y el propio autor advierte que puede repetir frases, inventar palabras y perder concordancia gramatical.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de carácter con dos bloques de anchura 128, dos cabezas de atención por bloque y una cabeza de copia (copy head) |
| Parametros totales | 638.976 valores float32 almacenados (incluidas tablas fijas); 491.520 parámetros aprendidos conservados de la inicialización |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 caracteres (al llenarse, el muestreador conserva la mitad más reciente) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (ar) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer de dos bloques con anchura 128, dos cabezas de atención por bloque, una cabeza de copia y 384 ranuras físicas de vocabulario. El vocabulario árabe efectivo tiene 40 identificadores, incluido el símbolo desconocido. Los índices originales de frontera, desconocido, espacio y salto de línea se mantuvieron en su posición; las ranuras de caracteres se remapearon según la frecuencia de aparición en el entrenamiento árabe. Las ranuras no usadas y el símbolo desconocido se suprimen, y el sesgo de salida directo usa las frecuencias unigrama del conjunto de entrenamiento con la escala de logits original. Los descriptores fijos y las tablas de posición conservan sus valores originales y no codifican categorías lingüísticas del árabe.

El entrenamiento usó el archivo de poesía clásica del corpus Tarab (Mo El-Haj, CC BY 4.0), normalizado con NFKC, sin marcas vocálicas ni alargamientos, con normalización de alif wasla y conservando letras árabes, espacios y saltos de línea. Se eliminaron poemas de menos de 20 caracteres normalizados y duplicados exactos. Un hash determinista asignó aproximadamente el 2 % de los poemas a validación, excluyendo los que contuvieran una línea normalizada presente en entrenamiento. Los poemas se empaquetaron en ventanas de 128 caracteres con un símbolo de frontera. El conjunto de entrenamiento tiene 40.467 poemas y 22.305.757 caracteres puntuados por pasada; el de validación, 696 poemas y 312.397 caracteres.

El entrenamiento se ejecutó en una NVIDIA H200 NVL con PyTorch 2.16.0 y CUDA 13.2, durante tres épocas, con lotes de 64 ventanas y semilla 857960057. Se usó AdamW con betas (0.9, 0.98), weight decay 0.01, recorte de norma de gradiente a 1, calentamiento de 150 pasos hasta 0.002 y decaimiento coseno hasta 0.0002, sin dropout.

## Capacidades

- Generación de texto a nivel de carácter en árabe, orientada a la continuación de versos de poesía clásica.
- Continuación de una línea inicial proporcionada por el usuario, con control de longitud, temperatura y semilla.
- Parada automática en fronteras de poema.
- Gestión de contexto limitado: al llenar los 128 caracteres, conserva la mitad más reciente.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al árabe; no conserva el tokenizador chino original.
- No dispone de modo de razonamiento (etiquetas think), visión ni audio.

## Casos de uso

- Generación experimental de versos árabes a partir de una línea inicial: el modelo continúa un arranque como "يا ليل" con hasta 120 caracteres nuevos, útil para explorar variaciones estilísticas sin coste de cómputo, ya que se ejecuta en CPU.
- Investigación sobre modelos a nivel de carácter: su tamaño (638.976 valores float32) y su implementación en PyTorch permiten estudiar el comportamiento de transformers mínimos y la transferencia de vocabulario entre idiomas.
- Reproducción de experimentos de comportamiento de agentes: sirve para replicar el muestreador de poesía del informe EIM-1 de OpenAI en un idioma distinto al original, con scripts de extracción, preparación y entrenamiento incluidos.
- Docencia y demostraciones de tokenización y remapeo de vocabulario: el código muestra cómo reasignar ranuras de vocabulario por frecuencia de entrenamiento conservando índices especiales.
- Pruebas de pipelines de generación en CPU: al no requerir GPU ni conexión a W&B, es adecuado para validar flujos de descarga, carga local y muestreo en entornos sin acelerador.
- Estudio de métricas de lenguaje a nivel de carácter: la perplejidad de validación (7,15 por carácter) y las curvas de pérdida registradas permiten analizar la convergencia de modelos pequeños sobre corpus poéticos.

## Benchmarks y rendimiento

| Evaluacion | Entropia cruzada (nats por caracter) |
|---|---:|
| Inicializacion arabe antes de entrenar | 3,84455 |
| Mejor validacion (paso 8.169) | 1,96670 |
| Ultimo intervalo de registro de entrenamiento | 1,96841 |

La perplejidad de validación fue de 7,15 por carácter. El mejor checkpoint de validación coincidió con el final. No hubo conjunto de test independiente ni evaluación humana. Las puntuaciones miden predicción de caracteres y no establecen calidad poética.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo almacena 638.976 valores float32 (aproximadamente 2,5 MB de pesos) y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no requiere GPU; la generación está documentada para CPU con Python 3.11 o superior.
- Cabe en cualquier GPU consumer y también en CPU sin acelerador.
- Opciones de despliegue: implementación PyTorch incluida en el repositorio (`sample.py` y `arabic_model.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento se realizó en una NVIDIA H200 NVL, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El único referente citado es el muestreador de poesía original de OpenAI, del que este modelo es una adaptación al árabe; no se publican métricas de aquel para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abduali/daughter-arabic | 638.976 valores float32 | 128 caracteres | Perplejidad 7,15 por carácter (validación) | No disponible | Hugging Face |
| Muestreador de poesía original (OpenAI) | No disponible | No disponible | No disponible | No disponible | HTML en CDN de OpenAI |

## Limitaciones y advertencias

- Puede repetir frases, inventar palabras y perder concordancia gramatical.
- No impone restricciones explícitas de métrica ni de rima.
- El contexto es de solo 128 caracteres; al llenarse, descarta la mitad más antigua.
- El entrenamiento se hizo sobre poesía clásica sin marcas vocálicas, por lo que la salida carece de diacríticos.
- Los datos de evaluación se limitan a validación; no hay conjunto de test independiente ni evaluación humana, y la perplejidad por carácter no mide calidad poética.
- La licencia del modelo no está disponible; el corpus Tarab está bajo CC BY 4.0 y el muestreador original no declara licencia separada para sus pesos.
- No conserva el tokenizador chino original, por lo que no es apto para ese idioma.
- Es un modelo experimental de investigación, no un modelo de propósito general para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Abduali/daughter-arabic
- Muestreador de poesía original (HTML): https://cdn.openai.com/ctf-cdn/daughter-poetry-sampler/ee89db84-2c67-4b71-8e74-06f09fb077b5/index.html
- Informe EIM-1 de OpenAI: https://openai.com/index/surprising-agent-behavior-in-eim1/
- Dataset Tarab: https://huggingface.co/datasets/drelhaj/Tarab/tree/7a7792a4489a5804da35febed6dcf0987ae652cc
- Archivo Classical CSV (fijado): https://huggingface.co/datasets/drelhaj/Tarab/resolve/7a7792a4489a5804da35febed6dcf0987ae652cc/tarab_by_dialect/tarab_Classical.csv
- Paper Tarab: https://arxiv.org/abs/2603.16601
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
