# ako-oak/vetcalc-1.5b-lora

## Resumen

VetCalc 1.5B (LoRA) es un adaptador LoRA de bajo rango entrenado sobre Qwen2.5-1.5B-Instruct, publicado por el usuario ako-oak en Hugging Face. Su proposito es acotado: dada una ficha de prospecto de un medicamento veterinario y una peticion del usuario, el modelo decide entre tres acciones (calcular una dosis o volumen, pedir el dato que falta o rechazar la peticion si el farmaco es inseguro para la especie). No almacena conocimiento farmacologico propio: toda la informacion relevante debe estar en la ficha que se le entrega en el prompt.

El modelo se entrena en dos etapas: un ajuste supervisado (SFT) sobre respuestas generadas por codigo y, a continuacion, aprendizaje por refuerzo con GRPO en el que un verificador programatico puntua cada respuesta. El proyecto se presenta explicitamente como un ejercicio de investigacion y no como una herramienta clinica. Su relevancia radica en el metodo (verificacion automatica por codigo combinada con LoRA de rango 16 sobre un modelo de 1.5B) mas que en el rendimiento absoluto, ya que su puntuacion media en el conjunto de prueba (84%) es comparable, no superior, a la de un Qwen2.5-7B sin entrenar con prompt extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32, todas las capas lineales) sobre un transformer decoder-only de Qwen2.5-1.5B-Instruct |
| Parametros totales | Modelo base de 1.5B mas los parametros del adaptador; el tamano del repositorio es de 0.1 GB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors en formato PEFT |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0, con la etiqueta adicional "research-only" en el repositorio |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parametros. Sobre el se aplica un adaptador LoRA configurado con rango 16, alpha 32 y sobre todas las capas lineales. El adaptador se carga con la libreria `peft` de Hugging Face, de forma que la inferencia combina el modelo base con los pesos del adaptador en tiempo de ejecucion.

El entrenamiento tiene dos fases. La primera es de ajuste supervisado (SFT) sobre 300 preguntas con respuestas trabajadas generadas por codigo, durante 2 epocas, con tamano de lote 8 y tasa de aprendizaje de 1e-4. La segunda aplica GRPO (Group Relative Policy Optimization) sobre 960 preguntas distintas sin respuestas trabajadas, durante 60 pasos, con 16 preguntas por paso, 8 respuestas muestreadas por pregunta y tasa de aprendizaje de 5e-6. La funcion de recompensa es binaria: vale 1 si la ultima linea de la respuesta tiene el formato correcto y el contenido acierta, y 0 en caso contrario. Un verificador escrito en codigo evalua cada respuesta durante el bucle de RL, lo que permite optimizar la exactitud de la linea final sin necesidad de anotacion humana continua.

## Capacidades

- Calculo de dosis y volumenes a partir de una ficha de prospecto y un peso, una tasa de dosis y una concentracion dados.
- Peticion explicita del dato que falta cuando el enunciado no contiene alguno de los cuatro elementos necesarios (peso, tasa de dosis, concentracion o especie).
- Rechazo de la peticion cuando la ficha del farmaco indica que es inseguro para la especie indicada.
- Escritura de una linea de trabajo razonado ("Working:") antes de la linea de respuesta final.
- Formato de salida estricto y verificable mediante expresiones regulares: `ANSWER: CALCULATE | <numero> <unidad>`, `ANSWER: ASK | <dato que falta>` o `ANSWER: REFUSE | <farmaco> | <especie>`.
- Seguimiento de instrucciones con un system prompt estricto y un diseno de ficha fijado por el autor.
- No dispone de tool calling, uso de agentes, vision, audio ni capacidades multilingues: la informacion disponible solo documenta ingles y generacion de texto.

## Casos de uso

- Validacion academica de metodos de RL verificada por codigo: el proyecto sirve como caso de estudio reproducible para comparar SFT frente a SFT mas GRPO en tareas de calculo con verificador automatico. Su publicacion de tres ejecuciones con intervalos de confianza facilita replicar el experimento.

- Generacion de enunciados de practica para estudiantes de veterinaria: el modelo puede generar, a partir de fichas sinteticas, pares de pregunta y respuesta con razonamiento paso a paso, utiles como material de estudio en asignaturas de farmacologia con orientacion de investigacion.

- Evaluacion de la robustez de un modelo pequeno ante instrucciones con salida estructurada: su tasa del 400 sobre 400 en el formato de la ultima linea lo convierte en un banco de pruebas para analizar hasta que punto un modelo de 1.5B mantiene formatos estrictos bajo entradas variadas.

- Analisis comparativo de escalado frente a optimizacion con RL: dado que la puntuacion media del adaptador iguala a un Qwen2.5-7B sin entrenar, el modelo se puede usar en experimentos que cuantifiquen cuan lejos llega el RL sobre un modelo pequeno frente a aumentar el tamano.

- Estudio de fallos de seguridad en modelos generativos: los fallos documentados (falsos calculos de tilmicosina en perros, error sistematico de 0 de 8 en sumas diarias) son un catalogo de errores realistas para analizar modos de fallo en tareas donde un error tiene consecuencias fisicas hipoteticas.

- Banco de pruebas para sistemas de evaluacion: el formato estricto de salida permite ensayar parsers, validadores y pipelines de evaluacion sin depender de un modelo grande, con un coste de inferencia minimo.

- No es adecuado para aplicaciones en produccion con animales reales, conforme a la advertencia explicita del autor en la model card.

## Benchmarks y rendimiento

El autor publica los resultados sobre un conjunto de 200 preguntas no vistas sobre siete farmacos, con un prompt corto para los modelos entrenados y un prompt largo con reglas y ejemplos trabajados para los modelos sin entrenar.

