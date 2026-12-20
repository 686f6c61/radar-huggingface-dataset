# Mezzofluent/mezzo-listening-packs

## Resumen

Mezzo listening packs es un conjunto de siete modelos de reconocimiento automático del habla (ASR) en formato ONNX, uno por idioma (ingles, espanol, frances, aleman, italiano, portugues y ruso), desarrollado por Mezzofluent. Su funcion concreta es el alineamiento forzado (*forced alignment*) de audio de audiolibros con el texto del libro correspondiente, de modo que la aplicacion Mezzo pueda resaltar cada palabra a medida que el narrador la pronuncia.

Tecnicamente son exportaciones a ONNX de los modelos `wav2vec2-large-xlsr-53-*` fine-tuneados por Jonatas Grosman sobre Common Voice y otros corpus abiertos, derivados a su vez de `facebook/wav2vec2-large-xlsr-53` de Meta AI. Cada fichero ha sido cuantizado dinamicamente a 8 bits (QUInt8) con ONNX Runtime, lo que reduce el peso del repositorio a 2,5 GB para los siete idiomas y permite ejecutar la inferencia en dispositivos con recursos limitados.

La relevancia practica reside en que ofrece un pipeline de alineamiento listo para produccion, multilingue y con licencia Apache 2.0, sin necesidad de entrenar modelos propios ni de depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder con cabecera CTC), exportado a ONNX |
| Parametros totales | no disponible (los modelos base `wav2vec2-large-xlsr-53` tienen del orden de 300 M, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz mono; salida de una fila por cada 20 ms de audio) |
| Tipos de cuantizacion | ONNX Runtime dynamic quantization con `weight_type=QUInt8` en MatMul y Gemm |
| Idiomas soportados | en, es, fr, de, it, pt, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8), un fichero `read_along_<lang>_int8.onnx` por idioma |

## Arquitectura y entrenamiento

Cada fichero es un export ONNX de un modelo `wav2vec2-large-xlsr-53` fine-tuneado para ASR con cabecera CTC sobre el vocabulario `vocab.json` del modelo base. La entrada es `input_values`: audio mono a 16 kHz normalizado a media cero y varianza unitaria. La salida son `logits` con una fila por cada 20 ms de audio, que se usan para el alineamiento forzado contra la transcripcion del libro.

Los modelos base fueron entrenados por Jonatas Grosman sobre Common Voice y otros datos de voz abiertos, partiendo de `facebook/wav2vec2-large-xlsr-53`. Mezzofluent no ha reentrenado los pesos: ha tomado exportaciones ONNX ya existentes de terceros (XDcobra para espanol, aleman e italiano; Poulpidot para frances; onnx-community para portugues y ruso; Okello para ingles, con transposiciones de pesos plegadas y entradas/salidas renombradas) y les ha aplicado cuantizacion dinamica a 8 bits con ONNX Runtime. No se documenta en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) con salida CTC en siete idiomas.
- Alineamiento forzado de audio con texto: permite obtener marcas temporales por palabra para sincronizar audiolibros.
- Procesamiento de audio a 16 kHz mono con normalizacion a media cero y varianza unitaria.
- Salida con resolucion temporal de 20 ms por token, adecuada para resaltado de palabras en tiempo real.
- Ejecucion en local mediante ONNX Runtime, sin dependencia de API externa.
- Multilingue: un modelo independiente por idioma (en, es, fr, de, it, pt, ru).
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso: es un modelo puramente acustico.

## Casos de uso

- Sincronizacion de audiolibros con texto: el modelo alinea el audio del narrador con la transcripcion del libro y produce marcas temporales por palabra, que la aplicacion usa para resaltar cada palabra mientras se reproduce el audio.
- Aplicaciones de lectura asistida (read-along): permite que lectores con dificultades o estudiantes de idiomas sigan el texto iluminado en tiempo real, con un fichero int8 por idioma que se descarga bajo demanda.
- Generacion de subtitulos con marcas por palabra: la salida CTC a 20 ms por token permite construir subtitulos sincronizados a nivel de palabra para contenido en siete idiomas.
- Indexacion y busqueda de archivos de audio: al alinear transcripciones con audio se pueden generar indices temporales que permiten saltar a un fragmento concreto de una grabacion larga.
- Transcripcion offline en dispositivos: al ser un ONNX int8 de pocos cientos de MB por idioma, puede ejecutarse en portatiles o moviles sin conexion, util en entornos con privacidad estricta.
- Alineamiento de corpus para investigacion en fonetica o prosodia: la resolucion de 20 ms por token permite extraer duraciones de palabras y silabas para analisis linguistico.
- Validacion de calidad de locuciones: comparar el audio grabado con el guion y detectar omisiones o desviaciones mediante las marcas de alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser modelos wav2vec2-large (~300 M de parametros en el base) cuantizados a int8, el peso por idioma es del orden de cientos de MB (el repositorio completo con siete ficheros ocupa 2,5 GB).
- GPU recomendadas: no se especifican; al ejecutarse con ONNX Runtime, funciona tanto en CPU como en GPU (CUDA o DirectML) y en aceleradores como CoreML.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con unos pocos GB de VRAM al cargar un solo idioma; no se aportan cifras concretas.
- Opciones de despliegue: ONNX Runtime (principal), con soporte de ejecucion en CPU, CUDA, CoreML y DirectML; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mezzo listening packs | no disponible (base ~300 M) | audio 16 kHz mono, salida cada 20 ms | 7 (en, es, fr, de, it, pt, ru) | Apache 2.0 | ONNX int8 |
| jonatasgrosman/wav2vec2-large-xlsr-53-* (base) | ~300 M (no confirmado) | audio 16 kHz mono | uno por modelo | Apache 2.0 | PyTorch / safetensors |
| onnx-community/wav2vec2-large-xlsr-53-* | ~300 M (no confirmado) | audio 16 kHz mono | uno por modelo | Apache 2.0 | ONNX |
| facebook/wav2vec2-large-xlsr-53 | ~300 M (no confirmado) | audio 16 kHz mono | 53 idiomas en preentrenamiento | Apache 2.0 | PyTorch / safetensors |

La diferencia principal frente a los modelos base es el empaquetado: Mezzofluent agrupa siete idiomas en un solo repositorio, con cuantizacion int8 y nombres de fichero homogeneos orientados al alineamiento forzado, mientras que los modelos de origen se distribuyen por separado y sin cuantizar.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo ni de tasa de error (WER) para estos ficheros cuantizados; la cuantizacion int8 puede degradar ligeramente la precision respecto a los modelos base en punto flotante.
- Riesgo de alucinacion en el sentido de transcripciones erroneas cuando el audio tiene ruido, acentos no representados en Common Voice o calidad baja; el alineamiento forzado depende de que la transcripcion coincida con el audio.
- La salida es CTC sobre el vocabulario del modelo base; no hay puntuacion ni normalizacion de texto garantizada.
- Cobertura limitada a siete idiomas; no se documenta soporte para otros.
- La licencia Apache 2.0 permite uso comercial, pero al ser obras derivadas de modelos de terceros conviene conservar los avisos de atribucion de los modelos base y de Meta AI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.
- No se documenta el proceso de exportacion ni scripts de evaluacion, lo que dificulta reproducir la cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mezzofluent/mezzo-listening-packs
- Modelo base de Meta AI: https://huggingface.co/facebook/wav2vec2-large-xlsr-53
- Modelos base de Jonatas Grosman (ejemplo en ingles): https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-english
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
