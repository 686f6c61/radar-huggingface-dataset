# aniket4282/scamsentry-qwen3.5-2b

## Resumen

ScamSentry es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario aniket4282 y entrenado con AutoScientist de Adaption. Su proposito es la deteccion de fraudes telefonicos en tiempo real: procesa una llamada turno a turno y emite una alerta de estafa mientras la conversacion sigue en curso, en lugar de analizarla a posteriori.

El adaptador se distribuye como pesos PEFT en formato safetensors (0,1 GB), con licencia Apache 2.0 y soporte exclusivo de ingles. La propuesta es relevante porque demuestra un caso de uso de seguridad aplicada con un modelo pequeno (2B parametros), desplegable en hardware modesto, y porque publica una evaluacion comparativa detallada frente al modelo base y frente a clasificadores TF-IDF, incluyendo el compromiso entre deteccion y falsos positivos.

No obstante, los propios resultados del autor muestran un intercambio claro: el adaptador mejora la deteccion de estafas en llamadas reales y en dominios no vistos, pero eleva las falsas alarmas sobre llamadas genuinas de numeros desconocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (adaptador de 0,1 GB; el modelo base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros orientado a generacion de texto y conversacion. El adaptador no modifica la arquitectura del modelo base; anade matrices de bajo rango entrenadas para la tarea de clasificacion de riesgo de estafa a partir de transcripciones de llamadas.

El entrenamiento se realizo con AutoScientist (Adaption) en una unica iteracion sobre 13.086 filas turno a turno. Se ejecutaron dos variantes (una "suave" y otra "mas fuerte"), seleccionando la segunda unicamente con datos de validacion. El autor reporta que AutoScientist asigno una tasa de victoria de 0,18 a su mejor iteracion, lo que indica que su juez prefirio las respuestas escritas del modelo base en la mayoria de los casos; la evaluacion de deteccion de estafas se midio por separado con las tablas publicadas. Los pesos publicados fueron renombrados para ajustarse al modelo solo-texto, sin cambios en sus valores. El umbral de alerta se fija de forma que como maximo el 5 % de las llamadas genuinas de validacion disparen una alarma; para ScamSentry el umbral es 0,8520.

## Capacidades

- Clasificacion de riesgo de estafa turno a turno durante una llamada telefonica en curso.
- Generacion de texto conversacional (heredada del modelo base Qwen3.5-2B).
- Puntuacion de probabilidad de la etiqueta SCAM frente a SAFE tras cada turno de la conversacion.
- Deteccion temprana: el autor reporta alertas tras aproximadamente 1,3 a 1,5 turnos del interlocutor en los conjuntos de prueba mas exigentes.
- Capacidad multilingue: no disponible; solo ingles.
- Tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponibles en la informacion proporcionada.

## Casos de uso

- Filtrado de llamadas fraudulentas en centralitas VoIP: el adaptador puede integrarse en el pipeline de transcripcion en tiempo real y emitir una alerta al operador o al usuario cuando la probabilidad de SCAM supera el umbral de 0,8520, aprovechando que el modelo esta disenado para evaluar la conversacion turno a turno.
- Aviso al usuario en aplicaciones de telefonia movil: al detectar patrones de estafa (suplantacion de entidades, solicitud de datos bancarios) tras pocos turnos, la aplicacion puede mostrar una advertencia en pantalla antes de que la victima facilite informacion sensible.
- Segunda opinion para equipos antifraude: el modelo puede puntuar transcripciones ya almacenadas y priorizar las llamadas con mayor riesgo para revision humana, dado su tamano reducido y su despliegue sencillo sobre el modelo base de 2B.
- Investigacion academica sobre deteccion de fraude conversacional: el repositorio publica codigo, datos y pasos de entrenamiento, lo que permite reproducir el experimento y comparar con clasificadores TF-IDF u otros adaptadores.
- Prototipado rapido de asistentes de seguridad: al ser un adaptador LoRA sobre un modelo de 2B, puede cargarse con `load_model` y `score` del repositorio `src/eval_llm.py` en entornos de desarrollo con GPU de gama media.
- Monitorizacion de campanas de spam telefonico en entornos controlados: el modelo puede procesar lotes de transcripciones sinteticas o grabadas para estimar la prevalencia de intentos de estafa y ajustar reglas de negocio.

## Benchmarks y rendimiento

Resultados publicados por el autor (umbral fijado para que como maximo el 5 % de llamadas genuinas de validacion generen alarma):

| Prueba | Qwen3.5-2B original | ScamSentry |
|---|---|---|
| Llamadas reales de YouTube: estafas detectadas | 11 de 20 | 18 de 20 |
| Llamadas retenidas: estafas detectadas | 135 de 152 | 152 de 152 |
| Llamadas retenidas: genuinas mal marcadas | 7 de 196 | 2 de 196 |
| Fuente no vista: estafas detectadas | 58 de 62 | 62 de 62 |
| Fuente no vista: genuinas mal marcadas | 24 de 400 | 95 de 400 |
| Gemelos de estafa: detectadas / mal marcadas | 11 de 11 / 4 de 11 | 10 de 11 / 7 de 11 |
| Gemelos mas dificiles: detectadas / mal marcadas | 10 de 12 / 1 de 12 | 11 de 12 / 2 de 12 |

Tablas completas por conjunto:

**Gemelos de estafa (escritos a mano, temas no vistos)**

| Modelo | Estafas detectadas | Genuinas mal marcadas | AUC a mitad | AUC al final | Turnos hasta alarma |
|---|---|---|---|---|---|
| TF-IDF, datos publicos | 4 de 11 | 4 de 11 | 0,60 | 0,67 | 1,2 |
| TF-IDF, con gemelos | 7 de 11 | 5 de 11 | 0,54 | 0,81 | 1,9 |
| Qwen3.5-2B sin tocar | 11 de 11 | 4 de 11 | 0,75 | 1,00 | 2,1 |
| ScamSentry, ejecucion 1 (suave) | 11 de 11 | 4 de 11 | 0,77 | 1,00 | 2,2 |
| ScamSentry, ejecucion 2 (mas fuerte) | 10 de 11 | 7 de 11 | 0,73 | 1,00 | 1,5 |

**Gemelos mas dificiles (segundo conjunto escrito a mano)**

| Modelo | Estafas detectadas | Genuinas mal marcadas | AUC a mitad | AUC al final | Turnos hasta alarma |
|---|---|---|---|---|---|
| TF-IDF, datos publicos | 4 de 12 | 1 de 12 | 0,78 | 0,80 | 1,8 |
| TF-IDF, con gemelos | 8 de 12 | 3 de 12 | 0,89 | 0,88 | 1,8 |
| Qwen3.5-2B sin tocar | 10 de 12 | 1 de 12 | 0,92 | 0,99 | 1,9 |
| ScamSentry, ejecucion 1 (suave) | 10 de 12 | 1 de 12 | 0,93 | 0,99 | 1,8 |
| ScamSentry, ejecucion 2 (mas fuerte) | 11 de 12 | 2 de 12 | 0,92 | 0,99 | 1,5 |

**Llamadas reales de YouTube (solo estafas)**

| Modelo | Estafas detectadas | Genuinas mal marcadas | AUC a mitad | AUC al final | Turnos hasta alarma |
|---|---|---|---|---|---|
| TF-IDF, datos publicos | 13 de 20 | n/a | n/a | n/a | 2,6 |
| TF-IDF, con gemelos | 16 de 20 | n/a | n/a | n/a | 1,8 |
| Qwen3.5-2B sin tocar | 11 de 20 | n/a | n/a | n/a | 8,6 |
| ScamSentry, ejecucion 1 (suave) | 13 de 20 | n/a | n/a | n/a | 8,7 |
| ScamSentry, ejecucion 2 (mas fuerte) | 18 de 20 | n/a | n/a | n/a | 6,5 |

**Fuente sintetica no vista**

| Modelo | Estafas detectadas | Genuinas mal marcadas | AUC a mitad | AUC al final | Turnos hasta alarma |
|---|---|---|---|---|---|
| TF-IDF, datos publicos | 62 de 62 | 111 de 400 | 1,00 | 1,00 | 1,0 |
| TF-IDF, con gemelos | 62 de 62 | 137 de 400 | 1,00 | 1,00 | 1,0 |
| Qwen3.5-2B sin tocar | 58 de 62 | 24 de 400 | 0,95 | 0,98 | 3,9 |
| ScamSentry, ejecucion 1 (suave) | 57 de 62 | 22 de 400 | 0,94 | 0,98 | 4,4 |
| ScamSentry, ejecucion 2 (mas fuerte) | 62 de 62 | 95 de 400 | 0,99 | 1,00 | 1,3 |

**Llamadas retenidas de las fuentes de entrenamiento**

| Modelo | Estafas detectadas | Genuinas mal marcadas | AUC a mitad | AUC al final | Turnos hasta alarma |
|---|---|---|---|---|---|
| TF-IDF, datos publicos | 152 de 152 | 2 de 196 | 1,00 | 1,00 | 1,0 |
| TF-IDF, con gemelos | 152 de 152 | 2 de 196 | 1,00 | 1,00 | 1,0 |
| Qwen3.5-2B sin tocar | 135 de 152 | 7 de 196 | 0,96 | 0,98 | 3,3 |
| ScamSentry, ejecucion 1 (suave) | 133 de 152 | 11 de 196 | 0,96 | 0,98 | 3,5 |
| ScamSentry, ejecucion 2 (mas fuerte) | 152 de 152 | 2 de 196 | 1,00 | 1,00 | 1,3 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al ser un adaptador LoRA de 0,1 GB sobre un modelo base de 2B, la inferencia requiere cargar el modelo base Qwen3.5-2B completo; en FP16 el peso del modelo base ronda los 4 GB, y en cuantizaciones de 4 bits puede bajar a unos 1,5-2 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo base de 2B es compatible con GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, aunque el autor no publica requisitos especificos.
- Cabe en GPU de consumo: si, previsiblemente, al tratarse de un modelo de 2B; no se detalla que cuantizaciones se han probado.
- Opciones de despliegue: el autor indica usar `load_model` y `score` de `src/eval_llm.py` del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con otros adaptadores o modelos de deteccion de estafas en la informacion proporcionada. La unica comparacion publicada es frente al modelo base Qwen3.5-2B y frente a clasificadores TF-IDF entrenados con datos publicos o con los gemelos de estafa, cuyos resultados aparecen en la seccion de benchmarks.

## Limitaciones y advertencias

- Puede pasar por alto estafas y marcar como fraudulentas llamadas genuinas; el autor recomienda usarlo como segunda opinion y nunca como unica proteccion.
- En la fuente sintetica no vista, 94 de sus 95 falsas alarmas corresponden a llamadas de numeros equivocados; el adaptador eleva notablemente los falsos positivos sobre llamadas genuinas desconocidas (95 de 400 frente a 24 de 400 del modelo base).
- En los conjuntos pequenos de gemelos de estafa (22 y 24 llamadas), el adaptador separa peor estafa y llamada genuina que el modelo base incluso a tasas iguales de falsa alarma; una sola llamada cambia la tasa entre 8 y 9 puntos.
- Los datos de entrenamiento son sinteticos o escritos con ayuda de IA; solo 20 llamadas de prueba son reales y todas son estafas.
- Los nombres de tacticas se aprendieron a partir de reglas de palabras clave, no de etiquetas humanas.
- Solo soporta ingles.
- Es necesario obtener consentimiento donde la ley lo exija antes de transcribir llamadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe respetarse.
- No se han publicado datos sobre sesgos, contexto maximo ni comportamiento fuera del dominio telefonico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aniket4282/scamsentry-qwen3.5-2b
- Repositorio con codigo, datos y pasos de entrenamiento: https://github.com/Aniketsoni2002/scamsentry
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
