# chuchur/zicut-models

## Resumen

ZiCut offline audio models es un repositorio de pesos en formato ONNX publicado por el usuario chuchur, pensado como conjunto de recursos descargables para la aplicacion ZiCut. No es un modelo de lenguaje generativo, sino una coleccion de redes de audio para tres tareas concretas: separacion de fuentes (vocal e instrumental), alineamiento forzado de canto en mandarin y conversion de voz cantada (voice conversion) para generar versiones cover.

El repositorio agrupa un separador de audio derivado de HT Demucs (via StemSplitio), una red de alineamiento de canto en mandarin basada en el checkpoint SOFA con diccionario extendido OpenCpop y un conjunto de seis grafos ONNX de Seed-VC v1 (44,1 kHz, condicionado por F0) para conversion de voz: encoder Whisper, encoder de estilo CAMPPlus, extractor de F0 RMVPE, regulador de longitud, estimador DiT CFM y vocoder BigVGAN a 44,1 kHz.

Su relevancia es practica: permite ejecutar un pipeline completo de procesamiento de audio (separacion, alineamiento fonetico y conversion de voz) de forma offline con ONNX Runtime, sin depender de frameworks de entrenamiento, lo que facilita el despliegue en aplicaciones de escritorio. El tamano del repositorio es de 2,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo de redes: HT Demucs (separacion), red de alineamiento de canto en mandarin (entrada mel [1, 128, T], salida con logits de frontera y fonema), Seed-VC v1 (Whisper encoder, CAMPPlus, RMVPE, length regulator, DiT CFM, BigVGAN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la entrada del alineador es una secuencia mel de longitud T variable) |
| Tipos de cuantizacion | Pesos convolucionales en INT8 simetrico con dequantizacion a coma flotante; grafos Seed-VC en float32 |
| Idiomas soportados | zh (mandarin) para el alineamiento de canto; el diccionario CMU se usa para pistas de pronunciacion en ingles |
| Licencia | no disponible para el conjunto; GPL-3.0 para los componentes Seed-VC (seed-vc/LICENSE) y licencias especificas por componente (vocal-separator/LICENSE, singing-aligner/LICENSE, CMUDICT-LICENSE) |
| Formato de pesos | ONNX (opset 17 en los grafos Seed-VC), con manifest.json de tamanos y checksums SHA-256 |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo, sino varios grafos ONNX independientes que se encadenan en el pipeline de ZiCut. El separador de audio acepta audio estereo a 44,1 kHz y procede de HT Demucs exportado a ONNX por StemSplitio. El alineador de canto en mandarin toma caracteristicas mel normalizadas con forma [1, 128, T] y devuelve logits de frontera y de fonema; deriva del checkpoint SOFA v1.0.1 con el diccionario extendido OpenCpop, y sus pesos convolucionales se almacenan en INT8 simetrico dequantizado en inferencia. Los modelos de AI cover bajo `seed-vc/` son los seis grafos ONNX de Seed-VC v1 a 44,1 kHz condicionados por F0, todos con entradas y salidas float32 y opset 17.

No se proporcionan datos sobre el numero de tokens, horas de audio de entrenamiento, composicion del dataset ni sobre tecnicas de ajuste (RLHF, DPO u otras), ya que no son modelos de lenguaje. La innovacion tecnica destacable es la exportacion a ONNX de un pipeline de voice conversion completo (encoder Whisper, estilo CAMPPlus, F0 RMVPE, DiT CFM y vocoder BigVGAN) para ejecucion offline con ONNX Runtime, junto con el almacenamiento INT8 de las convoluciones del alineador para reducir el peso del repositorio.

## Capacidades

- Separacion de audio estereo a 44,1 kHz en fuentes vocales e instrumentales (HT Demucs).
- Alineamiento forzado de canto en mandarin: deteccion de fronteras y fonemas a partir de caracteristicas mel.
- Conversion de voz cantada (singing voice conversion) condicionada por F0 a 44,1 kHz mediante Seed-VC v1.
- Extraccion de pitch fundamental (F0) con RMVPE.
- Codificacion de estilo de hablante con CAMPPlus y de contenido con el encoder Whisper.
- Sintesis de audio a 44,1 kHz con el vocoder BigVGAN.
- Uso de diccionario CMU para pistas de pronunciacion en ingles.
- Ejecucion offline con ONNX Runtime, sin necesidad de GPU ni de frameworks de entrenamiento.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.

## Casos de uso

