# erkint/zerre-tts

## Resumen

zerre-tts es un modelo de sintesis de voz (text-to-speech) para turco, entrenado desde cero por el desarrollador independiente erkint. Se distribuye en formato ONNX y su variante cuantizada a int8 ocupa 8,5 MB, lo que permite ejecutarlo directamente en el navegador mediante WebAssembly sin servidor, API ni GPU. El modelo cuenta con 4,5 millones de parametros y dos voces fijas (SES-A y SES-B) muestreadas a 24 kHz.

El modelo resuelve un problema muy concreto: la sintesis de voz en turco con un coste de despliegue minimo y una licencia permisiva (Apache-2.0) que habilita el uso comercial. Frente a alternativas como Piper `tr_TR-dfki` (63 MB, licencia no comercial) o Meta MMS-TTS (145 MB, CC BY-NC), zerre-tts ofrece un tamano entre 7 y 17 veces menor con una tasa de error de palabra (WER) inferior en las mediciones publicadas por el autor.

La arquitectura deriva de tiny-voca (Apache-2.0) y el entrenamiento se realizo sobre 11,93 horas de audio de audiolibros en turco con licencia abierta, en 65.000 pasos sobre una unica GPU L4 durante aproximadamente 6,5 horas. El modelo no realiza clonacion de voz ni streaming, y su prosodia esta orientada a lectura neutra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptada de tiny-voca (red neuronal para TTS, detalles internos no disponibles) |
| Parametros totales | 4,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa una frase por llamada) |
| Tipos de cuantizacion | int8 (recomendada, 8,5 MB) y fp32 (21,4 MB) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch (`inference.pt`, 18,2 MB) |
| Frecuencia de muestreo | 24 kHz |
| Voces | 2 fijas (SES-A, SES-B) |
| Entradas ONNX | `tokens` (int64 [1,N]), `stress` (int64 [1,N]), `voice` (int64 [1]), `speed`, `pitch_shift`, `pitch_range` (float32 [1]) |
| Salida ONNX | `audio` (float32) |
| Fonemizador | Externo al grafo: eSpeak NG `tr` o el fonemizador lexico con reglas de la demo |

## Arquitectura y entrenamiento

La arquitectura esta adaptada de tiny-voca, un proyecto Apache-2.0 de Muhammed Nazeem orientado a TTS ligero. El modelo recibe tokens foneticos y marcas de acento (`stress`) junto con parametros de control de voz, velocidad y tono, y produce audio a 24 kHz. La conversion de texto a fonemas queda fuera del grafo ONNX y debe realizarse con eSpeak NG en su variante turca o con el fonemizador basado en lexico y reglas incluido en la demo.

El entrenamiento utilizo corpus de audiolibros en turco con licencia abierta: 16 horas de audio original reducidas de 48 a 24 kHz y alineadas con un reconocedor de fonemas eSpeak, de las que se aceptaron 6.347 clips (11,93 horas). Se ejecutaron 65.000 pasos en una sola GPU L4 durante unas 6,5 horas, con un coste aproximado de 7 dolares. No se menciona el uso de RLHF ni DPO. El autor documenta una cadena de posprocesado (filtro paso alto a 90 Hz, realce de presencia de +2,5 dB a 3 kHz y sustraccion espectral) que reduce a la mitad la energia por debajo de 120 Hz responsable de un efecto de retumbe.

## Capacidades

- Sintesis de voz en turco a partir de texto, con dos voces fijas seleccionables (SES-A, SES-B).
- Control de velocidad, desplazamiento de tono (`pitch_shift`) y rango de tono (`pitch_range`) mediante parametros de entrada.
- Ejecucion en navegador mediante WebAssembly y ONNX Runtime, sin servidor ni GPU.
- Ejecucion en CPU con ONNX Runtime y en PyTorch para reentrenamiento o ajuste fino.
- Procesa una frase por llamada; el texto largo debe dividirse en fronteras de frase.
- No soporta clonacion de voz, streaming ni tool calling.
- No soporta otros idiomas distintos del turco.

## Casos de uso

- Lectura por voz en aplicaciones web: el modelo int8 de 8,5 MB se carga en el navegador via WASM y permite narrar contenido sin enviar texto a un servidor, lo que reduce latencia y preserva la privacidad del usuario.
- Accesibilidad en sitios y aplicaciones: integracion de lectura de pantalla en turco para personas con discapacidad visual dentro de entornos con recursos limitados, gracias al reducido tamano del binario.
- Asistentes de voz embebidos en dispositivos: despliegue en hardware de baja potencia (Raspberry Pi, microcontroladores con ONNX Runtime) donde un modelo de 8,5 MB cabe en memoria sin problemas.
- Prototipado rapido de interfaces conversacionales en turco: el modelo permite generar audio de prueba en pipelines de desarrollo sin coste de infraestructura ni dependencia de APIs externas.
- Aplicaciones educativas de aprendizaje de turco: sintesis de frases y vocabulario con dos voces distintas para ejercicios de escucha y repeticion.
- Generacion de audio para contenido editorial: narracion de articulos o documentacion en turco con prosodia de lectura neutra, adecuada para texto informativo.
- Distribucion en aplicaciones moviles o de escritorio: el peso reducido del modelo permite incluirlo como recurso empaquetado sin inflar el tamano de la aplicacion.

