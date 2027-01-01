# LutarianBlackBeard/hagglebot-0.6b

## Resumen

Hagglebot 0.6B es un ajuste fino de Qwen3-0.6B (596.049.920 parametros, licencia Apache 2.0) desarrollado por LutarianBlackBeard para un unico proposito: ser el modelo de lenguaje que impulsa un agente conversacional que negocia en nombre de una persona durante una llamada telefonica en directo, ya sea contra otro agente o contra una persona. No es un modelo de chat general: tiene seis tareas acotadas (interpretar instrucciones previas del usuario, comentarios privados durante la llamada, intervenciones de la contraparte sin agente, localizacion de hechos conocidos, seleccion de tactica de una lista de precios fijada por codigo y redaccion de la frase con un marcador `PRICE`).

Su relevancia practica radica en el despliegue: se distribuye en formato GGUF (cuantizacion de 8 bits) para llama.cpp y corre en un procesador convencional con aproximadamente 1 GB de memoria, lo que permite integrar un agente de negociacion en infraestructura sin GPU. El diseno delega toda la aritmetica y la validacion en codigo externo, de modo que el modelo solo interpreta y redacta; el autor advierte explicitamente de que no debe usarse sin esas comprobaciones. El repositorio ocupa 1,3 GB y acumula 561 descargas y 1 like desde su publicacion el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-0.6B (ajuste fino de las 14 capas superiores) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos almacenados en 8 bits; GGUF Q8 (`hagglebot-0.6b-q8.gguf`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B (Apache 2.0) y aplica entrenamiento adicional sobre las 14 capas superiores, dejando intacto el resto de la red. Los datos de entrenamiento proceden de tres fuentes sinteticas: un banco de frases propio, autojuego (self-play) entre dos agentes y lineas generadas y debatidas por agentes basados en Qwen3-4B (Apache 2.0). No se emplearon llamadas reales ni datos personales. La ultima fase de entrenamiento utilizo 5.787 ejemplos sintetizados por voces artificiales, reproducidos a traves de una linea telefonica simulada y transcritos de nuevo por un reconocedor de voz, partiendo de la media de dos ejecuciones anteriores. El pipeline de entrenamiento es publico.

La innovacion principal no es arquitectonica sino de diseno del sistema: el modelo no calcula precios ni valida hechos, sino que elige una tactica por nombre de un menu cuyos importes fija el codigo y redacta la intervencion insertando el marcador `PRICE` donde corresponde la cifra. El codigo comprueba cada respuesta antes de emitirla. El prompt format esta definido en los ficheros `backend/hagglebot/shorthand.py`, `strategy.py` y `speech.py` del repositorio.

## Capacidades

- Interpretacion de instrucciones del usuario antes de la llamada (preferencias, limites y objetivos de negociacion).
- Procesamiento de comentarios privados del usuario durante la llamada, separados del dialogo con la contraparte.
- Comprension del discurso de una persona sin agente.
- Localizacion de hechos conocidos para responder preguntas concretas sobre el objeto negociado.
- Seleccion de tactica por nombre a partir de un menu previamente valorado por codigo.
- Generacion de texto con plantilla: redaccion de la intervencion con el marcador `PRICE` en lugar del importe.
- Capacidad multilingue: limitada a ingles.
- Capacidad de vision, audio o modo de razonamiento explicito: no disponible.
- Tool calling y function calling genericos: no disponibles como capacidades del modelo; la interaccion con herramientas se resuelve mediante el protocolo acotado de tacticas y marcadores descrito.
- Razonamiento multi-paso dentro de las seis tareas definidas; no es un modelo de proposito general.

## Casos de uso

- Negociacion telefonica automatizada de segunda mano: el modelo gestiona la conversacion en tiempo real sobre una linea de voz, eligiendo tacticas y redactando frases con el marcador `PRICE` que el codigo sustituye por la cifra validada. Es adecuado porque su entrenamiento se realizo sobre voces sinteticas retransmitidas por linea telefonica simulada y transcritas por ASR, exactamente el ruido de canal del caso de uso.
- Asistente de negociacion para el usuario final: el usuario dicta su objetivo antes de la llamada y emite comentarios privados durante la conversacion; el modelo distingue ambos canales de la voz de la contraparte, lo que permite ajustar la estrategia sin intervenir en la locucion.
- Evaluacion de estrategias de regateo en investigacion: la seleccion de tactica por nombre sobre un menu de precios fijado por codigo convierte la negociacion en un problema observable y reproducible, util para comparar politicas de negociacion con las reglas escritas como linea base.
- Prototipos de agentes de voz en hardware sin GPU: con aproximadamente 1 GB de memoria y distribucion GGUF para llama.cpp, el modelo cabe en un procesador de portatil, Raspberry Pi o contenedor de bajo coste, lo que lo hace apto para demos y entornos de desarrollo sin aceleradores.
- Redaccion de intervenciones restringidas: el patron de generar texto con huecos (`PRICE`) rell enados por codigo es reutilizable en otros dominios donde el modelo no debe producir cifras, fechas o identificadores por si mismo, como presupuestos o citas.
- Integracion como componente de un pipeline de voz completo: el repositorio proporciona el proceso de descarga y configuracion (`uv sync --extra local`, `python -m hagglebot.get_model`) y la variable `LOCAL_MODEL_PATH`, de modo que el modelo se inserta como eslabon de un sistema mas amplio que orquesta reconocimiento de voz, logica de negocio y sintesis de voz.
- Evaluacion de robustez frente a asr: el modelo puede emplearse como sujeto de pruebas en tareas de comprension de voz telefonica, donde se miden tasas de acierto y de error sin solicitar aclaracion antes de cometer un fallo.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el modelo con una linea base de reglas escritas en tareas de examen propias, no en benchmarks estandar como MMLU o HumanEval.

| Prueba | Modelo | Reglas escritas |
|---|---|---|
| Examen de practica, 207 casos, aciertos | 91,3% | 54,6% |
| Examen de practica, errores sin preguntar antes | 2,4% | 24,2% |
| El mismo, transmitido por linea telefonica simulada, aciertos | 84,1% | 49,8% |
| El mismo, errores sin preguntar antes | 5,3% | 25,1% |
| Examen final, 77 casos, aciertos | 90,9% | 55,8% |
| Examen final, errores sin preguntar antes | 0 de 77 | 15 de 77 |
| Examen final para personas sin agente, 40 casos, aciertos | 82,5% | 50,0% |
| El mismo, errores sin preguntar antes | 3 de 40 | 4 de 40 |
| Frases excluidas del primer entrenamiento, 95 casos, aciertos | 80,0% | No ejecutado |

Los examenes finales se puntuaron una sola vez sobre esta version; los 77 casos tambien se puntuaron una sola vez sobre la version anterior. El autor indica que tanto los datos de entrenamiento como los examenes son propios y que cabe esperar puntuaciones inferiores con interlocutores reales. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1 GB de memoria en cuantizacion de 8 bits segun el autor; el repositorio completo ocupa 1,3 GB.
- GPU recomendadas: no se especifican; el modelo esta diseñado para ejecutarse en CPU.
- GPU de consumo: no aplica como requisito; al estar en GGUF puede cargarse en cualquier GPU con llama.cpp, pero el perfil previsto es CPU.
- Opciones de despliegue: llama.cpp (formato nativo del repositorio) y, por compatibilidad GGUF, Ollama y otros runners basados en llama.cpp. El modelo estan marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hagglebot 0.6B | 596.049.920 | No disponible | 90,9% en examen final propio de 77 casos; 84,1% en version telefonica simulada | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-0.6B (base) | 0,6B (familia Qwen3) | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Reglas escritas (linea base del autor) | No es un modelo neuronal | No aplica | 55,8% en el mismo examen final de 77 casos | No aplica | Codigo del repositorio |

No se dispone de datos comparativos frente a otros modelos de negociacion conversacional ni frente a benchmarks publicos de Qwen3-0.6B en la informacion suministrada.

## Limitaciones y advertencias

- Solo ingles y entrenado sobre compraventa de segunda mano entre dos personas; el dominio fuera de ese escenario no esta cubierto.
- Puede malinterpretar jerga y pistas indirectas; el sistema pregunta al usuario cuando la confianza cae por debajo de un umbral fijado.
- Puede describir un articulo con caracteristicas que no aparecen en el anuncio; las comprobaciones de Hagglebot bloquean las categorias conocidas, pero no todas.
- El autor advierte de que no debe usarse para regatear sin las validaciones de codigo: el modelo no fija precios ni verifica hechos por si mismo.
- Riesgo de alucinacion en la descripcion del objeto negociado, mitigado parcialmente por validaciones externas.
- No es un modelo de chat general; su uso fuera de las seis tareas previstas no esta soportado.
- El autor señala las pistas indirectas (por ejemplo, "mi vecino tiene una plataforma que nunca usa") como el area mas debil.
- Las puntuaciones publicadas proceden de examenes escritos por el propio autor y con interlocutores sinteticos; cabe esperar un rendimiento inferior con llamantes reales.
- Sin restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0 heredada del modelo base, que exige conservar avisos de licencia y atribucion.
- Contexto maximo no documentado en la informacion disponible, lo que impide garantizar margen en conversaciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LutarianBlackBeard/hagglebot-0.6b
- Repositorio del proyecto (rama `hagglebot/model`): https://github.com/RatChakraborty/TwilioVoiceAIHackathonProject/tree/hagglebot/model
- Repositorio del proyecto (raiz): https://github.com/RatChakraborty/TwilioVoiceAIHackathonProject
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Fichero GGUF referenciado, SHA-256 `hagglebot-0.6b-q8.gguf`: aaf579910335f67b8909d7bcaa309c305655a79f6fb0c1e932d17b76333d9f49
