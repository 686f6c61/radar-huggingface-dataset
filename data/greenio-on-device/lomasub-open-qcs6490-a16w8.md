# GreenIO-On-Device/lomasub-open-qcs6490-a16w8

## Resumen

lomasub-open-qcs6490-a16w8 es una distribucion cuantizada y compilada del modelo de reconocimiento automatico del habla (ASR) lomasub-open, adaptada para ejecutarse sobre el acelerador Hexagon V68 del SoC Qualcomm QCS6490. El autor de esta variante es GreenIO-On-Device, y el modelo base es lomasub/lomasub-open. El pipeline declarado es automatic-speech-recognition y el unico idioma soportado es el tailandes (th).

El modelo se distribuye en formato ONNX compilado para el backend QNN (Qualcomm Neural Network), con una configuracion de cuantizacion denominada a16w8 (activaciones de 16 bits y pesos de 8 bits). Esta pensado para inferencia en dispositivo (on-device), es decir, transcripcion de voz en hardware embebido sin depender de la nube. La etiqueta "whisper" sugiere que el modelo base deriva de la familia Whisper de OpenAI, aunque la model card no aporta detalles sobre arquitectura ni entrenamiento.

La relevancia de esta ficha radica en que ejemplifica el flujo de despliegue de modelos ASR en plataformas edge con aceleracion NPU, un caso cada vez mas comun en dispositivos IoT, wearables y equipos industriales. No obstante, la informacion publicada es muy escasa: no hay benchmarks, no hay detalles de entrenamiento y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la etiqueta "whisper" sugiere arquitectura transformer encoder-decoder de la familia Whisper, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | a16w8 (activaciones 16 bits, pesos 8 bits) sobre backend QNN |
| Idiomas soportados | tailandes (th) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX compilado para QNN (Hexagon V68) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base lomasub/lomasub-open. La etiqueta "whisper" en los metadatos apunta a un modelo de la familia Whisper, que emplea un transformer encoder-decoder con atencion completa y se entrena con pares audio-texto para transcripcion. Sin embargo, la model card no confirma esta arquitectura ni detalla el numero de capas, dimensiones o cabezas de atencion.

Tampoco hay datos sobre el corpus de entrenamiento: no se indica el numero de horas de audio, la composicion del dataset, si hubo fine-tuning especifico para tailandes ni si se aplicaron tecnicas de alineacion o post-procesado. La unica innovacion tecnica documentada es el proceso de cuantizacion y compilacion para el acelerador Hexagon V68 mediante QNN, que permite ejecutar el modelo en el SoC QCS6490 con precision mixta a16w8. No se detalla el proceso de calibracion ni las perdidas de precision asociadas.

## Capacidades

- Reconocimiento automatico del habla en tailandes: transcripcion de audio a texto.
- Ejecucion en dispositivo sobre el acelerador Hexagon V68 del SoC Qualcomm QCS6490.
- Inferencia con cuantizacion a16w8, orientada a reducir el consumo de memoria y mejorar el rendimiento en hardware embebido.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento (thinking), vision ni audio mas alla del ASR.
- Capacidad multilingue limitada al tailandes segun los metadatos.
- No se especifican capacidades de diarizacion, puntuacion automatica ni marcas de tiempo.

## Casos de uso

- Transcripcion de voz en dispositivos IoT: el modelo puede ejecutarse localmente en equipos con SoC QCS6490 para convertir comandos o dictado en texto sin enviar audio a la nube, reduciendo latencia y preservando la privacidad.
- Asistentes de voz embebidos en tailandes: integracion en altavoces inteligentes o terminales de kiosco que necesiten reconocimiento de voz local en este idioma.
- Subtitulado en tiempo real en hardware de bajo consumo: el formato ONNX con cuantizacion a16w8 permite desplegar el modelo en dispositivos con recursos limitados para generar subtitulos de audio en tailandes.
- Automatizacion industrial con interfaz por voz: operarios que dicten ordenes o registren incidencias en tailandes sobre terminales rugged con QCS6490, sin conectividad garantizada.
- Wearables y dispositivos medicos: captura de notas de voz o dictado clinico en tailandes procesado en el propio dispositivo, evitando el envio de datos sensibles.
- Prototipado de pipelines ASR edge: util para desarrolladores que quieran evaluar el flujo de compilacion QNN y la cuantizacion a16w8 antes de pasar a produccion con modelos propios.
- Investigacion en ASR de bajos recursos: como punto de partida para estudiar el impacto de la cuantizacion en la precision de transcripcion en tailandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo esta orientado a ejecucion en NPU Hexagon V68, no a GPU convencional.
- GPU recomendadas: no aplica para el artefacto publicado; el destino es el SoC Qualcomm QCS6490 con acelerador Hexagon V68.
- Compatibilidad con GPU de consumo: el formato ONNX compilado para QNN no esta pensado para ejecutarse en GPU de consumo como RTX 4090 o similares.
- Opciones de despliegue: runtime QNN de Qualcomm sobre el SoC QCS6490; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.
- Tamano del repositorio: 2,7 GB, lo que da una idea del espacio de almacenamiento necesario en el dispositivo.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos alternativos de ASR en tailandes o de despliegue edge sobre QCS6490. Los datos publicos del modelo (parametros, contexto, benchmarks) no estan disponibles, por lo que cualquier comparacion seria especulativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| lomasub-open-qcs6490-a16w8 | no disponible | no disponible | apache-2.0 | ONNX/QNN | ASR tailandes en QCS6490 |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Informacion muy escasa: la model card no documenta arquitectura, parametros, datos de entrenamiento ni proceso de cuantizacion, lo que dificulta evaluar su calidad.
- Idiomas: solo se declara tailandes; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinacion: como todo modelo ASR, puede generar transcripciones incorrectas o inventar palabras en audio ruidoso o con acentos no representados en el entrenamiento.
- Sesgos: no se documentan sesgos conocidos, pero al no haber informacion sobre el corpus de entrenamiento no se puede descartar un sesgo hacia determinados acentos, generos o registros del tailandes.
- Licencia apache-2.0: permite uso comercial, pero el modelo base lomasub/lomasub-open deberia verificarse por si tuviera condiciones adicionales.
- Dependencia de hardware: el artefacto esta compilado para Hexagon V68 y QCS6490; no es portable a otras plataformas sin recompilacion.
- Perdida de precision por cuantizacion: la configuracion a16w8 puede degradar la calidad de transcripcion respecto al modelo base en punto flotante, aunque no se publican metricas que lo cuantifiquen.
- Sin soporte comunitario: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de encontrar ayuda o incidencias resueltas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenIO-On-Device/lomasub-open-qcs6490-a16w8
- Modelo base: https://huggingface.co/lomasub/lomasub-open
- Perfil del autor: https://huggingface.co/GreenIO-On-Device
