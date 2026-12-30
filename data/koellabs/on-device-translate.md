# KoelLabs/on-device-translate

## Resumen

Koel On-Device Translate 01 es un sistema de traduccion automatica disenado para ejecutarse integramente en el dispositivo, ya sea en un navegador mediante WebAssembly o en un proceso local. Lo desarrolla KoelLabs y se distribuye bajo un modelo de pesos dividido en direcciones individuales: cada par de idiomas se puede descargar por separado (entre 17,7 y 45,7 MB incluyendo el runtime de navegador), o bien el conjunto completo de 25 direcciones en 195,1 MB. El modelo cubre ocho idiomas (aleman, ingles, espanol, frances, hindi, italiano, neerlandes y polaco) y prioriza escenarios de baja latencia, como subtitulos en directo o transcripcion de voz en streaming.

La propuesta diferencial es la latencia: sobre transcripciones de voz en streaming, Koel registro 3,37 ms de mediana por actualizacion de traduccion, frente a los 11,10 ms de la API Translator on-device de Chrome, con latencias inferiores tanto en mediana como en percentil 95 en las 25 direcciones evaluadas. En calidad, alcanza 71,70 chrF con un paquete de 72,2 MB sobre el conjunto completo FLORES-200 devtest (1.012 prompts por direccion para aleman a ingles, frances a ingles e ingles a frances).

El modelo esta pensado para aplicaciones que no pueden depender de un servidor: subtitulos en vivo, apps de viaje, chats multilingues y cualquier caso en el que el texto no deba salir del dispositivo. La model card no publica detalles de arquitectura de red ni numero de parametros, por lo que la evaluacion tecnica debe apoyarse en los datos de tamano, latencia y calidad chrF proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizado (el autor indica "quantized" en las etiquetas, sin detallar esquema) |
| Idiomas soportados | de, en, es, fr, hi, it, nl, pl (8 idiomas; 25 direcciones) |
| Licencia | Apache-2.0 (la model card menciona tambien MPL-2.0 en los metadatos) |
| Formato de pesos | binarios propios `.bin` (modelo) y `.kow` (worker WebAssembly); no se distribuye en safetensors ni GGUF |

Idiomas de origen y destino segun la model card:

| | Idiomas soportados |
|---|---|
| Desde | neerlandes `nl`, ingles `en`, frances `fr`, aleman `de`, italiano `it`, polaco `pl`, espanol `es` |
| Hacia | ingles `en`, frances `fr`, hindi `hi`, espanol `es` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura de red (transformer, encoder-decoder u otra), el numero de parametros ni la composicion del dataset de entrenamiento. Tampoco se especifica si hubo fases de ajuste fino con RLHF o DPO. Lo que si se detalla es la organizacion del sistema: un modelo `.bin` por direccion, acompanado de un worker `.kow` que contiene los kernels WebAssembly y las reglas linguisticas especificas de esa direccion, ambos verificados por SHA-256 antes de su uso en navegador.

La innovacion tecnica documentada se centra en la inferencia en streaming: cada actualizacion recibe la transcripcion completa hasta el momento (incluidas correcciones) y devuelve una traduccion que reemplaza a la anterior; una entrada marcada como final cierra el turno y reinicia el stream. El sistema distingue por defecto entre modo voz (transcripciones de habla) y modo escrito (texto con puntuacion), con un umbral de una sola frase que cambia el modo por defecto. Tambien existe una herramienta de escritorio (`koel-macos-arm64`, `koel-linux-x64`, `koel-windows-x64.exe`) que permite construir paquetes personalizados con las direcciones que se quieran conservar (`--export travel.bin de-en en-fr`).

## Capacidades

