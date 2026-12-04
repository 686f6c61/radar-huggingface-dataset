# 2008-horse/horse-british-english

## Resumen

Horse British English (en-GB) 1.1 es un modelo especializado en conversión de grafemas a fonemas (grapheme-to-phoneme, G2P) para inglés británico, concretamente para el acento estándar del sur de Inglaterra (Standard Southern British English, próximo a Received Pronunciation). Lo desarrolla 2008-horse y se distribuye como dos grafos ONNX más un fichero de vocabulario, sin código ni dependencias adicionales. Su función es recibir una palabra en inglés escrita con letras y devolver su transcripción fonética en IPA, con marcas de acento léxico.

El modelo resuelve un problema acotado pero recurrente en pipelines de síntesis de voz (TTS), diccionarios de pronunciación y herramientas de aprendizaje de idiomas: obtener la pronunciación británica de una palabra sin depender de un diccionario cerrado ni de un servicio en línea. Al ejecutarse en local mediante ONNX Runtime, es adecuado para entornos sin conectividad o con requisitos de privacidad.

Se trata de un modelo encoder-decoder pequeño (el paquete completo ocupa 5,1 MiB) con una ventana de entrada de hasta 32 caracteres por palabra y un máximo de 64 pasos de decodificación. No es un modelo de lenguaje: no genera texto libre ni mantiene conversación, sino que emite secuencias de símbolos fonéticos. La licencia es propietaria (horse-models-community-license-v2.0), gratuita para uso no comercial y sujeta a licencia para uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder seq2seq sobre ONNX (encoder.onnx + decoder-step.onnx) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de hasta 32 caracteres por palabra, hasta 64 pasos de decodificación |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (inglés británico, en-GB) |
| Licencia | horse-models-community-license-v2.0 (gratuita para uso no comercial; uso comercial requiere licencia) |
| Formato de pesos | ONNX (encoder.onnx, decoder-step.onnx) + vocab.json |
| Tamano del paquete | 5,1 MiB |
| Entrada | Una palabra en letras a-z con apóstrofos internos, máximo 32 caracteres |
| Salida | Símbolos IPA con dígito de acento (0, 1, 2) por vocal |
| Runtime probado | onnxruntime-node 1.19.2 (CPU) sobre Node.js 22 |

## Arquitectura y entrenamiento

La información disponible describe dos grafos ONNX: un encoder que procesa la secuencia de letras de entrada y un decoder que genera un símbolo fonético por paso de forma autorregresiva, realimentando la predicción anterior. El decoder mantiene estado (h, c, states, keys, mask), lo que sugiere un mecanismo de atención sobre la codificación de la entrada. La decodificación es greedy: se elige el símbolo con mayor puntuación, excluyendo `<pad>` y `<bos>`, con desempate por id más bajo, y se detiene al emitir `<eos>` o tras 64 pasos.

No se han publicado en la información disponible detalles sobre el número de parámetros, el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de alineación o ajuste fino (RLHF, DPO u otras). El vocabulario (vocab.json) define los símbolos fonéticos, los ids especiales y las reglas de generación. La innovación destacable es la de empaquetar el sistema como artefactos ONNX puros sin código, de modo que cualquier runtime compatible pueda ejecutarlo con un bucle de decodificación mínimo.

## Capacidades

- Conversión de grafemas a fonemas para inglés británico: dada una palabra escrita, devuelve su transcripción en IPA.
- Marcado de acento léxico: cada vocal de salida lleva un dígito (0 sin marca, 1 acento primario ˈ, 2 acento secundario ˌ) que el consumidor convierte en el símbolo IPA correspondiente.
- Normalización de entrada: convierte mayúsculas a minúsculas y apóstrofos tipográficos a apóstrofos ASCII.
- Rechazo controlado de entradas fuera de reglas: palabras con dígitos, guiones, espacios, cadena vacía o longitud superior a 32 caracteres devuelven ausencia de resultado.
- Ejecución totalmente offline: no requiere servidor ni conexión de red.
- Sin tool calling, sin capacidades de agente, sin visión ni audio, sin generación de texto libre.
- Una única predicción por grafía, sin contexto: los homógrafos (por ejemplo, "record") reciben una sola lectura.

## Casos de uso

