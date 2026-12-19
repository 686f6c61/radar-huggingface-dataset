# GorkemEdiz/se-primer-zorlanma

## Resumen

`GorkemEdiz/se-primer-zorlanma` es un clasificador tabular binario exportado a ONNX que estima la probabilidad de que un jugador, en una pantalla de decisión del juego educativo "SE Primer" (una historia de crisis de ingeniería del software), esté a punto de elegir la opción débil por encontrarse bloqueado. Lo desarrolla el usuario GorkemEdiz y su propósito es exclusivamente lúdico-educativo: cuando la probabilidad supera 0,5, el juego profundiza la narrativa y ofrece abrir el tutor al jugador, sin tomar la decisión por él.

No es un modelo de lenguaje: es una regresión logística de seis características de comportamiento (nivel del jugador, número de decisión, segundos de duda, cambios de foco entre opciones, mensajes al tutor y decisiones débiles previas) serializada con scikit-learn y skl2onnx. El modelo se entrenó íntegramente con 900 filas sintéticas generadas por un script propio, sin datos reales de jugadores ni información personal.

Su relevancia es acotada pero ilustrativa: demuestra un flujo completo de clasificación tabular ligera con verificación de paridad entre sklearn y ONNX (diferencia máxima de 1,19e-07), umbrales de aceptación definidos antes del entrenamiento y documentación explícita de las limitaciones derivadas de entrenar con datos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn) exportada a ONNX |
| Parametros totales | 6 caracteristicas de entrada, 2 clases de salida; el numero de parametros entrenables no se detalla en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | No disponible (modelo ONNX de precision float32) |
| Idiomas soportados | No disponibles (los nombres de caracteristicas y la documentacion estan en turco) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica entrenada sobre seis variables estandarizadas: `seviye` (nivel: 0 nuevo, 1 algo experimentado, 2 experimentado), `karar_no` (numero de decision: 1 arquitectura, 2 pruebas, 3 KVKK), `tereddut_sn` (segundos transcurridos en la pantalla de decision), `gidip_gelme` (numero de cambios de foco entre las opciones A y B), `tutor_mesaj` (mensajes escritos al tutor en esa pantalla) y `onceki_zayif` (numero de decisiones debiles previas). La entrada ONNX es `input` float32 de forma `[n, 6]` y la salida `probabilities` de forma `[n, 2]`, con `p = probabilities[:, 1]`.

El conjunto de entrenamiento (`data/oturumlar.csv`) contiene 900 filas, todas sinteticas, generadas por `data/uret_veri.py` con una regla y semilla documentadas en el README del repositorio. No hay datos reales de jugadores ni datos personales. Los coeficientes sobre entradas estandarizadas son: `seviye` -0,196; `karar_no` +0,015; `tereddut_sn` +0,925; `gidip_gelme` +0,537; `tutor_mesaj` +0,358; `onceki_zayif` +0,365. Las variables con mayor peso son el tiempo de duda y los cambios de foco entre opciones. La exportacion se realizo con skl2onnx 1.21.0 y onnxruntime 1.32.0 sobre scikit-learn 1.10.0 y Python 3.13.15.

## Capacidades

- Clasificacion binaria tabular: devuelve la probabilidad de que el jugador este a punto de tomar una decision debil.
- Inferencia sobre lotes de filas (`[n, 6]`), apta para ejecutarse en cada segundo mientras la pantalla de decision permanece abierta.
- Paridad numerica con la implementacion original de scikit-learn (diferencia maxima de 1,19e-07).
- Integracion sencilla en cualquier runtime compatible con ONNX (onnxruntime en Python, C++, Java, JavaScript, etc.).
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso: es un clasificador tabular puro.
- No tiene capacidades multilingues: las caracteristicas son numericas y los nombres de campo estan en turco.

## Casos de uso

