# AI999X/classical-physics-ai999x

## Resumen
classical-physics-ai999x es un motor de resolucion de problemas de fisica clasica desarrollado por AI999X y publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje neuronal: la model card lo describe como un motor compilado en Rust que calcula 162 magnitudes fisicas repartidas en 37 temas (cinematica, dinamica, energia, momento lineal, rotacion, gravitacion, oscilaciones, ondas y sonido, optica, termodinamica, electricidad y magnetismo), devolviendo formula, pasos, unidades y un motivo en texto plano cuando falta un dato o esta fuera de rango.

El problema que resuelve es la fiabilidad: en lugar de generar texto probabilista, el motor aplica formulas deterministicas, de modo que la misma consulta produce siempre la misma respuesta en Windows, Linux, en la aplicacion de escritorio, en la linea de comandos, en el navegador o desde Python 3.10+. La libreria `classical-physics-ai999x` se distribuye como paquete de 0,1 GB, funciona sin conexion y esta orientada a resolucion de ejercicios paso a paso y a soporte de tareas academicas.

La relevancia actual es acotada pero clara: para preguntas de fisica clasica con valores numericos, un solucionador simbolico determinista elimina la alucinacion caracteristica de los LLM, a costa de no cubrir razonamiento abierto, lenguaje natural libre ni dominios fuera de su catalogo de 162 calculos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Motor de calculo deterministico compilado en Rust (no es una red neuronal transformer; la model card no declara arquitectura de red) |
| Parametros totales | No disponible (no aplica: no se publican pesos neuronales; el repositorio ocupa 0,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo autoregresivo; la entrada es una consulta estructurada de calculo) |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; se distribuye como motor compilado (binarios Windows y Linux x86-64) y como paquete Python (`pip install classical-physics-ai999x`) |

## Arquitectura y entrenamiento
El modelo no emplea una arquitectura de red neuronal: segun la model card, es un unico motor compilado en Rust que implementa 162 calculos de fisica clasica en 37 temas, cada uno con su formula, sus pasos de resolucion y sus unidades. La logica de validacion devuelve una razon explicita en lugar de un numero cuando una entrada falta o queda fuera de rango, lo que evita resultados silenciosamente incorrectos.

No existe un proceso de entrenamiento con tokens ni de ajuste por RLHF o DPO; el conocimiento esta codificado como formulas y reglas de calculo. La validacion declarada por el autor consiste en 1347 preguntas documentadas con respuestas de referencia ("Golden answers"), ejecutadas sobre Windows y Linux con Python 3.10 a 3.14, con resultado de precision 1,0 e identidad de salida entre plataformas. Ese resultado figura en el model-index como no verificado (`verified: false`) y es una metrica autoinformada por el autor.

## Capacidades
- Calculo de 162 magnitudes de fisica clasica en 37 temas: cinematica, dinamica, energia, momento, rotacion, gravitacion, oscilaciones, ondas y sonido, optica, termodinamica, electricidad y magnetismo.
- Resolucion paso a paso: cada consulta devuelve formula, sustitucion, pasos intermedios y unidades.
- Validacion de entradas: cuando falta un dato o esta fuera de rango devuelve una explicacion en lenguaje natural en lugar de un valor numerico.
- Determinismo entre plataformas: misma respuesta declarada en Windows y Linux, con Python 3.10 a 3.14.
- Ejecucion offline completa, sin llamadas a red.
- Cuatro interfaces de uso: aplicacion de escritorio (Windows y Linux), linea de comandos `classical-physics`, navegador y biblioteca Python.
- Visualizacion: escenas y graficas generadas a partir del resultado calculado en la aplicacion de escritorio.
- No dispone de generacion de texto libre, razonamiento abierto, tool calling, capacidad de agentes, vision, audio ni soporte multilingue distinto del ingles.

