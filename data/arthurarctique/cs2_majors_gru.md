# ArthurArctique/cs2_majors_gru

## Resumen

`ArthurArctique/cs2_majors_gru` es un modelo de series temporales basado en una red neuronal recurrente GRU (Gated Recurrent Unit) entrenado para predecir, en tiempo real, dos eventos dentro de un round de Counter-Strike 2: qué equipo (Terroristas o Contraterroristas) ganará el round y, mientras la bomba no haya sido plantada, en qué sitio (A, B o ninguno) se plantará. El modelo consume una línea de estado cada 5 segundos desde el inicio del round y produce predicciones causales, sin acceso a información futura.

Lo desarrolla el usuario ArthurArctique y se publica como un `state_dict` de PyTorch de 64 324 pesos, acompañado de los ficheros de normalización y configuración necesarios para reproducir la inferencia. El entrenamiento se realizó sobre 8 172 rounds extraídos de 233 partidos de los seis Majors de CS2 celebrados entre 2024 y 2026 (Copenhague, Shanghái, Austin, Budapest, Colonia y Singapur), con 2 043 rounds adicionales reservados para test.

El interés del modelo es acotado pero claro: no es un modelo de lenguaje ni un sistema generalista, sino un predictor especializado de dominio con una arquitectura mínima (GRU de 96 unidades ocultas) que, según la model card, supera a una línea base heurística en la tarea de predicción del ganador (74,5 % frente a 72,9 %) y de forma más marcada en la predicción del sitio de plantado (60,7 % frente a 48,6 %). Su relevancia radica en servir como referencia reproducible para análisis de esports y como ejemplo de que una arquitectura recurrente pequeña puede ser competitiva frente a Transformers en este tipo de datos tabulares secuenciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (`nn.GRU(124, 96)`) con dropout de 0,25 y dos cabezas lineales de salida (1 score para ganador T, 3 scores para sitio de plantado) |
| Parametros totales | 64 324 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencia variable por round; una línea cada 5 segundos desde 0 s hasta el final del round (la model card muestra resultados hasta 120 s) |
| Tipos de cuantizacion | No disponible (los pesos se publican en precisión nativa de PyTorch; no se documentan versiones cuantizadas) |
| Idiomas soportados | Frances (`fr`); las columnas de texto del dataset (`carte`, `type_achat_*`, `niveau_equip_*`) se codifican como variables dummy |
| Licencia | No disponible |
| Formato de pesos | `gru.pt` (state_dict de PyTorch); ficheros auxiliares `normalisation.csv` y `reglages.json` |

## Arquitectura y entrenamiento

La arquitectura es un GRU estándar de una sola capa con 124 columnas de entrada y 96 unidades ocultas, seguido de un dropout de 0,25 y dos cabezas lineales: una que emite un único score para la probabilidad de que ganen los Terroristas y otra que emite tres scores para las clases "sin plantado", "sitio A" y "sitio B". El modelo procesa el round de forma causal: en cada paso temporal solo ha visto las líneas anteriores, lo que permite usarlo como predictor en directo.

El preprocesado descrito en la model card elimina columnas identificativas (match, major, equipos, número de mapa y de round), columnas objetivo (`vainqueur`, `T_gagne`, `site`, `avant_pose`), columnas calculadas sobre otros partidos y columnas duplicadas; convierte las columnas de texto en variables dummy; imputa valores vacíos con la mediana de cada columna; elimina columnas constantes; y estandariza cada columna con media y desviación típica calculadas sobre los 8 172 rounds de entrenamiento. El resultado son 124 columnas de entrada documentadas en `normalisation.csv`.

El entrenamiento usa pérdida de entropía cruzada para el ganador en todas las líneas del round, más entropía cruzada para el sitio únicamente en las líneas anteriores al plantado. El optimizador es AdamW con tasa de aprendizaje 0,0005 y weight decay 0,06, con recorte de gradiente a 1, lotes de 64 rounds, 8 épocas y semilla 42. La model card menciona además una campaña de búsqueda de hiperparámetros con 266 redes (GRU, LSTM y Transformers, entre 20 000 y 1,1 millones de pesos) y 25 configuraciones, cuyos resultados sobre el ganador oscilan entre 74,2 % y 74,7 % y sobre el sitio entre 60,1 % y 61,1 %, lo que sugiere que la tarea está cerca del techo de rendimiento con las características disponibles.

## Capacidades

- Predicción causal de la probabilidad de victoria de los Terroristas en cada línea temporal del round, actualizada cada 5 segundos.
- Predicción de la probabilidad de que la bomba se plante en el sitio A, en el sitio B o no se plante, únicamente mientras el plantado no se ha producido.
- Procesamiento de series temporales multivariantes de 124 características tabulares por paso (jugadores vivos, equipamiento, dinero, posiciones, granadas, kills, estado de la bomba, marcador, entre otras).
- Inferencia en CPU sin necesidad de GPU, dado el reducido tamaño del modelo (64 324 pesos).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni comportamiento de agente: es exclusivamente un clasificador secuencial de dominio específico.
- Soporte multilingüe limitado al tratamiento de columnas de texto en francés codificadas como variables dummy; no hay capacidades lingüísticas generativas.

## Casos de uso

