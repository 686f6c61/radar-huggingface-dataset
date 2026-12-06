# Lucasgitguy-co/Fly-Kev-System-One

## Resumen

Fly-Kev-System-One es un modelo de decisión experimental publicado por Lucasgitguy-co que combina un encoder de lenguaje congelado (Kev-0.8B, basado en Qwen3.5-0.8B) con un circuito aprendido de 80 células inspirado en el conectoma del cerebro de la mosca de la fruta (Drosophila melanogaster). El modelo no genera texto libre: su función es puntuar opciones de respuesta en preguntas de elección múltiple, preguntas de sí/no y valoraciones ordinales, y ajustar esas puntuaciones mediante una simulación de dinámica neuronal sobre un grafo dirigido de 1.296 aristas.

La relevancia del proyecto es fundamentalmente metodológica: demuestra que un circuito biológicamente inspirado, con solo 2.576 parámetros entrenables, puede mejorar las puntuaciones de un modelo base congelado en una tarea de decisión. Sobre un conjunto de test reservado de 1.302 preguntas, el sistema alcanza un 77,27 % de precisión en la opción superior frente al 73,12 % del modelo Kev sin el circuito, con una mejora paralela en el Brier score multiclase (0,3100 frente a 0,3497).

El modelo tiene un tamaño de repositorio de 0,0 GB y cero descargas en el momento de la consulta, lo que indica que se trata de una publicación reciente y de nicho. La licencia es MIT, aunque los pesos base y el adaptador Kev subyacentes están bajo Apache 2.0. No se dispone de información sobre longitud de contexto, idiomas soportados ni formatos de pesos más allá de lo que implica el runtime de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer congelado (Qwen3.5-0.8B + adaptador Kev) + cabeza de decisión + circuito de 80 nodos (rate model con 5 actualizaciones leaky) |
| Parametros totales | No disponible (el circuito entrenable tiene 2.576 parámetros; el encoder base es de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia por defecto en CPU con PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos base y adaptador Kev bajo Apache 2.0) |
| Formato de pesos | No disponible (runtime Python con PyTorch; checkpoints en directorios locales) |

## Arquitectura y entrenamiento

El sistema se compone de tres bloques. Primero, un encoder congelado Kev-0.8B (Qwen3.5-0.8B con adaptador Kev en la revisión `9a45d25eb2ab761841196625383fa1dff0e56c1e`) que lee la petición y produce una puntuación para cada respuesta permitida. Segundo, una cabeza entrenable que recibe esas puntuaciones, estadísticas de distribución, el tipo de pregunta, el nivel ordinal cuando aplica y palabras hasheadas de las claves de opción. Tercero, un circuito de 80 nodos y 1.296 aristas dirigidas: una proyección aprendida estimula 32 entradas del circuito, se aplican cinco actualizaciones de tasa leaky con contactos excitatorios normalizados, inhibición divisiva, sesgos celulares y tasas de fuga aprendidas, y una proyección desde 16 células de salida añade un residual a la puntuación de Kev.

El entrenamiento se realizó sobre 3.506 etiquetas de pregunta de dos paneles de desarrollo previos, con separación estricta por grupo o ID de registro entre splits (855 preguntas de validación para seleccionar época y temperatura). El ajuste se ejecutó en Modal con una función CPU (dos núcleos, 4 GiB de memoria, timeout de 20 minutos) y solo 2.576 parámetros entrenables. El grafo del circuito permanece fijo durante el ajuste; se trata de una aproximación de tasa graduada, y la capacidad lingüística proviene íntegramente de Kev. Los datos del circuito proceden de un snapshot JSON de FlySweeper, derivado de la reconstrucción FlyEM MaleCNS v1.0 de HHMI Janelia y Google Research (CC BY 4.0).

## Capacidades

- Puntuación de opciones en preguntas de elección múltiple: devuelve una distribución de probabilidad sobre las opciones permitidas.
- Preguntas de sí/no: devuelve la probabilidad de que la respuesta sea verdadera.
- Valoraciones ordinales: devuelve el nivel esperado (índice cero) para una escala ordenada.
- Acepta entrada de texto compartido o estado estructurado.
- Responde de forma independiente a preguntas de distinto tipo dentro de una misma petición.
- Servidor HTTP local con endpoint `/v1/systemone` para integración vía JSON.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso; es un modelo de decisión, no un LLM generativo.
- Capacidades multilingües: no disponibles (no documentadas).

## Casos de uso

