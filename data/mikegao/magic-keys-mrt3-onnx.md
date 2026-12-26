# mikegao/magic-keys-mrt3-onnx

## Resumen

Magic Keys MRT3 ONNX es una conversion a ONNX Runtime de Magenta RealTime 3 (MRT3), el modelo de generacion musical en streaming desarrollado por Google DeepMind bajo el identificador `mrt3_base`. El modelo escucha bloques de 40 ms de audio estereo a 48 kHz y genera 40 ms de acompanamiento por paso, condicionado por un prompt de texto (mediante el codificador MusicCoCa) y por un rol instrumental (bajo, bateria, "other" o una mezcla). Esta pensado para ejecutarse en Windows dentro de la aplicacion MIGAMO Magic Keys FX.

La contribucion de esta ficha es la reimplementacion del codigo de inferencia en PyTorch por frame de streaming, su exportacion a ONNX (opset 18) y la cuantizacion a 4 bits de las matrices del modelo de lenguaje y del modelo de profundidad mediante `MatMulNBits` con bloques de 32. No hay reentrenamiento ni ajuste fino: los pesos son derivados de los originales de Google.

Es relevante porque demuestra que un modelo de generacion musical en tiempo real puede ejecutarse fuera del stack de MLX de Apple, en entornos de escritorio con ONNX Runtime, manteniendo el caracter de streaming por tramas de 40 ms. El repositorio ocupa 1,9 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer temporal con transformer de profundidad RVQ de 12 niveles, mas codec neural SpectroStream (encoder/decoder en streaming) y codificador de texto MusicCoCa |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (procesamiento por tramas de streaming de 40 ms) |
| Tipos de cuantizacion | 4 bits (`MatMulNBits`, bloques de 32) en el modelo de lenguaje y el modelo de profundidad; encoder y decoder de audio en fp32 |
| Idiomas soportados | No disponibles (el condicionamiento es via prompt de texto en MusicCoCa) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | ONNX (opset 18) |

## Arquitectura y entrenamiento

El modelo original Magenta RealTime 3 es un modelo generativo de musica en streaming. En esta conversion, la inferencia se descompone en cuatro grafos ONNX que operan por trama: `audio_encode_step.onnx` convierte 1920 muestras estereo (40 ms a 48 kHz) en 8 tokens mediante el encoder SpectroStream en fp32; `lm_step.onnx` ejecuta el codificador de condicionamiento y el transformer temporal para una trama, cuantizado a 4 bits; `depth_sample.onnx` implementa el transformer de profundidad RVQ de 12 niveles junto con el muestreo top-k y Gumbel, tambien en 4 bits; y `codec_step.onnx` contiene el desquantizador RVQ y el decoder SpectroStream en streaming en fp32. El archivo `config.json` describe las formas y el layout de estado.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La unica innovacion tecnica documentada es la propia cadena de conversion: reimplementacion fiel del streaming por frame en PyTorch, exportacion a ONNX y cuantizacion de matrices a 4 bits con `MatMulNBits`. El autor indica que, antes de la cuantizacion, el export produce los mismos tokens que el modelo MLX de Google en fp32 para cada trama comparada con el mismo ruido; los ficheros de 4 bits son una aproximacion de esa referencia. El codificador de texto MusicCoCa reutiliza el de Magenta RealTime 2 (`mikegao/magic-keys-mrt2-onnx`).

## Capacidades

- Generacion de acompanamiento musical en streaming con tramas de 40 ms a 48 kHz estereo.
- Condicionamiento por prompt de texto mediante MusicCoCa.
- Control por rol instrumental: bajo, bateria, "other" o mezcla.
- Codificacion y decodificacion de audio en streaming con SpectroStream.
- Muestreo estocastico con top-k y Gumbel en el modelo de profundidad RVQ.
- Ejecucion en Windows mediante ONNX Runtime (objetivo declarado de la conversion).
- No se documentan capacidades de tool calling, agentes, vision, audio-a-texto ni razonamiento multi-paso.

## Casos de uso

