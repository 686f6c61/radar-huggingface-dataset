# AI999X/chemistry-ai999x

## Resumen

Chemistry (chemistry-ai999x) es un motor de calculo quimico determinista desarrollado por AI999X, distribuido como repositorio de Hugging Face con el pipeline declarado de question-answering y licencia Apache 2.0. No es un modelo de lenguaje neuronal: se trata de un motor compilado, escrito en Rust con una capa de uso en Python, que resuelve 119 calculos repartidos en 13 temas de quimica (estequiometria, leyes de los gases, disoluciones, equilibrio quimico, acidos y bases, cinetica, termoquimica, electroquimica, propiedades moleculares y espectroscopia).

El problema que aborda es la resolucion fiable de ejercicios de quimica con pasos intermedios, formula explicita y unidades, devolviendo una razon en texto plano cuando falta un dato o esta fuera de rango en lugar de una cifra inventada. Su propuesta de valor se apoya en tres rasgos: ejecucion totalmente offline en el equipo del usuario, ausencia de alucinacion por construccion (no hay generacion probabilistica de numeros) y cuatro vias de uso sobre el mismo motor compilado (aplicacion de escritorio, linea de comandos, navegador y paquete de Python).

Es relevante ahora porque cubre el nicho de calculo cientifico verificable frente a los asistentes generativos: para docencia, correccion automatica de problemas y herramientas de laboratorio donde un numero incorrecto tiene coste real. La model card declara una evaluacion sobre 461 preguntas documentadas con exactitud de 1,0, identica en Windows y Linux con Python 3.10 a 3.14.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de calculo determinista compilado en Rust con API en Python; no es una red neuronal |
| Parametros totales | No disponible (no aplica: no hay pesos de red neuronal; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica: no hay ventana de contexto) |
| Tipos de cuantizacion | No disponible (no aplica: no hay pesos que cuantizar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (distribucion como binarios compilados para Windows y Linux x86-64 y build en Python puro para macOS y ARM; tamano del repo 0,0 GB) |

## Arquitectura y entrenamiento

No existe entrenamiento ni ajuste por refuerzo. El sistema es un motor de reglas numericas que implementa 119 calculos en 13 dominios: cada calculo lleva asociada su formula, la secuencia de pasos, las unidades y una comprobacion de validez de las entradas. Cuando una entrada falta o queda fuera de rango, el motor devuelve una explicacion en lenguaje natural en lugar de un resultado, lo que elimina la posibilidad de fabricar cifras.

La implementacion es un nucleo compilado en Rust que se expone por cuatro interfaces sobre el mismo codigo: aplicacion de escritorio (Windows y Linux), CLI bajo el comando `chemistry`, version de navegador y paquete de Python (`pip install chemistry-ai999x`). En Windows y Linux x86-64 el paquete instala el mismo motor compilado; en macOS y ARM instala una version en Python puro que, segun el autor, produce las mismas respuestas. El campo `inference: false` de la model card confirma que no se sirve mediante runtimes de inferencia neuronales tipo Transformers, vLLM o llama.cpp.

## Capacidades

- Resolucion de 119 calculos de quimica en 13 temas, con formula, pasos y unidades en cada resultado.
- Cobertura tematica: estequiometria, leyes de los gases, disoluciones, equilibrio quimico, acidos y bases, pH, cinetica, termoquimica, electroquimica, propiedades moleculares y espectroscopia.
- Ejemplos citados en la documentacion: pH de un acido debil, ajuste de ecuaciones quimicas, ley de los gases ideales (calculo de presion), ecuacion de Arrhenius para la constante de velocidad a otra temperatura, masa atomica media a partir de isotopos, energia de Gibbs a partir de un potencial de celula, solubilidad molar con ion comun y grado de insaturacion.
- Deteccion de entradas ausentes o fuera de rango con devolucion de una razon legible en lugar de un numero.
- Ejecucion offline: todo el calculo ocurre en la maquina del usuario, sin llamadas a red.
- Escenas y graficas generadas a partir del resultado calculado en la aplicacion de escritorio (la interfaz se actualiza al mover un control de entrada).
- No dispone de generacion de texto libre, razonamiento abierto, generacion de codigo, vision, audio, tool calling ni soporte de agentes multi-paso.
- Multilingue: no; solo ingles.

## Casos de uso

- Correccion automatica de ejercicios de quimica: el motor devuelve pasos, formula y unidades, de modo que un sistema de evaluacion puede comparar el resultado y mostrar el desarrollo al estudiante, no solo la respuesta final.
- Herramienta de estudio offline para estudiantes: la aplicacion de escritorio y el paquete de Python permiten resolver problemas de estequiometria, gases o pH sin conexion y sin riesgo de cifras inventadas, algo critico en entornos de examen o laboratorios sin red.
- Integracion en cuadernos de laboratorio y pipelines de datos: la API de Python permite llamar a los 119 calculos desde scripts para convertir magnitudes medidas (presion, temperatura, concentracion) en resultados derivados de forma reproducible.
- Validacion cruzada de resultados de otros modelos: al ser determinista, sirve como oraculo de referencia para contrastar las respuestas numericas de asistentes generativos en tareas de quimica.
- CLI para automatizacion y CI: el comando `chemistry` en Windows y Linux permite incorporar comprobaciones de calculos quimicos en scripts de build o en tareas de verificacion de material docente.
- Uso en navegador para demos y material interactivo: la version web expone los mismos calculos con escenas y graficas, util para publicar ejemplos en una pagina de curso o en documentacion tecnica.
- Formacion interna en empresa quimica o farmaceutica: calculos de disoluciones, equilibrio y electroquimica con trazabilidad de pasos, sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Conjunto de evaluacion | Metrica | Valor | Nota |
|---|---|---|---|---|
| Question answering de quimica | Golden answers (461 preguntas documentadas, Windows y Linux, Python 3.10-3.14) | Accuracy | 1,0 | "Identica en todas las plataformas" |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar, y no serian comparables al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no aplica. No hay pesos de red neuronal que cargar en GPU; el motor se ejecuta en CPU.
- GPU recomendadas: ninguna. No requiere aceleracion grafica.
- GPU de consumo: irrelevante; el sistema funciona en cualquier equipo x86-64 con Windows o Linux, y en macOS y ARM mediante el build en Python puro.
- Opciones de despliegue: aplicacion de escritorio (Windows, Linux), CLI `chemistry`, version de navegador y paquete de Python 3.10 o superior. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, porque no existen pesos de transformer.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un motor de calculo numerico, la latencia esperada es de milisegundos por calculo, pero el autor no publica cifras.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (motores deterministas de calculo quimico empaquetados como repositorio de Hugging Face). Como referencia cualitativa, frente a un LLM de proposito general este sistema no genera texto libre ni razona sobre enunciados abiertos, pero garantiza resultados numericos reproducibles y ejecucion offline; no se dispone de datos para una comparacion cuantitativa con modelos concretos.

## Limitaciones y advertencias

- Cobertura cerrada: solo los 119 calculos de los 13 temas listados. Cualquier problema fuera de ese catalogo, o que requiera interpretar un enunciado en lenguaje natural, no se resuelve.
- Solo ingles: la documentacion y las salidas estan en ingles; no se declara soporte de otros idiomas.
- No es un modelo generativo: no puede redactar explicaciones libres, mantener conversaciones ni encadenar razonamiento abierto. El pipeline declarado (`question-answering`) debe interpretarse como resolucion de calculos, no como dialogo.
- La exactitud de 1,0 procede de una evaluacion propia del autor sobre 461 preguntas y esta marcada como no verificada (`verified: false`); no debe extrapolarse a problemas no incluidos en ese conjunto.
- El repositorio de Hugging Face no contiene los pesos ni el codigo fuente del motor; la distribucion real se hace por GitHub Releases y por `pip`. El tamano del repo es de 0,0 GB, por lo que el contenido del modelo reside fuera de Hugging Face.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y con las obligaciones de aviso habituales; no se han declarado restricciones adicionales en la model card.
- En macOS y ARM se instala un build en Python puro, distinto del motor compilado; el autor afirma equivalencia de respuestas, pero no se documenta un banco de pruebas especifico para esas plataformas mas alla de la nota de "identica en todas las plataformas".
- Entradas fuera de rango o incompletas devuelven una razon en lugar de un resultado: los sistemas que consuman la API deben gestionar esas respuestas como errores y no como valores numericos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI999X/chemistry-ai999x
- Pagina del modelo e interfaz web: https://www.ai999x.com/models/chemistry-ai999x/
- Capacidades detalladas: https://www.ai999x.com/models/chemistry-ai999x/#capabilities
- Aplicacion de escritorio, Windows x86-64 v1.6.8: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-chemistry-1.6.8-windows-x86_64.zip
- Aplicacion de escritorio, Linux x86-64 v1.6.8: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-chemistry-1.6.8-linux-x86_64.tar.gz
- CLI, Windows x86-64 v1.6.8: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-windows-x86_64.zip
- CLI, Linux x86-64 v1.6.8: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-linux-x86_64.tar.gz
- Repositorio de la aplicacion de escritorio: https://github.com/AI999X/ai999x-desktop
- Video de demostracion (MP4): https://www.ai999x.com/?ax_shot=chemistry-ai999x/clip.mp4
