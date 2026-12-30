# adimyth/indic-smart-turn

## Resumen

Indic Smart Turn es un clasificador de audio para deteccion de fin de turno (end-of-turn) en agentes de voz. Lo desarrolla el autor independiente adimyth y cubre ingles junto con once idiomas indios: hindi, marati, bengali, tamil, telugu, kannada, malayalam, guyaratí, punyabí, odia y asames. Su funcion es decidir, a partir unicamente del audio, si el usuario ha terminado de hablar o si solo ha hecho una pausa a mitad de frase, algo critico para evitar que un agente de voz interrumpa al hablante.

El modelo se construye a partir de los pesos de openai/whisper-base siguiendo la receta Pipecat Smart Turn v3, y se distribuye en formato ONNX con variantes tiny y base, cada una en int8 y fp32. Su atractivo principal es la eficiencia: el archivo base int8 corre en un solo nucleo de CPU (unos 45 ms en un MacBook y unos 120 ms en un nucleo x86 de servidor) con una ventana de 8 segundos de audio a 16 kHz, lo que permite integrarlo en pipelines de voz en tiempo real sin GPU dedicada.

Es relevante ahora porque la mayoria de los detectores de fin de turno estan entrenados solo para ingles, mientras que los agentes conversacionales desplegados en India necesitan baja latencia en idiomas como hindi o tamil. El proyecto publica datos de entrenamiento y resultados en el banco eot-bench de LiveKit, e incluye integracion directa con Pipecat mediante `LocalSmartTurnAnalyzerV3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador tipo Whisper (openai/whisper-base y whisper-tiny) con cabeza de clasificacion binaria, exportado a ONNX |
| Parametros totales | no disponible (el repo ocupa 0,3 GB con cuatro archivos ONNX) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 8 s a 16 kHz (espectrograma log-mel de 80 x 800) |
| Tipos de cuantizacion | int8 y fp32 |
| Idiomas soportados | en, hi, mr, bn, ta, te, kn, ml, gu, pa, or, as |
| Licencia | bsd-2-clause |
| Formato de pesos | ONNX (indic-smart-turn-base-int8.onnx, indic-smart-turn-base-fp32.onnx, indic-smart-turn-tiny-int8.onnx, indic-smart-turn-tiny-fp32.onnx) |

## Arquitectura y entrenamiento

El modelo parte de los pesos de openai/whisper-base (y de whisper-tiny para las variantes tiny) y se reentrena con la receta de Pipecat Smart Turn v3 para producir una probabilidad de turno completo a partir de los ultimos 8 segundos de audio, representados como un espectrograma log-mel de 80 bandas por 800 fotogramas. La salida es una probabilidad escalar que se compara con un umbral (por defecto 0,5; 0,32 recomendado para tamil). Todos los archivos comparten el mismo contrato de entrada y salida que Smart Turn v3, lo que facilita el cambio de modelo en un pipeline existente.

Los datos de entrenamiento incluyen conversaciones telefonicas reales en hindi e indio de IndicVoices, el conjunto TamilEOT, los datos de Pipecat (pipecat-ai/smart-turn-data-v3.2-train) y un conjunto propio, adimyth/indic-smart-turn-data. La version base incorpora ademas llamadas bancarias en ingles con roles interpretados de HarperValleyBank. No se usaron grabaciones de eot-bench para entrenar, aunque si se evaluaron unos 27 variantes del modelo durante el desarrollo, por lo que se recomienda esperar resultados algo inferiores en datos nuevos.

## Capacidades

- Clasificacion binaria de fin de turno: devuelve la probabilidad de que el turno del usuario haya terminado.
- Funciona solo con audio: no requiere transcripcion ni reconocimiento de voz previo.
- Soporte de doce idiomas: ingles y once idiomas indios.
- Pensado para agentes de voz: comparte el contrato de entrada (8 s, 16 kHz, 80 x 800 log-mel) y la salida de Smart Turn v3.
- Integracion directa con Pipecat mediante `LocalSmartTurnAnalyzerV3(const smart_turn_model_path=...)`.
- Inferencia en CPU: el int8 base necesita un nucleo a batch 1.
- Variantes tiny y base, cada una en int8 (CPU) y fp32 (Apple Silicon y GPU).

## Casos de uso

- Atencion al cliente en India: el modelo decide en cada pausa si el cliente ha terminado de hablar en hindi, marati o tamil, evitando interrupciones y bajando la latencia percibida en el agente.
- Call centers telefonizados: usa IndicVoices, que contiene conversaciones telefonicas reales, como base de entrenamiento, asi que es adecuado para audio de telefono con ruido de linea.
- Integracion en Pipecat: cualquier pipeline que use Smart Turn v3 puede sustituir el detector por defecto cambiando la ruta del modelo en una linea.
- Despliegue en servidores x86 sin GPU: el archivo base int8 ronda los 120 ms por llamada en un nucleo, lo que permite escalar por hilos sin acelerador.
- Evaluacion y comparacion de agentes de voz: el modelo puede servir como componente en pruebas de interrupcion con el banco eot-bench de LiveKit, donde el pensamiento repetido cada 100 ms mientras el usuario permanece en silencio reduce las interrupciones.
- Aplicaciones de toma de notas o dictado: marcar automaticamente finales de intervencion en subtitulado o grabaciones de reunion en ingles e idiomas indios.
- Investigacion multilingue en tarea de end-of-turn: el repo de datos adimyth/indic-smart-turn-data permite reproducir y extender el entrenamiento a otros idiomas.

## Benchmarks y rendimiento

Resultados en LiveKit eot-bench (interrupciones por cada 100 pausas a mitad de frase con una demora media de 300 ms; menor es mejor), usando la variante base fp32:

| Estrategia de consulta | Ingles | Hindi |
|---|---:|---:|
| Preguntar a 0,2 s y repetir cada 0,1 s mientras sigue el silencio | 27,0 | 15,9 |
| Preguntar una sola vez a 0,2 s de la pausa | 31,6 | 20,5 |
| Version anterior, repetida cada 0,1 s | 35,8 | 27,4 |

Precision en el conjunto de prueba publico (umbral 0,5, clips disjuntos por hablante): la variante base int8 promedia 87,0% frente al 87,6% de la version base anterior en los doce idiomas. Las mayores caidas frente a la release previa son tamil (-5,2 puntos), kannada (-2,9) y bengali (-1,0). En tamil, con umbral 0,32, la precision sube de aproximadamente 81% a 84% en los clips de prueba. Las comparativas detalladas frente a Smart Turn v3.2 se publican en forma de graficas (tiny int8, base int8, tiny fp32 y base fp32).

## Requisitos de hardware

- Inferencia en CPU: el archivo base int8 necesita un nucleo (intra_op_num_threads=1) a batch 1, con unos 45 ms en un MacBook y unos 120 ms en un nucleo x86 de servidor.
- Variante tiny int8: menor huella, misma arquitectura de entrada que Smart Turn v3.2; para CPU de baja capacidad.
- Apple Silicon y GPU: usar los archivos fp32 (el int8 depende ligeramente de la arquitectura de CPU).
- Despliegue: ONNX Runtime (CPUExecutionProvider); integracion con Pipecat (`LocalSmartTurnAnalyzerV3`). Otros entornos como vLLM, llama.cpp o TGI no aplican a este clasificador.
- Carpetas de despliegue: el repo completo ocupa 0,3 GB con los cuatro archivos ONNX; cada archivo individual pesa menos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Indic Smart Turn (base) | base de whisper-base (cifra exacta no disponible) | 8 s | en + 11 idiomas indios | BSD-2-Clause | ONNX, CPU/GPU, Pipecat |
| Smart Turn v3.2 (Pipecat) | whisper-tiny | no disponible | centrado en ingles | no disponible en esta fuente | ONNX, Pipecat, llama.cpp |
| Modelos eot-bench de referencia | no disponible | no disponible | principalmente ingles | no disponible | banco de LiveKit |

## Limitaciones y advertencias

- Ventana rigida de 8 s: el audio anterior se recorta; pausas muy largas o turnos con contextos extensos no se representan.
- El modelo solo devuelve una probabilidad de turno completo; no transcribe ni comprende el contenido, de modo que no detecta confusion semantica.
- En tamil la precision cae respecto a la release anterior; se recomienda ajustar el umbral a 0,32.
- Resultados de int8 ligeramente dependientes de la arquitectura de CPU; los fp32 son estables entre maquinas.
- eot-bench se uso solo para evaluar, pero unos 27 variantes se puntuaron sobre el, con lo que las cifras en datos nuevos seran algo peores.
- Licencia BSD-2-Clause: permisiva e incluye uso comercial, con obligaciones de mantener la nota de copyright y la clausula BSD.
- Riesgo de alucinacion no aplica (es un clasificador), pero si existe riesgo de clasificaciones erroneas con ruido ambiental o acentos no representados en los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adimyth/indic-smart-turn
- Datos de entrenamiento: https://huggingface.co/datasets/adimyth/indic-smart-turn-data
- Receta Smart Turn v3: https://github.com/pipecat-ai/smart-turn
- Banco eot-bench: https://github.com/livekit/eot-bench
- Post de publicacion: https://adimyth.in/essays/building-indic-smart-turn
- Video de prueba de pausas: https://huggingface.co/adimyth/indic-smart-turn/resolve/main/pause-test.mp4
- Modelo base: https://huggingface.co/openai/whisper-base
