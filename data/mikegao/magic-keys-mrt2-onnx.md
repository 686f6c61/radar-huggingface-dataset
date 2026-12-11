# mikegao/magic-keys-mrt2-onnx

## Resumen

Magic Keys MRT2 ONNX es una conversión a ONNX del modelo de generación musical en streaming Magenta RealTime 2 (MRT2), desarrollado originalmente por Google DeepMind. La conversión la firma el usuario mikegao para permitir que la aplicación MIGAMO Magic Keys ejecute el modelo en GPUs de Windows a través de ONNX Runtime (con backends CUDA, TensorRT o DirectML). No se trata de un lanzamiento oficial de Google, sino de un derivado que reimplementa los checkpoints JAX/Flax en PyTorch y los exporta a ONNX (opset 18) sin reentrenamiento ni ajuste fino.

El modelo genera audio estéreo a 48 kHz en tiempo real: cada ejecución de los tres grafos por fotograma produce 40 ms de audio (1920 muestras), condicionado por un prompt de texto procesado mediante MusicCoCa y por las notas MIDI que se mantienen pulsadas. La arquitectura interna combina un transformer temporal de 12 capas con un transformer de profundidad RVQ de 12 niveles y un decodificador SpectroStream con STFT inversa, todo diseñado para inferencia por streaming con buffers KV en anillo.

La relevancia de esta ficha radica en que expone un caso práctico de portabilidad de un modelo de audio generativo de Google a un stack ONNX multiplataforma, con verificación detallada frente a la implementación de referencia en MLX y con métricas de velocidad medidas en hardware de consumo. El repositorio ocupa 1,7 GB y se distribuye bajo licencia CC-BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer temporal de 12 capas + transformer de profundidad RVQ de 12 niveles + decodificador SpectroStream con STFT inversa; exportado a ONNX (opset 18) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana KV en anillo de 41 fotogramas (variante small); fila de condicionamiento de 144 tokens |
| Tipos de cuantizacion | Pesos en fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (el condicionamiento es por prompt de texto en inglés vía MusicCoCa) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | ONNX (con ficheros `.data` asociados), `config.json`, `manifest.json`, vocabulario SentencePiece (`spm.model`) |

## Arquitectura y entrenamiento

El modelo original Magenta RealTime 2 es un sistema de generación musical autorregresivo por fotogramas. La conversión divide la inferencia en tres grafos independientes: `lm_step.onnx` (embedding de condicionamiento más paso del transformer temporal de 12 capas, fp32), `depth_sample.onnx` (transformer de profundidad RVQ de 12 niveles con muestreo top-k y Gumbel) y `codec_step.onnx` (descuantizador RVQ, decodificador SpectroStream e STFT inversa en modo streaming). El texto se procesa con MusicCoCa: `text_encoder.onnx`, `mapper.onnx` y `pretrained_vector_quantizer.onnx` convierten el prompt en 12 tokens de estilo. La variante convertida es `mrt2_small`, con ventana KV de 41 fotogramas (frente a 25 de la variante base).

No hubo reentrenamiento ni ajuste fino: los checkpoints JAX/Flax se reimplementaron en PyTorch fotograma a fotograma y se exportaron a ONNX; los modelos TFLite de MusicCoCa se convirtieron con tf2onnx, reescribiendo dos operadores exclusivos de TFLite como operadores ONNX estándar. La verificación frente a la implementación de referencia de Google en MLX muestra que 250 fotogramas (10 s con cambio de acorde) son idénticos token a token en fp32 con la misma secuencia RNG, con logits dentro de 1e-4 y una SNR de audio de 93,9 dB. Frente al `.mlxfn` en bf16 que distribuye Google, el 94,2 % de los tokens muestreados coinciden, el mismo porcentaje que alcanza la propia ruta fp32 de Google, lo que indica que la diferencia proviene del redondeo bf16 frente a fp32 y no de la conversión. MusicCoCa ONNX produce tokens idénticos al TFLite en las 12 pruebas, con error de embedding inferior a 6e-6.

## Capacidades

- Generación de audio musical estéreo a 48 kHz en streaming, con 40 ms de audio por fotograma (1920 muestras).
- Condicionamiento por prompt de texto mediante MusicCoCa, que produce 12 tokens de estilo.
- Control por notas MIDI mantenidas, lo que permite interpretación tipo teclado con acompañamiento generado.
- Inferencia por fotogramas con estado persistente (buffers KV en anillo y estado de streaming del códec), apta para ejecución en tiempo real.
- Ejecución en GPUs de Windows mediante ONNX Runtime con los execution providers CUDA, TensorRT o DirectML.
- Compatibilidad con CPU como fallback (aunque no alcanza tiempo real).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá del control MIDI.

## Casos de uso

