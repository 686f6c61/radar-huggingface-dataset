# minagayid/atlas-hs-code-candidates

## Resumen

Atlas HS code candidates es un modelo de clasificación de texto desarrollado por minagayid que, dada una descripción de producto, propone las partidas arancelarias HS de 4 dígitos más probables. Está pensado para la herramienta Customs Compass, donde el usuario puede buscar por código, enlace de producto o descripción en lenguaje natural, y sirve como generador de candidatos para que un importador elija la línea correcta sin conocer de antemano el código. No es una opinión de clasificación, ni una resolución vinculante, ni una estimación de aranceles.

El modelo se entrenó sobre cuatro calendarios arancelarios publicados: la tarifa de la Autoridad Aduanera Egipcia (8.867 descripciones en árabe), el HTS de EE. UU. 2026 Rev 24, el Australian Working Tariff y la Nomenclatura Combinada de la UE 2026 (en inglés). En total, 1.263 partidas HS4 distintas. El resultado honesto del autor es que un modelo lineal TF-IDF + LinearSVC supera ampliamente a un transformer multilingüe (distilbert-base-multilingual-cased) con este volumen de datos, y que la generalización a partidas no vistas es nula en top-1.

Es relevante ahora porque muestra un caso realista de clasificación arancelaria asistida, con métricas separadas para líneas vistas y partidas no vistas, y porque documenta explícitamente las limitaciones de un enfoque cerrado cuando el catálogo de clases es grande y el texto de entrenamiento no se parece al lenguaje del usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (1-2 palabras + 3-5 caracteres) + LinearSVC; se comparó con distilbert-base-multilingual-cased |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (clasificación por descripción de línea, no generativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés y árabe |
| Licencia | CC0-1.0 |
| Formato de pesos | artefacto joblib (según el autor, pendiente de publicar en el repo; los pesos del baseline están en el Output del notebook de Kaggle) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal sobre características TF-IDF, con n-gramas de 1-2 palabras y de 3-5 caracteres, entrenado con LinearSVC. El pipeline incluye dos particiones: una aleatoria que retiene el 10% de las líneas (la misma partida aparece en entrenamiento y test) y otra de "partida no vista" que retiene el 10% de las partidas completas. El conjunto de entrenamiento ronda las 28.000 filas con 1.263 clases HS4.

Los datos provienen de cuatro calendarios arancelarios: la tarifa egipcia (8.867 descripciones deduplicadas de 19.303 filas de tipos, en árabe), el HTS de EE. UU. 2026 Rev 24, el Australian Working Tariff y la Nomenclatura Combinada de la UE 2026 (estos tres en inglés, repartiéndose parte de las 22.388 filas). El texto de entrenamiento es la descripción hoja de cada línea; para el calendario estadounidense, el último segmento de la jerarquía impresa. Se comparó con distilbert-base-multilingual-cased entrenado 2 épocas, y también con un run de presupuesto justo a 6 épocas y lr 1e-4.

## Capacidades

- Clasificación de texto multilingüe (inglés y árabe) para asignar descripciones de producto a partidas HS4.
- Generación de candidatos top-1, top-3 y top-5 de partida HS4.
- Predicción del capítulo arancelario (2 dígitos) como medida de generalización a categorías no vistas.
- Funciona sobre descripciones de línea de calendarios arancelarios publicados; no procesa enlaces de producto ni imágenes.
- No realiza aritmética de aranceles ni estimaciones de derechos.
- No es un modelo generativo: no hay tool calling, ni razonamiento multi-paso, ni modo de pensamiento.

## Casos de uso

- Asistencia a importadores en la búsqueda de partida: el usuario escribe una descripción de producto y el modelo devuelve las 5 partidas HS4 más probables para que el importador confirme la línea correcta en la interfaz de Customs Compass.
- Clasificación previa de catálogos de producto: para un listado de descripciones de proveedor, el modelo propone un capítulo y una partida candidata que luego un especialista revisa, reduciendo el tiempo de triaje manual.
- Soporte a herramientas de comercio exterior: integrado como paso de preclasificación en flujos donde el usuario no conoce el código y necesita un punto de partida antes de consultar la tarifa oficial.
- Filtrado por capítulo arancelario: cuando la confianza en la partida es baja (caso de partidas no vistas), el modelo puede al menos acotar el capítulo (2 dígitos) para orientar la búsqueda manual.
- Búsqueda en lenguaje natural sobre calendarios arancelarios: el modelo permite que el buscador de Customs Compass acepte descripciones en palabras además de códigos o enlaces, ampliando la accesibilidad de la herramienta.
- Evaluación de enfoques de clasificación arancelaria: el repositorio documenta la comparación entre TF-IDF + LinearSVC y distilbert multilingüe, útil como referencia metodológica para equipos que abordan problemas de clasificación con catálogos grandes y pocos datos por clase.
- Clasificación en árabe de descripciones de producto: el rendimiento en árabe (0,79 top-1 en split aleatorio) lo hace adecuado para preclasificar descripciones en ese idioma dentro del calendario egipcio.

## Benchmarks y rendimiento

| Modelo | Conjunto | Split | top-1 | top-3 | top-5 | capítulo (2 dígitos) top-1 |
|---|---|---|---|---|---|---|
| TF-IDF (1-2 palabras + 3-5 caracteres) + LinearSVC | en | aleatorio | 0,483 | 0,617 | 0,655 | 0,666 |
| TF-IDF + LinearSVC | en | partida no vista | 0,000 | 0,000 | 0,000 | 0,421 |
| TF-IDF + LinearSVC | ar | aleatorio | 0,794 | 0,875 | 0,895 | 0,892 |
| TF-IDF + LinearSVC | ar | partida no vista | 0,000 | 0,000 | 0,000 | 0,557 |
| TF-IDF + LinearSVC | en+ar | aleatorio | 0,578 | 0,693 | 0,724 | 0,732 |
| distilbert-base-multilingual-cased, 2 épocas | en+ar | aleatorio | 0,132 | 0,178 | 0,215 | 0,238 |
| distilbert-base-multilingual-cased, 2 épocas | en+ar | partida no vista | 0,078 | 0,164 | 0,189 | 0,204 |
| baseline de mayoría de capítulo | en | aleatorio | 0,107 | - | - | - |
| baseline de mayoría de capítulo | ar | aleatorio | 0,080 | - | - | - |

El autor señala que el modelo barato gana por amplio margen con este volumen de datos, y que el transformer rinde peor incluso antes del test de partida no vista. En partidas no vistas, el top-1 cae a cero por construcción, ya que un clasificador cerrado no puede nombrar una clase que nunca vio; solo el capítulo arancelario conserva cierta capacidad de generalización (0,42 en inglés y 0,56 en árabe).

## Requisitos de hardware

- Inferencia en CPU: el modelo es TF-IDF + LinearSVC, por lo que puede ejecutarse en CPU sin GPU dedicada.
- VRAM estimada para inferencia: no disponible; no requiere GPU para el baseline lineal.
- GPU recomendadas: no aplica para el baseline; el transformer comparado (distilbert-base-multilingual-cased) se entrenó en GPU de Kaggle, pero no se especifican requisitos de inferencia.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: artefacto joblib cargado con scikit-learn; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Atlas HS code candidates (TF-IDF + LinearSVC) | Clasificador lineal sobre TF-IDF | no disponible | no aplica | top-1 0,578 (en+ar, aleatorio); 0,000 en partida no vista | CC0-1.0 | Pesos en Output del notebook de Kaggle; joblib pendiente en el repo |
| distilbert-base-multilingual-cased (2 épocas) | Transformer multilingüe | no disponible | no disponible | top-1 0,132 (en+ar, aleatorio); 0,078 en partida no vista | no disponible | Disponible en Hugging Face (modelo base) |
| Baseline de mayoría de capítulo | Regla trivial | no aplica | no aplica | top-1 0,107 (en) y 0,080 (ar) | no aplica | No aplica |

## Limitaciones y advertencias

- Una partida no vista puntúa cero en top-1 por construcción: un clasificador de conjunto cerrado no puede nombrar una clase que nunca vio. Las cifras de capítulo (0,42 en inglés y 0,56 en árabe) son la única medida honesta de generalización a una categoría que nadie catalogó.
- El modelo aprende la redacción de los catalogadores: el texto de entrenamiento es la fraseología del calendario arancelario, no cómo describe un comprador un producto. Una frase de usuario ("fundas de móvil, silicona") está fuera de distribución.
- El árabe puntúa mucho más alto que el inglés (0,79 frente a 0,48 top-1) porque el calendario egipcio tiene menos formulaciones distintas por partida y el conjunto árabe es más auto-similar; no significa que el árabe sea más fácil en el mundo real.
- Solo HS4: no se predicen las líneas nacionales de 8 dígitos de Egipto. La herramienta sigue necesitando su paso de confirmación "¿es esta tu línea?".
- No hay obtención de enlaces de producto, ni imágenes, ni aritmética de aranceles.
- No es una opinión de clasificación, ni una resolución, ni una estimación de derechos; su uso en producción requiere validación humana.
- Licencia CC0-1.0, sin restricciones conocidas para uso comercial.
- Sesgos conocidos: no disponibles más allá de la sobrerrepresentación de la redacción del calendario y de la mayor auto-similitud del conjunto árabe.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí riesgo de proponer partidas incorrectas cuando la descripción está fuera de distribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/minagayid/atlas-hs-code-candidates
- Notebook de reproducción (v2): https://www.kaggle.com/code/minagayid/atlas-hs-code-candidates-v2
- Notebook de transformer con presupuesto justo: https://www.kaggle.com/code/minagayid/atlas-hs-transformer-fair-budget
- Herramienta Customs Compass: https://atlasworkbench.pages.dev
