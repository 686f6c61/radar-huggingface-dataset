# konstbet/parakeet-ctc-0.6b-ja-dialogue-onnx

## Resumen

`konstbet/parakeet-ctc-0.6b-ja-dialogue-onnx` es una exportación ONNX del cabezal CTC del modelo `dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue`, un ajuste fino de DeNA AI sobre `nvidia/parakeet-tdt_ctc-0.6b-ja` orientado al reconocimiento de voz en diálogos en japonés. El resultado es un modelo de reconocimiento automático del habla (ASR) de aproximadamente 0,6 mil millones de parámetros, empaquetado en un único fichero ONNX cuantizado a q4 de 486 MB, pensado para ejecutarse en el navegador mediante Transformers.js y WebGPU.

La relevancia de esta variante radica en dos factores. Por un lado, el ajuste fino de DeNA AI está entrenado para devolver una transcripción vacía ante audio que solo contiene ruido, en lugar de alucinar texto, lo que lo hace adecuado para subtitulado en directo sobre audio de pestañas, música de fondo o entornos ruidosos. Por otro lado, la exportación a ONNX con cuantización q4 y su integración con la interfaz estándar de Parakeet (`AutoProcessor`, `AutoTokenizer`, `AutoModelForCTC`) permiten desplegar ASR japonés en cliente sin infraestructura de servidor.