- Interpretación musical asistida en directo: un teclista mantiene acordes MIDI y el modelo genera acompañamiento estéreo a 48 kHz en tiempo real, con la latencia de 25 ms por fotograma medida en una RTX 4070 Ti.
- Aplicaciones de escritorio en Windows: el despliegue vía DirectML permite integrar el modelo en apps nativas sin depender de CUDA, ampliando la base de GPUs compatibles.
- Prototipado de instrumentos generativos: los tres grafos ONNX separados permiten instrumentar cada etapa (condicionamiento, muestreo RVQ, decodificación) y medir latencias por componente.
- Investigación en generación musical condicionada por texto: la conversión verificada token a token facilita reproducir experimentos de la implementación de referencia de Google en un stack ONNX.
- Sistemas de acompañamiento adaptativo: el control por notas MIDI y por prompt de estilo permite variar la textura musical mientras se mantiene la interpretación del usuario.
- Evaluación de portabilidad de modelos de audio: sirve como referencia para medir la fidelidad de conversiones JAX/Flax a ONNX mediante comparación de tokens, logits y SNR de audio.
- Integración en pipelines de audio en tiempo real: el formato ONNX con manifiesto de tamaños y hashes SHA-256 facilita la verificación de integridad en despliegues automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye métricas de verificación y velocidad, que se recogen a continuación:

| Metrica | Resultado |
|---|---|
| Fidelidad fp32 frente a MLX de referencia (250 fotogramas, 10 s) | Tokens idénticos; logits dentro de 1e-4; SNR de audio 93,9 dB |
| Coincidencia de tokens frente a `.mlxfn` bf16 de Google | 94,2 % (idéntico al 94,2 % de la ruta fp32 de Google) |
| MusicCoCa ONNX frente a TFLite | Tokens idénticos en 12 prompts; error de embedding < 6e-6 |
| Velocidad en RTX 4070 Ti (ONNX Runtime 1.23 CUDA EP, sin ajuste) | 25 ms por fotograma de 40 ms (tiempo real) |
| Velocidad en CPU | 70-150 ms por fotograma (no alcanza tiempo real) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 1,7 GB en fp32, por lo que se requiere al menos esa cantidad de memoria para cargar todos los grafos.
- GPU recomendadas: RTX 4070 Ti verificada a tiempo real (25 ms por fotograma de 40 ms); se espera margen adicional en A100, H100 y GPUs de gama alta con soporte CUDA o TensorRT.
- GPU de consumo: sí, cabe en GPUs de consumo con al menos 2 GB de VRAM libre; la RTX 4070 Ti es el caso medido.
- Opciones de despliegue: ONNX Runtime 1.23 con execution providers CUDA, TensorRT o DirectML; también ejecución en CPU (70-150 ms por fotograma, insuficiente para tiempo real).
- Latencia y throughput: 25 ms por fotograma de 40 ms de audio en RTX 4070 Ti, lo que deja un margen de 15 ms por fotograma; en CPU la latencia supera el presupuesto de tiempo real entre 1,75 y 3,75 veces.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| Magic Keys MRT2 ONNX (esta ficha) | Audio musical en streaming, ONNX | Ventana KV de 41 fotogramas; 40 ms por fotograma | CC-BY 4.0 | Hugging Face (mikegao/magic-keys-mrt2-onnx) |
| google/magenta-realtime-2 (original) | Audio musical en streaming, JAX/Flax y MLX | Ventana KV de 41 fotogramas (small) o 25 (base) | CC-BY 4.0 | Hugging Face (google/magenta-realtime-2) |
| Implementación de referencia magenta/magenta-realtime v3.0.0 | Código de inferencia | No aplica | Apache 2.0 (código) | GitHub (magenta/magenta-realtime) |

No se dispone de datos de benchmarks comparativos con otros modelos de generación musical en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado no oficial de Google: no debe presentarse como lanzamiento de Google DeepMind.
- La licencia CC-BY 4.0 exige atribución a Google LLC / Google DeepMind y a la fuente `google/magenta-realtime-2` en la revisión `mrt2-2.1.0`.
- Se aplican los términos de uso de Magenta RealTime 2: uso responsable y prohibición de generar contenido que infrinja derechos de terceros. Google no reclama derechos sobre las salidas generadas.
- Solo se ha convertido la variante `mrt2_small`; no hay conversión de la variante base.
- Los pesos están en fp32 y no se documentan cuantizaciones alternativas, lo que limita el despliegue en hardware con poca memoria.
- En CPU la inferencia no alcanza tiempo real (70-150 ms por fotograma de 40 ms).
- La ventana de contexto es corta (41 fotogramas en anillo), lo que restringe la coherencia musical a escalas de tiempo breves.
- No se documentan idiomas soportados ni evaluación de sesgos; el condicionamiento por texto depende de MusicCoCa y de su vocabulario SentencePiece.
- Riesgo de alucinación musical y de artefactos en el audio no cuantificado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mikegao/magic-keys-mrt2-onnx
- Modelo base: https://huggingface.co/google/magenta-realtime-2
- Revisión del modelo base: https://huggingface.co/google/magenta-realtime-2/tree/mrt2-2.1.0
- Código de referencia: https://github.com/magenta/magenta-realtime
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