- Síntesis de voz (TTS) con acento británico: el modelo proporciona la secuencia de fonemas IPA que un sintetizador necesita para pronunciar cada palabra, sustituyendo o complementando un diccionario de pronunciación cerrado y cubriendo palabras fuera de léxico.
- Diccionarios y herramientas de aprendizaje de inglés: generación automática de transcripciones fonéticas británicas para fichas de vocabulario, con marcas de acento que ayudan al estudiante a colocar el estrés.
- Preprocesado en pipelines de ASR o evaluación de pronunciación: alinear la forma escrita esperada con su forma fonética canónica en en-GB para comparar con la producción del hablante.
- Aplicaciones móviles o de escritorio offline: al ocupar 5,1 MiB y ejecutarse en CPU con ONNX Runtime, puede embeberse en apps sin conectividad ni backend.
- Procesamiento por lotes de léxicos: enriquecer listas de palabras generales con su IPA británica de forma determinista y local, sin límites de cuota de API.
- Sistemas con requisitos de privacidad: al no enviar datos a un servidor, es apto para entornos donde el texto de entrada no puede salir de la máquina.
- Herramientas de accesibilidad: generación de guías de pronunciación para lectores de pantalla o materiales educativos con acento británico coherente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el ejemplo de referencia, ejecutado tal cual, produce la salida mostrada y que se probó con 2.156 entradas adicionales (palabras de una lista general de inglés, palabras con mayúsculas y apóstrofos, y entradas que deben rechazarse), pero no se incluyen métricas agregadas de precisión, recall ni comparación con otros sistemas.

## Requisitos de hardware

- VRAM: no aplica; el paquete pesa 5,1 MiB y está diseñado para ejecución en CPU mediante ONNX Runtime.
- GPU: no se requieren; el runtime probado es onnxruntime-node 1.19.2 en CPU. Cualquier GPU es innecesaria para este tamaño.
- Cabe en cualquier equipo de consumo: un portátil o un dispositivo móvil con Node.js 22 y ONNX Runtime es suficiente.
- Opciones de despliegue: onnxruntime-node (probado), y en general cualquier runtime ONNX compatible (onnxruntime para Python, C++, Java, etc.) implementando el bucle de decodificación descrito.
- Latencia y throughput: no disponibles de forma agregada; por la naturaleza del modelo (hasta 64 pasos autorregresivos por palabra) la latencia esperada es de milisegundos por palabra en CPU, aunque no se publican cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas / acento | Formato | Licencia | Contexto / entrada |
|---|---|---|---|---|---|
| Horse British English (en-GB) 1.1 | G2P encoder-decoder | en-GB | ONNX | Propietaria, no comercial gratuita | 32 caracteres por palabra |
| Horse American English (en-US) | G2P encoder-decoder | en-US | ONNX | Propietaria (misma familia) | no disponible |
| CMUdict / sistemas basados en diccionario | Léxico estático | en-US (principalmente) | Texto | Dominio público / variable | Limitado al léxico incluido |
| eSpeak NG (G2P por reglas) | Reglas fonológicas | Múltiples, incluido en-GB | Código + datos | GPL | Sin límite práctico por palabra |

La comparación con alternativas de la misma categoría (otros G2P basados en redes neuronales) no está disponible en la información proporcionada. Frente a un diccionario estático, la ventaja es la cobertura de palabras fuera de léxico; frente a sistemas por reglas, la ventaja es la inferencia aprendida, a costa de una licencia restrictiva para uso comercial.

## Limitaciones y advertencias

- Alcance estrictamente limitado: solo procesa una palabra por invocación, con letras a-z y apóstrofos internos, máximo 32 caracteres; no maneja frases, números, guiones ni espacios.
- Una sola lectura por grafía: los homógrafos con pronunciaciones distintas según la categoría gramatical (por ejemplo, "record") reciben una única transcripción, sin desambiguación contextual.
- Sin mecanismo de corrección: la salida es exactamente lo que el modelo escribe; no se consulta, corrige ni repara.
- Riesgo de error en palabras poco frecuentes, nombres propios o extranjerismos, no cuantificado en la información disponible.
- Sesgo de acento: representa el inglés británico estándar del sur de Inglaterra; no cubre otros acentos regionales británicos.
- Licencia: gratuita solo para uso no comercial; el uso comercial requiere licencia expresa según horse-models-community-license-v2.0.
- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta conversación; usarlo fuera de la tarea G2P no es válido.
- Dependencia de un runtime externo y de un bucle de decodificación propio, que no forman parte de la descarga y deben implementarse correctamente.
- Fecha de creación y actualización del repositorio (2026) y ausencia de descargas o likes: ecosistema y validación comunitaria aún inexistentes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2008-horse/horse-british-english
- Página del modelo: https://2008-horse.com/models/horse-british-english/
- Documentación: https://2008-horse.com/models/horse-british-english/docs/
- Guía de inicio rápido: https://2008-horse.com/models/horse-british-english/docs/quickstart/
- Página de la familia Horse English (incluye en-US): https://2008-horse.com/models/horse-english/
- Licencia: fichero LICENSE incluido en el repositorio
