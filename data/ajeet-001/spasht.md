# Ajeet-001/Spasht

## Resumen

Spasht (स्पष्ट, "claro/crisp") es un sintetizador de voz offline multi-locutor para hindi e hinglish, desarrollado por Ajeet-001 y orientado especificamente a accesibilidad mediante lectores de pantalla (NVDA 2026.1+ en Windows de 64 bits y navegadores offline via ONNX Runtime Web). No es un modelo de lenguaje generativo, sino un sistema TTS completo que combina un frontend fonetico en JavaScript (`hindi_frontend.js`) con cabezales acusticos exportados a ONNX.

La version `v0.2.0` incorpora dos voces "studio" de 10,29M de parametros cada una (ONNX FP32 de 39,57 MiB, opset 14, 42 operaciones) para hindi femenino y masculino, con un cabezal iSTFT hibrido tipo Vocos (`ConvNeXt1D` condicionado por fase F0 armonica continua y rama de ruido estocastica, resuelto en una unica iFFT real Cooley-Tukey). Se mantiene la voz femenina compacta `v0.1.0` de 6,12M de parametros (23,90 MiB) para despliegues de huella minima.

Su relevancia radica en el nicho: TTS 100% offline, ejecutable en un solo hilo de CPU a 28x-49x tiempo real, con licencia permisiva (CC-BY-4.0 en pesos, Apache 2.0 en codigo) y un add-on NVDA autocontenido de 121,62 MiB que incluye las tres voces, el frontend y las ruedas de Python 3.13.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS hibrido: frontend fonetico determinista + cabezal Vocos-Hybrid iSTFT (`ConvNeXt1D` + rama de ruido estocastica + iFFT real Cooley-Tukey en opset 14) |
| Parametros totales | 10.291.241 (voces studio v0.2.0); 6.115.813 (voz compacta v0.1.0) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible; pesos liberados en FP32 ONNX (opset 14) |
| Idiomas soportados | Hindi (hi), ingles (en), hinglish como registro mixto |
| Licencia | CC-BY-4.0 para pesos y corpus derivados (atribucion obligatoria a AI4Bharat Rasa y OpenBMB VoxCPM2); Apache 2.0 para el codigo |
| Formato de pesos | ONNX (opset 14), tres ficheros: `spasht_hi_f_studio.onnx`, `spasht_hi_m_studio.onnx`, `spasht_hi_f_rasa.onnx` / `hindi_tts.onnx` |

## Arquitectura y entrenamiento

El sistema separa el procesamiento linguistico del acustico. El frontend (`hindi_frontend.js`) realiza la normalizacion de texto hindi/hinglish, incluyendo numeros, simbolos monetarios (₹), OTP y siglas, y produce la representacion fonetica que alimenta al cabezal neuronal. El cabezal de sintesis es un hibrido Vocos: un `ConvNeXt1D` condicionado por fase F0 armonica continua y una rama de ruido estocastica que alimenta una iSTFT resuelta como una unica iFFT real Cooley-Tukey. Segun la model card, este diseno elimina el zumbido mecanico de baja frecuencia tipico de los generadores de tren de pulsos de fase minima, manteniendo un coste computacional bajo (42 operaciones en el grafo ONNX).

El modelo se entrena sobre el corpus `ai4bharat/Rasa` y la metrica declarada es CER. La implementacion se presenta como "clean-room" desde cero, con licencia Apache 2.0 para el codigo y atribucion obligatoria a AI4Bharat Rasa y OpenBMB VoxCPM2 para pesos y corpus derivados. No se detallan en la informacion disponible el numero de tokens, horas de audio, composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en TTS). Tampoco se especifica el esquema de entrenamiento (duracion, batch, precision) ni la arquitectura exacta del encoder de texto.

## Capacidades

- Sintesis de voz hindi e hinglish con dos voces studio (femenina y masculina) y una voz compacta femenina adicional.
- Manejo de texto mixto hindi/ingles, cifras, simbolos monetarios (₹), OTP y siglas, segun los ejemplos de la model card.
- Distincion de pares foneticos complejos: oclusiones en cuatro puntos de articulacion (क/ख/ग/घ) y geminadas (पता frente a पत्ता, कॉल frente a काल).
- Ejecucion 100% offline en CPU: 28x-49x tiempo real en un solo hilo segun el autor.
- Salida a 24 kHz mono.
- Integracion como add-on de NVDA 2026.1+ en Windows x64, con runtime de Python 3.13 empaquetado.
- Ejecucion en navegador offline mediante ONNX Runtime Web.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio de entrada ni capacidades de agente: es un modelo TTS puro.

## Casos de uso

