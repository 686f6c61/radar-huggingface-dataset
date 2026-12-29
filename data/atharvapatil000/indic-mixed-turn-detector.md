# atharvapatil000/indic-mixed-turn-detector

## Resumen

indic-mixed-turn-detector es un modelo de clasificacion de texto (deteccion de fin de turno, end-of-turn) disenado para agentes de voz que atienden llamadas en seis idiomas indios (hindi, marathi, gujarati, bengali, tamil y telugu) y en ingles, incluyendo sus variantes romanizadas y mezcladas con ingles (code-mixing). Lo desarrolla el usuario atharvapatil000 y se publica bajo licencia MIT, con arquitectura derivada de mmBERT-small de jhu-clsp y destilacion de conocimiento a partir de un modelo profesor Gemma 4 E2B ajustado para la tarea.

El problema que resuelve es concreto: los bots de voz tradicionales usan el silencio como senal de que el interlocutor ha terminado de hablar, pero en hindi, marathi, gujarati, bengali, tamil y telugu el verbo principal aparece al final de la frase, de modo que una pausa antes del verbo puede confundirse con el final del turno. El modelo recibe la transcripcion del llamante y la ultima pregunta del bot, y decide si el llamante ha terminado (responder) o sigue hablando (esperar).

Es relevante en 2026 porque cubre 13 etiquetas idioma-guion (seis idiomas en script indico, seis en latin/romanizado o mezcla con ingles, y ingles puro) con una AUC media declarada del 97,4 % y una latencia inferior a 7 ms en CPU, lo que permite integrarlo en pipelines de voice agents en tiempo real sin depender de GPU. Se distribuye en formato ONNX, con variantes int8 (438 MB) y fp32 (564 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de jhu-clsp/mmBERT-small (modelo estudiante destilado) |
| Parametros totales | No disponible (el modelo base mmBERT-small no detalla cifra en la informacion proporcionada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (declarado como modelo de clasificacion de turno, sin ventana indicada en la informacion) |
| Tipos de cuantizacion | int8 y fp32 (dos variantes ONNX publicadas) |
| Idiomas soportados | hi, mr, gu, bn, ta, te, en (13 etiquetas idioma-guion: los seis idiomas en script indico, los seis en script latin/romanizado o mezcla con ingles, y ingles) |
| Licencia | MIT (profesor: Apache 2.0) |
| Formato de pesos | ONNX (int8 y fp32) |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto basado en mmBERT-small (jhu-clsp) como estudiante, entrenado mediante destilacion de conocimiento a partir de Gemma 4 E2B como profesor, que fue ajustado especificamente para deteccion de fin de turno. La tarea se formula como clasificacion binaria (fin de turno / continuacion) sobre dos entradas: la transcripcion del llamante y la ultima pregunta emitida por el bot. El diseno es "script-aware", es decir, distingue explicitamente entre texto en script indico y texto con caracteres latin (romanizado o mezcla con ingles) asignando una etiqueta de idioma-guion por turno.

Los datos de entrenamiento no se detallan en la informacion proporcionada: no hay numero de tokens, composicion del dataset, ni si se aplico RLHF o DPO. El desarrollo se orienta a code-mixing conversacional, donde varias palabras de una misma frase en indico pueden aparecer en caracteres latin o en ingles manteniendo el resto en script indico. No se han documentado en la model card innovaciones como decodificacion especulativa ni attention linear, dado que el modelo es de clasificacion y no generativo.

## Capacidades

- Deteccion de fin de turno (end-of-turn) en conversaciones de voz: clasifica si el llamante ha terminado de hablar o solo ha hecho una pausa.
- Soporte de 13 etiquetas idioma-guion: `hi`, `mr`, `gu`, `bn`, `ta`, `te` (script indico); `hi-Latn`, `mr-Latn`, `gu-Latn`, `bn-Latn`, `ta-Latn`, `te-Latn` (romanizado o mezcla con ingles); y `en`.
- Manejo de code-mixing intra-frase: la misma oracion puede mezclar palabras en script indico con palabras en ingles ("time", "appointment", "please") o estar completamente romanizada.
- Manejo de alternancia de idioma entre frases: una frase en indico seguida de otra en ingles (o viceversa) se clasifica segun el final de la ultima frase.
- Sensibilidad al orden sintactico: reconoce cuando falta el verbo final (por ejemplo "चाहिए", "हवी आहे", "જોઈએ છે", "চাই", "வேணும்", "కావాలి") y mantiene el turno abierto hasta que llega.
- Inferencia en CPU con latencia baja (3,5 ms int8 / 6,2 ms fp32 mediana).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente telefonica automatizada en India: el bot puede decidir por turno si el llamante ha completado su frase (por ejemplo una pregunta de horarios o cita) en hindi, marathi, gujarati, bengali, tamil, telugu o ingles, con mezcla de palabras en ingles, reduciendo interrupciones y respuestas prematuras.
- Reserva de citas y turnos con fines de salud o servicio tecnico: el modelo espera a que llegue el verbo final ("necesito una cita", "quiero reservar"), evitando respuestas del bot cuando el llamante aun no ha completado su peticion.
- Gestion de cancelaciones y reembolsos en centros de llamadas: con frases mixtas como "मुझे ticket cancel करना है. I will not be travelling tomorrow because…", el modelo distingue la continuacion (wait) del final del turno (reply) gracias a su trato de la alternancia de idioma entre frases.
- Triaje inicial de llamadas de urgencia o soporte: al ser un modelo de pocos milisegundos y ejecutable en CPU, puede desplegarse como primer componente en cascadas de ASR + turn detection + LLM sin consumo de GPU, permitiendo latencias de extremo a extremo compatibles con telefonica en tiempo real.
- Moderacion de turnos en IVR multiidioma: la deteccion script-aware permite enrutar de forma fiable al agente o idioma adecuado segun la etiqueta idioma-guion emitida sobre el turno del llamante.
- Integracion en agents de voz open source (por ejemplo pipelines tipo Pipecat, LiveKit Agents o similares): el ONNX int8 se puede ejecutar en la misma maquina del orquestador para decidir cuando liberar el turno al LLM y al TTS sin depender de colas de GPU.
- Comprension de contextos de pago o verificacion de identidad por telefono: cuando el llamante dicta numeros y se detiene a recordarlos, el modelo evita cortar la locucion a mitad de la lectura porque detecta que aun falta completar la estructura gramatical.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| End-of-turn detection | Held-out conversation turns, 13 language-script tags (custom) | Mean AUC across 13 tags | 0,974 | No |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones oficiales con modelos de deteccion de turno alternativos.

## Requisitos de hardware

- VRAM estimada: 438 MB para la variante int8 en CPU; 564 MB para fp32; no se detalla requisito de VRAM minima (puede ejecutarse sin GPU).
- GPU recomendadas: no aplica de forma especifica; el modelo esta pensado para CPU y entra en cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090, A100, H100) si se quisiera acelerar con CUDA/ONNX Runtime, pero no hay datos de throughput en GPU en la informacion proporcionada.
- Cabe en GPU consumer: si; el modelo int8 ocupa 438 MB, muy por debajo de la capacidad de cualquier GPU consumer actual.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) como libreria declarada; posible conversion a los formatos propios de frameworks adicionales no documentados en la model card.
- Latencia: 3,5 ms (int8) y 6,2 ms (fp32), mediana en CPU. No se proporciona throughput (turnos por segundo) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indic-mixed-turn-detector | No disponible (basado en mmBERT-small) | No disponible | AUC media 0,974 declarada por el autor en 13 etiquetas idioma-guion | MIT | Hugging Face (atharvapatil000) |
| Modelos de deteccion de turno basados en silencio (heuristica) | No aplica | No aplica | No comparable con metrica AUC documentada | No aplica | Generico en frameworks de voice agents |
| Otros clasificadores multilingues basados en mmBERT-small | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos oficiales de modelos comparables de deteccion de fin de turno para code-mixing indico en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card, pero el modelo esta entrenado para seis idiomas indios y su variante romanizada; su comportamiento en otros idiomas o dialectos no esta avalado.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero si puede producir falsos positivos o negativos en la clasificacion de fin de turno, especialmente en transcripciones ruidosas de ASR.
- Limitaciones de contexto: la longitud de contexto no esta declarada; el modelo procesa la transcripcion del llamante y la ultima pregunta del bot, pero no se especifica el limite maximo de entrada.
- Dependencia de la calidad de la transcripcion: los errores de ASR pueden alterar la etiqueta idioma-guion esperada y degradar la deteccion.
- Restricciones de licencia: MIT es permisiva para uso comercial; el profesor (Gemma 4 E2B) es Apache 2.0, sin restricciones adicionales conocidas.
- Caveat de produccion: la AUC de 0,974 es un resultado declarado por el autor y no verificado; conviene validar sobre trafico propio antes de desplegar.
- No aplica a tareas distintas de la deteccion de fin de turno ni a idiomas fuera de los siete listados.

## Enlaces

- Hugging Face: https://huggingface.co/atharvapatil000/indic-mixed-turn-detector
- Modelo base: jhu-clsp/mmBERT-small (referenciado en la model card; enlace directo no proporcionado en la informacion disponible)
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales; el unico resultado devuelto fue una pagina de inicio de sesion de Pinterest sin relacion con el modelo.