## Benchmarks y rendimiento

El autor publica mediciones de WER (word error rate) sobre conjuntos reducidos, transcritos con Whisper large-v3. No son benchmarks estandarizados.

| Variante | WER | Tamano |
|---|---:|---:|
| fp32 | 14,0 % | 21,38 MB |
| int8 | 15,3 % | 8,55 MB |

El autor reporta ademas un WER del 1,3 % sobre 20 clips reservados y del 12,7 % sobre 8 frases nuevas. La discrepancia entre ambos conjuntos indica que las muestras son demasiado pequenas para extraer conclusiones robustas.

Comparativa de WER entre modelos TTS para turco, segun datos del autor (los conjuntos de evaluacion difieren entre modelos):

| Modelo | Parametros | Tamano de despliegue | WER turco | MB/WER | Licencia | Navegador |
|---|---:|---:|---:|---:|---|---|
| zerre-tts (int8) | 4,5 M | 8,5 MB | 1,3 % | 6,5 | Apache-2.0 | Si |
| okur-tts | 9,8 M | ~23 MB | 1,81 % | 12,8 | Apache-2.0 | Si |
| Piper tr_TR-dfki | ~16 M | 63 MB | 3,14 % | 20,1 | CC BY-NC-SA | Si |
| Meta MMS-TTS | 36 M | ~145 MB | 5,74 % | 25,3 | CC BY-NC | Si |
| sanoTTS | 0,5-2,3 M | ~2,8 MB | 30,3 % | 0,09 | GPL-3.0 | Si |
| Kokoro-82M | 82 M | ~330 MB | sin turco | — | Apache-2.0 | Si |
| XTTS-v2 | 467 M | ~2 GB | — | — | CPML (NC) | No |

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el modelo int8 (8,5 MB) y el fp32 (21,4 MB) caben en memoria RAM de cualquier dispositivo.
- GPU recomendadas: ninguna necesaria. Para reentrenamiento, el autor uso una unica NVIDIA L4.
- Cabe en cualquier GPU de consumo e incluso en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime (CPU y WASM en navegador), PyTorch (`inference.pt`), WebAssembly.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que el entrenamiento completo (65.000 pasos) tardo unas 6,5 horas en una L4.

## Comparativa con modelos similares

| Criterio | zerre-tts | okur-tts | Piper tr_TR-dfki | Meta MMS-TTS |
|---|---|---|---|---|
| Parametros | 4,5 M | 9,8 M | ~16 M | 36 M |
| Tamano int8/despliegue | 8,5 MB | ~23 MB | 63 MB | ~145 MB |
| WER turco (autor) | 1,3 % | 1,81 % | 3,14 % | 5,74 % |
| Voces | 2 | 1 | 1 | 1 |
| Licencia | Apache-2.0 | Apache-2.0 | CC BY-NC-SA | CC BY-NC |
| Uso comercial | Si | Si | No | No |
| Navegador (WASM) | Si | Si | Si | Si |

zerre-tts se posiciona como la opcion de menor tamano con licencia comercial permisiva entre los modelos con WER bajo en turco. Piper y MMS-TTS ofrecen menor calidad medida y licencias restrictivas para uso comercial. okur-tts es la alternativa mas cercana en licencia y despliegue, pero con mayor tamano y una sola voz.

## Limitaciones y advertencias

- Solo dispone de dos voces fijas (SES-A, SES-B); no admite clonacion de voz ni streaming.
- La prosodia es de lectura neutra: las interrogaciones y exclamaciones se reproducen con debilidad.
- Nombres extranjeros y abreviaturas se pronuncian incorrectamente con frecuencia.
- El WER se midio sobre conjuntos muy pequenos (20 clips y 8 frases), por lo que debe interpretarse como una comprobacion de cordura y no como un benchmark fiable.
- Las voces se entrenaron a partir de grabaciones con licencia abierta sin clonacion; no se reclama ninguna identidad de hablante. La revision legal para uso comercial es responsabilidad del usuario.
- El fonemizador es externo al grafo: la calidad final depende de eSpeak NG `tr` o del fonemizador de la demo.
- Procesa una sola frase por llamada; el texto largo debe dividirse manualmente.
- No hay datos publicados sobre sesgos, latencia ni throughput.
- Riesgo de alucinacion acustica (pronunciacion erronea) en terminos fuera del vocabulario de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erkint/zerre-tts
- Demo: https://erkinemreta1.github.io/zerre-tts/
- Codigo y receta de entrenamiento: https://github.com/erkinemreta1/zerre-tts
- Arquitectura base tiny-voca: https://github.com/n4ze3m/tiny-voca
