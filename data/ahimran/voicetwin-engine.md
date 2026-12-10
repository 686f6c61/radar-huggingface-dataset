# ahimran/voicetwin-engine

## Resumen

VoiceTwin engine es un paquete de pesos ONNX para síntesis de voz (text-to-speech) con clonación de voz, publicado por el usuario ahimran en Hugging Face. No se trata de un modelo entrenado desde cero: todos los pesos provienen de Chatterbox-Turbo ONNX de Resemble AI (licencia MIT), y el autor únicamente ha adaptado algunos grafos ONNX para que puedan ejecutarse en el navegador mediante ONNX Runtime Web. El objetivo declarado es servir de motor al espacio VoiceTwin, una aplicación web que clona una voz a partir de unos 10 segundos de audio y ejecuta la inferencia íntegramente en el navegador del visitante.

La arquitectura subyacente es la de Chatterbox-Turbo, un sistema TTS con componentes separados de codificador de voz, decodificador condicional y modelo de lenguaje, empaquetados aquí como ficheros ONNX cuantizados (q4 y q4f16). El repositorio ocupa aproximadamente 1 GB y solo declara soporte para inglés. La relevancia de esta ficha es limitada: se trata de una redistribución con modificaciones de compatibilidad, no de una contribución de investigación ni de un modelo nuevo.

La fecha de creación del repositorio (2026-12-08) y la ausencia total de descargas y likes indican que es un artefacto reciente y sin adopción pública. Cualquier evaluación técnica debe remitirse al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema TTS de Chatterbox-Turbo: modelo de lenguaje + codificador de voz + decodificador condicional (grafos ONNX independientes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 y q4f16 (modelo de lenguaje en ambas variantes); fp16 para embeddings; q4 para codificador y decodificador |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime, onnxruntime-web) |
| Tamano del repositorio | aproximadamente 1.0 GB |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento alguno: el autor afirma explícitamente que ningún peso fue reentrenado ni modificado en valor. Los componentes son el modelo de lenguaje (`language_model_q4f16` para GPU y `language_model_q4` para WebAssembly), el codificador de voz (`speech_encoder_q4`), el decodificador condicional (`conditional_decoder_q4`), los embeddings (`embed_tokens_fp16`) y el tokenizador, todos heredados de ResembleAI/chatterbox-turbo-ONNX en la revisión `d21799bd0354adb85e348b8a0442a8405110a2cf`.

La única innovación técnica es de compatibilidad: en las variantes q4 se sustituye la operación `GatherBlockQuantized` por una tabla en fp16 más `Gather` y `Cast`, porque WebAssembly no dispone de esa operación, y se ajusta `MatMulNBits` con `accuracy_level=4`. El autor indica que las tablas sustituidas se verificaron contra las originales, obteniendo los mismos tokens de voz y la misma transcripción (Whisper) para la misma entrada. No se detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO, ya que eso correspondería a la model card del modelo base, no incluida en la información disponible.

## Capacidades

- Síntesis de voz a partir de texto en inglés.
- Clonación de voz con aproximadamente 10 segundos de audio de referencia.
- Ejecución en navegador: WebGPU para el modelo de lenguaje y WebAssembly para el resto de componentes.
- Inferencia local en el dispositivo del visitante, sin envío de audio a servidores (según la descripción del espacio).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz.
- No se documenta multilingüismo: solo inglés.

## Casos de uso

- Clonación de voz en aplicaciones web sin backend: el paquete ONNX permite ejecutar el pipeline completo en el navegador, de modo que el audio del usuario no sale de su equipo, lo que simplifica el cumplimiento de privacidad.
- Demos interactivas de TTS: un espacio de Hugging Face o una página estática puede ofrecer síntesis de voz con voz personalizada sin coste de GPU en servidor, usando WebGPU cuando esté disponible.
- Prototipado de asistentes de voz personales: un desarrollador puede integrar el motor en una aplicación de escritorio o web para generar respuestas habladas con la voz del propio usuario.
- Accesibilidad: lectura en voz alta de contenido web con una voz clonada del usuario, útil para personas que pierden capacidad de habla y quieren conservar su timbre.
- Generación de audiolibros o pódcast de prueba: con la debida autorización, producir narraciones con una voz concreta para validar guiones antes de una grabación profesional.
- Investigación sobre TTS en el edge: servir de base para experimentos de cuantización y despliegue ONNX en WebGPU, comparando latencia y calidad frente a la variante q4 en WebAssembly.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (MOS, WER, similitud de hablante) ni comparaciones cuantitativas; solo menciona una verificación cualitativa de equivalencia de tokens y transcripción tras la sustitución de operaciones.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa aproximadamente 1 GB, por lo que en GPU el consumo de memoria será del orden de ese tamaño más los búferes de activación, sin cifra oficial.
- GPU recomendadas: no se especifican. El diseño apunta a WebGPU en el navegador, lo que en la práctica implica GPUs integradas o dedicadas compatibles con WebGPU (por ejemplo, arquitecturas recientes de Intel, AMD, NVIDIA o Apple).
- Cabe en GPU de consumo: sí, por tamaño del paquete, aunque no hay requisitos mínimos publicados.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WebAssembly) es el objetivo declarado; ONNX Runtime nativo sería plausible pero no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VoiceTwin engine (este) | no disponible | no disponible | MIT | ONNX | Redistribución adaptada de Chatterbox-Turbo para navegador |
| ResembleAI/chatterbox-turbo-ONNX | no disponible | no disponible | MIT | ONNX | Modelo base original, sin adaptaciones para WebAssembly |
| Otros TTS con clonación (p. ej. XTTS, Bark) | no disponible en la informacion proporcionada | no disponible | variable | variable | No se aportan datos comparativos en la información disponible |

La comparación cuantitativa con alternativas no está disponible; la única referencia fiable es el modelo base, del que este repositorio solo difiere en las operaciones adaptadas.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de calidad en otros idiomas.
- Riesgo de uso indebido: la clonación de voz exige consentimiento explícito; el autor advierte de clonar únicamente la propia voz o una voz con permiso.
- No hay métricas publicadas de calidad, similitud de hablante ni robustez ante ruido en la referencia.
- Las modificaciones de grafos (sustitución de `GatherBlockQuantized`) podrían introducir diferencias numéricas no cuantificadas más allá de la comprobación cualitativa mencionada.
- Repositorio sin descargas ni validación comunitaria; no debe tratarse como referencia estable en producción.
- La licencia MIT permite uso comercial, pero los derechos del trabajo original corresponden a Resemble AI y conviene conservar la atribución.
- No se documentan sesgos; al ser un modelo de voz, pueden aparecer sesgos de acento y prosodia heredados del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahimran/voicetwin-engine
- Modelo base: https://huggingface.co/ResembleAI/chatterbox-turbo-ONNX
- Espacio VoiceTwin: https://huggingface.co/spaces/akborimranfortest/VoiceTwin
