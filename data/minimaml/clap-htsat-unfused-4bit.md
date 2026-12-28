# MinimaML/clap-htsat-unfused-4bit

## Resumen

CLAP (htsat-unfused) 4bit es una versión comprimida del modelo de audio y texto CLAP de LAION, publicada por Minima Machine Learning (MinimaML). El original empareja sonidos con descripciones textuales y también permite buscar clips similares a partir de ejemplos, lo que lo convierte en una herramienta de clasificación zero-shot y detección de eventos sonoros sin necesidad de entrenamiento específico por tarea.

La aportación de esta ficha es la reducción drástica del tamaño: el archivo completo pasa de 614,5 MB a 59,7 MB (aproximadamente una décima parte) y existe además una variante solo de audio de 15,3 MB. Mantiene la arquitectura HTSAT-unfused del original, con cuantización de 2 a 4 bits en las matrices grandes, y según el autor pierde aproximadamente un punto de precisión en la tarea principal de búsqueda de sonidos por nombre.

Es relevante para despliegues en dispositivo, aplicaciones de clasificación de audio en tiempo real o entornos con VRAM y almacenamiento limitados, donde cargar el modelo original completo no es viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTSAT-unfused (audio) + codificador de texto de CLAP; pesos cuantizados en 2-4 bits por bloques |
| Parametros totales | No disponible (tamaño de archivo: 59,7 MB versión completa; 15,3 MB versión solo audio; original 614,5 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2-4 bits con una escala por bloque (64 en parte de audio, 128 en parte de texto); 4 bits en audio, 3 bits en texto, 2 bits en tabla de palabras; partes pequeñas en 16 bits |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio `.small` cargado con `load_small.py` (requiere `numpy`, `torch`, `transformers`; probado con 5.27) |

## Arquitectura y entrenamiento

El modelo deriva de `laion/clap-htsat-unfused`, que combina un codificador de audio HTSAT (hierarchical token-semantic audio transformer) con un codificador de texto, alineados en un espacio común mediante aprendizaje contrastivo. En esta versión de MinimaML, las matrices grandes se almacenan como códigos de 2 a 4 bits con una escala por bloque de números (bloques de 64 en la parte de audio y de 128 en la parte de texto) y una lista de niveles por matriz ajustada a la intensidad de uso de cada entrada. Las partes pequeñas se conservan en 16 bits.

Tras la cuantización, la parte de texto se reentrenó durante 300 pasos para reproducir las respuestas del modelo original sobre títulos y descripciones de sonidos, sin usar los clips ni los nombres del conjunto de test. No se indica en la model card si hubo otras fases de entrenamiento o datos adicionales, y los datos originales de entrenamiento de LAION CLAP no están detallados en la información disponible.

## Capacidades

- Clasificación zero-shot de audio mediante consultas en lenguaje natural (por ejemplo, "a dog barking", "glass breaking").
- Búsqueda de sonidos similares a partir de uno o varios clips de ejemplo, mediante embedding de audio y similitud coseno.
- Detección de eventos sonoros.
- Emparejamiento entre texto y audio en un espacio vectorial común (`logits_per_audio`).
- Variante solo de audio optimizada exclusivamente para búsqueda por ejemplo.
- Funcionamiento on-device por su reducido tamaño.
- No soporta visión, tool calling, agentes ni generación de texto.

## Casos de uso

- Detección de eventos sonoros en dispositivos de borde: el modelo de 59,7 MB cabe en memoria de microcontroladores o móviles y permite clasificar sonidos ambientales en tiempo real sin cruzar la red.
- Búsqueda de audio en librerías y archivos: etiquetar automáticamente clips por consultas textuales ("sirena", "tolva") sin un clasificador entrenado por categoría.
- Indexación de archivos de podcast o grabaciones: generar vectores de audio para búsqueda semántica por contenido sonoro a partir de descripciones.
- Aplicaciones de accesibilidad: notificación de sonidos relevantes en el entorno, usando la variante de 15,3 MB como componente compacto dentro de una aplicación móvil.
- Sistemas de vigilancia o monitorización industrial: detectar anomalías sonoras enseñando unos pocos ejemplos al modelo sound-only y comparando nuevas capturas frente al centroide de muestras positivas.
- Prototipado rápido en investigación: evaluar soluciones de clasificación de audio zero-shot sin descargar el modelo original de 614 MB.
- Aplicaciones embebidas en Raspberry Pi o dispositivos con poca RAM, donde cargar CLAP completo resulta inviable.

## Benchmarks y rendimiento

Evaluación sobre la mitad de clips CC0 o CC-BY de FSD50K (4.234 clips, 989 subidores, 178 nombres con al menos 20 ejemplos para pruebas de ejemplo). Métrica: mean average precision × 100. Rangos al 95 % sobre subidores.

| Test | Original | Este modelo | Diferencia |
|---|---|---|---|
| Buscar sonidos por nombre | 55,42 | 54,27 | -1,15 [-1,58, -0,68] |
| Con 1 ejemplo (solo audio) | 39,52 | 39,03 | -0,49 [-0,60, -0,36] |
| Con 5 ejemplos (solo audio) | 60,41 | 59,84 | -0,57 [-0,74, -0,38] |
| Con 20 ejemplos (solo audio) | 68,63 | 67,92 | -0,71 [-0,91, -0,51] |

Advertencia del autor: CLAP se entrenó con sonidos de Freesound y FSD50K proviene de Freesound, por lo que las puntuaciones absolutas pueden estar sesgadas al alza para ambos modelos; lo relevante es la diferencia entre ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: entorno de ~60 MB de pesos en la versión completa; ~15 MB en la variante solo audio, más tramos intermedios de activación y el coste del codificador de audio y texto.
- GPU recomendadas: cualquier GPU con memoria suficiente; no se especifican modelos concretos.
- Cabe en GPU de consumo y en CPU: el tamaño del archivo lo hace viable en dispositivos de borde, móviles y single-board computers.
- Opciones de despliegue: no se documentan servidores como vLLM, TGI, Ollama o llama.cpp; el uso indicado es directo con `numpy`, `torch` y `transformers`, cargando con `load_small.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Licencia | Tarea | Disponibilidad |
|---|---|---|---|---|
| MinimaML/clap-htsat-unfused-4bit (este) | 59,7 MB (completo) / 15,3 MB (solo audio) | Apache 2.0 | Audio-texto y búsqueda por ejemplo | Hugging Face |
| laion/clap-htsat-unfused (original) | 614,5 MB | Apache 2.0 | Audio-texto y búsqueda por ejemplo | Hugging Face |
| Otras alternativas de la misma categoría | No disponibles | No disponible | No disponible | No disponible |

Comparado con el original, la diferencia es de precisión (-0,49 a -1,15 puntos MAP según la tarea) a cambio de una reducción de tamaño de aproximadamente diez veces.

## Limitaciones y advertencias

- La precisión es ligeramente inferior a la del modelo original en todas las tareas evaluadas.
- La evaluación se realizó en FSD50K, derivado de Freesound (el mismo origen que los datos de entrenamiento de CLAP), por lo que puede no reflejar rendimiento en dominios sonoros distintos.
- No se especifican sesgos conocidos ni coberturas de idioma; la model card no detalla los idiomas soportados por el codificador de texto.
- Riesgo de falsos positivos o negativos en nombres de sonidos no representados en el vocabulario de entrenamiento de CLAP.
- Dependencia de un script propio (`load_small.py`) y de un formato `.small` no estándar; no es directamente interoperable con ecosistemas como `transformers` sin ese loader.
- Licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de atribución y aviso de cambios.
- El modelo original se incluye sin modificar (config y tokenizador); cualquier condición del original aplica igualmente.

## Enlaces

- Hugging Face: https://huggingface.co/MinimaML/clap-htsat-unfused-4bit
- Modelo base: https://huggingface.co/laion/clap-htsat-unfused
- Dataset de evaluación FSD50K: https://zenodo.org/records/4060432
