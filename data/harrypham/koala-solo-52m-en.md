# harrypham/koala-solo-52m-en

## Resumen

Koala-Solo-52M es un modelo de sintesis de voz (text-to-speech) en ingles de 52 millones de parametros, desarrollado por Harry Pham en Melipy AI Labs y publicado en Hugging Face bajo licencia MIT. Se trata de un modelo destilado a partir del habla generada por ResembleAI Chatterbox Turbo, aunque no contiene pesos de Chatterbox: la arquitectura es una red nueva y compacta disenada especificamente para sintesis de voz en dispositivo.

Su relevancia actual reside en la combinacion de tamano minimo (tres ficheros ONNX INT8 que suman 67,7 MB), ejecucion en CPU de movil aproximadamente cuatro veces mas rapida que el tiempo real (RTF de 0,24 a 0,25 en una Galaxy S22 con cuatro nucleos rapidos) y una calidad subjetiva cercana a la del profesor: UTMOS de 4,11 para la voz Daisy frente a 4,22 de Chatterbox Turbo. Ofrece dos voces fijas (Daisy, femenina y por defecto; Kilo, masculina) y etiquetas para risas, suspiros, jadeos y toses.

El sacrificio es claro: no soporta clonacion de voz, solo dos voces predefinidas y unicamente ingles. La arquitectura reemplaza el modelo de lenguaje autorregresivo y el procesamiento de prompts de voz por voces fijas, duraciones explicitas y un modelo de flujo de cuatro pasos, acompanado de un vocoder propio de 4 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz con modelo de flujo (4 pasos) y vocoder dedicado de 4M parametros; sin modelo de lenguaje autorregresivo |
| Parametros totales | 52M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no LLM) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (tres ficheros, 67,7 MB en total) |

## Arquitectura y entrenamiento

Koala-Solo-52M es una red nueva entrenada mediante destilacion sobre el habla sintetizada por Chatterbox Turbo, no un ajuste fino de sus pesos. La model card aclara que Hugging Face la etiqueta como fine-tune porque no existe una etiqueta especifica para modelos destilados. La arquitectura elimina los componentes pesados innecesarios para la tarea: no hay modelo de lenguaje token a token ni procesamiento de prompt de voz por cada frase. En su lugar incorpora voces fijas, duraciones explicitas y un modelo de flujo que solo necesita cuatro pasos de inferencia. El vocoder, disenado a proposito, tiene 4 millones de parametros y, medido de forma aislada reconstruyendo los clips del profesor, elevo su UTMOS de 3,68 a 4,21 durante el desarrollo del proyecto.

El modelo funciona a 24 kHz y se distribuye como tres ficheros ONNX cuantizados a INT8. La voz Kilo se anadio el 29 de diciembre de 2026 mediante un fichero adicional de 17 KB, compartiendo las mismas tres redes con Daisy. El autor senala que Kilo suena menos limpia que Daisy. Para la conversion de texto a fonemas se apoya en la libreria misaki (que descarga el modelo spaCy `en_core_web_sm` en el primer uso) y, opcionalmente, en eSpeak NG para palabras fuera de diccionario. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Sintesis de voz en ingles a 24 kHz con dos voces fijas: Daisy (femenina, por defecto) y Kilo (masculina).
- Expresiones vocales no verbales mediante etiquetas: `[laugh]`, `[chuckle]`, `[sigh]`, `[gasp]` y `[cough]`.
- Duraciones explicitas y control de semilla (`--seed`) para obtener distintas lecturas de una misma frase.
- Ejecucion en CPU sin GPU ni NPU, con PyTorch innecesario en inferencia.
- Procesamiento de numeros y simbolos en texto (por ejemplo, "$42.50" y "6:15").
- Conversion de texto a fonemas mediante misaki, con respaldo opcional en eSpeak NG.
- No soporta clonacion de voz ni otros idiomas distintos del ingles.

## Casos de uso

- Asistentes de voz en movil sin conexion: el modelo cabe en 67,7 MB y corre en CPU a RTF de 0,24-0,25, lo que permite respuestas habladas en tiempo real en dispositivos de gama media sin depender de la nube.
- Lectura de notificaciones y mensajes en aplicaciones Android o iOS: la integracion via ONNX Runtime y la ausencia de PyTorch simplifican el empaquetado en apps nativas.
- Audiolibros y narracion de texto largo en servidores modestos: la ventana de contexto no aplica, y el bajo consumo de CPU permite procesar lotes de texto en paralelo en hardware barato.
- Sistemas de accesibilidad para personas con discapacidad visual: sintesis local en dispositivos de bajo coste con voces masculina y femenina seleccionables.
- Interfaces conversacionales de juguete o domotica: las etiquetas de risa, suspiro y tos aportan prosodia expresiva que mejora la naturalidad percibida en respuestas cortas.
- Generacion de locuciones para prototipos y demos: la licencia MIT y el reducido tamano facilitan su inclusion en repositorios y pipelines de CI sin restricciones de uso comercial.
- Pruebas de investigacion en destilacion de TTS: sirve como referencia reproducible de un modelo de 52M destilado de un profesor de 350M con metricas UTMOS publicadas.

