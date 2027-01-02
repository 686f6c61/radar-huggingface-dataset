# kammakamma/KammaJet

## Resumen

KammaJet (`KAMMA-JET-01`) es un modelo de clasificación de jets de partículas desarrollado por KammaKamma que distingue si un jet ha sido iniciado por un quark o por un gluon. Se trata de una red neuronal de partículas con invariancia a permutaciones (arquitectura deep sets) con aproximadamente 72.000 pesos, pensada para física de altas energías y astrofísica de partículas.

El modelo se ha entrenado con 200.000 jets simulados con Pythia 8 a 14 TeV en el rango de energía de 500 a 550 GeV, reservando 40.000 para evaluación. Sobre ese conjunto de prueba alcanza un AUC de 0,902, con una eficiencia del 74 % de quarks a una tasa del 10 % de gluones.

Su relevancia actual reside en que ofrece una alternativa ligera y ejecutable en CPU (sin ficheros pickle, basada en safetensors) para tareas de etiquetado y análisis de jets, con pesos y textos bajo CC BY 4.0 y código bajo MIT, además de documentar de forma explícita sus limitaciones, en particular que solo ha sido validado sobre simulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de partículas con invariancia a permutaciones (deep sets) |
| Parámetros totales | ~72.000 pesos |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación, no de secuencia de texto) |
| Tipos de cuantización | No disponible (el modelo se distribuye en safetensors para ejecución en CPU) |
| Idiomas soportados | Inglés (documentación y etiquetas); la entrada no es texto sino partículas |
| Licencia | CC BY 4.0 (pesos y textos); código MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

KammaJet es una red de partículas de tipo deep sets: procesa conjuntos de partículas con invariancia a permutaciones, de modo que el resultado no depende del orden en que se presentan las partículas del jet. La entrada es un tensor de forma (n, partículas, 4) con las cuatro variables habituales de un jet: momento transverso en GeV, rapidez, azimut y número de partícula PDG, con filas no usadas a cero (formato de los ficheros de EnergyFlow para jets de quark y gluon). El modelo tiene del orden de 72.000 pesos, lo que lo hace extremadamente pequeño frente a modelos generativos.

El entrenamiento utilizó 200.000 jets simulados con Pythia 8 a 14 TeV, en el rango de 500 a 550 GeV, con un radio de jet de 0,4, de los cuales 40.000 quedaron retenidos para prueba. No se detalla en la información disponible si hubo ajuste fino con datos reales, ni la composición exacta del dataset más allá de la simulación. El autor indica que el modelo se desarrolló con ayuda de IA (Claude).

## Capacidades

- Clasificación binaria de jets: distingue si el jet procede de un quark o de un gluon.
- Invariancia a permutaciones: el orden de las partículas de entrada no altera la predicción.
- Entrada variables cinemáticas: momento transverso (GeV), rapidez, azimut y número de partícula PDG.
- Ejecución en CPU sin necesidad de GPU ni ficheros pickle.
- Variante adicional entrenada con un fichero que incluye quarks charm y bottom (AUC 0,894).
- Capacidad para extraer una puntuación por jet que ordena los jets según su probabilidad de ser iniciado por un quark.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multilingües.

## Casos de uso

- Análisis de física de colisionadores: clasificación de jets en estudios de QCD y búsquedas de nueva física, donde distinguir la composición quark/gluon de los jets mejora la sensibilidad de análisis posteriores.
- Etiquetado rápido de conjuntos simulados: al ejecutarse en CPU y sin GPU, permite etiquetar grandes muestras Pythia 8 dentro de un pipeline de análisis sin coste elevado de cómputo.
- Validación de metodologías de clasificación: sirve como línea base ligera (72.000 pesos, AUC 0,902) frente a la que comparar modelos más grandes en tareas de jet tagging.
- Educación y divulgación: ejemplo didáctico de redes de partículas y deep sets, con código de carga y predicción muy simple y documentado.
- Investigación astrofísica de partículas: clasificación de jets en contextos donde se trabaja con eventos hadrónicos simulados y se busca un modelo reproducible y de licencia abierta.
- Integración en scripts de análisis existentes: la API de carga mediante `huggingface_hub` y la entrada compatible con el formato de EnergyFlow permiten incorporar el modelo sin adaptar los datos ya preparados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento reportados por el autor son los siguientes, sobre 40.000 jets simulados reservados para prueba:

| Evaluación | Resultado |
|---|---|
| Jets retenidos, título quark/gluon | AUC 0,902 |
| Eficiencia a tasa de 10 % de gluones | 74 % de quarks |
| Fichero con charm y bottom incluidos | AUC 0,894 |
| Solo número de partículas | AUC 0,84 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU sin GPU.
- GPU recomendadas: no disponible; no requiere GPU.
- Cabe en consumer GPU: no aplica; puede ejecutarse en CPU por su tamaño (~72.000 pesos).
- Opciones de despliegue: Python con numpy, torch, safetensors y huggingface_hub; carga mediante `snapshot_download` y la función `load` del paquete `kamma_models`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni resultados de referencia para establecer una comparación.

## Limitaciones y advertencias

- Entrenado únicamente sobre simulación: los jets reales de CMS de 2011 no tienen etiqueta de verdad, y su puntuación media (0,60) es plausible pero no demuestra nada.
- Dominio restringido: entrenado para energías de 500 a 550 GeV y radio de jet de 0,4; fuera de ese rango su validez no está demostrada.
- Un modelo adicional incluye quarks charm y bottom (AUC 0,894), pero no se detalla en la información disponible la composición ni el uso recomendado de cada variante.
- No es un modelo de lenguaje ni de propósito general: no cubre texto, visión, código ni agentes.
- Las puntuaciones son probabilidades de clasificación simulada, no calibración sobre datos reales de detector.
- Riesgo de alucinación: no aplica en el sentido convencional, aunque las predicciones sobre datos fuera de dominio pueden ser poco fiables.
- Licencia: pesos y textos bajo CC BY 4.0 con obligación de crédito (incluye la cadena de crédito indicada por el autor); código bajo MIT.
- Desarrollado con ayuda de IA (Claude), según declara el autor.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaJet
- GitHub del proyecto: https://github.com/KammaKamma/kamma-models
- Dataset de jets de quark y gluon de Pythia 8 (Komiske, Metodiev, Thaler): https://doi.org/10.5281/zenodo.3164691