## Casos de uso
- Correccion automatica de bancos de ejercicios: el motor recibe los parámetros de un enunciado de, por ejemplo, energia cinetica de traslacion o frecuencia angular de un oscilador amortiguado y devuelve formula, pasos y unidades de forma determinista, lo que permite generar hojas de soluciones reproducibles sin revision manual de cada resultado.
- Tutoria de fisica en centros educativos: integrado via Python 3.10+ en una plataforma de ejercicios, explica el procedimiento paso a paso y, ante datos incompletos, indica que falta en lugar de ofrecer un numero inventado, lo que reduce el riesgo de aprendizaje de procedimientos erroneos.
- Validacion de pipelines de calculo en ingenieria: se usa como oraculo de referencia offline para comprobar los resultados de simulaciones de reactancia capacitiva, potencia por corriente y resistencia, o velocidad de escape frente a implementaciones propias.
- Laboratorios docentes con equipos sin conexion: la aplicacion de escritorio para Windows y Linux genera escenas y graficas a partir de la respuesta calculada, util en aulas con red restringida o en practicas de campo.
- Herramienta de linea de comandos para investigadores: el binario `classical-physics` permite resolver calculos concretos desde scripts y terminales, con salida estable entre plataformas para integrarla en notebooks y flujos reproducibles.
- Empaquetado en entornos Python: `pip install classical-physics-ai999x` instala el motor compilado en Windows y Linux x86-64, y una version en Python puro con las mismas respuestas en macOS y ARM, lo que facilita su inclusion en aplicaciones existentes sin dependencias de GPU.
- Asistente de resolucion de problemas de mecanica orbital y cohetes: calculos como el cambio de velocidad de Tsiolkovsky o la velocidad de escape se obtienen con los pasos y unidades explicitos, adecuados para documentacion tecnica y material didactico.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| Question answering de fisica clasica | Golden answers (1347 preguntas documentadas, Windows + Linux, Python 3.10-3.14) | Accuracy, "identical on every platform" | 1,0 (verificado: false) |

No consta ningun otro benchmark (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM: no se requiere GPU; el motor es de CPU y funciona sin acelerador.
- Espacio en disco: el repositorio ocupa 0,1 GB; los binarios de escritorio y de linea de comandos se descargan como archivos comprimidos desde GitHub.
- CPU y sistemas operativos: Windows y Linux x86-64 con Python 3.10 a 3.14 para el motor compilado; en macOS y ARM se instala una version en Python puro con las mismas respuestas.
- Cabe en cualquier portatil o equipo de escritorio sin GPU dedicada (A100, H100 o RTX 4090 no son necesarias ni aplicables).
- Opciones de despliegue: aplicacion de escritorio (Windows, Linux), binario de linea de comandos `classical-physics`, uso en navegador desde la pagina del modelo y biblioteca Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican al no existir pesos de red neuronal.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (solucionadores deterministas de fisica clasica empaquetados como biblioteca o aplicacion local), y no se dispone de datos de rendimiento de alternativas para establecer una comparacion.

## Limitaciones y advertencias
- Cobertura restringida a fisica clasica: 162 calculos en 37 temas. No cubre fisica cuantica, relatividad, mecanica de fluidos avanzada ni temas fuera del catalogo.
- Solo ingles: las entradas y las explicaciones de error estan en `en`.
- No es un modelo generativo: no mantiene conversaciones abiertas, no redacta explicaciones libres ni interpreta enunciados en texto sin extraer antes los parametros.
- El resultado de precision 1,0 sobre 1347 preguntas es autoinformado y aparece marcado como no verificado (`verified: false`) en el model-index; debe tratarse como una declaracion del autor.
- La etiqueta "zero-hallucination" es una afirmacion de marketing del autor: el motor no alucina en el sentido de inventar cifras, pero depende de que la formula y el rango de entrada esten correctamente implementados.
- Los binarios publicados solo cubren Windows y Linux x86-64; en macOS y ARM se recurre a la version en Python puro, sin datos publicados sobre diferencias de rendimiento.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y conservacion de avisos; no se declaran restricciones adicionales en la informacion disponible.
- Verificar las magnitudes fisicas y unidades de los resultados antes de usarlos en contextos de ingenieria critica.

## Enlaces
- Hugging Face: https://huggingface.co/AI999X/classical-physics-ai999x
- Pagina del modelo en AI999X: https://www.ai999x.com/models/classical-physics-ai999x/
- Capacidades del modelo: https://www.ai999x.com/models/classical-physics-ai999x/#capabilities
- Clip de demostracion (MP4): https://www.ai999x.com/?ax_shot=classical-physics-ai999x/clip.mp4
- Aplicacion de escritorio Windows: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-classical-physics-1.6.8-windows-x86_64.zip
- Aplicacion de escritorio Linux: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-classical-physics-1.6.8-linux-x86_64.tar.gz
- Linea de comandos Windows: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-windows-x86_64.zip
- Linea de comandos Linux: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-linux-x86_64.tar.gz
- Repositorio de escritorio: https://github.com/AI999X/ai999x-desktop
