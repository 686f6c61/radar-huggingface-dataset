# mmmhusto/TTS-husto

## Resumen

Regulus (publicado en el repositorio `mmmhusto/TTS-husto`) es un sistema de texto a voz (TTS) multilingüe y abierto desarrollado por el usuario de Hugging Face mmmhusto. Su versión v6.0, publicada el 28 de diciembre de 2026, amplía el soporte a ocho idiomas: eslovaco, inglés, checo, polaco, alemán, español, italiano y ruso, con una voz por idioma en los seis idiomas añadidos y dos voces en inglés (una femenina de audiolibro y una masculina conversacional). El objetivo es ofrecer síntesis de voz de calidad medida que se ejecute íntegramente en hardware propio, sin claves de API, sin costes por carácter y sin enviar audio fuera del dispositivo.

Técnicamente combina un modelo acústico de 42 millones de parámetros con un vocodificador de 18 millones, exportados a ONNX, lo que permite inferencia con `onnxruntime` en CPU de servidor o portátil y con `onnxruntime-web` en el navegador (WebGPU o WebAssembly). El paquete eslovaco solo requiere `numpy`, `onnxruntime` y `soundfile`. La generación se hace oración por oración, de modo que la reproducción puede empezar mientras se sigue sintetizando el resto del texto.

Su relevancia actual radica en la combinación de huella reducida (unos 41,8 millones de parámetros en total), licencia abierta CC BY-SA 4.0, soporte de clonación de voz en inglés a partir de 10 a 30 segundos de audio y una tasa de error de caracteres declarada de aproximadamente el 1,3 % en eslovaco y cerca del 1 % en cada uno de los seis idiomas nuevos, con frontend de texto que resuelve números, fechas, horas, importes y abreviaturas según las reglas de cada idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico de 42 M de parametros con flow-matching mas vocodificador de 18 M (Regulus 5); exportado a ONNX |
| Parametros totales | 41.829.514 (metadatos del Hub) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; la generacion es por frases y por oraciones |
| Tipos de cuantizacion | No disponible (pesos exportados en ONNX; el autor no detalla variantes cuantizadas) |
| Idiomas soportados | Eslovaco, ingles, checo, polaco, aleman, espanol, italiano y ruso (metadatos de idioma: en, sk; la model card declara los ocho) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El sistema se compone de un modelo acustico de 42 millones de parametros basado en flow-matching y un vocodificador neuronal de 18 millones de parametros denominado Regulus 5, que segun el autor es aproximadamente 13 veces mas rapido que BigVGAN en CPU y que tambien se publica por separado en el repositorio `mmmhusto/Regulus-Vocoder` para su uso con otros modelos TTS. Ambos componentes se exportan a ONNX, lo que habilita ejecucion en CPU mediante `onnxruntime` y en navegador mediante `onnxruntime-web` con WebGPU o WebAssembly. La version v5.1 grabada con BigVGAN puede reproducirse indicando `vocoder="bigvgan"`.

El entrenamiento emplea un conjunto de datos declarado en la model card: `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts`, `eustlb/dailytalk` y `PHBJT/cml-tts-filtered`. No se especifica el numero total de horas ni de tokens, ni si hubo etapas de RLHF o DPO. El frontend de texto es una parte destacada del sistema: en eslovaco resuelve flexiones de caso para numeros, fechas, horas, dinero y porcentajes, abreviaturas, asimilacion de sonoridad entre palabras, acentuacion, entonacion interrogativa y pausas, ademas de unos 360 nombres extranjeros pronunciados segun la convencion eslovaca. En los seis idiomas nuevos el frontend tambien expande numeros, fechas, horas, importes y abreviaturas segun las reglas de cada lengua.

## Capacidades

- Sintesis de voz multilingue en ocho idiomas: eslovaco, ingles, checo, polaco, aleman, espanol (pronunciacion de Espana), italiano y ruso.
- Dos voces en ingles (femenina de estilo audiolibro y masculina conversacional) y una voz por idioma en los seis idiomas incorporados en la v6.0.
- Clonacion de voz en ingles a partir de 10 a 30 segundos de habla, con el consentimiento del propietario de la voz (introducida en la v2.2).
- Normalizacion de texto por idioma: numeros, fechas, horas, importes, porcentajes y abreviaturas; en eslovaco, ademas, flexiones de caso, asimilacion de sonoridad, acento, preguntas y pausas, y unos 360 nombres extranjeros.
- Generacion en streaming oracion por oracion, lo que permite iniciar la reproduccion antes de completar textos largos.
- Ejecucion sin conexion: los archivos se descargan una vez y despues no se necesita red.
- Despliegue en servidor o portatil sobre CPU con `onnxruntime` y en navegador con `onnxruntime-web` (WebGPU o WebAssembly).
- Modo rapido en CPU para ingles, declarado como aproximadamente 9 veces mas rapido que el tiempo real.
- Separacion del vocodificador (Regulus 5) como componente reutilizable con otros modelos TTS.

## Casos de uso