El modelo está licenciado bajo CC BY 4.0, es monolingüe en japonés y su uso previsto declarado son los subtítulos en vivo en dispositivo. Se trata de un artefacto derivado: el autor de la exportación es `konstbet`, mientras que los pesos originales proceden de NVIDIA y DeNA AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT-CTC (encoder FastConformer con cabezal CTC), exportado a ONNX |
| Parametros totales | 0,6 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente del encoder; la salida es `frames/8`) |
| Tipos de cuantizacion | q4 (MatMulNBits, block 32, simetrica); pesos exportados desde fp16 |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`onnx/model_q4.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es un Parakeet TDT-CTC de NVIDIA, una arquitectura de ASR basada en encoder FastConformer con un cabezal CTC (y en el modelo original, tambien un decodificador TDT). Esta exportación concreta contiene unicamente el grafo CTC, con una entrada `input_features` de tipo float32 con forma `[batch, frames, 80]` correspondiente a las características mel del `ParakeetProcessor` en orden temporal, y una salida `logits` de tipo float32 con forma `[batch, frames/8, 3073]`, donde el id 3072 corresponde al token blank. El tokenizer y el preprocesador siguen la interfaz publicada de Parakeet CTC.

El ajuste fino de DeNA AI sobre el que se basa esta exportación fue entrenado con Common Voice, el split de entrenamiento de FLEURS, voz sintetica y audio que solo contiene ruido. Esta ultima componente es la que permite que el modelo devuelva una transcripcion vacia ante audio sin habla, en lugar de generar texto alucinado. Los pesos se exportaron desde el checkpoint NeMo en fp16 y se cuantizaron a q4; segun el autor, los ids de token en decodificacion voraz coinciden con la exportacion fp32 en los clips de evaluacion. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en japones a partir de audio mono a 16 kHz en formato Float32Array.
- Decodificacion CTC con vocabulario de 3073 entradas (incluido el token blank en el id 3072).
- Deteccion de audio sin habla: devuelve transcripcion vacia ante ruido, musica o silencio, en lugar de alucinar texto.
- Robustez declarada ante audio ruidoso, incluyendo audio de pestañas del navegador y lechos musicales.
- Ejecucion en navegador mediante Transformers.js con backend WebGPU y dtype q4.
- Compatibilidad directa con las clases `AutoProcessor`, `AutoTokenizer` y `AutoModelForCTC` de Transformers.js.
- No soporta tool calling, function calling, agentes, vision, audio de entrada mas alla de la transcripcion ni modo de razonamiento explicito.

## Casos de uso

- Subtitulado en vivo en el navegador: el modelo puede transcribir audio capturado por el microfono o por una pestaña y renderizar subtitulos en tiempo real, ya que el grafo ONNX q4 de 486 MB cabe en memoria del cliente y se ejecuta sobre WebGPU sin backend.
- Transcripcion de reuniones y videollamadas en japones: al devolver transcripcion vacia ante silencios y ruido, evita insertar texto fantasma en las pausas, lo que reduce la necesidad de postprocesado para limpiar la salida.
- Accesibilidad en contenido audiovisual japones: generacion de subtitulos para videos, podcasts o retransmisiones donde no existe pista de subtitulos, aprovechando la tolerancia declarada a musica de fondo.
- Prototipado rapido de interfaces de voz: al integrarse con la API estandar de Transformers.js, permite validar un pipeline de ASR japones en una aplicacion web sin desplegar servidores de inferencia.
- Procesamiento por lotes en cliente de grabaciones cortas: transcripcion de notas de voz o clips en aplicaciones web progresivas, manteniendo el audio en el dispositivo y evitando enviar datos a un servidor.
- Filtrado y segmentacion de audio: la salida vacia ante ruido puede usarse como senal auxiliar para detectar segmentos sin habla antes de pasarlos a un modelo mayor o a un sistema de diarizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los ids de token en decodificacion voraz coinciden con la exportacion fp32 en los clips de evaluacion, sin aportar metricas como WER, CER ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para los pesos q4 (486 MB) mas el estado de activaciones y buffers del encoder; el consumo real depende de la longitud del audio de entrada.
- GPU recomendadas: cualquier GPU con soporte de WebGPU para el caso de navegador; en servidor, GPU con suficiente memoria para el grafo ONNX (cualquier GPU consumer moderna es suficiente por tamano).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer reciente, dado el tamano de 486 MB del fichero q4.
- Opciones de despliegue: Transformers.js con WebGPU (soporte declarado); al ser un grafo ONNX estandar, es tecnicamente desplegable con ONNX Runtime, aunque la model card solo documenta el uso via Transformers.js.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `konstbet/parakeet-ctc-0.6b-ja-dialogue-onnx` | 0,6 B | no disponible | ja | CC BY 4.0 | ONNX q4 | Exportacion CTC para Transformers.js; entrenado para no alucinar ante ruido |
| `dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue` | 0,6 B | no disponible | ja | no disponible en la informacion proporcionada | NeMo (checkpoint original) | Modelo base del ajuste fino; incluye cabezal TDT ademas de CTC |
| `nvidia/parakeet-tdt_ctc-0.6b-ja` | 0,6 B | no disponible | ja | no disponible en la informacion proporcionada | NeMo | Modelo original de NVIDIA sin el ajuste fino para dialogo |

## Limitaciones y advertencias

- Modelo monolingue en japones: no transcribe otros idiomas y no se ha documentado comportamiento multilingue.
- Es una exportacion derivada: los pesos proceden de NVIDIA y DeNA AI; el autor de la exportacion es `konstbet`. Cualquier problema de calidad del reconocimiento es atribuible al modelo base, no a la cuantizacion, segun la model card.
- La cuantizacion q4 puede introducir degradacion en audio dificil; la model card solo afirma coincidencia de ids voraces con fp32 en los clips de evaluacion, sin cuantificar el impacto en WER.
- Solo se exporta el cabezal CTC; no se incluye el decodificador TDT del modelo original, por lo que no se dispone de las posibles ventajas de precision del decodificador TDT.
- Riesgo de alucinacion reducido pero no eliminado: la model card afirma que devuelve transcripcion vacia ante ruido, pero no se documentan tasas de error en audio real de produccion.
- No se documentan sesgos conocidos, rendimiento por acento o dialecto, ni comportamiento con audio de baja calidad o lejano al microfono.
- Uso comercial permitido bajo CC BY 4.0, con obligacion de atribucion a NVIDIA y DeNA AI; conviene revisar los terminos de los modelos base antes de redistribuir.
- No soporta tool calling, agentes ni otras capacidades mas alla de la transcripcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/konstbet/parakeet-ctc-0.6b-ja-dialogue-onnx
- Modelo base (ajuste fino de DeNA AI): https://huggingface.co/dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
