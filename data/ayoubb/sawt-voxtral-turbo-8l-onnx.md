# ayoubb/sawt-voxtral-turbo-8l-onnx

## Resumen

Sawt Voxtral-Turbo 8L es una exportación a ONNX de 4 bits del modelo de reconocimiento automático del habla `ayoubb/moulsot-voxtral-turbo-8l-250h`, desarrollada por el usuario ayoubb. Se trata de un modelo destilado de 8 capas orientado a transcripción en tiempo real de dariya marroquí, francés, inglés y español, entrenado sobre aproximadamente 250 horas de audio de Marruecos y Europa. Su rasgo diferencial es que está empaquetado para ejecutarse íntegramente en el navegador mediante WebGPU y WASM, sin servidor ni envío de audio a terceros.

La arquitectura combina un codificador de audio convolucional causal con RoPE de 32 capas, un adaptador con reducción de muestreo 4x y un decodificador de 8 capas con atención GQA y AdaRMSNorm. El vocabulario del `lm_head` y de la tabla de embeddings se ha podado sin pérdida hasta 99.840 tokens, y los pesos se cuantizan en formato `MatMulNBits` afín con bloques de 32, lo que reduce el paquete completo a unos 1,53 GB.

El modelo es relevante porque cubre un hueco poco atendido: ASR de bajo coste para dariya (código ISO `ary`), una variedad lingüística con escasos recursos, junto con las lenguas coloniales y europeas habituales en el contexto marroquí. La licencia Apache 2.0 y el formato ONNX portátil facilitan su integración en aplicaciones web y su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador convolucional causal + encoder de audio RoPE de 32 capas + adaptador con downsample 4x + decodificador de 8 capas GQA con RoPE y AdaRMSNorm |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 afín (`MatMulNBits`, bloque 32) para encoder, decoder y embeddings |
| Idiomas soportados | ar, ary (dariya marroquí), fr, en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado) + binario de embeddings + JSON de metadatos |

## Arquitectura y entrenamiento

El modelo sigue un esquema tipo Voxtral adaptado a un tamaño reducido. El front-end de audio es un stem convolucional causal seguido de un encoder de 32 capas con codificación posicional rotatoria (RoPE) y una etapa de reducción de muestreo 4x; después, un adaptador proyecta las representaciones hacia el decodificador. El decodificador consta de 8 capas con atención de grupos de consultas (GQA), RoPE y AdaRMSNorm, con dos configuraciones de latencia indicadas en los metadatos: 240 ms y 480 ms. La salida se genera mediante `argmax` sobre un `lm_head` podado a 99.840 tokens.

El entrenamiento se realizó sobre aproximadamente 250 horas de audio marroquí y europeo, según la model card. No se especifican el número de tokens de texto, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; estos datos no están disponibles. La innovación principal del artefacto es el proceso de exportación: poda sin pérdida del vocabulario Tekken (tabla de decodificación de bytes para ar, fr, en y es), cuantización afín Q4 con bloques de 32 pensada para una desquantización rápida en JavaScript, y empaquetado de la filterbank mel Slaney 128x201 exacta junto con los metadatos de padding y retardo para reproducir el preprocesado en el navegador.

## Capacidades

- Reconocimiento automático del habla en tiempo real para dariya marroquí, árabe, francés, inglés y español.
- Transcripción con dos modos de latencia configurables (240 ms y 480 ms).
- Ejecución íntegra en el navegador mediante WebGPU y WASM, sin servidor.
- Procesamiento local y privado del audio (no se envía a ningún backend).
- Decodificación de bytes mediante tabla Tekken podada para los cuatro idiomas.
- Preprocesado de audio reproducible en cliente gracias a la filterbank mel incluida en los metadatos.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento explícito.

## Casos de uso

