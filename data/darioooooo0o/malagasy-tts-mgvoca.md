# darioooooo0o/malagasy-tts-mgvoca

## Resumen

mg-voca es un modelo de síntesis de voz (text-to-speech) para malgache, publicado por el desarrollador independiente darioooooo0o. Su propuesta central es el tamaño: un artefacto ONNX de 21 MB que genera voz a 24 kHz con dos timbres (femenino y masculino) y que funciona en CPU, sin GPU ni PyTorch, lo que lo hace apto para telefonos y pestañas de navegador. Forma pareja con un modelo de reconocimiento de voz del mismo autor (malagasy-stt-300m), de modo que una aplicacion pueda escuchar una orden y responder en voz alta de forma totalmente offline.

La relevancia es de nicho pero clara: el malgache es una lengua con muy poca cobertura en el ecosistema TTS, y disponer de un modelo Apache 2.0, ligero y ejecutable en dispositivo reduce la barrera para aplicaciones de accesibilidad, navegacion o atencion al cliente en Madagascar. El autor es explicito sobre el estado del proyecto: primera version, con limites documentados y sin revision por parte de hablantes nativos.

La model card no detalla la arquitectura interna (no indica si es un transformer, un modelo acustico con vocoder neuronal o una variante de VITS), ni el numero de parametros, ni el volumen de datos de entrenamiento. Solo se documentan el tamano del fichero, la frecuencia de muestreo, el front-end de texto y un conjunto de mediciones objetivas y subjetivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS exportado a ONNX; no se especifica la familia) |
| Parametros totales | no disponible (el artefacto ONNX ocupa 21 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; una llamada sintetiza una frase de hasta unas 500 letras |
| Tipos de cuantizacion | no disponible (se distribuye un unico fichero ONNX, `mgvoca.onnx`) |
| Idiomas soportados | malgache (mg) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime; el autor menciona que existe un modelo PyTorch equivalente) |
| Frecuencia de muestreo de salida | 24 kHz |
| Voces | dos: femenina (F) y masculina (M) |
| Dependencias de inferencia | onnxruntime, numpy, soundfile, huggingface_hub |
| Front-end de texto | `mg_text.py` (Python sin dependencias); equivalentes en Kotlin y Swift en el SDK de la app |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo: no se indica si se trata de un transformer autoregresivo, un modelo acustico no autoregresivo con vocoder, ni que tipo de decodificador emplea. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del corpus, el origen de las grabaciones ni si hubo etapas de ajuste fino o preferencia. El autor solo confirma que existe una version PyTorch cuyas salidas coinciden con el ONNX "dentro del ruido de coma flotante", lo que sugiere una exportacion directa sin destilacion ni cuantizacion adicional.

El componente mejor documentado es el front-end de texto (`mg_text.py`), que normaliza numeros, fechas, horas, importes en ariary, numeros de telefono, abreviaturas y marcas de acentuacion. Esta implementado en Python puro y replicado en Kotlin y Swift dentro del SDK de aplicacion, lo que indica que el autor ha priorizado la portabilidad del preprocesado tanto como la del modelo. La innovacion tecnica destacable no es algorítmica sino de empaquetado: un TTS de 21 MB que corre en CPU con latencia de decenas de milisegundos.

## Capacidades

- Sintesis de voz en malgache a 24 kHz con dos timbres seleccionables (femenino y masculino).
- Normalizacion de texto en malgache: numeros, fechas, horas, cantidades en ariary, telefonos y abreviaturas.
- Tratamiento de prestamos del frances por reglas de reescritura (por ejemplo, "credit" se convierte en "kredy" y "parametres" en "parametra"), con resultados de pronunciacion no verificados.
- Inferencia en CPU pura mediante ONNX Runtime, sin necesidad de GPU ni de PyTorch.
- Ejecucion en dispositivo: telefono Android (integracion con la app de ejemplo del modelo STT) y navegador.
- Integracion con reconocimiento de voz del mismo autor para construir un bucle escuchar-hablar completamente offline.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo de sintesis.

## Casos de uso

- Asistentes de voz offline en Android: el modelo se coloca en `assets/mgvoca.onnx` de la app de ejemplo del STT y permite responder en voz alta a comandos hablados sin conexion, con latencia mediana de 146 ms por frase.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de mensajes, saldos o notificaciones en malgache dentro de una aplicacion movil, aprovechando que el modelo cabe en el almacenamiento de un telefono de gama baja.
- Atencion al cliente telefónica automatizada: respuestas cortas pregrabadas o generadas al vuelo para menus IVR en malgache, con la ventaja de que el coste por inferencia en CPU es minimo.
- Anuncios de saldo y transacciones en servicios financieros: el front-end convierte correctamente importes en ariary (por ejemplo, "Ny volanao dia 2500 Ar") en habla, lo que encaja con notificaciones bancarias o de telefonia movil.
- Navegacion y avisos en vehiculo o transporte: frases cortas de instruccion generadas en tiempo real en un dispositivo empotrado sin GPU.
- Educacion y aprendizaje de idiomas: generacion de pares de audio para vocabulario y frases de ejemplo en malgache, con dos voces para practicar la discriminacion auditiva.
- Prototipado web: al ser un ONNX pequeno, puede cargarse en una pestaña de navegador para demos de TTS en malgache sin infraestructura de servidor.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card son los siguientes.

