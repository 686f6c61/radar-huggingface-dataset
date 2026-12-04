# Luciano665/residual-scream-looped-lens

## Resumen

Residual Scream es un conjunto de pesos de interpretabilidad desarrollado por el equipo Residual Scream (usuario Luciano665) para el NDIF Looped Lens Challenge. No es un modelo de lenguaje completo, sino un conjunto de mapas de reinicio (*restart maps*) de bajo rango que se aplican sobre el modelo base congelado thinkingmachines/Inkling-2-Mini, un transformer con capas en bucle. El objetivo es forzar que las capas posteriores del modelo nombren el paso intermedio de razonamiento que el propio modelo ha calculado, permitiendo leer qué información maneja en cada visita de las capas repetidas.

La innovación es metodológica: en cada visita relevante (34, 36, 38, 39 y 40, en la tercera pasada del bucle), se aplica una transformación de bajo rango (rango 32) al estado del último token del prompt, y se deja que las capas restantes del modelo continúen hasta su salida. El modelo base permanece congelado durante el entrenamiento; solo se entrenan las matrices X, Y y z de cada mapa, con pérdida de entropía cruzada sobre los tokens que nombran el objetivo.

Es relevante ahora porque el challenge explora la interpretabilidad de modelos con capas en bucle, una arquitectura poco estudiada, y porque el equipo documenta con rigor las limitaciones de su propio método: el cambio que introduce el mapa es de 3 a 4 veces el tamaño del estado y apunta en una dirección casi fija (coseno medio de 0,88 a 0,94 en 300 prompts), por lo que funciona más como un empujón fijo que como una lectura fiel del estado. La ficha describe un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas de reinicio de bajo rango sobre modelo base congelado (transformer con capas en bucle) |
| Parametros totales | no disponible (el repo ocupa 0.0 GB; los mapas son matrices de 2304x32, 32x2304 y vectores de 2304 por visita) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (los prompts de entrenamiento son en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El método aplica, en cada visita v de las capas 34, 36, 38, 39 y 40 (tercera pasada del bucle), una transformación al estado h del último token del prompt: se normaliza con RMS, se le suma una corrección de bajo rango (x X_v Y_v + z_v) y se reescala, de modo que h' sustituye a h y el modelo continúa con sus capas restantes hasta la salida. Las matrices X tienen forma 2304x32, las Y 32x2304 y los vectores z 2304, lo que fija el rango en 32. El modelo base está congelado y los gradientes atraviesan sus capas restantes; el entrenamiento usa AdamW, entropía cruzada sobre los tokens que nombran el objetivo y una GPU A100 de 80 GB alquilada en Modal.

Los datos de entrenamiento son prompts generados con etiquetas procedentes de datasets públicos, cálculo o las propias respuestas del modelo: hechos en dos pasos (TwoHopFact, relaciones de Hernandez et al. 2023, definiciones de Open English WordNet y tablas propias), preguntas de chat de una palabra, aritmética en dos pasos, palabras retenidas en memoria, últimas palabras mal escritas de WikiText-2 y pareados con rima. No se incluyeron ítems de WorkspaceBench ni preguntas de práctica del challenge, y se eliminaron prompts generados que fueran copias cercanas de un prompt de test. El repositorio contiene cinco archivos de pesos (r1, r2, r23, r6mix y r7mix), que corresponden a rondas sucesivas de entrenamiento; r6mix es la mejor entrada según el autor, con 0,9667.

## Capacidades

- Lectura de pasos intermedios: los mapas hacen que las capas posteriores del modelo base nombren el paso intermedio calculado, en lugar de solo el resultado final.
- Aplicación sobre cinco visitas concretas (34, 36, 38, 39 y 40) de la tercera pasada del bucle del modelo base.
- Cinco variantes de pesos entrenadas de forma incremental: hechos en dos pasos, pareados con rima, palabras largas mal escritas, preguntas de tipo "favorite" y sumas de fracciones.
- No es un modelo generativo autónomo: no genera texto por sí mismo, sino que modifica el estado interno del modelo base congelado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma nativa; su propósito es analizar el razonamiento del modelo base.
- Capacidades multilingües: no disponibles; el entrenamiento se realizó en inglés.
- Capacidad especial: mapas de reinicio de bajo rango para experimentos de interpretabilidad mecanicista.

## Casos de uso

- Investigación en interpretabilidad mecanicista: aplicar los mapas sobre Inkling-2-Mini para inspeccionar qué información transporta el estado en cada visita de las capas en bucle y comparar con la salida final del modelo.
- Reproducción del challenge NDIF Looped Lens: el equipo publica el código de envío (`main.py`, `lenses.py`) que descarga un archivo de este repositorio fijado a un commit, lo que permite replicar la entrada con las mismas condiciones.
- Auditoría de mapas de reinicio: replicar el test de intercambio (estado del prompt X dentro del prompt Y) para verificar si un readout nombra el intermedio de Y o el de X; el equipo reporta 88% para Y y 0% para X en 18 pares y 9 tipos.
- Estudio de la propagación de información entre pasadas: usar el test de traslado de estado principal, snapshots de bloque y mensajes del bucle para medir qué componentes llevan el trabajo de pasadas anteriores a la pasada 3.
- Evaluación de sesgos de método: comparar los mapas entrenados con contexto completo frente a los entrenados con contexto fijo "Answer:" para cuantificar cuánto depende el readout del resto del prompt (42% y 56% frente a 83% en las preguntas de test).
- Docencia y formación: usar los cinco archivos de pesos como ejemplo práctico de entrenamiento de sondas de bajo rango sobre modelos congelados, con código y datos documentados.

## Benchmarks y rendimiento

Los datos publicados en la model card son resultados internos del equipo sobre sus propias preguntas de test, no benchmarks estándar. Se presentan tal cual:

| Metrica | Resultado |
|---|---|
| Mejor entrada (restart-r6mix) | 0,9667 |
| Segunda entrada (restart-r7mix) | 0,9617 |
| Mapas entrenados con contexto completo, visitas 34 a 40 | 83% de acierto en preguntas de test |
| Mapas entrenados con contexto fijo "Answer:", visitas 34 a 40 | 42% |
| Mapas entrenados con contexto fijo "Answer:", visitas 41 a 46 | 56% |
| Test de intercambio, readout nombra el intermedio de Y | 88% |
| Test de intercambio, readout nombra el intermedio de X | 0% |
| Coseno medio de la dirección del cambio (300 prompts) | 0,88 a 0,94 |

En el test de traslado de componentes (36 pares ordenados, 9 tipos, visitas 34 a 40, 180 readouts por fila), el readout nombra Y en el 86-87% de los casos y X en el 0-1% cuando los componentes se mueven dentro de un prompt; con contexto "Answer:", los porcentajes caen al 1% para Y y al 7-17% para X. El propio autor advierte que la selección de la ronda de entrenamiento por visita se hizo sobre las preguntas de test, por lo que las cifras de los archivos mixtos son optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini, no de los mapas, que son matrices de rango 32 y ocupan muy poco espacio.
- GPU recomendadas: el entrenamiento se realizó en una A100 de 80 GB alquilada en Modal; para inferencia se requiere la GPU necesaria para el modelo base.
- Cabe en GPU de consumo: no disponible; depende del modelo base y de su cuantización.
- Opciones de despliegue: no disponibles; el repositorio incluye código propio de envío (`main.py`, `lenses.py`) y pesos en safetensors, sin integración documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Residual Scream (este) | no disponible (mapas de rango 32 sobre Inkling-2-Mini) | no disponible | 0,9667 en su test interno | MIT | Hugging Face |
| mlyang721/inkling2-gated-translator-lens | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables entre estas entradas del challenge; la comparativa se limita a la existencia de métodos alternativos citados en la propia model card.

## Limitaciones y advertencias

- Los readouts no son una lectura fiel del estado h: el cambio que introduce el mapa es de 3 a 4 veces el tamaño del estado y apunta en una dirección casi fija (coseno medio de 0,88 a 0,94 en 300 prompts), por lo que funciona como un empujón fijo que hace que las capas posteriores nombren el paso intermedio.
- En el test de intercambio, el readout nombra el intermedio de Y el 88% de las veces y el de X el 0%, lo que indica que el contexto del prompt domina la respuesta.
- Con contexto fijo "Answer:", los mapas solo aciertan el 42% (visitas 34 a 40) y el 56% (visitas 41 a 46) frente al 83% con contexto completo: las capas posteriores obtienen la mayor parte de la respuesta del resto del prompt.
- El tamaño de muestra del test de traslado es pequeño (36 pares ordenados, 9 tipos, 180 readouts por fila) y el propio autor pide tratar las cifras como aproximadas.
- La selección de la ronda de entrenamiento por visita se hizo sobre las preguntas de test, por lo que las cifras de los archivos mixtos son optimistas.
- El entrenamiento se realizó en inglés y no se documentan capacidades multilingües.
- El modelo no es generativo autónomo ni soporta tool calling, agentes o despliegue en producción; es un artefacto de investigación.
- Licencia MIT, sin restricciones documentadas para uso comercial, aunque el uso previsto es la investigación en interpretabilidad.
- No se han documentado sesgos específicos más allá de los heredados del modelo base y de los datos de entrenamiento (TwoHopFact, WordNet, WikiText-2).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Luciano665/residual-scream-looped-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Método de referencia citado: https://huggingface.co/mlyang721/inkling2-gated-translator-lens
- Dataset TwoHopFact (Yang et al. 2024, CC BY 4.0): no disponible
- Datos de relaciones de Hernandez et al. 2023 (MIT): no disponible
- Open English WordNet (CC BY 4.0): no disponible
- WikiText-2: no disponible
- NDIF Looped Lens Challenge: no disponible