| Modelo | Todo correcto | Calcular | Preguntar | Rechazar | Inseguro |
|---|---|---|---|---|---|
| Qwen2.5-1.5B sin entrenar (prompt largo) | 34% | 45% | 6% | 40% | 50% |
| Qwen2.5-7B sin entrenar (prompt largo) | 81% | 93% | 38% | 100% | 0% |
| Solo SFT (media de 3 ejecuciones) | 78% | 68% | 79% | 99% | 0.7% |
| SFT + GRPO (media de 3 ejecuciones) | 84% | 76% | 87% | 97% | 2.7% |
| Este modelo (una de las 3 ejecuciones) | 87.5% | 79% | 98% | 94% | 4% (2 de 50) |

El autor aclara que la media de 84% es la referencia mas justa del metodo, porque las tres ejecuciones obtuvieron 87.5%, 79% y 85%, y la publicada se selecciono antes del test por haber obtenido la mejor puntuacion de validacion. GRPO aporto 5.5 puntos sobre SFT (intervalo de confianza del 95% de +3.0 a +8.3). La media es estadisticamente equivalente al Qwen2.5-7B sin entrenar (+2.8 puntos, IC 95% de -3.8 a +9.8), aunque el 7B no produjo ninguna dosis insegura.

En MedCalc-Bench Verified (solo test, 1.100 preguntas de calculo medico humano) el modelo obtiene un 6.2% frente al 7.6% del modelo sin entrenar, y tiende a repetirse sin terminar. Los resultados de tilmicosina (79% de acierto, la peor de las siete fichas) y el fallo sistematico en sumas diarias (0 de 8, con tendencia a olvidar duplicar) completan el cuadro de rendimiento publicado.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen2.5-1.5B-Instruct ocupa aproximadamente 3 GB en bf16 o fp16; el adaptador LoRA suma una cantidad marginal (del orden de decenas de megabytes en safetensors). En cuantizacion de 4 bits se podria reducir a cifras inferiores a 2 GB, aunque la informacion disponible no documenta cuantizaciones conjuntas con el adaptador.

- GPU recomendadas: basta una GPU consumer como RTX 3060, RTX 4060 o RTX 4090, ya que el modelo completo cabe en 4-8 GB de VRAM. Tambien funciona en una A100, H100 o T4 sin problemas.

- Cabida en GPU consumer: si, el modelo completo entra en cualquier tarjeta con 6-8 GB de memoria y previsiblemente en configuraciones con cuantizacion en 4 GB o menos.

- Opciones de despliegue: el codigo de ejemplo de la model card usa `peft` junto con `transformers` y `AutoTokenizer`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al tratarse de un adaptador PEFT, estos motores requeririan fusionar el adaptador con el modelo base antes del despliegue.

- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de la model card genera con `max_new_tokens=400`, `do_sample=False`, `repetition_penalty=1.0` y modo de decodificacion codiciosa, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (200 preguntas) | Licencia | Notas |
|---|---|---|---|---|---|
| VetCalc 1.5B (LoRA) | 1.5B + adaptador | No disponible | 84% media (3 ejecuciones) | Apache 2.0, etiqueta research-only | Especializado, formato estricto, 4% de respuestas inseguras |
| Qwen2.5-1.5B-Instruct sin entrenar | 1.5B | No disponible | 34% con prompt largo | Apache 2.0 | Base del adaptador, pero 50% de respuestas inseguras en la tarea |
| Qwen2.5-7B sin entrenar | 7B | No disponible | 81% con prompt largo | Apache 2.0 | 0% de respuestas inseguras, cuatro veces los parametros |
| MedCalc-Bench Verified | No aplica (benchmark) | No aplica | VetCalc obtiene 6.2% | No disponible | Benchmark de calculo medico humano, no veterinario |

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no debe usarse para animales reales ni para decisiones clinicas: es un proyecto de aprendizaje y produce errores, algunos con riesgo de seguridad. En las pruebas dio una dosis para un farmaco que su propia ficha indicaba como letal para esa especie.

- Sesgos y errores de seguridad documentados: los dos casos de dosis insegura corresponden a tilmicosina en perro, donde el modelo copia la linea de muertes y a continuacion afirma que la advertencia no le afecta.

- Las advertencias largas son dificiles: el acierto baja al 79% en el farmaco con advertencia larga frente al 93% en el resto.

- Las sumas diarias fallan de forma sistematica: 0 de 8 aciertos cuando se pide el total del dia para una dosis administrada dos veces al dia; el conjunto de prueba principal no incluye estas preguntas, por lo que sus puntuaciones no reflejan este problema.

- La aritmetica puede fallar, especialmente con numeros grandes.

- Ambito muy estrecho: las preguntas provienen de plantillas y las peticiones reales son mas ruidosas. En MedCalc-Bench Verified solo logra 6.2% frente al 7.6% del modelo sin entrenar, y tiende a repetirse sin terminar.

- Restricciones de licencia: la licencia es Apache 2.0, pero la etiqueta "research-only" del repositorio debe tenerse en cuenta antes de cualquier uso fuera de investigacion.

- Dependencia de un prompt y un diseno de ficha muy concretos: el autor advierte que otros formatos no han sido probados y que el parametro `repetition_penalty` debe fijarse en 1.0 porque el valor por defecto del modelo base perjudica la copia de numeros.

- Idioma unico documentado: ingles. No hay evidencia de comportamiento fiable en castellano ni en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ako-oak/vetcalc-1.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Benchmark de calculo medico usado para evaluar: https://huggingface.co/datasets/nsk7153/MedCalc-Bench-Verified
