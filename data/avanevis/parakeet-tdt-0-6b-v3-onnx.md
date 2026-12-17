# avanevis/parakeet-tdt-0.6b-v3-onnx

## Resumen

Parakeet TDT 0.6B v3 ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) Parakeet TDT 0.6B v3 de NVIDIA, convertido por el usuario istupakov y reempaquetado sin modificaciones por avanevis. El modelo original emplea una arquitectura NeMo Conformer con decodificacion TDT (Token-and-Duration Transducer) y aproximadamente 600 millones de parametros, disenada para transcripcion multilingue en 25 idiomas europeos, entre ellos el castellano.

La relevancia de esta copia concreta es de infraestructura: ofrece los pesos ya convertidos a ONNX en dos variantes, una cuantizada a int8 para ejecucion en CPU y otra en precision completa (fp32) para GPU NVIDIA, de modo que el despliegue no requiere el stack NeMo ni PyTorch. El repositorio incluye sumas SHA-256 por fichero para verificar la integridad de las descargas. La licencia es CC BY 4.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (600M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | int8 (CPU) y fp32 (GPU NVIDIA) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder-model.onnx + encoder-model.onnx.data, decoder_joint-model.onnx, nemo128.onnx, vocab.txt) |
| Libreria | onnx-asr |
| Tamano del repositorio | 3,2 GB |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |
| Conversion ONNX original | istupakov/parakeet-tdt-0.6b-v3-onnx (commit 12905fe4f1766394867ef901b8ef4673a1f4fe2b) |

## Arquitectura y entrenamiento

El modelo original de NVIDIA se basa en un encoder Conformer (convolucion + atencion) acoplado a un decodificador de tipo Transducer con prediccion conjunta de token y duracion (TDT). Este esquema evita el uso de CTC puro y permite alinear audio y texto de forma mas eficiente, reduciendo pasos de decodificacion frente a transducers clasicos. El paquete ONNX separa el encoder (`encoder-model.onnx` mas su fichero de datos externo de 2,47 GB) del decoder-joint (`decoder_joint-model.onnx`) e incluye `nemo128.onnx`, el extractor de caracteristicas de audio, y `vocab.txt` con el vocabulario.

No se dispone en la informacion proporcionada de datos sobre el numero de horas de audio de entrenamiento, la composicion del dataset, el uso de tecnicas de aumento de datos ni si hubo ajuste fino supervisado adicional. La conversion a ONNX realizada por istupakov no introduce cambios en los pesos: la copia de avanevis es byte a byte identica al repositorio original, segun la model card.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 25 idiomas europeos, incluido el castellano.
- Transcripcion multilingue con un unico modelo, sin necesidad de seleccionar idioma manualmente por lo que indica la model card.
- Ejecucion en CPU mediante la variante int8 y en GPU NVIDIA mediante la variante fp32.
- Integracion mediante la libreria `onnx-asr`, sin dependencia de PyTorch ni de NeMo en tiempo de inferencia.
- Verificacion de integridad de ficheros mediante sumas SHA-256 publicadas.
- No se documentan en la informacion disponible capacidades de traduccion, diarizacion de hablantes, puntuacion avanzada, tool calling ni modos de razonamiento.

## Casos de uso

- Transcripcion de reuniones y llamadas en castellano: el modelo procesa audio en streaming o por lotes con la variante int8 en CPU, lo que permite desplegarlo en servidores sin GPU y obtener texto de reuniones internas sin enviar audio a servicios externos.
- Subtitulado de video y generacion de transcripciones para accesibilidad: al cubrir 25 idiomas europeos, un mismo pipeline puede transcribir contenido en espanol, frances, aleman o polaco sin cambiar de modelo.
- Atencion al cliente con analitica de voz: transcripcion de grabaciones de call center para alimentar busquedas, resumenes o clasificacion posterior, ejecutando la variante int8 en CPU para reducir coste por hora de audio.
- Dictado y entrada de voz en aplicaciones de escritorio: la variante int8 (encoder de 636 MB y decoder de 30 MB) cabe en equipos de usuario y permite dictado local sin conexion.
- Procesamiento por lotes de archivos de audio en pipelines de datos: la variante fp32 en GPU NVIDIA ofrece mayor precision para conjuntos grandes de grabaciones que se procesan de forma asincrona.
- Investigacion en ASR multilingue: el paquete ONNX sirve como linea base reproducible y verificable por hash para comparar con otros modelos o para estudiar el comportamiento del decoder TDT en distintos idiomas.
- Transcripcion en entornos con requisitos de soberania de datos: al ejecutarse en local con licencia CC BY 4.0 y sin llamadas a API externas, encaja en organizaciones que no pueden enviar audio a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la variante fp32 en GPU: los ficheros de encoder suman aproximadamente 2,48 GB (datos externos) mas el decoder-joint de 72 MB; el consumo real de memoria depende del framework ONNX Runtime y del tamano de lote, pero el modelo cabe holgadamente en GPUs con 4-6 GB de VRAM.
- Variante int8 para CPU: encoder de 636 MB y decoder de 30 MB, apta para equipos de escritorio y servidores sin GPU.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de ONNX Runtime (por ejemplo RTX 3060, RTX 4090, A100, H100); no se especifican requisitos minimos concretos en la informacion.
- Cabe en GPU de consumo: si, la variante fp32 cabe en GPUs consumer con al menos 4 GB de VRAM.
- Opciones de despliegue: `onnx-asr` (libreria indicada en el repositorio) sobre ONNX Runtime en CPU o GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 ONNX (esta copia) | 600M | 25 europeos | ONNX (int8 y fp32) | CC BY 4.0 | Copia verificada por hash del ONNX de istupakov |
| nvidia/parakeet-tdt-0.6b-v3 | 600M | 25 europeos | Pesos NeMo/PyTorch | CC BY 4.0 | Modelo original de NVIDIA |
| istupakov/parakeet-tdt-0.6b-v3-onnx | 600M | 25 europeos | ONNX | CC BY 4.0 | Conversion ONNX de referencia |
| Whisper large-v3 (comparativa de categoria) | 1550M | ~99 | PyTorch, GGUF, ONNX | MIT | Mayor cobertura de idiomas, mas pesado; datos no verificados en esta busqueda |

## Limitaciones y advertencias

- Es una copia de terceros: avanevis no es el autor del modelo ni de la conversion ONNX, y NVIDIA no respalda esta distribucion.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribucion a NVIDIA y a istupakov; conviene conservar el fichero `LICENSE` y las referencias en la documentacion del producto.
- El modelo cubre 25 idiomas europeos; no se documenta soporte para idiomas fuera de esa lista.
- No hay datos publicados en la informacion disponible sobre tasas de error (WER), sesgos por acento o dominio, ni comportamiento con audio ruidoso.
- Al ser un modelo ASR puro, no realiza traduccion, diarizacion ni puntuacion avanzada por si mismo; cualquier funcionalidad adicional requiere modelos auxiliares.
- La variante fp32 depende de un fichero de datos externo (`encoder-model.onnx.data`) que debe descargarse junto al `.onnx`; un despliegue incompleto falla al cargar.
- Las versiones del repositorio solo anaden ficheros y nunca reemplazan los existentes, segun la model card; para nuevas versiones debe consultarse el repositorio original de istupakov.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/avanevis/parakeet-tdt-0.6b-v3-onnx
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversion ONNX original: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Commit exacto copiado: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx/tree/12905fe4f1766394867ef901b8ef4673a1f4fe2b
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Sitio del reempaquetador: https://avanevis.com