| Metrica | Voz F | Voz M | Referencia (grabaciones reales) | Condiciones |
|---|---|---|---|---|
| Tasa de error de caracteres con reconocedor independiente | 6,1 % | 7,8 % | 7,9 % / 10,7 % | 28 frases reservadas por voz, con numeros, fechas e importes en ariary |
| Naturalidad (escala 1-5) | 3,5 | 3,5 | 4,83 | Escucha ciega, 10 clips sinteticos frente a 6 reales, un unico evaluador |
| Latencia mediana por frase | 146 ms | 146 ms | no aplica | ONNX Runtime, CPU, 2 hilos; percentil 95 de 247 ms |
| Velocidad relativa | ~105x tiempo real | ~105x tiempo real | no aplica | Misma configuracion |
| Fidelidad ONNX frente a PyTorch | coincidencia dentro del ruido de coma flotante | idem | no aplica | Mismas frases en ambos motores |

No se han publicado resultados de benchmarks estandar de TTS (MOS con multiples evaluadores, WER sobre corpus completo, comparaciones con otros sistemas) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU. El fichero ONNX ocupa 21 MB en disco y su huella en memoria es del orden de decenas de MB.
- GPU recomendadas: ninguna necesaria. El modelo esta disenado para CPU y el autor no reporta cifras en GPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada; el caso objetivo es telefono movil y navegador.
- CPU: el benchmark usa 2 hilos, con latencia mediana de 146 ms por frase y percentil 95 de 247 ms.
- Opciones de despliegue: ONNX Runtime (Python), integracion nativa en Android mediante el SDK del autor, y carga en navegador por ser un artefacto ONNX pequeno. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput estimado: aproximadamente 105 veces mas rapido que tiempo real en las condiciones medidas (2 hilos de CPU).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos TTS comparables para malgache en la documentacion proporcionada. Los sistemas TTS multilingues habituales no cubren esta lengua o no publican datos de calidad especificos, y la model card no incluye comparaciones con alternativas. Por tanto, la comparativa se limita a los datos internos del propio autor (voz sintetica frente a grabaciones reales) recogidos en la seccion de benchmarks.

## Limitaciones y advertencias

- Ningun hablante nativo de malgache ha revisado la pronunciacion, las frases de la app de demostracion ni los prestamos del frances, segun advierte el propio autor.
- La evaluacion de naturalidad (3,5 sobre 5) proviene de un unico evaluador, por lo que es una impresion y no un resultado estadisticamente solido.
- Los prestamos del frances se reescriben por reglas y pueden sonar incorrectos: "credit" se pronuncia "kredy", "parametres" como "parametra", "wifi" como "waify", "code" como "kaody" y "mode" como "moda". El autor probo alternativas con evaluadores automaticos sin mejora clara.
- Algunos nombres propios no estan resueltos por el front-end de texto.
- Una llamada sintetiza una sola frase de hasta aproximadamente 500 letras; los textos mas largos deben dividirse manualmente en puntos.
- El modelo solo cubre malgache; no es multilingue y no admite otros idiomas de entrada.
- Es un modelo puramente generativo de audio: no razona, no usa herramientas y no procesa texto mas alla de la normalizacion descrita.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor recomienda leer la seccion de limitaciones antes de usarlo en produccion.
- Al ser una primera version con descargas muy bajas (0 en el momento de la consulta), no hay evidencia de uso en produccion ni comunidad que haya reportado fallos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darioooooo0o/malagasy-tts-mgvoca
- Modelo de reconocimiento de voz complementario: https://huggingface.co/darioooooo0o/malagasy-stt-300m
- Ejemplo de audio, voz femenina: https://huggingface.co/darioooooo0o/malagasy-tts-mgvoca/resolve/main/audio/01_F.wav
- Ejemplo de audio, voz masculina: https://huggingface.co/darioooooo0o/malagasy-tts-mgvoca/resolve/main/audio/01_M.wav
- Script de inicio rapido incluido en el repo: `mg-tts/examples/quickstart_tts.py`
- Front-end de texto incluido en el repo: `mg_text.py`