- Acompanamiento instrumental en directo: el modelo consume 40 ms de audio del interprete y devuelve 40 ms de acompanamiento, lo que permite generar una pista de bajo o bateria sincronizada en tiempo real dentro de una aplicacion de teclado como MIGAMO Magic Keys FX.
- Generacion de pistas por rol en un DAW ligero: seleccionar el rol "bass" o "drums" y un prompt de texto para obtener una linea coherente con la entrada, sin necesidad de un servidor GPU.
- Prototipado musical en escritorio Windows: al estar exportado a ONNX Runtime, se integra en aplicaciones nativas sin depender del stack de MLX de Apple.
- Control creativo por prompt en aplicaciones interactivas: cambiar el prompt de MusicCoCa en caliente para variar el estilo del acompanamiento mientras suena la entrada.
- Investigacion sobre codecs neuronales en streaming: los grafos de SpectroStream permiten estudiar la cuantizacion RVQ de 12 niveles y el comportamiento del muestreo Gumbel por trama.
- Evaluacion de cuantizacion a 4 bits en modelos generativos de audio: comparar la salida de `lm_step.onnx` y `depth_sample.onnx` cuantizados frente a la referencia fp32 para medir la degradacion introducida por `MatMulNBits`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 1,9 GB y combina grafos de 4 bits (modelo de lenguaje y profundidad) con grafos fp32 (encoder y decoder de audio).
- GPU recomendadas: no disponibles. El destino declarado es Windows con ONNX Runtime, sin especificar acelerador.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (libreria declarada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El diseno es de streaming con pasos de 40 ms de audio, pero no se publican mediciones de latencia por trama.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / trama | Licencia | Disponibilidad |
|---|---|---|---|---|
| Magic Keys MRT3 ONNX (este) | Conversion ONNX 4-bit de MRT3 | Trama de 40 ms, 48 kHz estereo | CC-BY 4.0 | Hugging Face, ONNX Runtime |
| google/magenta-realtime-3 (`mrt3_base`) | Modelo original de Google DeepMind | Trama de 40 ms, 48 kHz estereo | CC-BY 4.0 | Hugging Face, referencia en MLX |
| mikegao/magic-keys-mrt2-onnx | Conversion ONNX de Magenta RealTime 2 | No disponible | No disponible | Hugging Face |
| magenta/magenta-realtime v3.0.0 | Codigo de inferencia | No aplica | Apache 2.0 | GitHub |

## Limitaciones y advertencias

- No es una publicacion oficial de Google: se trata de un derivado de Magenta RealTime 3 y asi debe atribuirse.
- La cuantizacion a 4 bits de `lm_step.onnx` y `depth_sample.onnx` es una aproximacion; la fidelidad de tokens solo se verifico en fp32 antes de cuantizar.
- La licencia CC-BY 4.0 exige atribucion a Google LLC / Google DeepMind, enlazar la licencia e indicar los cambios realizados.
- Se aplican los terminos de uso de Magenta RealTime 3: uso responsable y prohibicion de generar contenido que infrinja derechos de terceros.
- No se documentan sesgos, idiomas soportados ni evaluaciones de calidad musical.
- Riesgo de alucinacion en el sentido de generar acompanamientos incoherentes con el prompt o la entrada: no hay datos publicados sobre estabilidad a largo plazo del streaming.
- No hay informacion sobre latencia real, requisitos minimos de hardware ni comportamiento en GPU de consumo.
- El repositorio no tiene descargas ni "likes" registrados, por lo que no existe validacion comunitaria publica.
- El pipeline de la tarea no esta definido en Hugging Face, lo que complica el uso con las utilidades estandar de la plataforma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mikegao/magic-keys-mrt3-onnx
- Modelo base: https://huggingface.co/google/magenta-realtime-3
- Revision del modelo base: https://huggingface.co/google/magenta-realtime-3/tree/mrt3-3.0.0
- Codigo de inferencia original: https://github.com/magenta/magenta-realtime
- Conversion previa (MRT2): https://huggingface.co/mikegao/magic-keys-mrt2-onnx
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