- Lectura de pantalla en NVDA: el add-on `spasht-0.2.0.nvda-addon` sustituye la voz del lector de pantalla en Windows con tres timbres seleccionables, funcionando sin conexion y con latencia baja gracias a la ejecucion en CPU a 28x-49x tiempo real.
- Accesibilidad web offline: integracion via ONNX Runtime Web en navegadores sin red para leer interfaces, formularios y notificaciones en hindi e ingles, util en entornos con conectividad restringida o requisitos de privacidad.
- Lectura de notificaciones bancarias y financieras: el frontend normaliza OTP, importes en rupias y acronimos UPI, lo que permite locutar alertas de transacciones con pronunciacion correcta de cifras y simbolos.
- Aplicaciones de bajo consumo en dispositivos modestos: la voz compacta de 6,12M de parametros (23,90 MiB) cabe en equipos con poca RAM y sin GPU, adecuada para kioscos, terminales o portatiles antiguos.
- Contenido educativo y audiolibros en hindi: la voz studio de 10,29M de parametros ofrece calidad suficiente para prosas y noticias, segun las demos publicadas, con coste de sintesis muy inferior al tiempo real.
- Pruebas de accesibilidad en CI: el modelo puede integrarse en pipelines que generen avisos hablados o validen la pronunciacion de cadenas concretas (pares foneticos, cifras, simbolos) sin depender de servicios en la nube.
- Sistemas de megafonia o avisos locales: al ser offline y determinista, es apto para entornos industriales o institucionales sin salida a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara CER como metrica, pero no aporta valores numericos ni comparaciones con otros sistemas TTS. El unico dato de rendimiento cuantitativo es la velocidad de sintesis: 28x-49x tiempo real en un solo hilo de CPU.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU. Los pesos ocupan 39,57 MiB (voces studio) y 23,90 MiB (voz compacta) en FP32 ONNX.
- GPU recomendadas: no disponibles ni necesarias; no se documenta ruta GPU.
- GPU de consumo: irrelevante para el caso de uso, ya que el objetivo es ejecucion en CPU.
- Despliegue: ONNX Runtime (escritorio y Web), add-on NVDA 2026.1+ en Windows x64 con Python 3.13 empaquetado, y el frontend `hindi_frontend.js`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: 28x-49x tiempo real en un unico hilo de CPU, segun el autor; no se especifica la CPU de referencia.
- Repositorio: 0,3 GB en total; el add-on NVDA ocupa 121,62 MiB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Ejecucion offline | Notas |
|---|---|---|---|---|---|---|
| Spasht v0.2.0 | TTS hibrido Vocos + iSTFT | 10,29M (studio) / 6,12M (compacta) | hi, en, hinglish | CC-BY-4.0 (pesos), Apache 2.0 (codigo) | Si, CPU y navegador | Orientado a NVDA y accesibilidad |
| Piper | TTS neuronal (VITS) | No disponible | Multiples | MIT (segun proyecto) | Si, CPU | Ecosistema amplio de voces; no verificado en esta busqueda |
| Coqui TTS | Framework TTS | Variable segun modelo | Multiples | MPL 2.0 / modelos con licencias propias | Si | Framework generalista, no especifico de hindi accesible |
| AI4Bharat Indic-TTS | TTS para lenguas indias | No disponible | Varias lenguas indias | No disponible | Parcial | Fuente del dataset Rasa citado por Spasht |

Los datos de los modelos alternativos no provienen de la informacion proporcionada en esta ficha y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Cobertura linguistica limitada a hindi, ingles y hinglish; no hay soporte declarado para otras lenguas indias ni para espanol.
- Es un modelo TTS, no un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- No se publican valores de CER ni evaluaciones subjetivas (MOS) que permitan cuantificar la calidad frente a alternativas.
- La licencia CC-BY-4.0 exige atribucion a AI4Bharat Rasa y OpenBMB VoxCPM2 en pesos y corpus derivados; el incumplimiento afecta al uso comercial.
- El add-on NVDA esta restringido a Windows x64 y NVDA 2026.1+, lo que excluye Linux, macOS y versiones anteriores del lector.
- El frontend de normalizacion de texto (`hindi_frontend.js`) es una pieza critica: errores en cifras, simbolos o siglas se traducen directamente en pronunciacion incorrecta.
- Riesgo de alucinacion acustica no documentado; en TTS este fenomeno se manifiesta como artefactos o prosodia anomala en entradas fuera de distribucion (texto muy largo, caracteres no soportados, mezclas de idiomas no previstas).
- No se documentan sesgos de genero o dialectales en las voces liberadas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ajeet-001/Spasht
- Repositorio de codigo: https://github.com/Ajeetkrup/Spasht
- Dataset citado: https://huggingface.co/datasets/ai4bharat/Rasa
- Paper de referencia sobre FastSpeech 2: https://arxiv.org/abs/2006.04558
- Paper de referencia sobre Vocos: https://arxiv.org/abs/2306.00814
- Paper de referencia sobre iSTFTNet: https://arxiv.org/abs/2306.00814 (verificar correspondencia; la model card cita tambien 2001.04643 y 2010.05646)
- Demos de audio: https://huggingface.co/Ajeet-001/Spasht/tree/main/samples/v02