- Análisis de retransmisiones de esports en directo: el modelo puede integrarse en un pipeline que lea el estado del round desde la API de telemetría del juego cada 5 segundos y muestre en pantalla la probabilidad de victoria y de sitio de plantado, aprovechando su naturaleza causal para no filtrar información futura.
- Estudio retrospectivo de decisiones tácticas: investigadores pueden ejecutar el modelo sobre rounds históricos de los Majors para cuantificar cómo evoluciona la probabilidad de victoria tras eventos concretos (una baja, una compra forzada, un plantado temprano) y comparar estrategias entre equipos.
- Detección de momentos de giro en un round: al comparar la probabilidad predicha en pasos consecutivos, se pueden identificar cambios bruscos asociados a eventos clave, útil para generar resúmenes automáticos o clips destacados.
- Evaluación de jugadores y entrenadores: el modelo permite medir el impacto de decisiones individuales sobre la probabilidad de victoria en un contexto de estado del round, sirviendo como herramienta de apoyo en análisis de rendimiento.
- Línea base para modelos más complejos de análisis de CS2: al estar publicados los pesos, la normalización y los hiperparámetros, cualquier equipo que desarrolle un predictor más avanzado puede compararse contra este GRU con la misma partición de datos y el mismo protocolo de validación cruzada.
- Investigación sobre arquitecturas recurrentes en datos tabulares secuenciales: el modelo y la campaña de 266 redes documentada en la model card sirven como caso de estudio reproducible sobre cuándo un GRU pequeño iguala a Transformers en tareas de series temporales de baja dimensionalidad.
- Predicción de plantado para sistemas de apuestas o fantasy: la salida de tres clases (sin plantado, A, B) puede alimentar modelos de decisión en plataformas de análisis de apuestas, siempre que se respete la licencia (no disponible) y la legislación aplicable.

## Benchmarks y rendimiento

Los resultados publicados en la model card proceden de una validación cruzada en 10 paquetes de partidos: cada uno de los 8 172 rounds de entrenamiento se predice con un GRU que no vio su partido. La comparación es contra una línea base heurística ("sin modelo": gana el equipo con más jugadores vivos y, a igualdad, el mejor equipado; para el sitio, siempre "sin plantado").

| Tarea | GRU | Sin modelo |
|---|---|---|
| Ganador del round, acierto por línea | 74,5 % | 72,9 % |
| Sitio de plantado, acierto por línea antes del plantado | 60,7 % | 48,6 % |

Desglose por segundo del round:

| | 0 s | 30 s | 60 s | 90 s | 120 s |
|---|---|---|---|---|---|
| Ganador: GRU | 63,6 % | 70,2 % | 77,1 % | 84,0 % | 91,7 % |
| Ganador: sin modelo | 62,7 % | 69,0 % | 75,2 % | 81,9 % | 86,4 % |
| Sitio: GRU | 47,6 % | 58,3 % | 65,7 % | 75,5 % | — |
| Sitio: sin modelo | 47,2 % | 47,0 % | 48,8 % | 52,7 % | — |

A los 120 segundos la bomba ya está siempre plantada, por lo que la tarea de sitio deja de aplicarse. La model card indica que el GRU publicado se reentrenó después con los 8 172 rounds completos y los mismos hiperparámetros, por lo que las cifras anteriores reflejan su rendimiento esperado sobre partidos no vistos. No se publican resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de ese tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en precisión nativa de PyTorch (64 324 parámetros en float32 equivalen a unos 257 KB), más el estado del GRU durante la inferencia; el modelo cabe holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: ninguna en particular; el modelo puede ejecutarse en CPU sin penalización apreciable. Cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o profesional (A100, H100) es sobredimensionada para esta carga.
- Cabe en GPU consumer: sí, en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: inferencia directa con PyTorch (`torch.load` del `state_dict` y `model.eval()`), tal como muestra el ejemplo de la model card. No se documentan exportaciones a ONNX, TorchScript, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño del modelo, la latencia por paso sería del orden de microsegundos en CPU, pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados en la misma categoría (predictores de estado de round de CS2 basados en redes recurrentes) en la información proporcionada. La model card menciona una campaña interna de 266 redes (GRU, LSTM y Transformers de 20 000 a 1,1 millones de pesos) con rendimientos muy próximos entre sí (74,2–74,7 % en ganador y 60,1–61,1 % en sitio), pero no se detallan modelos concretos ni referencias públicas.

| Modelo | Parámetros | Contexto | Ganador | Sitio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ArthurArctique/cs2_majors_gru` | 64 324 | Secuencia por round (5 s por paso) | 74,5 % | 60,7 % | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a 233 partidos de los seis Majors de 2024 a 2026, por lo que el modelo puede no generalizar a otros niveles de competición, mapas, parches o metajuegos distintos a los del conjunto de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de predicciones mal calibradas cuando el estado del round se aleja de la distribución de entrenamiento (por ejemplo, rondas con configuraciones atípicas o datos faltantes imputados con la mediana).
- Limitaciones de contexto: el modelo solo procesa rounds con líneas cada 5 segundos desde 0 s; no maneja resoluciones temporales distintas ni rounds incompletos sin el preprocesado documentado. La predicción de sitio deja de tener sentido tras el plantado.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si se permite el uso comercial. Debe consultarse con el autor antes de cualquier despliegue en producción.
- Caveat para producción: el modelo depende de un esquema de 124 columnas exactamente en el orden y con la normalización de `normalisation.csv`; cualquier cambio en el pipeline de extracción de datos invalidará las predicciones. Además, el rendimiento en la tarea de sitio (60,7 %) es modesto y debe interpretarse con cautela.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado información sobre mantenimiento, versionado ni soporte del autor.
- El modelo está etiquetado con idioma `fr` y las columnas de texto del dataset están en francés; no se ha documentado comportamiento con datos en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArthurArctique/cs2_majors_gru
- Repositorio GitHub del autor: https://github.com/ArthurArctique/cs2_majors_analysis
- Notebook de resultados: https://github.com/ArthurArctique/cs2_majors_analysis/blob/main/resultats_python/resultats_python.ipynb
- Dataset de referencia: https://huggingface.co/datasets/Malekbennabi3/CS2_MAJOR
