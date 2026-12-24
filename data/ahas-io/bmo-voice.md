# ahas-io/bmo-voice

## Resumen

BMO voice es un modelo de conversion de voz (voice conversion) basado en RVC v2, desarrollado por el usuario ahas-io para el servidor de voz de la plataforma BMO. Se trata de un modelo Applio RVC v2 entrenado sobre las lineas grabadas del personaje BMO, aplicado sobre la voz base `F1` de Supertonic en coreano. El repositorio ocupa 0,2 GB y contiene tres artefactos: `voice.toml` (ajustes del servidor de voz), `model.pth` (pesos RVC v2) y `model.index` (indice de caracteristicas).

El modelo sustituye a la voz anterior basada en Fish S2-Pro, que fue retirada el 18 de diciembre de 2026 y cuyos archivos se eliminaron del repositorio. Su relevancia es limitada: no es un modelo de proposito general sino un artefacto de produccion interno de una plataforma concreta, con cero descargas y cero likes en el momento de la consulta. La etiqueta de pipeline en Hugging Face es text-to-speech, aunque tecnicamente se trata de conversion de voz sobre una voz base ya sintetizada.

El modelo base declarado en los metadatos de Hugging Face es `fishaudio/s2-pro`, coherente con el historial del repositorio, si bien la implementacion actual es RVC v2 y ya no depende de los pesos de Fish.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion, generador neuronal con indice de caracteristicas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (conversion de voz, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | fish-audio-research-license |
| Formato de pesos | PyTorch (`model.pth`) e indice de caracteristicas (`model.index`); configuracion en `voice.toml` |

## Arquitectura y entrenamiento

El modelo es un RVC v2 (Retrieval-based Voice Conversion) generado con Applio, el entorno de entrenamiento y inferencia derivado de RVC. En este esquema, un extractor de caracteristicas de contenido (tipicamente HuBERT) codifica el audio fuente y un generador neuronal lo recodifica con el timbre del hablante objetivo, apoyandose en un indice de caracteristicas (`model.index`) que recupera vectores proximos del hablante objetivo para mejorar la similitud de timbre.

El checkpoint se identifica como `bmo-rvc_200e_5000s`, lo que indica 200 epocas de entrenamiento sobre 5000 segmentos o pasos de audio (la nomenclatura del autor no permite distinguir con certeza cual de las dos interpretaciones aplica). Los datos de entrenamiento son las lineas grabadas del personaje BMO. El autor no documenta el numero de tokens ni la duracion total del dataset, ni si se aplico alguna fase de ajuste fino adicional o post-procesado.

En produccion, la conversion no se aplica a una grabacion humana sino a la salida de la voz `F1` de Supertonic en coreano; sobre esa salida se aplican los parametros de `voice.toml` (motor, voz base, idioma, tono o pitch, tasa del indice y nivel de proteccion).

## Capacidades

- Conversion de voz (timbre) hacia la voz del personaje BMO a partir de audio de entrada ya sintetizado.
- Control de tono (pitch) y de tasa de recuperacion del indice (`index rate`) mediante configuracion.
- Ajuste de proteccion (`protect`) para limitar artefactos y preservar rasgos del audio fuente.
- Integracion directa con el servidor de voz de la plataforma BMO mediante el archivo `voice.toml`.
- Soporte de coreano como idioma principal del pipeline de voz.
- No es un modelo de generacion de texto: no tiene razonamiento, codigo, matematicas, tool calling, modo thinking ni capacidades de agente.

## Casos de uso

- Servidor de voz de la plataforma BMO: el instalador descarga `voice.toml`, `model.pth` y `model.index` y los registra como la voz `bmo`; es el caso de uso para el que el modelo fue creado y el unico documentado por el autor.
- Personaje sintetico en aplicaciones conversacionales: sobre la salida de la voz `F1` de Supertonic en coreano, la conversion RVC aporta el timbre de BMO sin cambiar el contenido linguistico.
- Localizacion al ingles de una voz de personaje existente: la etiqueta de idioma incluye `en`, de modo que el mismo timbre puede aplicarse sobre audio fuente en ingles, siempre que la voz base y el `voice.toml` se reajusten.
- Prototipado de voces para un asistente conversacional: al ser un artefacto de 0,2 GB, cabe en un equipo de desarrollo y permite iterar sobre `pitch`, `index rate` y `protect` sin reentrenar.
- Evaluacion de sustitucion de motor TTS: el repositorio documenta la migracion de Fish S2-Pro a RVC v2, lo que sirve como referencia tecnica para comparar ambos enfoques en el mismo servidor.
- Demo y pruebas de integracion en CI de la plataforma BMO: el conjunto de tres archivos permite reproducir el estado exacto de la voz `bmo` en un entorno de pruebas.
- No se recomienda su uso fuera de ese servidor: no hay documentacion, benchmarks ni soporte de la comunidad para otros pipelines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta metricas objetivas de similitud de voz (SIM, EER), MOS, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion. El repositorio pesa 0,2 GB, lo que sugiere que los pesos caben en cualquier GPU con al menos 2-4 GB de VRAM, aunque el pico real depende del extractor de caracteristicas y del modelo de voz base (Supertonic `F1`) que se ejecute en paralelo.
- GPU recomendadas: no disponibles. Por tamano, el artefacto es apto para GPU de consumo; no hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: previsiblemente si, dada la ausencia de pesos grandes (0,2 GB totales), aunque no hay medicion confirmada.
- Opciones de despliegue: el entorno documentado es Applio con RVC v2 y el servidor de voz propio de la plataforma BMO. No hay instrucciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo que permitan compararlo con alternativas. A nivel categorial se puede situar frente a:

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| ahas-io/bmo-voice | RVC v2 (conversion de voz) | 0,2 GB de repo | fish-audio-research-license | Repositorio Hugging Face, uso previsto interno de la plataforma BMO |
| Modelos RVC v2 genericos de la comunidad | Conversion de voz | no disponible | Variable | Amplia distribucion en plataformas de intercambio de modelos |
| Voz anterior Fish S2-Pro del mismo proyecto | TTS/voice design | no disponible | fish-audio-research-license | Retirada el 18-12-2026 |
| Voz base Supertonic `F1` (usada como fuente) | TTS | no disponible | no disponible | Integrada en el servidor de voz de la plataforma |

No hay datos publicados de parametros, contexto, calidad subjetiva ni benchmarks para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia `fish-audio-research-license`: es una licencia orientada a investigacion, por lo que el uso comercial requiere revision y posible autorizacion expresa; no es equivalente a Apache 2.0 ni a MIT.
- Uso restringido en la practica: el autor lo describe como la voz del servidor de la plataforma BMO, dirigida a sus propias lineas grabadas de personaje; el alcance fuera de ese contexto no esta definido.
- Datos de voz del personaje: el checkpoint se entreno con lineas grabadas de BMO, lo que anade consideraciones de derechos sobre la voz y el personaje que la licencia del repositorio no resuelve.
- Sin datos de robustez: no hay evaluacion de artefactos, naturalidad ni comportamiento ante cambios de idioma o de voz base.
- Dependencia del pipeline: cualquier uso fuera de Applio RVC v2 y del servidor BMO exige reconfigurar `voice.toml` (motor, voz base, idioma, pitch, index rate y protect) sin documentacion de referencia.
- Eleccion de idioma: la fuente es coreana y solo se declara soporte de coreano e ingles; el rendimiento en otros idiomas no esta verificado.
- Riesgo de alucinacion de contenido: en conversion de voz no aplica igual que en un LLM, pero el modelo puede distorsionar la inteligibilidad del audio fuente con valores agresivos de pitch o index rate.
- Estado de mantenimiento: el proyecto ya retiro una voz previa (Fish S2-Pro) y no consta hoja de ruta ni changelog publico.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- [Hugging Face: ahas-io/bmo-voice](https://huggingface.co/ahas-io/bmo-voice)
- [Modelo base declarado: fishaudio/s2-pro](https://huggingface.co/fishaudio/s2-pro)