- Anotación asistida en paneles de evaluación: el modelo puntúa opciones de respuesta en encuestas o paneles de desarrollo, y la distribución resultante puede usarse para priorizar revisión humana en las preguntas con menor confianza.
- Clasificación de respuestas en pipelines de datos: dado un estado estructurado y un conjunto de opciones, el sistema devuelve una distribución que puede umbralizarse para etiquetar registros de forma automática.
- Filtrado de preguntas de sí/no en curación de datasets: la probabilidad de verdad permite descartar o conservar ítems según un umbral configurable, con la ventaja de que el circuito añade calibración sobre el modelo base.
- Valoraciones ordinales en formularios: para escalas tipo Likert, el nivel esperado devuelto sirve como estimación agregada sin necesidad de generar texto.
- Investigación en neurocomputación: el bundle permite reproducir el ajuste local (`train.py`) y comparar el efecto del circuito frente al modelo congelado, con métricas y hashes en `runs/local/metrics.json`.
- Prototipado de sistemas de decisión de bajo coste: la inferencia corre en CPU por defecto y el entrenamiento cabe en dos núcleos y 4 GiB, lo que facilita experimentación sin GPU.
- Servicio local de decisión vía HTTP: el endpoint `/v1/systemone` permite integrar el modelo en un servicio interno que reciba JSON y devuelva distribuciones, útil para pruebas de concepto.

## Benchmarks y rendimiento

Resultados locales en CPU sobre el conjunto de test reservado (1.302 preguntas en 833 grupos; 1.182 de elección, 80 de sí/no y 40 de valoración), ponderados por pregunta:

| Modelo | Precisión opción superior | Brier score multiclase |
|---|---|---|
| Fly-Kev-System-One (con circuito) | 77,27 % | 0,3100 |
| Kev congelado (sin circuito) | 73,12 % | 0,3497 |
| Kev con temperatura ajustada en validación | 73,12 % | 0,3487 |

El autor advierte que estos resultados no miden una ventaja frente a una cabeza aprendida de tamaño similar con otro cableado, y que la cobertura de entrenamiento original del modelo padre es una consideración separada.

## Requisitos de hardware

- Inferencia por defecto en CPU; no se requiere GPU para el circuito ni para la cabeza.
- Entrenamiento en Modal: dos núcleos de CPU, 4 GiB de memoria, timeout de función de 20 minutos; GPU innecesaria en esta etapa.
- VRAM estimada para inferencia: no disponible (el encoder base de 0,8B puede ejecutarse en CPU; una estimación GPU requeriría conocer la cuantización, dato no publicado).
- GPU recomendadas: no disponibles; el proyecto no documenta requisitos de GPU.
- Despliegue: script `decide.py` con modo CLI y servidor HTTP local en el puerto 8009; entorno Python 3.12 con `requirements.txt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base Kev-0.8B (Apache 2.0, basado en Qwen3.5-0.8B) es la referencia directa, y los resultados comparativos frente a él están en la tabla de benchmarks.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni soporta conversación multi-turno.
- El circuito es una aproximación de tasa graduada sobre un grafo fijo; no reproduce fielmente la dinámica biológica del conectoma.
- Los resultados de benchmarks son del propio autor, sobre un test reservado de su panel, y no comparan contra cabezas aprendidas alternativas con distinto cableado.
- No hay información publicada sobre sesgos, idiomas soportados ni longitud de contexto.
- El repositorio tiene 0,0 GB y cero descargas; la madurez y el soporte de la comunidad son mínimos.
- La licencia MIT del bundle no cubre necesariamente los pesos base y el adaptador Kev, que están bajo Apache 2.0; conviene verificar la compatibilidad en uso comercial.
- Los datos del circuito derivan de FlyEM MaleCNS v1.0 (CC BY 4.0), lo que impone obligaciones de atribución sobre esa porción.
- El checkpoint local y el entrenado en Modal residen en directorios distintos; seleccionar el equivocado altera los resultados.
- En producción, la dependencia de un runtime Python con PyTorch y de un encoder de 0,8B en CPU limita el throughput; no se han publicado cifras de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One
- Repositorio Kev: https://github.com/jaredpalmer/kev
- Repositorio kev-improved: https://github.com/Gitguy268/kev-improved
- Circuito FlySweeper: https://github.com/Kaos599/fly-brain-minesweeper/blob/main/data/malecns_circuit.json
- Fly Dino: https://github.com/cobanov/flyjump
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Fruit-fly brain research: https://github.com/AbijahKaj/fruit-fly-brain-research
- gfly: https://github.com/SimonSaysGiveMeSmile/gfly
- Modelo Shiu: https://github.com/philshiu/Drosophila_brain_model
- Port snnTorch: https://github.com/Neuromorphicism/fly-brain-snntorch
- Awesome Fly: https://github.com/cobanov/awesome-fly
