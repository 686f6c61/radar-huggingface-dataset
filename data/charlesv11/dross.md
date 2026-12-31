# charlesv11/dross

## Resumen

Dross es un modelo de clasificación de texto en inglés, desarrollado por charlesv11 dentro del proyecto Conifer, que puntúa hasta qué punto una publicación de X "suena a slop": farming de engagement, hype vacío, spam y consejos copiados y pegados. Está pensado para funcionar en el navegador como parte de la extensión gratuita [Dross](https://dross.conifer.build), que limpia el feed de X, y se distribuye como un derivado de BAAI/bge-small-en-v1.5 con el vocabulario reducido a 14.000 piezas. El repositorio incluye también, en la carpeta `large/`, adaptadores para Gemma 4 31B y Qwen3.8 27B que no se usan en la extensión.

El problema que aborda es el ruido de las redes sociales y la falta de un filtro de baja latencia que funcione en cliente, sin depender de un servidor. Según la model card, el modelo pequeño identifica el 56 % del slop cuando se marca el 2 % de publicaciones correctas y el 79 % cuando ese umbral sube al 5 %; la versión grande alcanza el 89 % y el 96 % en los mismos escenarios. El alcance del recuento de parámetros no está verificado; la model card menciona 27 millones de pesos y un archivo `model.bin` de 27,5 MB en 8 bits.

La relevancia inmediata reside en su despliegue: es un clasificador de 14.000 piezas y 126 piezas de contexto efectivo (unas 90 palabras) que puede ejecutarse en webassembly dentro del navegador, con una licencia MIT y un pipeline `text-classification` compatible con `transformers`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (finetune de BAAI/bge-small-en-v1.5, vocabulario reducido a 14.000 piezas) |
| Parametros totales | No disponible (la model card indica 27 millones de pesos; alcance no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 126 piezas (unas 90 palabras) |
| Tipos de cuantizacion | 8 bits (`model.bin`, 27,5 MB) y safetensors en precisión completa |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, model.bin (8 bits), config.json, vocab.txt, pieces.py |
| Pipeline | text-classification |
| Sistema de tokenización | Propio (`pieces.py`), no el tokenizador BERT estándar |

## Arquitectura y entrenamiento

El modelo se construye sobre BAAI/bge-small-en-v1.5, un transformer tipo BERT para representaciones de texto. Al base se le reduce el vocabulario a 14.000 piezas, aprendidas del teacher, y se sustituye el tokenizador estándar por un segmentador propio en `pieces.py` que conserva emojis, saltos de línea y mayúsculas como señales, y reemplaza enlaces y nombres. Según la model card, usar el tokenizador BERT estándar produce puntuaciones incorrectas. El modelo lee las primeras 126 piezas de una publicación, aproximadamente 90 palabras.

El entrenamiento es de destilación en cascada. Se parte de 3,3 millones de publicaciones en inglés de cuatro colecciones públicas de Hugging Face (`SinclairSchneider/tweets_sample_2026`, `Rabrg/community-archive`, `gsjcm/x_dataset_28` y `bdkzk/x_dataset_204`). Tres lectores de IA (Opus, Astra y Neon) puntuaron unas 6.100 publicaciones siguiendo la rúbrica del proyecto y un modelo de 35B puntuó 42.000 más. Con esas etiquetas se afinó Qwen3-8B como teacher, que etiquetó 430.000 publicaciones. Finalmente, el modelo pequeño se entrenó con las puntuaciones del teacher para el resto de publicaciones y con los juicios de los lectores. La model card no menciona RLHF ni DPO; el proceso descrito es de destilación supervisada.

## Capacidades

- Clasificación binaria/ordinal de texto en inglés: devuelve una puntuación numérica por publicación (a mayor puntuación, más se parece a slop) y una etiqueta `"clear"`, `"likely"` o `"fine"`.
- Detección de patrones concretos: farming de engagement, hype vacío, spam, alarmismo, aperturas del tipo "this is insane" y consejos copiados y pegados.
- Procesamiento de texto con señalización de formato: mantiene emojis, saltos de línea y mayúsculas como características de entrada.
- Ejecución en navegador mediante webassembly y versión cuantizada a 8 bits para la extensión.
- No es un detector de IA: juzga cómo se lee una publicación, no quién o qué la escribió.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; es un clasificador de una sola pasada.
- Capacidad multilingüe: limitada al inglés.

## Casos de uso

- Filtrado de feed en el navegador: la extensión Dross evalúa cada publicación visible de X y la pliega u ordena según la puntuación; es viable por su tamaño reducido y su ejecución en webassembly.
- Moderación asistida de comunidades: un administrador puede marcar publicaciones con etiqueta `"clear"` para revisión humana, como paso previo a una cola de moderación.
- Investigación sobre calidad de contenido: un analista puede etiquetar corpus de publicaciones en inglés de 2026 y medir la prevalencia de slop por temas, usando `Dross.judge()` en lote.
- Clasificación previa en pipelines de datos: filtrar un feed antes de pasarlo a un modelo de análisis más costoso, reduciendo el volumen de entradas irrelevantes en un 56-79 % según el umbral.
- Prototipado de extensiones y herramientas de cliente: el formato `model.bin` de 8 bits y la licencia MIT permiten integrar el clasificador en extensiones de navegador o aplicaciones locales sin servidor.
- Etiquetado de conjuntos de datos: generar etiquetas preliminares en publicaciones en inglés para entrenar otro modelo o para depurar discursos con criterios explícitos de la rúbrica del proyecto.
- Evaluación de cuentas o campañas: agrupar publicaciones de una cuenta por puntuación media y revisar manualmente las más altas; la model card desaconseja usarlo como evidencia sobre una persona.

## Benchmarks y rendimiento

La model card declara resultados sobre 823 publicaciones públicas en inglés de X de 2026 que el modelo no vio durante el entrenamiento, etiquetadas por tres lectores de IA y ponderadas a una mezcla típica con un 10 % de slop. Los datos son declarados por el autor y no están verificados:

| Metrica | Valor | Verificado |
|---|---|---|
| Recall: slop marcado (Balanced) | 0,857 | No |
| Falsos positivos: publicaciones correctas marcadas (Balanced) | 0,113 | No |
| ROC-AUC | 0,926 | No |

Umbrales adicionales declarados sobre el mismo conjunto:

| Umbral | Slop marcado | Publicaciones correctas marcadas | Publicaciones buenas marcadas |
|---|---|---|---|
| Relaxed (1) | 67 % | 6,7 % | 4,2 % |
| Balanced (0) | 86 % | 11 % | 6,6 % |
| Strict (−0,85) | 88 % | 20 % | 14 % |

La model card añade que, cuando se le da la publicación completa en lugar de los 280 caracteres visibles, el umbral Balanced marca el 94 % de 264 publicaciones largas de slop frente al 80 % con el texto recortado, y también aumenta los falsos positivos en publicaciones largas correctas (61 % frente a 49 % sobre 344 casos difíciles).

## Requisitos de hardware

- Inferencia en CPU: el modelo es un BERT de aproximadamente 27 millones de pesos; la model card no ofrece medidas de VRAM ni de latencia. El archivo cuantizado a 8 bits ocupa 27,5 MB, por lo que cabe holgadamente en memoria de cualquier dispositivo.
- GPU: no se han publicado requisitos de GPU. Un modelo de este tamaño se ejecuta sin dificultad en cualquier GPU de consumo o incluso en CPU y en el navegador.
- Ejecución en cliente: la extensión lo despliega en webassembly; en Python se carga con `torch`, `transformers` y `huggingface_hub`.
- Opciones de despliegue: `transformers` con `torch`; la model card no menciona vLLM, llama.cpp, Ollama ni TGI para este modelo. La descarga recomendada excluye `large/` con `hf download charlesv11/dross --exclude "large/*"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Comentario |
|---|---|---|---|---|---|
| Dross (este modelo) | ~27 millones de pesos (no verificado) | 126 piezas (~90 palabras) | 86 % de slop marcado con 11 % de falsos positivos; ROC-AUC 0,926 | MIT | Diseñado para navegador; solo inglés y solo X |
| Dross large (Gemma 4 31B y Qwen3.8 27B con adaptadores) | Adaptadores sobre modelos de 27-31B | No disponible | 89 % de slop marcado con 2 % de publicaciones correctas; 96 % con 5 % | Propia, descrita en `large/README.md` | Requiere ~120 GB de memoria gráfica; no se usa en la extensión |
| Detector genérico de spam en inglés con BERT | Variable | Variable | No disponible | Variable | No se dispone de un equivalente público del mismo autor ni de resultados comparables en la información proporcionada |

La model card no incluye comparativas directas con otros modelos públicos de spam o engagement-bait; la única comparación es interna entre el modelo pequeño y los adaptadores grandes.

## Limitaciones y advertencias

- Sesgo hacia publicaciones de tecnología: lanzamientos, consejos y noticias de producto se confunden con farming; es donde se concentran la mayoría de los errores.
- Cobertura incompleta: el slop sin petición explícita (alarmismo, aperturas tipo "this is insane" o historias de negocios de segunda mano) suele pasar sin marcar.
- Textos muy cortos: no aprendió de publicaciones de menos de tres palabras; la extensión no consulta al modelo en esos casos.
- Idioma y plataforma: solo se entrenó con publicaciones en inglés de X; no se debe usar en otros idiomas ni en otros sitios.
- Sesgo de evaluación: los rótulos de entrenamiento y de test fueron producidos por lectores de IA, por lo que el modelo hereda su criterio de gusto; ningún panel humano lo ha revisado.
- Equidad no medida: no se ha estudiado si penaliza de forma desigual a dialectos o a inglés de segunda lengua.
- No es un detector de IA: juzga el estilo, no la autoría ni el origen del texto.
- Riesgo de falso positivo: con el umbral Balanced se marca el 11 % de publicaciones correctas y el 6,6 % de las etiquetadas como buenas; en el umbral estricto esos porcentajes suben al 20 % y al 14 %.
- Contexto limitado: lee solo las primeras 126 piezas; en publicaciones largas, el texto oculto tras "Show more" no se evalúa salvo que se le pase completo.
- Uso comercial: la licencia MIT permite uso comercial, pero la model card recomienda no usar la puntuación para sancionar cuentas, decidir quién puede leer qué ni como evidencia sobre una persona.
- Datos de entrenamiento: las publicaciones y sus juicios no se han publicado por derechos de autor; dos de las cuatro colecciones de origen no declaran licencia. 29 de las 2.400 publicaciones de entrenamiento evaluadas tienen una copia casi idéntica en el conjunto mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlesv11/dross
- Extensión Dross: https://dross.conifer.build
- Rúbrica de evaluación (COMPASS): https://github.com/Conifer-Development/dross/blob/main/docs/COMPASS.md
- Código de entrenamiento: https://github.com/Conifer-Development/dross/tree/main/tools/train
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Colecciones de datos mencionadas: `SinclairSchneider/tweets_sample_2026`, `Rabrg/community-archive`, `gsjcm/x_dataset_28`, `bdkzk/x_dataset_204` (en Hugging Face)