- Subtitulado en directo de reuniones y clases: el modelo transcribe audio de micrófono con latencia de 240 o 480 ms y puede integrarse en una aplicación web que muestre subtítulos sin enviar datos a un servidor.
- Dictado por voz en aplicaciones web: un editor de texto o un formulario puede incorporar transcripción local en dariya, francés o español, útil en entornos con conectividad limitada o requisitos de privacidad.
- Atención al cliente en Marruecos: permite transcribir llamadas o mensajes de voz en dariya y francés para alimentar un sistema de tickets o análisis de sentimiento, manteniendo el audio en el dispositivo del agente.
- Accesibilidad para personas con discapacidad auditiva: generación de subtítulos en tiempo real en navegador para contenidos multimedia en árabe marroquí y lenguas europeas.
- Investigación lingüística sobre dariya: recopilación y transcripción de corpus orales de bajo recurso, con la ventaja de que la licencia Apache 2.0 permite redistribuir derivados.
- Herramientas educativas offline: aplicaciones de aprendizaje de lenguas que evalúan la pronunciación o transcriben ejercicios orales sin depender de la nube, gracias al paquete ONNX de 1,53 GB que puede cachearse en el cliente.
- Análisis de contenido audiovisual: transcripción por lotes de archivos de audio en un pipeline local con ONNX Runtime, sin coste de API y con control total sobre los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete completo ocupa aproximadamente 1,53 GB, por lo que la inferencia requiere al menos esa cantidad de memoria disponible para los pesos cuantizados.
- En navegador, se recomienda un dispositivo con WebGPU habilitado; el rendimiento depende del backend gráfico y de la implementación de `MatMulNBits` en el runtime.
- En GPU de escritorio, una tarjeta con 4 GB o más de VRAM debería ser suficiente para cargar el modelo cuantizado; no se dispone de cifras oficiales de consumo.
- Cabe en GPU de consumo como la RTX 3060, RTX 4060 o superiores, así como en portátiles con gráficas integradas modernas mediante WASM, aunque con mayor latencia.
- Opciones de despliegue: ONNX Runtime (WebGPU o WASM) en navegador, ONNX Runtime nativo en servidor, y potencialmente otros runtimes compatibles con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- No se publican cifras de latencia ni de throughput más allá de las ventanas de 240 ms y 480 ms del decodificador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Sawt Voxtral-Turbo 8L ONNX | no disponible (8 capas de decodificador) | no disponible | ar, ary, fr, en, es | Apache 2.0 | ONNX Q4 |
| Whisper small | 244 M | 30 s de audio | multilingue (99 idiomas) | MIT | safetensors, GGUF, ONNX |
| Whisper medium | 769 M | 30 s de audio | multilingue (99 idiomas) | MIT | safetensors, GGUF, ONNX |
| Voxtral Mini (Mistral) | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | safetensors |

La comparación es orientativa: Whisper no está especializado en dariya y su ventana de audio es fija de 30 segundos, mientras que Sawt está destilado y optimizado para streaming en navegador. No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo destilado de 8 capas: la precisión puede ser inferior a la de modelos ASR de mayor tamaño, especialmente en audio con ruido o acentos no vistos.
- Entrenado sobre unas 250 horas, un volumen reducido frente a corpus multilingües masivos; el rendimiento fuera del dominio marroquí y europeo puede degradarse.
- La cobertura de dariya depende de la calidad y variedad del corpus de entrenamiento; no se documentan métricas de error por idioma.
- Riesgo de alucinación en pasajes ambiguos o con silencio, habitual en modelos de secuencia a secuencia.
- La cuantización Q4 puede introducir pérdida de precisión respecto al modelo original en safetensors.
- El soporte en navegador depende de WebGPU y de la implementación del runtime; en dispositivos antiguos puede no funcionar o ser lento.
- No se documentan sesgos específicos, pero al entrenarse con audio de Marruecos y Europa puede infrarepresentar otras variedades del árabe.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el modelo en el dominio concreto antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayoubb/sawt-voxtral-turbo-8l-onnx
- Modelo base: https://huggingface.co/ayoubb/moulsot-voxtral-turbo-8l-250h
- Demo en navegador: https://sawtma.vercel.app