- Traduccion entre 25 direcciones sobre 8 idiomas, con origen restringido a nl, en, fr, de, it, pl, es y destino a en, fr, hi, es.
- Traduccion en streaming: procesamiento incremental de transcripciones con reemplazo de la traduccion anterior en cada actualizacion.
- Modos diferenciados de voz y texto escrito, con deteccion automatica para frases sueltas.
- Ejecucion 100 % local y sin conexion una vez cargado el modelo, tanto en navegador (WebAssembly) como en proceso local.
- Empaquetado selectivo: descarga de pares individuales o construccion de paquetes a medida con la herramienta de escritorio.
- API para Node.js sin dependencias de paquetes (`openTranslator`), con soporte de modo `speech` y de la bandera `final` para cerrar turnos.
- Integracion en navegador mediante un worker WebAssembly por direccion y verificacion de integridad SHA-256.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, vision ni audio.

## Casos de uso

- Subtitulos y captions en directo: el modo streaming admite actualizaciones frecuentes de la transcripcion con correcciones, con 3,37 ms de latencia mediana por actualizacion, lo que permite mostrar traducciones que se refinan a medida que llega el reconocimiento de voz sin retrasar la visualizacion.
- Apps de viaje offline: con paquetes por direccion de 17,7 a 45,7 MB (por ejemplo, en-fr ocupa 18,7 MB incluyendo el worker), la traduccion funciona sin cobertura en frases de menus, carteles o conversaciones puntuales.
- Chats multilingues en navegador: el ejemplo HTML traduce mientras se escribe; el flujo de voz y texto escrito cubre mensajes con y sin puntuacion, y todo el procesamiento ocurre en el cliente.
- Privacidad y cumplimiento normativo: al no enviar texto al servidor, es adecuado para documentos o mensajes sensibles en entornos con restricciones de transferencia de datos, como atencion al cliente interna o comunicaciones sanitarias.
- Traduccion en el cliente de aplicaciones web y Electron: el worker `.kow` y el modelo `.bin` se cargan desde un checkout local o desde Hugging Face, con verificacion SHA-256, lo que simplifica auditorias y despliegues.
- Procesamiento por lotes en escritorio: la CLI (`./koel-macos-arm64 en fr "The train arrives at noon."`) permite automatizar traducciones desde scripts y construir paquetes reducidos con `--export` para distribuir solo los idiomas necesarios.

## Benchmarks y rendimiento

La model card aporta calidad medida en chrF sobre FLORES-200 devtest (1.012 prompts por direccion) y latencia comparada con la API Translator on-device de Chrome. Los resultados publicados son:

| Metrica | Koel | Referencia Chrome Translator API |
|---|---|---|
| chrF (FLORES-200 devtest, aleman a ingles, frances a ingles e ingles a frances) | 71,70 chrF | no disponible |
| Tamano del paquete evaluado | 72,2 MB | no disponible |
| Latencia mediana por actualizacion en transcripciones de voz | 3,37 ms | 11,10 ms |
| Latencia percentil 95 en transcripciones de voz | inferior a la referencia en las 25 direcciones (valor numerico no disponible) | superior en las 25 direcciones |

La grafica de la model card situa a Koel en la frontera de Pareto entre tamano y chrF frente a 41 sistemas evaluados en el conjunto completo de FLORES-200; no se publican resultados por direccion en el extracto disponible, aunque se enlaza una seccion de resultados held-out para las 25 direcciones. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generalistas, al tratarse de un modelo de traduccion.

## Requisitos de hardware

- Inferencia local en CPU: el sistema esta disenado para ejecutarse en navegador y en proceso local, por lo que el requisito principal es el tamano del paquete (de 17,7 a 45,7 MB por direccion o 195,1 MB para las 25 direcciones, incluidos los workers WebAssembly).
- VRAM: no aplica en los modos documentados (WebAssembly y CLI local); no se indican requisitos de GPU.
- GPU recomendadas: no disponible; no se documenta aceleracion por GPU especifica.
- Compatibilidad con GPU de consumo: no disponible, no se documenta soporte de CUDA ni de otro backend acelerado.
- Opciones de despliegue documentadas: navegador con modulos WebAssembly (worker `.kow` y loader `web/loader.mjs`), API de Node.js sin dependencias (`src/index.mjs`), y binarios de escritorio para macOS arm64, Linux x64 y Windows x64.
- Latencia: 3,37 ms de mediana por actualizacion en streaming de voz sobre el banco comparativo con la API de Chrome; no se publican cifras de throughput en textos largos ni de consumo de memoria.