- Deteccion de bloqueo en el juego SE Primer: el juego evalua cada segundo la probabilidad `p` y, si supera 0,5, profundiza la narrativa y ofrece abrir el tutor, sin decidir por el jugador. Es el caso de uso disenado y documentado por el autor.
- Analisis de telemetria de sesiones educativas: agregar las probabilidades por pantalla de decision para identificar que decisiones (arquitectura, pruebas, KVKK) generan mas bloqueo entre jugadores.
- Ajuste de la curva de dificultad: comparar la distribucion de `p` por nivel (`seviye`) para calibrar cuando se introduce cada tipo de decision en el guion del juego.
- Prototipado de tutoria adaptativa: usar `p` como senal para decidir si se muestra una pista proactiva, un mensaje del tutor o ninguna intervencion.
- Investigacion sobre modelos tabulares sinteticos: el repositorio documenta el generador, la semilla, los umbrales de aceptacion previos al entrenamiento y la paridad sklearn-ONNX, lo que lo convierte en un ejemplo reproducible de flujo completo.
- Integracion en pipelines ONNX existentes: al ser un modelo de 6 entradas y 2 salidas, puede anadirse a un servicio de inferencia ya desplegado con onnxruntime sin cambiar de stack.
- Educacion en ingenieria del software: el propio juego y el modelo sirven como material docente para ilustrar decisiones arquitectonicas, de pruebas y de proteccion de datos (KVKK).

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre un split estratificado del 25 % (n = 225, semilla 42):

| Metrica | Valor |
|---|---|
| ROC-AUC | 0,8425 |
| Recall @ 0,5 | 0,7907 |
| Precision | 0,816 |
| F1 | 0,8031 |
| Exactitud | 0,7778 |
| Exactitud de la clase mayoritaria (baseline) | 0,5733 |
| Brier | 0,1607 |

Umbral de aceptacion definido antes del entrenamiento (spec.md, seccion 8): ROC-AUC >= 0,75 y recall >= 0,6. El modelo lo supera. Diferencia maxima de probabilidad entre ONNX y sklearn: 1,19e-07. No se han publicado resultados de benchmarks frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula. Al tratarse de una regresion logistica con 6 caracteristicas y salida de 2 clases, el modelo ocupa unos pocos kilobytes y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente; onnxruntime puede usar CPU por defecto.
- Cabe en cualquier GPU de consumo (y en GPUs integradas) sin restricciones, aunque no aporta ventaja usar GPU.
- Opciones de despliegue: onnxruntime (Python, C++, Java, JavaScript, C#), servidores de inferencia ONNX, o cualquier runtime compatible con ONNX. No aplica vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no se han publicado mediciones en la informacion disponible. Por la naturaleza del modelo, la latencia por inferencia sera del orden de microsegundos a milisegundos en CPU, pero no hay cifras confirmadas por el autor.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. El modelo es un clasificador tabular binario especifico del juego SE Primer, sin alternativas publicadas del mismo autor ni de terceros en el mismo dominio. Como referencia generica de la categoria, cualquier regresion logistica o arbol de decision tabular con 6 caracteristicas cumpliria una funcion equivalente, pero no se dispone de datos de rendimiento de esos modelos sobre este conjunto concreto.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: las metricas miden los supuestos del generador, no el comportamiento de jugadores reales. No debe considerarse generalizable sin reentrenar con sesiones reales.
- Desplazamiento de distribucion: `tereddut_sn` se midio en el momento de la decision durante el entrenamiento, pero en produccion el modelo se ejecuta cada segundo mientras la pantalla esta abierta (vease RELEASE.md, despliegue en sombra).
- En pantallas tactiles, el cambio de foco entre opciones (`gidip_gelme`) se observa con menos frecuencia, por lo que la probabilidad puede quedar baja en movil.
- La regresion logistica traza una frontera lineal y no captura interacciones entre caracteristicas (por ejemplo, nivel x tiempo de duda).
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivarse de un generador sintetico hereda los sesgos de sus reglas de generacion.
- Riesgo de alucinacion: no aplica en sentido estricto (no genera texto), pero la probabilidad puede ser poco fiable fuera del dominio de entrenamiento.
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion; no se indican restricciones adicionales.
- Usos prohibidos por el autor: evaluar, calificar, examinar, contratar o emitir juicios sobre la capacidad de una persona; cualquier contexto fuera del juego o datos de comportamiento de otra interfaz.
- Caveat de produccion: el modelo no toma decisiones, solo informa de la probabilidad; la logica de intervencion debe residir en el juego.

## Enlaces

- Hugging Face: https://huggingface.co/GorkemEdiz/se-primer-zorlanma
- No se han encontrado en la busqueda web otros enlaces relevantes (paper, blog, repositorio o demo) distintos de la propia pagina del modelo.
