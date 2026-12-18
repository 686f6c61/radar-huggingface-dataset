# el4s/adoptium

## Resumen

Adoptium v2 es un adaptador LoRA (PEFT) de rango 32 entrenado sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el4s con AutoScientist de Adaption Labs. Su proposito no es reescribir codigo, sino localizar el defecto: recibe un fragmento de codigo y un sintoma descrito en lenguaje natural y devuelve un objeto JSON compacto que apunta a un agente de correccion hacia la causa raiz (funcion o simbolo responsable, evidencia copiada literalmente del codigo y una sugerencia de siguiente accion).

La version 2 se entreno especificamente sobre los fallos de la v1, medida en un conjunto de test de 1.000 casos en 17 lenguajes. Las mejoras declaradas por el autor en una muestra de 200 casos son notables: localizacion correcta del codigo defectuoso del 50 % al 79 %, evidencia literal del 26 % al 88 % y respuestas con numero de linea reducidas del 87 % al 1 %. El adaptador ocupa 0,2 GB, se distribuye con licencia Apache-2.0 y esta pensado para integrarse como paso de triaje previo a un agente de parcheo.

Su relevancia actual radica en que propone un patron de descomposicion de tareas para agentes de codigo: separar la localizacion del bug de la generacion del parche, usando un modelo pequeno (2B) especializado en lugar de un modelo grande generalista, lo que reduce coste y latencia en pipelines de depuracion automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B; rango 32, alpha 64, dropout 0.05 |
| Parametros totales | No disponible (modelo base de 2B; el adaptador LoRA anade un subconjunto no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles (el test cubre 17 lenguajes de programacion; los nuevos ejemplos de entrenamiento se centran en Go, Java, C# y Kotlin) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 con dropout 0.05, montado sobre el transformer Qwen/Qwen3.5-2B. El entrenamiento se realizo con la receta: 3 epocas, learning rate 2e-4 con scheduler coseno, sin calculo de perdida sobre los tokens del prompt y sin aumento de plataforma. El adaptador se entreno con la instruccion fija al inicio de un unico turno de usuario (sin mensaje de sistema), seguida del bloque de codigo y el sintoma; esa instruccion se distribuye como PROMPT.txt junto a los pesos.

El dataset de entrenamiento consta de 247 ejemplos distintos expandidos a 1.235 filas (cada ejemplo en 5 formulaciones de instruccion con la respuesta sin cambios). De ellos, 147 proceden de la v1 convertida (eliminando referencias a lineas, recortando la evidencia a la linea de codigo defectuosa y descartando 18 ejemplos sin cita de codigo) y 100 son nuevos en Go, Java, C# y Kotlin, orientados a los puntos debiles de la v1: fragmentos de 12 a 20 lineas con el bug despues de senuelos, async/await, manejo de null, fechas y horas, return ausente, comparaciones erroneas y sintomas que se manifiestan lejos de la causa. Cada ejemplo nuevo paso un validador automatico (claves exactas, evidencia copiada literalmente que contiene el ancla dorada, sin referencias a lineas y sin solapamiento con los conjuntos de test). El win rate declarado frente a Adaption es 0.9009.

## Capacidades

- Localizacion de bugs en fragmentos de codigo a partir de un sintoma descrito en lenguaje natural.
- Salida estructurada en JSON minificado con exactamente seis claves: `approach`, `diagnosis`, `location`, `evidence`, `fix_hint` y `confidence`.
- Identificacion del simbolo o funcion responsable (no numeros de linea), pensada para que un agente de correccion busque la evidencia en el fichero.
- Evidencia copiada literalmente del fragmento de codigo, para localizar la linea por busqueda de texto.
- Sugerencia de siguiente accion (`fix_hint`) orientada a un agente de parcheo.
- Nivel de confianza (`high`, `medium`, `low`) como pista, aunque no calibrado.
- Cobertura de 17 lenguajes de programacion en el conjunto de test; refuerzo especifico en Go, Java, C# y Kotlin.
- Capacidad de razonamiento multi-paso limitada: un unico root cause por llamada.
- No incluye tool calling, function calling, vision ni audio.

## Casos de uso

- Triaje automatico de incidencias en produccion: un pipeline recibe el stack trace o el sintoma reportado, extrae el fragmento de codigo relevante y llama a Adoptium para obtener la funcion o simbolo sospechoso; el JSON resultante se pasa a un agente de parcheo que solo necesita leer esa region del fichero en lugar de todo el repositorio.
- Revision de pull requests asistida: el modelo puede senalar la causa raiz de un fallo detectado por tests en CI, devolviendo `evidence` literal que el revisor puede buscar en el diff para verificar la localizacion.
- Agentes de depuracion multi-paso: al separar localizacion de correccion, Adoptium actua como primer paso de un agente mayor; su salida JSON con `fix_hint` alimenta la siguiente accion del agente sin que este tenga que razonar sobre todo el codigo.
- Analisis de regresiones en bases de codigo grandes: con fragmentos de hasta unas 20 lineas y un sintoma claro, el modelo localiza el defecto en lenguajes como Go, Java, C# o Kotlin, donde la v2 recibio entrenamiento especifico.
- Educacion y formacion en depuracion: el campo `diagnosis` en una frase y `evidence` literal permiten explicar al desarrollador por que una linea concreta causa el sintoma, sin reescribir el programa.
- Clasificacion de bugs en herramientas de issue tracking: el JSON de salida se puede almacenar y agregar para detectar patrones de defectos recurrentes (por ejemplo, manejo de null o comparaciones erroneas) por modulo o por lenguaje.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 0,2 GB sobre un modelo de 2B, puede ejecutarse en CPU (el autor reporta unos 41 s por respuesta con 2 hilos) o en GPU consumer para analisis por lotes de fragmentos cortos.

## Benchmarks y rendimiento

Resultados declarados por el autor en una muestra de 200 casos extraidos de un conjunto de test de 1.000 casos en 17 lenguajes (misma maquina, decodificacion greedy, limite de 350 tokens, puntuacion automatica):

| Medida (200 casos, 17 lenguajes) | v1 | v2 |
|---|---|---|
| JSON valido | 95 % | 95 % |
| Encontro el codigo defectuoso | 50 % | 79 % |
| `evidence` es codigo literal en su totalidad | 26 % | 88 % |
| Respuestas con numero de linea | 87 % | 1 % |
| Mediana de segundos por respuesta (2 hilos de CPU) | 39 | 41 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 2B, el consumo depende del modelo base y de la precision utilizada.
- GPU recomendadas: no especificadas por el autor. Un modelo de 2B cabe con holgura en GPU consumer (por ejemplo, RTX 4090, RTX 3090 o inferiores con suficiente VRAM), aunque no hay datos publicados de latencia en GPU.
- Ejecucion en CPU: el autor reporta una mediana de 41 s por respuesta con 2 hilos de CPU y decodificacion greedy con limite de 350 tokens; con mas nucleos la latencia deberia reducirse.
- Opciones de despliegue: el ejemplo oficial usa `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) junto con `peft` (`PeftModel.from_pretrained`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a otros localizadores de bugs o adaptadores especializados. La unica comparacion disponible es interna, entre Adoptium v1 y v2 (ver seccion de benchmarks). Como referencia estructural, el modelo se apoya en Qwen/Qwen3.5-2B como base, pero no hay cifras que permitan compararlo con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento en localizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adoptium v2 | Adaptador LoRA sobre base de 2B | No disponible | 79 % de localizacion correcta en test propio (200 casos, 17 lenguajes) | Apache-2.0 | Hugging Face (el4s/adoptium) |
| Adoptium v1 | Adaptador LoRA sobre base de 2B | No disponible | 50 % de localizacion correcta en el mismo test | Apache-2.0 | Hugging Face (revision v1) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La confianza no esta calibrada: la v2 responde `high` en todas las ocasiones, aunque acierta el 83 % de las veces en el test del autor. Debe tratarse como una pista, no como una probabilidad.
- Los nuevos ejemplos de entrenamiento cubren Go, Java, C# y Kotlin; en el resto de lenguajes la mejora proviene principalmente de las correcciones de formato, no de ejemplos especificos.
- Es un localizador, no un corrector: devuelve un unico root cause por llamada y esta ajustado a fragmentos cortos (hasta unas 20 lineas) con un sintoma explicitado.
- La salida puede truncarse antes de completar el JSON si se reduce el limite de tokens; el autor reporta un 95 % de JSON valido con el limite por defecto de 350 tokens.
- El entrenamiento se hizo con una instruccion fija y un unico turno de usuario sin mensaje de sistema; desviarse de ese formato puede degradar la calidad de la salida.
- Latencia elevada en CPU (alrededor de 40 s por respuesta con 2 hilos), lo que limita su uso interactivo sin GPU o sin mas nucleos.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- No hay datos publicados sobre sesgos, idiomas naturales soportados ni comportamiento fuera de los 17 lenguajes de programacion evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/el4s/adoptium
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs: https://adaptionlabs.ai
