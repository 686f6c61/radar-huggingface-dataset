# destrcutive/catt-ed-onnx-int8

## Resumen

`destrcutive/catt-ed-onnx-int8` es una copia cuantizada dinámicamente a int8 del export ONNX del modelo CATT (Character-based Arabic Tashkeel Transformer) en su variante encoder-decoder, alojado originalmente en `oddadmix/catt-ed-onnx`, que a su vez proviene del release `ed_model_onnx.zip` del repositorio `abjadai/catt`. El modelo realiza tashkeel (diacritización) de texto árabe: añade las marcas vocálicas (harakat) que el árabe escrito omite habitualmente, paso previo necesario para una síntesis de voz o lectura correcta.

La cuantización se aplicó con `onnxruntime.quantization.quantize_dynamic` usando `weight_type=QInt8` en modo per-tensor, con ONNX 1.23.2 y ONNX Runtime 1.22.0. El resultado son dos ficheros ONNX (`encoder_int8.onnx` de unos 11,7 MB y `decoder_int8.onnx` de unos 15,0 MB) que exponen las mismas entradas y salidas que el modelo original.

Su relevancia práctica es acotada pero concreta: el autor indica que se usa en el móvil, dentro de una app de narración de cuentos, para vocalizar texto árabe antes de pasarlo a TTS. La licencia es Apache-2.0 y el modelo base es de acceso público, lo que facilita su integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder basado en caracteres (CATT, Character-based Arabic Tashkeel Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (QInt8, per-tensor) mediante `onnxruntime.quantization.quantize_dynamic` |
| Idiomas soportados | arabe (`ar`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (dos ficheros: `onnx/encoder_int8.onnx` y `onnx/decoder_int8.onnx`) |

## Arquitectura y entrenamiento

CATT es un transformer encoder-decoder que opera a nivel de carácter sobre texto árabe para predecir y añadir diacríticos. El export ONNX mantiene la separación en dos grafos: un encoder que recibe `src` y `src_mask`, y un decoder que recibe `trg`, `enc_src`, `trg_mask` y `src_trg_mask`. Esta ficha corresponde a la variante encoder-decoder; el repositorio original de abjadai incluye otras variantes.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El autor de la model card advierte que CATT podría haber visto Tashkeela durante el entrenamiento, por lo que las métricas absolutas sobre ese corpus serían optimistas. La innovación técnica de esta ficha concreta es la cuantización dinámica a int8, que reduce el tamaño de los pesos manteniendo prácticamente intacta la calidad de salida.

## Capacidades

- Diacritización (tashkeel) de texto árabe a nivel de carácter.
- Generación secuencial con decodificación greedy en los experimentos reportados.
- Entrada y salida compatibles con el export ONNX original (`src`, `src_mask`, `trg`, `enc_src`, `trg_mask`, `src_trg_mask`).
- Ejecución en dispositivos con recursos limitados gracias a la cuantización int8 (el caso de uso declarado es un móvil).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Soporte multilingüe: únicamente árabe.

## Casos de uso

- Vocalización previa a TTS en aplicaciones móviles: el modelo añade los diacríticos que el texto árabe omite, de modo que el motor de síntesis de voz pronuncia correctamente. Es el escenario declarado por el autor (narrador de cuentos en una app).
- Narración de cuentos y audiolibros en árabe: procesar el texto capítulo a capítulo antes de enviarlo al sintetizador, con un modelo de ~27 MB en total que cabe en el almacenamiento de cualquier teléfono.
- Accesibilidad para lectores principiantes o personas con dificultades de lectura del árabe: mostrar el texto completamente vocalizado facilita la lectura y el aprendizaje.
- Preparación de corpus para entrenamiento de modelos de voz: diacritizar transcripciones o textos de dominio antes de alinear con audio.
- Normalización lingüística en pipelines de edición: aplicar tashkeel a contenido generado o importado antes de publicarlo, reduciendo ambigüedad de pronunciación.
- Procesamiento en el dispositivo sin conexión: al ser ONNX int8 de pequeño tamaño, puede ejecutarse localmente con ONNX Runtime en Android/iOS o en un servidor ligero, sin depender de una API externa.

## Benchmarks y rendimiento

| Modelo | Corpus | Decodificacion | Tasa de error de diacriticos |
|---|---|---|---|
| CATT encoder-decoder completo | 181 frases de `arbml/tashkeelav2` test + 60 lineas de manga | Greedy | 6,905 % |
| `catt-ed-onnx-int8` | 181 frases de `arbml/tashkeelav2` test + 60 lineas de manga | Greedy | 6,905 % |

El autor indica además que el modelo completo y el int8 difieren en el 0,45 % de las letras. Advierte que la tasa absoluta puede ser optimista si CATT vio Tashkeela en entrenamiento, y que lo relevante es la diferencia entre ambas versiones, que en este caso es nula en la métrica reportada.

## Requisitos de hardware

- Tamaño en disco de los pesos: ~11,7 MB (`encoder_int8.onnx`) + ~15,0 MB (`decoder_int8.onnx`), unos 27 MB en total.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los grafos, el modelo cabe holgadamente en cualquier dispositivo con unas pocas decenas de MB libres.
- GPU recomendadas: no se especifican; el caso de uso declarado es ejecución en móvil, por lo que CPU es suficiente.
- Cabe en GPU de consumo (RTX 4090, etc.) y en cualquier móvil moderno; también en Raspberry Pi y similares.
- Opciones de despliegue: ONNX Runtime (incluido en móvil vía ONNX Runtime Mobile), y en servidor cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| `destrcutive/catt-ed-onnx-int8` | Encoder-decoder de caracteres, int8 | no disponible | no disponible | Apache-2.0 | ONNX |
| `oddadmix/catt-ed-onnx` (modelo base) | Encoder-decoder de caracteres, sin cuantizar | no disponible | no disponible | Apache-2.0 | ONNX |
| CATT original (`abjadai/catt`) | Transformer de caracteres para tashkeel | no disponible | no disponible | Apache-2.0 | PyTorch / ONNX |

No se dispone de datos de benchmarks de otros modelos de diacritización árabe en la información proporcionada, por lo que la comparación se limita a variantes del propio CATT.

## Limitaciones y advertencias

- El modelo solo soporta árabe; no debe esperarse comportamiento correcto en otros idiomas.
- La tasa de error de diacríticos reportada (6,905 %) puede ser optimista si el modelo base vio Tashkeela durante el entrenamiento; no es una estimación limpia de generalización.
- No hay datos publicados sobre sesgos, comportamiento en dominios fuera de los evaluados (manga y Tashkeelav2) ni robustez ante texto ruidoso o dialectal.
- La cuantización int8 dinámica puede introducir pequeñas diferencias numéricas frente al modelo completo; el autor reporta un 0,45 % de letras distintas, pero no se detalla el impacto en casos límite.
- No se documenta longitud máxima de contexto; textos muy largos podrían requerir troceado.
- La licencia Apache-2.0 permite uso comercial con atribución y sin garantías; conviene revisar el fichero `LICENSE` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado por Hugging Face es 0,0 GB, lo que sugiere que los ficheros podrían no estar subidos o que la metadata no se ha actualizado; conviene verificar la disponibilidad real de los pesos antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/destrcutive/catt-ed-onnx-int8
- Modelo base en Hugging Face: https://huggingface.co/oddadmix/catt-ed-onnx
- Repositorio CATT (abjadai): https://github.com/abjadai/catt
- Paper citado: Faris Alasmary et al., *CATT: Character-based Arabic Tashkeel Transformer* (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Corpus de evaluación mencionado: `arbml/tashkeelav2` (no se proporciona URL directa en la información disponible)
