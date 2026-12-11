# jekunz/true-friends-pixel-translit-s3

## Resumen

True Friends pixel (translit, seed 3) es un codificador de texto basado en PIXEL, una arquitectura que procesa el texto renderizado como imagen en lugar de tokenizarlo. Lo desarrolla jekunz como parte del proyecto *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*, cuyo objetivo es estudiar cómo distintos tipos de codificadores alinean palabras similares entre lenguas emparentadas. Este modelo concreto es uno de los tres codificadores emparejados del estudio (PIXEL, subword y carácter) y se corresponde con la semilla 3.

El modelo cuenta con 111.655.680 parámetros (aproximadamente 112 M), 12 capas, 768 unidades ocultas y 12 cabezas de atención con RoPE. Se preentrenó con enmascaramiento al 25 % durante 100 000 pasos sobre 256 fragmentos por paso, usando FineWeb-2 (y FineWeb para inglés) en 21 lenguas eslavas y germánicas. La variante "translit" incluye en el entrenamiento un 10 % de documentos cirílicos seguidos de su transliteración, lo que busca reforzar la alineación entre escrituras.

Su relevancia es fundamentalmente de investigación: permite comparar representaciones basadas en píxeles frente a subword y carácter en tareas de alineación léxica cross-lingüe, y ofrece un codificador ligero (0,4 GB de repo) que cabe en hardware modesto. No es un modelo generativo ni un modelo de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PIXEL (transformer que procesa texto renderizado como imagen), 12 capas, 768 unidades ocultas, 12 cabezas, RoPE |
| Parametros totales | 111.655.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/quantizadas) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 lenguas eslavas y germánicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un codificador transformer tipo PIXEL: en lugar de operar sobre tokens de subpalabras, recibe el texto renderizado como imagen y lo divide en parches de 16 píxeles, con tamaño de fuente 12 y la fuente fijada a Noto Sans. Consta de 12 capas, 768 unidades ocultas y 12 cabezas de atención con codificación posicional rotatoria (RoPE). El renderizado debe replicarse tal cual se hizo en el entrenamiento mediante el renderizador adaptativo de la librería mpixel y el alias de fuente definido en `pretraining/font_alias.py` del repositorio de código.

El preentrenamiento usó enmascaramiento al 25 % durante 100 000 pasos, con 256 fragmentos por paso, sobre FineWeb-2 (FineWeb para inglés) en 21 lenguas eslavas y germánicas. La variante "translit" añade al corpus un 10 % de documentos ciríclicos presentados como pasajes seguidos de su transliteración, una innovación orientada a que el modelo aprenda correspondencias entre escrituras cirílica y latina a nivel de representación visual. No se documentan fases de RLHF, DPO ni ajuste supervisado; se trata de un codificador preentrenado, no de un modelo instruido.

## Capacidades

- Codificación de texto renderizado como imagen en parches de 16 px, generando representaciones vectoriales del texto.
- Alineación cross-lingüe de palabras similares entre lenguas eslavas y germánicas, el objetivo central del proyecto.
- Manejo de texto en escritura cirílica y latina, con refuerzo explícito de la correspondencia entre ambas gracias al entrenamiento con transliteraciones.
- Cobertura de 21 idiomas: polaco, checo, eslovaco, croata, esloveno, bosnio, ruso, ucraniano, bielorruso, búlgaro, macedonio, serbio, inglés, alemán, neerlandés, afrikáans, luxemburgués, sueco, danés, noruego bokmål e islandés.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión general ni modo thinking: es un codificador, no un modelo generativo.

## Casos de uso

- Investigación en alineación léxica cross-lingüe: usar las representaciones del codificador para medir similitud entre palabras de lenguas emparentadas y comparar con los codificadores subword y carácter del mismo estudio, aprovechando que los tres están emparejados por diseño experimental.
- Análisis de robustez frente a escritura: evaluar si un codificador basado en píxeles alinea mejor términos cirílicos y latinos (por ejemplo, ruso y polaco) que un tokenizador subword, gracias al 10 % de datos con transliteración.
- Búsqueda y deduplicación multilingüe: generar embeddings de pasajes en las 21 lenguas cubiertas para detectar documentos casi duplicados entre escrituras distintas en corpus eslavos y germánicos.
- Estudios de transferencia entre lenguas de recursos altos y bajos: comparar el comportamiento del modelo en islandés o luxemburgués frente a ruso o alemán dentro del mismo espacio de representación.
- Reproducción de experimentos académicos: al ser un checkpoint con semilla fijada (seed 3) y código público, sirve para replicar los resultados del paper y como línea base en trabajos de representación visual de texto.
- Prototipado ligero en hardware modesto: con 112 M de parámetros y 0,4 GB de pesos, se puede cargar en una GPU de consumo para experimentos de extracción de características sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB solo para pesos (112 M de parámetros); con activaciones y renderizado de imágenes, un margen de 1-2 GB es prudente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está claramente sobredimensionado para estas últimas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained`, junto con la librería `mpixel` (instalable desde el repositorio de ilkerkesen en GitHub) para el renderizado adaptativo. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends pixel (translit, s3) | 111,7 M | no disponible | PIXEL (texto como imagen) | Apache 2.0 | Hugging Face |
| Codificador subword de True Friends | no disponible | no disponible | Subword | no disponible | Repositorio del proyecto |
| Codificador carácter de True Friends | no disponible | no disponible | Basado en caracteres | no disponible | Repositorio del proyecto |
| Codificadores multilingües tipo XLM-R base | ~278 M | 512 | Subword | MIT | Hugging Face |

La comparación más directa es con los otros dos codificadores emparejados del mismo estudio (subword y carácter), que comparten corpus y protocolo de entrenamiento y difieren únicamente en la representación de entrada. Frente a codificadores multilingües convencionales como XLM-R, este modelo es aproximadamente 2,5 veces más pequeño y sustituye el tokenizador por renderizado de imagen, lo que cambia por completo el preprocesado necesario.

## Limitaciones y advertencias

- Es un codificador preentrenado: no genera texto, no sigue instrucciones y no admite diálogo ni tool calling.
- El preprocesado es frágil: exige replicar exactamente el renderizado de entrenamiento (parches de 16 px, fuente 12, Noto Sans fijada mediante el alias de fuente); desviarse de él degrada las representaciones.
- Cobertura lingüística limitada a 21 lenguas eslavas y germánicas; fuera de ese conjunto no hay garantías.
- Riesgo de sesgos heredados de FineWeb-2 y FineWeb, con la composición y filtrado propios de esos corpus web.
- No se documentan evaluaciones de rendimiento, por lo que no hay evidencia publicada de su calidad frente a alternativas en tareas downstream.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para producción como servicio final, sino como componente de investigación.
- Ausencia de datos sobre longitud de contexto y cuantizaciones disponibles limita la planificación de despliegues a gran escala.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: ecosistema mínimo, sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-pixel-translit-s3
- Código del proyecto: https://github.com/jekunz/true-friends
- Librería mpixel: https://github.com/ilkerkesen/mpixel
