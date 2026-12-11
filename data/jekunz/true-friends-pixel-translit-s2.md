# jekunz/true-friends-pixel-translit-s2

## Resumen

True Friends: pixel model (translit, seed 2) es un codificador de texto basado en visión (PIXEL) desarrollado por jekunz como parte del trabajo *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. El modelo forma parte de un conjunto de tres codificadores emparejados (PIXEL, subword y basado en caracteres) diseñados para estudiar la alineación cross-lingüe de palabras similares entre lenguas eslavas y germánicas. Resuelve el problema de representar texto como imagen renderizada para que un transformer de visión capture similitudes ortográficas entre lenguas emparentadas sin depender de tokenizadores específicos.

Arquitectura transformer de 12 capas, 768 unidades ocultas, 12 cabezas de atención y RoPE, con 111.655.680 parámetros totales. Se preentrenó con enmascaramiento al 25% durante 100.000 pasos sobre 256 fragmentos por paso extraídos de FineWeb-2 (FineWeb para inglés) en 21 lenguas eslavas y germánicas. La variante "translit" incluye un 10% de documentos cirílicos como pasajes seguidos de su transliteración, lo que introduce señal de alineación entre escrituras.

Es relevante para investigación en multilingüismo y representaciones libres de tokenizador: demuestra que un codificador puramente visual puede alinear palabras similares entre lenguas con alfabetos distintos (latino y cirílico) sin vocabulario compartido. Su licencia Apache 2.0 y su tamaño compacto (0,4 GB) lo hacen accesible para experimentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión (PIXEL), 12 capas, 768 unidades ocultas, 12 cabezas, RoPE |
| Parámetros totales | 111.655.680 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un codificador transformer de 12 capas con 768 unidades ocultas, 12 cabezas de atención y codificación posicional rotatoria (RoPE). A diferencia de un transformer de texto convencional, opera sobre representaciones visuales del texto: cada entrada se renderiza como imagen con el renderizador adaptativo de la librería mpixel, en parches de 16 píxeles y tamaño de fuente 12, con la fuente fijada a Noto Sans. El modelo produce representaciones contextuales de la imagen textual, no tokens discretos.

El preentrenamiento usó enmascaramiento al 25% durante 100.000 pasos, con 256 fragmentos por paso, sobre FineWeb-2 (FineWeb para inglés) en 21 lenguas eslavas y germánicas. La variante "translit" añade un 10% de documentos cirílicos presentados como pasajes seguidos de su transliteración, lo que fuerza al modelo a alinear representaciones entre escrituras. No se documenta en la información disponible el uso de RLHF, DPO ni fases de ajuste supervisado posteriores. El modelo es un codificador, no un generador: no incluye cabeza de lenguaje.

## Capacidades

- Codificación de texto renderizado como imagen mediante el renderizador adaptativo de mpixel (parches de 16 px, fuente 12, Noto Sans).
- Representaciones cross-lingües alineadas para palabras similares entre lenguas eslavas y germánicas.
- Manejo conjunto de alfabeto latino y cirílico sin tokenizador compartido, gracias al entrenamiento con transliteraciones.
- Extracción de embeddings contextuales por capa para tareas de similitud léxica y alineación.
- Soporte de 21 lenguas: eslavas (pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr) y germánicas (en, de, nl, af, lb, sv, da, nb, is).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un codificador.
- No dispone de modo thinking, visión general (solo texto renderizado) ni audio.

## Casos de uso

- Investigación en alineación léxica cross-lingüe: obtener embeddings de pares de palabras en lenguas emparentadas (por ejemplo, polaco y ruso) y medir similitud coseno para estudiar cognados y falsos amigos, aprovechando el entrenamiento con transliteraciones.
- Evaluación de representaciones libres de tokenizador: comparar el codificador PIXEL con las variantes subword y character del mismo trabajo para aislar el efecto del tokenizador en tareas de similitud.
- Búsqueda de cognados en corpus multilingües: indexar embeddings de términos renderizados y recuperar candidatos ortográficamente próximos entre alfabetos latino y cirílico.
- Detección de préstamos y transliteraciones: usar las representaciones para identificar palabras de origen común entre lenguas eslavas con distinta escritura.
- Análisis de similitud ortográfica para normalización de nombres propios: emparejar variantes transliteradas de un mismo nombre entre lenguas del conjunto soportado.
- Reproducción de experimentos académicos: el repositorio de código permite regenerar el pipeline de renderizado y evaluar el modelo en los benchmarks del paper, útil para revisión por pares y replicación.
- Estudio de sesgos de representación visual del texto: analizar cómo el renderizado (fuente, tamaño, resolución) afecta a la calidad de los embeddings en lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los 111,7 M de parámetros (0,45 GB de pesos más activaciones); el repositorio ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es más que suficiente. Para procesar lotes grandes de imágenes renderizadas conviene una GPU con 8-16 GB (RTX 4070, RTX 4090, A10).
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650, RTX 3050 y modelos integrados con suficiente memoria compartida.
- Opciones de despliegue: carga mediante `transformers.AutoModel` con el registro de mpixel (`mpixel.models.auto_register`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles. El coste dominante es el renderizado de texto a imagen, no la inferencia del transformer.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| true-friends-pixel-translit-s2 | 111,7 M | no disponible | Codificador PIXEL cross-lingüe | Apache 2.0 | Hugging Face |
| Codificador subword de True Friends | no disponible | no disponible | Codificador subword cross-lingüe | no disponible | Repositorio del proyecto |
| Codificador character de True Friends | no disponible | no disponible | Codificador basado en caracteres cross-lingüe | no disponible | Repositorio del proyecto |
| XLM-R base | 278 M | 512 | Codificador de texto multilingüe | MIT | Hugging Face |

La comparación más directa es con los otros dos codificadores del mismo trabajo (subword y character), que comparten datos y objetivo de entrenamiento pero difieren en la representación de entrada. Frente a XLM-R, este modelo evita el tokenizador y cubre alfabetos latino y cirílico mediante renderizado visual, a costa de un pipeline de inferencia más complejo.

## Limitaciones y advertencias

- Es un codificador, no un modelo generativo: no produce texto, no responde a instrucciones y no admite tool calling.
- El pipeline de inferencia exige renderizar el texto con mpixel (parches de 16 px, fuente 12, Noto Sans fijada); desviarse de esta configuración degrada las representaciones.
- Solo cubre 21 lenguas eslavas y germánicas; no se ha evaluado en otras familias lingüísticas.
- Riesgo de sesgo derivado de FineWeb-2: la composición del corpus condiciona las representaciones hacia registros web y puede infrarrepresentar variedades dialectales o de bajos recursos.
- El entrenamiento con transliteraciones puede favorecer la alineación de palabras ortográficamente próximas y penalizar pares con relación semántica pero forma distinta.
- No se documentan evaluaciones de robustez, calibración ni sesgos sociales en la información disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo está pensado para investigación; su valor en producción es limitado al no ser generativo.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria del funcionamiento fuera del entorno del autor.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-pixel-translit-s2
- Código del proyecto: https://github.com/jekunz/true-friends
- Librería mpixel: https://github.com/ilkerkesen/mpixel
- Paper: no disponible en la información proporcionada