## Benchmarks y rendimiento

| Metrica | Koala-Solo-52M | Chatterbox Turbo (profesor) | Diferencia |
|---|---|---|---|
| Parametros | 52M | 350M (segun Resemble AI) | 6,7 veces menos |
| Ficheros ONNX 8 bits | 67,7 MB | 1.120 MB (764 MB sin el lector de voz de referencia) | 11 a 17 veces menor |
| UTMOS, 100 lineas, Daisy | 4,11 | 4,22 | 0,11 inferior |
| UTMOS, 100 lineas, Kilo | 3,69 | 3,81 | 0,12 inferior |
| Duracion media de risa / risita, Daisy | 0,67 s / 0,49 s | 0,69 s / 0,53 s | similar |
| Duracion media de risa / risita, Kilo | 0,68 s / 0,51 s | 0,69 s / 0,49 s | similar |
| RTF en Galaxy S22, 4 nucleos rapidos | 0,24-0,25 (version anterior) | no medido | no disponible |
| Voces | dos fijas (Daisy, Kilo) | cualquiera, desde un clip | no comparable |

La model card menciona como referencia que Chatterbox Nano, un modelo mas pequeno de la misma familia y distinto del profesor, obtuvo un RTF de 1,34 en tiempo transcurrido (1,82 sumando etapas solapadas) en el mismo telefono, en una unica ejecucion con otros modelos cargados; el autor advierte que es una guia aproximada y no una comparacion equivalente. No se han publicado resultados de benchmarks adicionales como MMLU o HumanEval, que no aplican a un modelo TTS.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU sin GPU ni NPU; tres ficheros ONNX INT8 de 67,7 MB en total.
- Memoria: el peso de los ficheros es inferior a 100 MB; la RAM adicional depende del runtime ONNX Runtime y de la libreria misaki.
- GPU recomendadas: no se requieren; no se han publicado mediciones en GPU.
- Cabe en cualquier dispositivo con CPU moderna, incluidos moviles de gama media como la Galaxy S22.
- Opciones de despliegue: ONNX Runtime (Python via `infer.py`, con parametro `threads`), integracion nativa en apps moviles mediante ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: RTF de 0,24-0,25 en Galaxy S22 con cuatro nucleos rapidos para la version anterior de una sola voz; el autor indica que la version actual no se ha cronometrado en telefono. En las pruebas citadas, Chatterbox Nano mostro RTF de 1,34-1,82 en el mismo dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano ONNX 8 bits | UTMOS (Daisy) | Voces | Idiomas | Licencia |
|---|---|---|---|---|---|---|
| Koala-Solo-52M | 52M | 67,7 MB | 4,11 | dos fijas | ingles | MIT |
| Chatterbox Turbo | 350M | 1.120 MB (764 MB sin lector de voz) | 4,22 | cualquier voz por clonacion | no disponible | MIT |
| Chatterbox Nano | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Chatterbox Nano aparece en la model card como modelo mas pequeno de la misma familia, no como profesor, con un RTF de 1,34-1,82 en Galaxy S22; no se proporcionan mas especificaciones. No se dispone de comparativas con otros modelos TTS en la informacion disponible.

## Limitaciones y advertencias

- No soporta clonacion de voz: solo existen dos voces fijas, Daisy y Kilo.
- Unicamente ingles; no se ha entrenado ni validado en otros idiomas.
- Kilo suena menos limpia que Daisy segun el propio autor, y su UTMOS es 0,42 puntos inferior.
- No se ha cronometrado la version actual con dos voces en telefono: las cifras de RTF provienen de la version anterior de una sola voz.
- La etiqueta `base_model: finetune` de Hugging Face es imprecisa: el modelo es destilado, no un ajuste fino de Chatterbox Turbo, y no contiene pesos de Resemble AI.
- El respaldo opcional con eSpeak NG depende de un componente GPL-3.0-or-later no incluido; si se usa, deben revisarse las obligaciones de licencia del binario distribuido.
- El modelo depende de misaki y de la descarga de `en_core_web_sm` en el primer uso, lo que afecta a entornos sin red o con politicas estrictas de dependencias.
- Riesgo de artefactos prosodicos o de pronunciacion en palabras fuera de diccionario, numeros y abreviaturas no cubiertos por los fonemizadores.
- UTMOS es una metrica automatica de naturalidad; no sustituye a una evaluacion humana y puede sobreestimar la calidad percibida.
- No es un lanzamiento de Resemble AI; el soporte y mantenimiento corren a cargo de Harry Pham / Melipy AI Labs.

## Enlaces

- Hugging Face: https://huggingface.co/harrypham/koala-solo-52m-en
- Chatterbox Turbo (modelo profesor): https://huggingface.co/ResembleAI/chatterbox-turbo
- Chatterbox Turbo ONNX: https://huggingface.co/ResembleAI/chatterbox-turbo-ONNX
- misaki (conversion de texto a fonemas): https://github.com/hexgrad/misaki
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
