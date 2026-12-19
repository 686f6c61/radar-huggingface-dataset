# BibbyResearch/texjepa

## Resumen

texjepa es un encoder auto-supervisado de pequeno tamano (3,0 M de parametros totales, 1,5 M en el encoder) desarrollado por BibbyResearch para modelar la estructura de documentos en fuente LaTeX. Aplica el paradigma JEPA (Joint-Embedding Predictive Architecture) a codigo LaTeX: en lugar de reconstruir tokens, aprende a predecir el embedding latente de una vista de un bloque documental a partir de otra vista del mismo bloque, donde las vistas son transformaciones a nivel de fuente (mascaras de spans, permutacion de claves de cita, referencia y etiqueta, y jitter de numeros).

El modelo se entrena desde cero sobre 542 fuentes LaTeX de arXiv (97.450 bloques estructurales, 10 categorias tematicas) y produce embeddings de 160 dimensiones por bloque. Su relevancia no es tanto de rendimiento bruto como metodologica: la model card documenta de forma explicita el colapso del objetivo JEPA con el peso de regularizacion por defecto de LeJEPA (0,05) y la correccion necesaria (normalizacion a longitud unitaria con stop-gradient en la norma y peso de regularizacion 10), ademas de comparar de forma honesta contra un encoder inicializado aleatoriamente.