- Lectura de textos largos en eslovaco con cifras y fechas: el frontend resuelve flexiones de caso, horas e importes ("Dňa 3. mája o 14:30 prišlo 250 ľudí") y el streaming por frases permite reproducir mientras se genera, lo que es adecuado para audiolibros, boletines y notas de prensa.
- Accesibilidad web sin dependencias de la nube: al ejecutarse con `onnxruntime-web` en WebGPU o WebAssembly, se puede integrar un lector de paginas en el propio navegador sin enviar texto a terceros ni requerir clave de API.
- Asistentes de voz en el dispositivo para aplicaciones de escritorio: el paquete eslovaco solo necesita `numpy`, `onnxruntime` y `soundfile`, lo que simplifica el empaquetado en herramientas locales que deben funcionar sin conexion.
- Generacion de avisos y locuciones para sistemas de megafonia o transporte: la expansion de abreviaturas y de horas y fechas en cada uno de los ocho idiomas cubre la lectura de anuncios con cifras sin preprocesado manual.
- Audiolibros y contenido narrado en ingles con clonacion de voz: la clonacion desde 10 a 30 segundos permite mantener una voz consistente a lo largo de un proyecto con el consentimiento del titular, y el modo rapido en CPU acelera el procesado por lotes.
- Prototipado de voces en productos multilingues: una sola arquitectura cubre eslovaco, checo, polaco, aleman, espanol, italiano, ruso e ingles, lo que reduce el numero de modelos a mantener en produccion.
- Pruebas de calidad de audio en tuberias de datos: el vocodificador Regulus 5 se publica por separado y puede combinarse con otros modelos TTS para evaluar alternativas de sintesis con coste de CPU reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara metricas propias: alrededor del 1,3 % de tasa de error de caracteres en frases no vistas en eslovaco, cerca del 1 % en cada uno de los seis idiomas nuevos, y una velocidad en CPU de aproximadamente 9 veces el tiempo real en el modo rapido de ingles y de unas 13 veces la velocidad de BigVGAN para el vocodificador Regulus 5.

## Requisitos de hardware

- Huella de parametros: 41.829.514 parametros totales; el repositorio ocupa 2,4 GB, pero la model card indica un modelo acustico de 42 M y un vocodificador de 18 M, adecuados para ejecucion en CPU.
- VRAM estimada: no disponible de forma explicita; no se publican cifras de memoria para GPU ni para las exportaciones ONNX.
- GPU recomendadas: no disponible; la model card no prescribe GPU concretas (no menciona A100, H100 ni RTX 4090).
- Ejecucion en GPU de consumo: el autor no publica cifras por modelo de GPU; si documenta ejecucion en CPU y en navegador con WebGPU.
- Opciones de despliegue: `onnxruntime` en servidor o portatil (CPU) y `onnxruntime-web` en navegador (WebGPU o WebAssembly); para el paquete eslovaco, `numpy`, `onnxruntime` y `soundfile`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: modo rapido de ingles en CPU aproximadamente 9 veces mas rapido que el tiempo real; Regulus 5 aproximadamente 13 veces mas rapido que BigVGAN en CPU. No se detallan latencias absolutas.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros sistemas TTS, por lo que no es posible elaborar una tabla de comparacion con cifras verificables.

| Aspecto | Regulus (TTS-husto) | Alternativas |
|---|---|---|
| Parametros | 41.829.514 (42 M acustico + 18 M vocodificador) | No disponible |
| Idiomas | 8 (sk, en, cs, pl, de, es, it, ru) | No disponible |
| Longitud de contexto | No disponible (streaming por frases) | No disponible |
| Rendimiento | CER ~1,3 % en eslovaco y ~1 % en los seis idiomas nuevos | No disponible |
| Licencia | CC BY-SA 4.0 | No disponible |
| Disponibilidad | ONNX y safetensors en el Hub, demo en navegador | No disponible |

## Limitaciones y advertencias

- El autor solo publica tasas de error de caracteres propias; no hay evaluaciones independientes ni resultados comparativos con otros sistemas.
- La clonacion de voz esta limitada al ingles y requiere el consentimiento del propietario de la voz; su uso indebido puede vulnerar derechos de imagen y voz segun la jurisdiccion.
- La licencia CC BY-SA 4.0 exige atribucion y que las obras derivadas se distribuyan bajo la misma licencia, lo que condiciona el uso comercial y la integracion en productos propietarios.
- Los metadatos del Hub listan solo `en, sk` como idiomas, mientras que la model card declara ocho; conviene verificar el comportamiento real de los seis idiomas nuevos antes de usarlos en produccion.
- No se documentan sesgos, composicion demografica del conjunto de datos ni comportamiento ante entradas adversarias.
- No se detallan requisitos de memoria ni latencias absolutas por hardware, ni se describen variantes cuantizadas.
- La generacion se realiza por frases; textos largos pueden introducir dependencias de prosodia entre frases que no se abordan en la documentacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmmhusto/TTS-husto
- Vocodificador Regulus: https://huggingface.co/mmmhusto/Regulus-Vocoder
- Demo en navegador (ocho idiomas): https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Muestras de audio en eslovaco: https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_comparison.wav
- Muestra de audio con cifras y fechas: https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_spravy.wav
- Muestra de audio de relato: https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_pribeh.wav
- Muestra de audio con nombres propios: https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_mena.wav
- Muestra de audio con preguntas y exclamaciones: https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_otazky.wav
