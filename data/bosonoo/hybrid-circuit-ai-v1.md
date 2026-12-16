# Bosonoo/hybrid-circuit-ai-v1

## Resumen

hybrid-circuit-ai-v1 es un modelo de investigación de red neuronal recurrente con estado, entrenado desde cero por el autor independiente Bosonoo. No emplea arquitectura transformer ni componentes preentrenados: se trata de un circuito analógico simulado de 5.004.047 parámetros entrenados que opera a nivel de carácter, leyendo y emitiendo un carácter por paso de tiempo. Su estado interno se almacena en las propias "tensiones" de las celdas y en 6.144 enlaces que se comportan como memristores, sin consultas a memoria externa.

El modelo está diseñado para un mundo sintético muy acotado: mantiene conversaciones tipadas de 6 a 20 turnos (y hasta 48 en pruebas), recuerda hechos que se le comunican, responde "I don't know." cuando no dispone de la información y dibuja trazos simples como secuencias de pasos de lápiz. No es un chatbot generalista: su vocabulario, gramática y tareas están definidos por reglas en un conjunto cerrado de plantillas (saludos, hechos personales, tazas, habitaciones, conteo, interruptor de luz y dibujos).

Su relevancia es fundamentalmente investigadora: demuestra que una red recurrente con estado analógico simulado y entrenamiento desde cero puede sostener memoria episódica verificable, calibración de "no lo sé" y generación estructurada (dibujos) sin transformer. El repositorio incluye tres copias entrenadas con semillas distintas (1, 2 y 3) para comprobar la reproducibilidad de los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red recurrente con estado, circuito analógico simulado (sin transformer) |
| Parametros totales | 5.004.047 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (memoria en estado interno; pruebas de hasta 48 turnos) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`; ejecución en CPU) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (modelo); código del proyecto bajo AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo es un circuito analógico simulado entrenado desde cero con PyTorch. No contiene capas de atención ni pesos preentrenados: la información se mantiene en el estado de las celdas y en 6.144 enlaces con comportamiento de memristor, lo que le confiere memoria persistente entre turnos. La operación es carácter a carácter (character-level), tanto en entrada como en salida, lo que explica la necesidad de escribir con puntuación completa y números en palabras.

El entrenamiento se realizó tres veces con semillas aleatorias distintas (1, 2 y 3), y las tres copias se distribuyen en el repositorio para permitir la verificación independiente de cada resultado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica principal es el propio sustrato: un circuito analógico simulado con estado recurrente que sustituye la atención por dinámica de voltajes y enlaces tipo memristor, con memoria persistente guardada en disco entre sesiones (`--rest` frente a continuación desde el estado guardado).

## Capacidades

- Generación de texto carácter a carácter en inglés, restringida a un mundo sintético cerrado de plantillas.
- Memoria episódica de hechos comunicados por el usuario (nombre del perro, ciudad, color favorito) con capacidad de actualización ("No, my dog's name is Max.").
- Razonamiento sobre estado de objetos y ubicaciones: tazas con pelota, habitaciones con personas, conteo de manzanas, estado de un interruptor de luz.
- Calibración de incertidumbre: responde "I don't know." cuando no se le ha informado del dato solicitado.
- Generación de dibujos como secuencias de pasos de lápiz (64 combinaciones: 2 tamaños, 8 formas, 4 direcciones), codificadas con caracteres `6` derecha, `8` arriba, `4` izquierda, `2` abajo.
- Persistencia de estado entre sesiones: al cerrar y reabrir, conserva lo aprendido si no se reinicia desde reposo.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en arquitecturas recurrentes con estado: el modelo sirve como banco de pruebas reproducible (tres semillas) para estudiar memoria episódica y olvido en redes sin atención, comparando tasas de acierto a 11 o más turnos de distancia.
- Estudio de calibración y abstención: su tasa de "I don't know." (94,96–96,52 %) lo convierte en un caso práctico para investigar cómo una red pequeña aprende a reconocer los límites de su conocimiento.
- Evaluación de memoria persistente entre sesiones: el guardado y restauración del estado en disco permite experimentos sobre continuidad de contexto sin ventana de atención, útil para comparar con mecanismos de caché en transformers.
- Docencia y divulgación de arquitecturas no transformer: el proyecto incluye un script de chat que valida por reglas cada respuesta, lo que facilita demostrar en aula las diferencias entre un circuito con estado y un modelo generativo convencional.
- Prototipado de generación estructurada de bajo coste: la emisión de dibujos como secuencias de pasos discretos ilustra cómo un modelo carácter a carácter puede producir salidas estructuradas verificables sin gramáticas externas.
- Pruebas de reproducibilidad en entrenamiento desde cero: las tres copias con semillas distintas permiten validar metodologías de evaluación con barras definidas a priori y criterios de aceptación por línea.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. Las cifras son porcentaje de respuestas correctas (cada respuesta cuenta como correcta solo si todos los caracteres lo son; cada dibujo, solo si todos los pasos de lápiz lo son). La barra de aceptación se fijó antes de la ejecución y cada línea debe cumplirse en las tres copias.

| Prueba | seed 1 | seed 2 | seed 3 | Barra | Resultado |
|---|---|---|---|---|---|
| El test es sólido: desde reposo y desde práctica puntúa igual | 0,02 | 0,01 | 0,03 | dentro de 10 | cumple |
| Preguntas sobre cosas que se le dijeron | 83,84 | 85,45 | 90,52 | 75 | cumple |
| Lo mismo, 11 turnos o más después | 69,10 | 67,42 | 78,09 | 50 | cumple |
| "I don't know." cuando no se le dijo | 96,02 | 94,96 | 96,52 | 90 | cumple |
| Sesiones de 30 a 48 turnos, nunca practicadas | 73,38 | 76,20 | 81,00 | 60 | cumple |
| Dibuja la imagen nombrada en la petición | 94,22 | 89,60 | 87,80 | 90 | falla en seeds 2 y 3 |
| Vuelve a dibujar su imagen tras una corrección | 85,03 | 84,23 | 82,04 | 90 | falla |
| Cerrado y reabierto: las mismas respuestas | 6 de 6 | 6 de 6 | 6 de 6 | todas | cumple |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU sin tarjeta gráfica. El tamaño del repositorio es de 0,1 GB.
- GPU recomendadas: ninguna; el autor indica que no se necesita tarjeta gráfica.
- Cabe en cualquier equipo consumer: el requisito es Python 3 con PyTorch y NumPy (probado con Python 3.13, PyTorch 2.15 y NumPy 2.5).
- Opciones de despliegue: script de chat propio (`circuit_v1_chat.py`) incluido en el repositorio de código; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: un segundo o dos por respuesta en CPU.

## Comparativa con modelos similares

No disponible. El modelo pertenece a una categoría de investigación muy específica (circuito analógico simulado con estado, entrenado desde cero, carácter a carácter) y la información proporcionada no incluye modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Ámbito cerrado: solo comprende las plantillas enseñadas (saludos, hechos, tazas, habitaciones, conteo, luz y dibujos); no es un chatbot generalista.
- Idioma único: solo inglés, y con reglas estrictas de formato (puntuación final obligatoria, números en palabras, mayúsculas significativas).
- Nivel de carácter: no maneja dígitos ni texto libre fuera de las plantillas.
- Alucinación: el riesgo se manifiesta como respuestas incorrectas dentro del dominio, no como invención de contenido; la tasa de abstención correcta es alta pero no perfecta (94,96–96,52 %).
- Rendimiento irregular en dibujos: no alcanza la barra del 90 % en dos de las tres semillas al dibujar la imagen solicitada, y falla en las tres al redibujar tras corrección.
- Licencias: el modelo es MIT, pero el código del proyecto es AGPL-3.0, lo que condiciona el uso y la redistribución del software asociado.
- Uso en producción: no está pensado para ello; es un modelo de investigación en un mundo sintético.
- Dependencias de versión: probado con versiones concretas de Python, PyTorch y NumPy, y con un commit específico (`bcb5819`) de la rama `claude-v1-hand`.

## Enlaces

- Hugging Face: https://huggingface.co/Bosonoo/hybrid-circuit-ai-v1
- Repositorio de código: https://github.com/Bosonoo/hybrid-circuit-ai (rama `claude-v1-hand`, commit `bcb5819`)
- No se han encontrado otros enlaces (papers, blogs o demos) en la información disponible.
