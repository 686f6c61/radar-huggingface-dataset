# Ashmeet21/gurbani-kirtan-model

## Resumen

Gurbani kirtan speech model es un modelo de reconocimiento automático del habla (ASR) especializado en panyabí, derivado de `surindersinghssj/indicconformer-pa-v3-kirtan`, que a su vez es un ajuste fino del modelo de AI4Bharat `indicconformer_stt_pa_hybrid_ctc_rnnt_large`. Lo publica el usuario Ashmeet21 y su propósito es alimentar los subtítulos en directo de kirtan (recitación cantada de himnos sij) en la aplicación Gurbani Reader, que se ejecuta íntegramente en el navegador mediante onnxruntime-web, sin enviar audio a ningún servidor.

La contribución principal del autor no es un nuevo entrenamiento, sino una conversión a ONNX con cuantización dinámica de pesos a 8 bits (QInt8, per-channel) sobre las operaciones MatMul y Gemm, seguida de un troceado del fichero resultante en dos partes de 94 MB que, unidas, forman un único `model.onnx` de 187 MB (sha256 `908fb8736bf43243d35d90c180789e7990c959b8e7502b5a8e96d1a3540cb381`). El repositorio ocupa 0,4 GB e incluye además `tokens.txt` con la lista de tokens propia del modelo.

Es relevante por dos motivos: demuestra un patrón de despliegue de ASR en el cliente (privacidad por diseño, sin coste de inferencia en servidor) y documenta de forma reproducible el pipeline de cuantización y particionado, lo que facilita replicar el proceso con otros checkpoints de la familia IndicConformer. El modelo está pensado para un dominio acústico muy concreto, el canto devocional, y no como un ASR generalista de panyabí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (IndicConformer, cabecera CTC; el checkpoint original es híbrido CTC+RNNT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la información disponible) |
| Tipos de cuantizacion | INT8 dinámica, per-channel, sobre MatMul y Gemm (onnxruntime 1.31) |
| Idiomas soportados | panyabí (pa) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero de 187 MB dividido en `model.onnx.part0` y `model.onnx.part1`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es IndicConformer, la variante de Conformer que AI4Bharat desarrolló para lenguas índicas dentro de su familia de ASR. El checkpoint original `indicconformer_stt_pa_hybrid_ctc_rnnt_large` combina una cabecera CTC con una cabecera RNNT (transducer); el fichero del que deriva este modelo, `onnx-pa-only/fp32/indicconformer-pa-ctc.onnx`, conserva la cabecera CTC para el idioma panyabí. El ajuste fino intermedio de Surinder Singh (`indicconformer-pa-v3-kirtan`, commit `aab3be661f94f97ec0d74a587eb1ca01780e75f0`) adapta el modelo al dominio del kirtan, es decir, a voz cantada con acompañamiento instrumental y a la fonética particular del gurbani.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, ni sobre si se aplicaron técnicas de alineación forzada, aumento de datos o decodificación con modelo de lenguaje. La innovación técnica documentada por el autor de este repositorio es exclusivamente de despliegue: cuantización dinámica a INT8 con `quantize_dynamic` limitada a las operaciones MatMul y Gemm, y división del binario con `split -b 94000000` para sortear límites de tamaño en la entrega de artefactos. El resultado se ejecuta con onnxruntime-web, lo que implica decodificación CTC greedy o con prefijos en el cliente.

## Capacidades

- Reconocimiento de voz en panyabí, con especialización en canto devocional sij (kirtan) y recitación de gurbani.
- Transcripción en streaming o por segmentos dentro del navegador mediante onnxruntime-web, con el audio procesado localmente.
- Salida CTC: al no incluir la cabecera RNNT en el fichero convertido, la decodificación disponible es la de la cabecera CTC.
- Ejecución sin conexión y sin backend: el modelo y la tokenización (`tokens.txt`) se sirven como activos estáticos.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada más allá del propio ASR, ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al panyabí; no hay indicios de transferencia a otras lenguas índicas en este artefacto.

## Casos de uso

