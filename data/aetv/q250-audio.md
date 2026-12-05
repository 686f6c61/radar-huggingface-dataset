# AETV/Q250-Audio

## Resumen

AETV Q250-Audio es un paquete de cuatro grafos ONNX orientado a la codificacion conjunta fuente-canal (JSCC) de audio estereo de programa a 48 kHz para el modo Q250 A/V del proyecto AETV, una iniciativa de television de radioaficionado. No se trata de un modelo de lenguaje ni de un modelo generativo generalista: es un componente de un codec neuronal de audio pensado para transmitir sonido estereo sobre canales de radio con ancho de banda muy limitado, combinando compresion neuronal y robustez frente a errores de canal en una sola etapa.

El paquete deriva del autoencoder variacional KVAE-Audio-Stereo de Kandinsky Lab, del que incluye dos grafos exportados a ONNX. Sobre esa base, el autor anade un codificador JSCC estereo v6 congelado y un decodificador ajustado finamente sobre la forma de onda especifica del canal Q250, seleccionado en el paso 600 de entrenamiento. Cada palabra de audio transporta 19.200 valores JSCC por segundo, repartidos en cuatro cuartos sobre los dos bordes del canal de imagen Q250.

Su relevancia es acotada pero clara: demuestra un pipeline de audio neuronal en tiempo real sobre hardware de radioaficionado, con validacion en una prueba de antena de 36 segundos entre Pluto y RTL-SDR usando una RTX 4090, en la que se entregaron las 576 tramas de video y los 36 segundos de estereo sin perdidas de captura. No hay datos publicados sobre idiomas, benchmarks ni rendimiento en CPU o DirectML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional (KVAE-Audio-Stereo) exportado a ONNX, con codificador JSCC estereo v6 y decodificador ajustado para el canal Q250 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 200 ms de contexto KVAE en cada extremo de la palabra, mas una palabra recibida de lookahead |
| Tipos de cuantizacion | no disponible (se distribuyen grafos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el modelo opera sobre senal de audio, no sobre texto) |
| Licencia | artistic-2.0-and-mit (licencia compuesta; ver LICENSE.md) |
| Formato de pesos | ONNX (cuatro grafos) mas manifiesto `q250-audio.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El componente central es KVAE-Audio-Stereo, un autoencoder variacional de audio estereo de Kandinsky Lab, exportado a ONNX en dos de los cuatro grafos del paquete. Sobre el se anade un codificador JSCC estereo v6 congelado, que transforma la representacion latente en una secuencia de valores transmitibles por el canal de radio, y un decodificador que se ajusto finamente sobre la forma de onda del canal Q250 con separacion de bordes a 50 kHz, eligiendose el checkpoint del paso 600. La formulacion JSCC implica que la compresion y la proteccion frente a errores de canal se optimizan conjuntamente, en lugar de encadenar un codec de fuente y un codigo de canal independientes.

La tasa es de 19.200 valores JSCC por segundo de audio, divididos en cuatro cuartos que el modem envia sobre los dos bordes del canal de imagen Q250. El runtime emplea 200 ms de contexto KVAE en cada extremo de la palabra y una palabra de lookahead, lo que introduce una latencia estructural ligada a la duracion de palabra y al contexto. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un codec de audio).

## Capacidades

- Codificacion y decodificacion de audio estereo de programa a 48 kHz para el modo Q250 A/V.
- Codificacion conjunta fuente-canal (JSCC): integra compresion y robustez de canal en una unica transformacion neuronal.
- Generacion de palabras de audio de 19.200 valores JSCC por segundo, con reparto en cuatro cuartos sobre dos bordes del canal.
- Operacion en tiempo real con contexto de 200 ms por extremo y una palabra de lookahead.
- Integracion con el ecosistema AETV mediante el Model Manager y el manifiesto `q250-audio.json`.
- Ejecucion sobre ONNX Runtime, con validacion en GPU (RTX 4090) y soporte declarado de DirectML (sin validacion en tiempo real).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto: es un componente de audio, no un modelo de lenguaje.

## Casos de uso

- Television de radioaficionado en modo Q250 A/V: el paquete proporciona el audio estereo de programa que acompania al modelo de imagen Q250, de modo que ambos extremos del enlace seleccionan Q250 A/V y obtienen video y sonido sincronizados sobre el mismo canal.
- Enlaces de emergencia con ancho de banda reducido: al integrar compresion y proteccion de canal en una sola etapa JSCC, el audio tolera condiciones de canal degradadas mejor que una cadena codec-codigo de canal separada, lo que resulta adecuado para comunicaciones de respaldo.
- Experimentacion en radio definida por software: el paquete se instala con el Model Manager de AETV y se ejecuta sobre ONNX Runtime, lo que permite reproducir la cadena completa con un Pluto como emisor y un RTL-SDR como receptor.
- Investigacion en codificacion neuronal de audio: los cuatro grafos ONNX y el manifiesto con checksums permiten analizar por separado el export de KVAE, el codificador JSCC v6 y el decodificador ajustado al canal Q250.
- Validacion de pipelines en tiempo real: la prueba documentada de 36 segundos con 576 tramas de video y 36 segundos de estereo sin perdidas de captura sirve como referencia para medir latencia y estabilidad de la cadena completa.
- Docencia y demostraciones de JSCC: el caracter abierto del proyecto y la licencia compuesta permiten usar el paquete en entornos academicos para ilustrar la diferencia entre codificacion separada y conjunta fuente-canal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la validacion en tiempo real: una RTX 4090 ejecuto simultaneamente codificacion y decodificacion Q250 durante una prueba de antena Pluto a RTL-SDR de 36 segundos, con entrega de las 576 tramas de video y de los 36 segundos de estereo sin huecos de captura ni descartes de cola. El autor indica explicitamente que el rendimiento en CPU y en DirectML queda fuera de esa validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,0 GB, pero no se desglosa el tamano por grafo ni el consumo en ejecucion.
- GPU recomendadas: RTX 4090, unica GPU con validacion en tiempo real documentada para codificacion y decodificacion simultaneas.
- Cabe en GPU de consumo: si, al menos en RTX 4090; no se documenta el comportamiento en GPU de gama inferior.
- Opciones de despliegue: ONNX Runtime (via el Model Manager de AETV o apuntando el ajuste Settings → Station → Q250 audio model al manifiesto `q250-audio.json`); se menciona DirectML como backend, sin validacion en tiempo real.
- Latencia y throughput: no se publican cifras de latencia ni de throughput; estructuralmente hay 200 ms de contexto por extremo y una palabra de lookahead, ademas de la duracion de palabra de un segundo (19.200 valores JSCC).
- CPU: el rendimiento en CPU queda fuera de la validacion del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Tasa / contexto | Licencia | Validacion en tiempo real |
|---|---|---|---|---|
| AETV Q250-Audio | Codec neuronal JSCC de audio estereo sobre ONNX | 19.200 valores JSCC/s; contexto de 200 ms por extremo | artistic-2.0-and-mit | Si, en RTX 4090 (36 s, sin perdidas) |
| kandinskylab/KVAE-Audio-Stereo | Autoencoder variacional de audio estereo (modelo base) | no disponible | no disponible en la informacion proporcionada | no disponible |
| Codecs neuronales de audio convencionales (p. ej. familia EnCodec/Opus) | Codec de fuente sin proteccion de canal integrada | no disponible | no disponible | no disponible |

La comparativa con codecs genericos es estructural: AETV Q250-Audio anade codificacion conjunta fuente-canal y un ajuste especifico al canal Q250, mientras que un codec convencional requeriria una etapa separada de correccion de errores. No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo de proposito general: solo produce y consume audio estereo para el modo Q250 A/V de AETV.
- El decodificador esta ajustado finamente sobre la forma de onda del canal Q250 con separacion de bordes a 50 kHz; su uso fuera de ese canal o de ese modo no esta validado.
- La validacion en tiempo real se limita a una RTX 4090 y a una unica prueba de 36 segundos; no hay datos de estabilidad en sesiones largas, en CPU ni en DirectML.
- La latencia estructural incluye 200 ms de contexto por extremo, una palabra de lookahead y palabras de un segundo, lo que puede ser inadecuada para aplicaciones de conversacion interactiva.
- Licencia compuesta artistic-2.0-and-mit con `license: other`: es imprescindible revisar LICENSE.md antes de cualquier uso comercial, ya que las condiciones de los componentes de Kandinsky Lab pueden imponer restricciones adicionales.
- El paquete depende del resto de la cadena AETV (modelo de imagen Q250, modem, manifiesto y Model Manager); no funciona de forma aislada.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica porque el modelo no procesa texto; cualquier evaluacion en esos terminos no aplica.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AETV/Q250-Audio
- Modelo base KVAE-Audio-Stereo: https://huggingface.co/kandinskylab/KVAE-Audio-Stereo/tree/a2de4a60e777e88896d6bab2069ad53b584e0abe
- Repositorio del proyecto AETV: https://github.com/plaingca/AETV
- Licencias de componentes: LICENSE.md (incluido en el repositorio del modelo)
- Checksums de ficheros: SHA256SUMS (incluido en el repositorio del modelo)