## Comparativa con modelos similares

| Modelo | Tamano de distribucion | Idiomas y direcciones | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koel On-Device Translate 01 | 17,7 a 45,7 MB por direccion; 195,1 MB las 25 direcciones (con runtime) | 25 direcciones sobre 8 idiomas | 71,70 chrF (FLORES-200 devtest, 3 direcciones evaluadas con detalle) | Apache-2.0 (metadatos con MPL-2.0) | Hugging Face, CLI de escritorio, demo web |
| Chrome Translator API on-device | incluida en el navegador | no disponible | no disponible | no disponible | integrada en Chrome |
| Otros modelos de traduccion neural abiertos | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos es frente a la API Translator de Chrome: en el mismo escenario de transcripciones de voz, Koel obtiene 3,37 ms de mediana frente a 11,10 ms y menor percentil 95 en las 25 direcciones evaluadas. No se dispone de datos que permitan comparar con modelos como NLLB o Marian sobre estos mismos parametros.

## Limitaciones y advertencias

- Cobertura asimetrica: el modelo traduce desde 7 idiomas hacia solo 4 de destino (en, fr, hi, es); no hay direcciones entre idiomas distintos de los destinos, lo que restringe combinaciones como de a it o es a pl.
- Sin datos de sesgo, alucinacion ni degradacion por dominio: la model card no documenta evaluaciones de sesgo ni comportamiento ante textos largos o fuera de dominio.
- Arquitectura y parametros no publicados: no es posible estimar requisitos de memoria ni auditar el proceso de entrenamiento a partir de la informacion disponible.
- Licencia: los metadatos incluyen Apache-2.0 y MPL-2.0 a la vez; conviene verificar en el repositorio que licencia aplica a los binarios `.bin` y a los workers `.kow` antes de redistribuirlos en producto.
- Reputacion y adopcion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de mantenimiento a largo plazo.
- Dependencia de la verificacion de integridad: en navegador, la carga segura de los paquetes depende de la comprobacion SHA-256 contra `web/packages.json`; distribuir los archivos por otros canales sin ese control invalida la garantia.
- Streaming: cada actualizacion debe enviar la transcripcion completa, lo que puede penalizar en textos muy largos; no se documenta el coste de memoria del stream ni un limite maximo de longitud de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KoelLabs/on-device-translate
- Demo en vivo: https://koellabs.com/demo/translate
- Modelo completo (`model.bin`): https://huggingface.co/KoelLabs/on-device-translate/resolve/main/model.bin
- Directorio de pares de idiomas: https://huggingface.co/KoelLabs/on-device-translate/tree/main/pairs
- Par ingles a frances (`en-fr.bin`): https://huggingface.co/KoelLabs/on-device-translate/resolve/main/pairs/en-fr.bin
- Paquete de cuatro direcciones (`four.bin`): https://huggingface.co/KoelLabs/on-device-translate/resolve/main/four.bin
- Worker WebAssembly de ingles a frances: https://huggingface.co/KoelLabs/on-device-translate/resolve/main/pairs/en-fr.kow
- Worker WebAssembly completo: https://huggingface.co/KoelLabs/on-device-translate/resolve/main/web/full.kow
- Binario macOS arm64: https://huggingface.co/KoelLabs/on-device-translate/resolve/main/bin/koel-macos-arm64
- Binario Linux x64: https://huggingface.co/KoelLabs/on-device-translate/resolve/main/bin/koel-linux-x64
- Binario Windows x64: https://huggingface.co/KoelLabs/on-device-translate/resolve/main/bin/koel-windows-x64.exe
