# krut42/voice-typhoon-edge-th-ctc-int8

## Resumen

Voice Typhoon Edge TH CTC INT8 es un modelo de reconocimiento automatico del habla (ASR) para tailandes, exportado en formato ONNX y cuantizado a INT8 para su ejecucion en dispositivos de baja memoria mediante el runtime sherpa-onnx. Lo publica el usuario krut42 en Hugging Face y deriva del modelo Typhoon ASR Edge de typhoon-ai, del que conserva la arquitectura CTC y al que se le han cuantizado los pesos de las operaciones MatMul constantes a INT8, manteniendo las convoluciones en FP32.

El modelo resuelve el problema de transcripcion de voz a texto en tailandes en entornos con recursos limitados, como moviles, sistemas embebidos o navegadores, donde un modelo ASR completo no cabria. Acepta caracteristicas log-mel de 80 bins para audio de 16 kHz y utiliza la cabeza CTC auxiliar para la decodificacion.

Su relevancia es practica: ofrece una via de despliegue ligera y estandarizada (ONNX + sherpa-onnx) para una lengua con relativamente pocos recursos ASR open source. El repositorio tiene un tamano de 0.0 GB segun los metadatos, lo que sugiere que los pesos no estan efectivamente subidos o que el conteo no se ha actualizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (cabeza CTC auxiliar sobre un modelo base no detallado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (en ASR, ventana de audio dependiente del runtime) |
| Tipos de cuantizacion | INT8 en pesos MatMul constantes; convoluciones en FP32 |
| Idiomas soportados | tailandes (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (exportacion para sherpa-onnx) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Typhoon ASR Edge. Lo unico confirmado es que se trata de un modelo ASR con cabeza CTC y que la exportacion acepta caracteristicas log-mel de 80 bins para audio muestreado a 16 kHz. El proceso de conversion ha cuantizado a INT8 los pesos de las multiplicaciones matriciales constantes, dejando las operaciones convolucionales en FP32, una estrategia habitual para reducir tamano y latencia sin degradar en exceso la precision.

No se dispone de datos sobre el volumen de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste fino supervisado o de refuerzo, ni sobre innovaciones tecnicas adicionales mas alla de la propia cuantizacion y el empaquetado para sherpa-onnx. El modelo es una adaptacion derivada del checkpoint de typhoon-ai, y los cambios y la atribucion se documentan en el archivo NOTICE.txt del repositorio.

## Capacidades

- Reconocimiento automatico del habla en tailandes a partir de audio de 16 kHz.
- Extraccion de caracteristicas log-mel de 80 bins como entrada.
- Decodificacion mediante cabeza CTC.
- Inferencia en dispositivos de baja memoria gracias a la cuantizacion INT8.
- Integracion con el ecosistema sherpa-onnx (runtime ONNX ligero).
- No consta soporte de tool calling, agentes, vision, audio multimodal ni modo de razonamiento.
- Capacidad multilingue limitada al tailandes segun los metadatos.

## Casos de uso

- Transcripcion de voz en aplicaciones moviles: el modelo puede empaquetarse en una app Android o iOS a traves de sherpa-onnx y transcribir dictado en tailandes sin conexion, gracias al reducido peso de los pesos INT8.
- Subtitulado en directo de reuniones o clases en tailandes: al procesar audio de 16 kHz en streaming con el runtime, permite generar subtitulos en local sin enviar el audio a la nube.
- Asistentes de voz embebidos: integracion en dispositivos IoT o Raspberry Pi donde el presupuesto de memoria es muy ajustado y un modelo ASR completo no cabria.
- Atencion al cliente telefonica: transcripcion de llamadas en tailandes para su posterior analisis o enrutamiento, ejecutando el modelo en servidores modestos.
- Accesibilidad: conversion de voz a texto para personas con discapacidad auditiva en entornos sin conectividad.
- Investigacion en ASR de bajos recursos: punto de partida para experimentar con cuantizacion y despliegue ONNX en una lengua con pocos modelos ligeros disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX INT8 de baja memoria, se espera que quepa en CPU sin GPU dedicada, aunque no se especifica el tamano exacto.
- GPU recomendadas: no disponible; el modelo esta pensado para CPU y dispositivos embebidos.
- Compatibilidad con GPU de consumo: no confirmada; el enfoque sherpa-onnx prioriza CPU.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Formato | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Voice Typhoon Edge TH CTC INT8 | Tailandes | ONNX | INT8 | CC BY-SA 4.0 | Derivado de Typhoon ASR Edge, orientado a sherpa-onnx |
| Typhoon ASR Edge (typhoon-ai) | Tailandes | no disponible | no disponible | no disponible | Modelo base del que deriva esta adaptacion |
| Otros modelos ASR tailandeses open source | Tailandes | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar parametros, contexto o rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta tailandes; no es multilingue.
- Al estar cuantizado a INT8, puede presentar una ligera perdida de precision frente al modelo base en FP32.
- No se han publicado metricas de calidad (WER, CER) que permitan evaluar su rendimiento real.
- El repositorio figura con 0.0 GB, por lo que conviene verificar que los pesos esten efectivamente disponibles antes de integrarlo.
- La licencia CC BY-SA 4.0 obliga a atribuir y a compartir las obras derivadas bajo la misma licencia; revisar las implicaciones para uso comercial.
- Riesgo de alucinacion o transcripciones incorrectas en audio con ruido, acentos marcados o vocabulario especializado, como en cualquier modelo ASR.
- No consta soporte de puntuacion, diarizacion ni otras funciones avanzadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krut42/voice-typhoon-edge-th-ctc-int8
- Modelo base Typhoon ASR Edge: https://huggingface.co/typhoon-ai/typhoon-asr-edge/tree/da33d5b3ddb219e9151baf2b4429dfe50cfdc0f8
- Licencia CC BY-SA 4.0: https://huggingface.co/krut42/voice-typhoon-edge-th-ctc-int8/blob/main/LICENSE-CC-BY-SA-4.0.txt
- Atribucion y cambios: https://huggingface.co/krut42/voice-typhoon-edge-th-ctc-int8/blob/main/NOTICE.txt
