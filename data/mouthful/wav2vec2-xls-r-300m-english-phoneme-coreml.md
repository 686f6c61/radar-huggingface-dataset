# mouthful/wav2vec2-xls-r-300m-english-phoneme-coreml

## Resumen

`mouthful/wav2vec2-xls-r-300m-english-phoneme-coreml` es la conversion a Core ML (ML Program, fp16) del reconocedor de fonemas en ingles `mouthful/wav2vec2-xls-r-300m-english-phoneme`, un modelo basado en wav2vec2-XLS-R de 300 millones de parametros afinado para reconocimiento fonetico. Lo publica el usuario `mouthful` con el objetivo concreto de ejecutar la evaluacion de pronunciacion del juego Mouthful en iPhone, sin depender de un runtime de Python ni de ONNX.

El artefacto es un `model.mlmodelc` compilado de 602 MB, con una interfaz de entrada muy definida: un tensor `xm` de forma (1, 2, n) que combina la onda de audio a 16 kHz normalizada (canal 0) y una mascara de relleno (canal 1), con `n` restringido a 32000, 64000, 96000, 128000 o 192000 muestras (2, 4, 6, 8 y 12 segundos). La salida son logits por fotograma con una resolucion temporal de 20 ms, pensados para decodificacion CTC.

Su relevancia es practica mas que de investigacion: demuestra como llevar un modelo acustico de 300M a produccion en movil con cuantizacion fp16, GPU en lugar de Neural Engine, y una fidelidad verificada frente a la version ONNX fp16 (0 discrepancias en 52 clips de prueba).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLS-R), transformer de codificacion de audio con cabeza CTC |
| Parametros totales | 300 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la entrada se limita a ventanas de 2, 4, 6, 8 o 12 s de audio a 16 kHz |
| Tipos de cuantizacion | fp16 (Core ML ML Program) |
| Idiomas soportados | ingles (reconocimiento de fonemas en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML compilado (`model.mlmodelc`), 602 MB |

## Arquitectura y entrenamiento

El modelo deriva de wav2vec2-XLS-R-300m, un encoder transformer auto-supervisado entrenado sobre audio multilingue, afinado posteriormente para reconocimiento de fonemas en ingles y con decodificacion CTC (el `pad_token_id` de `config.json` actua como blank de CTC). La variante publicada aqui no anade entrenamiento: es una conversion directa mediante `coremltools` a formato ML Program en fp16 del checkpoint `mouthful/wav2vec2-xls-r-300m-english-phoneme`.

Detalles tecnicos relevantes de la conversion: la entrada se empaqueta como `xm` float32 de forma (1, 2, n), donde el canal 0 es la forma de onda normalizada a media cero y varianza unitaria y el canal 1 es una mascara binaria que distingue muestras reales de relleno. La salida son logits de forma (1, n_frames, vocab), de los que deben conservarse los primeros `(len - 400) // 320 + 1` fotogramas, con un fotograma cada 20 ms. El autor recomienda ejecutar en GPU (`MLComputeUnitsCPUAndGPU`) y evitar el Neural Engine, cuyo calculo en media precision altera los logits aproximadamente 9 veces mas.

## Capacidades

- Reconocimiento de fonemas en ingles a partir de audio a 16 kHz, con salida de logits por fotograma para decodificacion CTC.
- Procesamiento de ventanas de audio de 2, 4, 6, 8 o 12 segundos mediante relleno con mascara.
- Evaluacion de pronunciacion (veredicto aprobado/suspendido) integrada en el juego Mouthful.
- Inferencia en dispositivo en iPhone usando Core ML y GPU.
- No soporta generacion de texto, tool calling, agentes, vision ni otras modalidades.
- Soporte multilingue: no disponible (modelo especifico de ingles).

## Casos de uso

- Evaluacion de pronunciacion en apps moviles: el modelo emite logits CTC por fonema que permiten comparar la transcripcion fonetica del usuario con la esperada y generar una puntuacion o veredicto aprobado/suspendido, como hace Mouthful en iPhone.
- Juegos y apps educativas de idiomas: al ejecutarse en Core ML sobre GPU con latencias de 22 a 101 ms para clips de 2 a 12 s, permite feedback casi en tiempo real en dispositivos Apple sin conexion a servidor.
- Transcripcion fonetica offline en iOS: util para herramientas de accesibilidad o dictado que necesiten fonemas en lugar de texto, sin enviar audio a la nube.
- Analisis acustico por lotes en macOS: al ser un ML Program de Core ML, puede integrarse en pipelines locales de procesamiento de audio para investigacion fonetica con clips cortos.
- Prototipado de sistemas de correccion de acento: los logits por fotograma permiten alinear la pronunciacion del hablante con la referencia y localizar fonemas problematicos.
- Integracion en apps Swift con `coremltools`/Core ML: el paquete incluye `vocab.json` y `config.json`, lo que simplifica la decodificacion CTC en la app sin dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una verificacion de equivalencia: los veredictos aprobado/suspendido del juego coincidieron con el modelo ONNX fp16 en los 52 clips de prueba (0 discrepancias; las puntuaciones difieren en 0,1 o menos en la mayoria, con cambio de mediana 0).

Rendimiento medido en iPhone 17 con GPU (sobre el modelo coreano, de mismo tamano de red):

| Duracion del audio | Latencia |
|---|---|
| 2 s | ~22 ms |
| 4 s | ~42 ms |
| 6 s | ~54 ms |
| 8 s | ~75 ms |
| 12 s | ~101 ms |

## Requisitos de hardware

- VRAM/RAM: el paquete compilado ocupa 602 MB en fp16; en inferencia en dispositivo el consumo es del orden de esa cifra mas los buffers de activacion.
- GPU recomendadas: GPU de iPhone (el autor indica `MLComputeUnitsCPUAndGPU`); no se recomienda Neural Engine por perdida de precision en los logits.
- Cabe en hardware consumer: si, en iPhone y en Mac con Core ML; no se proporcionan requisitos para GPU de escritorio NVIDIA/AMD porque el formato es Core ML.
- Opciones de despliegue: Core ML en iOS/macOS (unico formato publicado); para otros entornos habria que usar el modelo base en formato original (`mouthful/wav2vec2-xls-r-300m-english-phoneme`), cuyos formatos de pesos no se detallan en la informacion disponible.
- Latencia y throughput: 22 a 101 ms por clip de 2 a 12 s en iPhone 17 con GPU, segun la medicion del autor sobre el modelo de mismo tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mouthful/wav2vec2-xls-r-300m-english-phoneme-coreml | 300M | ventanas de 2-12 s a 16 kHz | Core ML fp16 | apache-2.0 | Conversion para iPhone; GPU recomendada, evitar Neural Engine |
| mouthful/wav2vec2-xls-r-300m-english-phoneme | 300M | no disponible | no disponible | apache-2.0 (heredada) | Modelo base en HF; referencia de precision frente a la version Core ML |
| Modelo ONNX fp16 del mismo autor | 300M | no disponible | ONNX fp16 | no disponible | Usado como referencia de equivalencia (52 clips, 0 discrepancias) |
| wav2vec2-XLS-R-300m (original de Facebook/Meta) | 300M | audio a 16 kHz | PyTorch/safetensors | no disponible en la informacion | Encoder multilingue auto-supervisado, no afinado a fonemas en ingles |

## Limitaciones y advertencias

- Modelo especifico de ingles: no reconoce fonemas de otros idiomas.
- Entrada restringida a cinco duraciones fijas (2, 4, 6, 8 y 12 s); clips mas largos deben trocearse y los mas cortos rellenarse con mascara.
- El Neural Engine degrada la precision de los logits aproximadamente 9 veces mas que la GPU; en produccion debe forzarse `MLComputeUnitsCPUAndGPU`.
- Solo se publica el artefacto Core ML: no hay pesos en safetensors ni GGUF en este repositorio, lo que limita su uso fuera del ecosistema Apple.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto libre), pero la decodificacion CTC puede producir fonemas espurios en audio ruidoso o con relleno mal enmascarado.
- La validacion reportada es limitada (52 clips de prueba); no hay benchmarks publicos de error fonetico (PER/WER) en la informacion disponible.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; soporte de la comunidad no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mouthful/wav2vec2-xls-r-300m-english-phoneme-coreml
- Modelo base: https://huggingface.co/mouthful/wav2vec2-xls-r-300m-english-phoneme
- Documentacion de Core ML / coremltools: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