- Subtitulado en directo de kirtan en la web: el modelo transcribe la recitación en el propio navegador y alimenta los subtítulos de la aplicación Gurbani Reader, de modo que el audio del usuario nunca sale del dispositivo y no se incurre en costes de GPU en servidor.
- Aplicaciones religiosas y de estudio del gurbani: transcripción de grabaciones de sesiones de kirtan para generar índices buscables por texto, aprovechando que el modelo está ajustado al vocabulario y la fonética de los himnos.
- Archivo y accesibilidad de grabaciones históricas: conversión de cintas o directos de kirtan en transcripciones para personas con discapacidad auditiva, con la ventaja de que el procesado puede hacerse por lotes en local sin depender de una API externa.
- Herramientas de escritorio o extensiones de navegador con privacidad estricta: cualquier producto que requiera ASR de panyabí en un entorno sin conectividad o con requisitos de cumplimiento que prohíban enviar audio a terceros.
- Investigación en ASR de dominio cantado: el checkpoint sirve como línea base para estudiar el impacto de la cuantización INT8 per-channel en la tasa de error de un modelo Conformer sobre voz cantada.
- Prototipado rápido de demos web: al ser un único ONNX de 187 MB dividido en dos partes, se puede desplegar en un CDN estático y cargar con onnxruntime-web sin infraestructura de inferencia dedicada.
- Evaluación comparativa de pipelines de cuantización: útil para medir la degradación de precisión de `quantize_dynamic` con `op_types_to_quantize=["MatMul","Gemm"]` frente al checkpoint fp32 de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER, CER ni comparaciones con otros sistemas, ni tampoco latencias o throughput medidos.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario principal, ya que la inferencia se ejecuta en el navegador con onnxruntime-web (WebAssembly o WebGPU según configuración). El fichero ONNX pesa 187 MB, por lo que la huella de memoria residente será del orden de varios cientos de MB sumando activaciones y buffers.
- GPU recomendadas: no disponible. Al ser un despliegue de cliente, el rendimiento depende del hardware del usuario; en servidor, una GPU de gama media bastaría para un modelo Conformer de este tamaño, pero no hay datos publicados.
- GPU de consumo: no hay requisitos documentados; el artefacto está pensado para ejecutarse en el dispositivo del usuario final, incluidos portátiles y móviles modernos.
- Opciones de despliegue: onnxruntime-web (navegador), onnxruntime nativo para Python/C++ y cualquier runtime compatible con ONNX. No se documenta conversión a GGUF ni soporte específico de vLLM, llama.cpp, Ollama o TGI, que además no son el entorno natural para un modelo ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gurbani kirtan speech model (este) | no disponible | no disponible | pa | Apache-2.0 | ONNX INT8 | Ajustado a kirtan, pensado para navegador |
| surindersinghssj/indicconformer-pa-v3-kirtan | no disponible | no disponible | pa | no disponible en la información | ONNX fp32 | Modelo base del que deriva este artefacto |
| AI4Bharat indicconformer_stt_pa_hybrid_ctc_rnnt_large | no disponible | no disponible | pa (multilingüe índico en la familia) | no disponible en la información | no disponible | Checkpoint original híbrido CTC+RNNT |
| Whisper large-v3 | 1.550 M | 30 s de audio | multilingüe | MIT | safetensors, GGUF, etc. | ASR generalista; no especializado en kirtan |

La comparación cuantitativa de precisión no es posible con los datos disponibles; las diferencias principales frente a alternativas generalistas como Whisper son la especialización de dominio, el tamaño reducido del artefacto y el enfoque de ejecución en cliente.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste fino está orientado a kirtan y gurbani; el rendimiento en panyabí conversacional general no está documentado y probablemente sea inferior al de un ASR generalista.
- Sin métricas publicadas: no hay WER ni CER que permitan estimar la calidad real, ni comparación entre la versión INT8 y el fp32 de origen.
- La cuantización dinámica INT8 puede degradar la precisión en fonemas poco frecuentes; no se documenta ninguna evaluación de ese impacto.
- Riesgo de alucinación inherente a los modelos CTC: en pasajes instrumentales o con coro puede emitir texto espurio, y la decodificación sin modelo de lenguaje externo no corrige esas salidas.
- El artefacto distribuido contiene solo la cabecera CTC; quien necesite la precisión del decodificador RNNT del checkpoint original tendrá que recurrir al modelo base.
- El modelo se entrega troceado en dos ficheros que deben concatenarse en el orden correcto; un ensamblado erróneo produce un binario inválido sin aviso claro.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del checkpoint de AI4Bharat del que deriva, no documentadas en la información disponible.
- Sin garantías de mantenimiento: 0 descargas y 0 likes en el momento de la consulta, y sin documentación sobre evaluación o soporte.
- El procesado de audio en el navegador depende de las capacidades del dispositivo del usuario; no hay datos de latencia que permitan garantizar una experiencia en tiempo real en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashmeet21/gurbani-kirtan-model
- Modelo base: https://huggingface.co/surindersinghssj/indicconformer-pa-v3-kirtan
- Aplicación Gurbani Reader: https://gurbani-reader.netlify.app
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de AI4Bharat (referencia del checkpoint original `indicconformer_stt_pa_hybrid_ctc_rnnt_large`): no disponible en la información proporcionada
- Paper de IndicConformer: no disponible en la información proporcionada