Se publican dos brazos: uno solo JEPA (`model.safetensors`) y uno hibrido que anade una cabeza de prediccion de tokens enmascarados sobre el mismo tronco (`model_h.safetensors`). El entrenamiento se realizo en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con objetivo JEPA (prediccion en espacio latente), dimension de embedding 160 |
| Parametros totales | 3.027.072 (3,0 M); 1,5 M en el encoder |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Bloques de hasta 96 tokens LaTeX |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada restringida a fuente LaTeX) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` brazo JEPA, `model_h.safetensors` brazo hibrido) |

## Arquitectura y entrenamiento

El tronco es un transformer encoder que mapea una vista de bloque a un vector de 160 dimensiones. Un predictor condicionado por el rol de seccion del bloque (abstract, intro, related, method, results, discussion, conclusion, appendix, acknowledgements, other) transforma un embedding en el otro. La perdida es el error cuadratico simetrico entre prediccion y objetivo mas un regularizador SIGReg (estadistico de Epps-Pulley contra una normal estandar sobre 256 proyecciones 1-D aleatorias, 17 nudos, peso 10). No hay profesor EMA ni stop-gradient en la rama objetivo.

El particionado de datos divide el cuerpo LaTeX en comandos de seccion y empaqueta cada segmento en bloques de como maximo 96 tokens con un tokenizador consciente de LaTeX (secuencias de control, `\begin{env}`, numeros colapsados a `<NUM>`, palabras en minusculas). Cada bloque lleva el rol de seccion inferido de su encabezado, su posicion en el documento, el identificador del paper y la categoria primaria de arXiv. Las dos vistas del mismo bloque son: vista A con un 0-30 % de tokens reemplazados por un token de mascara; vista B tras perturbacion que preserva semantica (claves de cita, referencia y etiqueta sustituidas por otras reales del corpus, numeros con jitter) mas enmascarado de spans independiente.

Hallazgo tecnico destacado: con el peso de regularizacion publicado de LeJEPA (0,05) el objetivo colapsa en 75 pasos (dispersion de embeddings 0,009, perdida de prediccion 3e-4). La solucion aplicada es normalizar el embedding a longitud unitaria con stop-gradient en la norma y elevar el peso del regularizador a 10, con lo que la dispersion se mantiene en 0,65-0,76 y la perdida de prediccion en 0,11-0,34 a lo largo de 1800 pasos. El brazo hibrido anade una cabeza de prediccion de tokens enmascarados sobre el mismo tronco (peso 0,5, vocabulario de los 3000 tokens mas frecuentes).

## Capacidades

- Codificacion de bloques de fuente LaTeX en embeddings de 160 dimensiones.
- Prediccion de la dinamica latente entre bloques consecutivos de un documento (rollout de 1, 3 y 5 bloques).
- Clasificacion lineal de categoria arXiv (6 clases) y de rol de seccion (9 clases) sobre el encoder congelado.
- Recuperacion de bloques del mismo paper (same-paper retrieval) mediante similitud de embeddings.
- Invarianza a enmascarado de tokens y a perturbaciones de claves de cita, referencia, etiqueta y numeros.
- El brazo hibrido recupera informacion de superficie mediante prediccion de tokens enmascarados.
- No es un modelo generativo de texto: no hay decodificacion autoregresiva, tool calling, agentes ni capacidades multilingues documentadas.

## Casos de uso

- Segmentacion y etiquetado de estructura en un editor de LaTeX: el modelo asigna a cada bloque un embedding y un rol de seccion, lo que permite alimentar paneles de navegacion, plegado de secciones y resaltado contextual en herramientas tipo workspace de escritura cientifica.
- Deteccion de cambios estructurales entre versiones de un manuscrito: comparando embeddings de bloques homonimos antes y despues de una edicion se pueden senalar secciones cuyo contenido ha cambiado de forma sustantiva, gracias a la invarianza a claves de cita y numeros.
- Prediccion de la siguiente seccion en un documento en construccion: el mapa lineal de dinamica latente predice el embedding del siguiente bloque con R2 de 0,131 (0,162 en el brazo hibrido) sobre papers no vistos, util para sugerir continuidad estructural.
- Clasificacion automatica de bloques por rol para corpus cientificos: con un probe lineal se obtiene un 36,2 % de acierto en 9 clases (44,1 % en el brazo hibrido) frente a un azar de ~11 %, suficiente para preetiquetado asistido que luego se revisa.
- Filtrado y organizacion de repositorios arXiv: los embeddings permiten agrupar bloques por categoria tematica (40,0 % en 6 clases, 44,6 % en el brazo hibrido, azar 16,7 %) para construir indices explorables de literatura.
- Analisis de invarianza en pipelines de citas: al ser insensible a la sustitucion de claves de cita y referencia, el encoder sirve para comprobar si dos bloques son estructuralmente equivalentes aunque difieran en sus etiquetas.
- Investigacion sobre objetivos JEPA: el par de checkpoints (solo JEPA e hibrido) y las curvas de colapso documentadas lo convierten en un banco de pruebas reproducible en CPU para estudiar regularizacion y colapso en datos estructurados.

## Benchmarks y rendimiento

Resultados con encoder congelado, probes lineales y papers no vistos:

| Probe | Hibrido (1773 pasos) | Solo JEPA (1800 pasos) | Encoder init aleatoria | Azar |
|---|---|---|---|---|
| Categoria arXiv (6 clases) | 44,6 % | 40,0 % | 41,0 % | 16,7 % |
| Rol de seccion (9 clases) | 44,1 % | 36,2 % | 36,8 % | ~11 % |
| Same-paper retrieval R@1 | 15,3 % | 13,7 % | 24,7 % | 1,7 % |
| Ajuste lineal de dinamica latente, R2 en held-out | 0,162 | 0,131 | 0,071 | - |
| Rollout de 1 bloque, coseno con la verdad | 0,549 | 0,509 | 0,730 | persistencia 0,432 |
| Rollout de 3 bloques, coseno con la verdad | 0,551 | 0,502 | -0,017 | persistencia 0,428 |
| Rollout de 5 bloques, coseno con la verdad | 0,530 | 0,480 | -0,007 | persistencia 0,422 |

Lectura declarada por el autor: los probes de contenido estatico pierden frente a un encoder aleatorio (un transformer inicializado al azar con pooling de media enmascarada se comporta como una bolsa de tokens LaTeX, baseline fuerte para categoria e identidad de paper); el objetivo JEPA intercambia informacion de superficie por invarianza y predictibilidad. La ganancia aparece en la dinamica latente: un unico mapa lineal ajustado en papers de entrenamiento predice el embedding del siguiente bloque en papers no vistos y sobrevive a un rollout de cinco bloques, donde el mapa del encoder aleatorio diverge al tercer paso. El brazo hibrido recupera informacion de superficie sin perder la geometria predictiva, salvo en same-paper retrieval (24,7 % del baseline frente a 15,3 %).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para 3,0 M de parametros; el modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; el entrenamiento publicado se realizo en CPU.
- Cabe en GPU consumer: si, en cualquier tarjeta con mas de 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: la model card indica `library_name: texjepa`, una libreria propia; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El formato de pesos es safetensors, cargable con las librerias estandar de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| texjepa (solo JEPA) | 3,0 M (1,5 M encoder) | bloques de 96 tokens | JEPA sobre fuente LaTeX | MIT | Hugging Face |
| texjepa (hibrido) | 3,0 M (1,5 M encoder) | bloques de 96 tokens | JEPA + prediccion de tokens enmascarados | MIT | Hugging Face |
| Encoder transformer init aleatoria (baseline del autor) | no disponible | bloques de 96 tokens | pooling de media enmascarada | no aplica | no disponible |
| LeJEPA (referencia metodologica citada) | no disponible | no disponible | JEPA con regularizador SIGReg | no disponible | no disponible |

No se identifican en la informacion disponible otros modelos comparables especificos de estructura de fuente LaTeX. La comparativa relevante que aporta el propio autor es frente al encoder inicializado aleatoriamente y frente a un baseline de bolsa de tokens, no frente a modelos de lenguaje de proposito general.

## Limitaciones y advertencias

- Los probes de contenido estatico no superan a un encoder aleatorio en same-paper retrieval (15,3 % frente a 24,7 %) y el margen en categoria y rol es modesto.
- El modelo no genera texto ni realiza tareas de lenguaje natural; su salida son embeddings de bloques LaTeX.
- El contexto esta limitado a bloques de 96 tokens LaTeX, lo que fragmenta secciones largas.
- El entrenamiento se limita a 542 fuentes de arXiv y 10 categorias, por lo que la generalizacion a otros estilos de LaTeX, idiomas o dominios no esta evaluada.
- El colapso del objetivo JEPA es sensible a hiperparametros: con el peso de regularizacion por defecto de LeJEPA (0,05) el entrenamiento colapsa en 75 pasos.
- Los resultados de rollout se miden con un mapa lineal ajustado sobre papers de entrenamiento; no se documenta el rendimiento con predictores no lineales.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero el modelo se publica como estudio metodologico y no como componente listo para produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.
- La libreria `texjepa` referenciada en la model card no esta documentada en la informacion disponible; el ejemplo de uso aparece truncado en el README.

## Enlaces

- Hugging Face: https://huggingface.co/BibbyResearch/texjepa
- Sitio del autor (Bibby AI): https://trybibby.com