- Generacion de AI covers: el pipeline encadena separacion vocal, extraccion de F0 con RMVPE y conversion con Seed-VC v1 para transformar la voz de una grabacion en la de otro cantante manteniendo la melodia original.
- Karaoke y sincronizacion de letras: el alineador de canto en mandarin produce logits de frontera y fonema que permiten generar marcas temporales por silaba o caracter para resaltar la letra en tiempo real.
- Edicion de pistas vocales: el separador HT Demucs permite aislar la voz de una mezcla estereo para aplicar procesado posterior (EQ, reverb, conversion) sin afectar al acompanamiento.
- Aplicaciones de escritorio offline: al distribuirse como grafos ONNX con manifest de checksums, ZiCut puede empaquetar el pipeline en una app local sin conexion a servicios en la nube.
- Prototipado de investigacion en voice conversion: los seis grafos Seed-VC permiten sustituir componentes individuales (por ejemplo, el vocoder o el extractor de F0) para experimentar con variantes.
- Transcripcion fonetica asistida de canto: el alineador con diccionario OpenCpop y CMU puede usarse para obtener transcripciones foneticas alineadas de grabaciones en mandarin y pistas en ingles.
- Evaluacion de calidad de sintesis: el vocoder BigVGAN a 44,1 kHz sirve como referencia para comparar la calidad de audio de otros vocoders en tareas de conversion de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2,2 GB en disco y los grafos Seed-VC operan en float32, por lo que se recomienda al menos 4-6 GB de VRAM para cargar el pipeline completo en GPU.
- GPU recomendadas: no disponible; al ser grafos ONNX, funcionan en cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) y tambien en CPU.
- Compatibilidad con GPU de consumo: si, el pipeline esta disenado para ejecucion offline en equipos de escritorio; el separador y el vocoder son los componentes mas costosos.
- Opciones de despliegue: ONNX Runtime (libreria declarada en el repositorio); no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a modelos de audio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZiCut offline audio models | Pipeline ONNX de separacion, alineamiento y voice conversion | no disponible | no aplica | no disponible (GPL-3.0 en Seed-VC) | Hugging Face (chuchur/zicut-models) |
| HT Demucs (original) | Separacion de fuentes | no disponible | no aplica | MIT (segun el repositorio de Demucs) | GitHub facebookresearch/demucs |
| SOFA v1.0.1 | Alineamiento de canto en mandarin | no disponible | no aplica | no disponible | GitHub qiuqiao/SOFA |
| Seed-VC v1 | Voice conversion | no disponible | no aplica | GPL-3.0 | GitHub Plachtaa/Seed-VC |

La diferencia principal de ZiCut respecto a los proyectos originales es que empaqueta los modelos ya exportados a ONNX con checksums y un manifest, lo que simplifica el despliegue offline, a costa de quedar ligado a las versiones concretas de los checkpoints subyacentes.

## Limitaciones y advertencias

- El alineador de canto esta entrenado para mandarin; los resultados en otros idiomas son aproximados, segun la propia model card.
- Los componentes Seed-VC estan bajo licencia GPL-3.0, lo que impone obligaciones de copyleft si se distribuye una aplicacion que los incluya.
- La licencia del conjunto y de los componentes de separacion y alineamiento no esta declarada de forma explicita en la informacion disponible; es necesario revisar los ficheros LICENSE por componente antes de un uso comercial.
- El repositorio no incluye datos de rendimiento ni de calidad objetiva (MOS, WER, etc.), por lo que no se puede evaluar su precision frente a los modelos originales.
- Es necesario usar la configuracion y los diccionarios correspondientes; un desajuste entre versiones de grafos y diccionarios puede degradar el alineamiento.
- El separador requiere audio estereo a 44,1 kHz; entradas mono o con otra frecuencia de muestreo necesitan preprocesado.
- No es un modelo de lenguaje: no debe emplearse para tareas de generacion de texto, codigo o razonamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/chuchur/zicut-models
- HT Demucs: https://github.com/facebookresearch/demucs
- StemSplitio htdemucs-onnx: https://huggingface.co/StemSplitio/htdemucs-onnx/tree/d54ed9eb60e258ea82131c6ee14578628816456a
- SOFA v1.0.1: https://github.com/qiuqiao/SOFA/releases/tag/v1.0.1
- Diccionario OpenCpop de SOFA: https://github.com/qiuqiao/SOFA/tree/9549c6a86d16019c817eefe4bb8183405da524cc/dictionary
- CMU Pronouncing Dictionary: https://github.com/cmusphinx/cmudict
- Seed-VC: https://github.com/Plachtaa/Seed-VC
