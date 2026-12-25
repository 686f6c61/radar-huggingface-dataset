# kickvn/drumship

## Resumen

DrumShip es un conjunto de tres modelos ONNX publicados por el usuario kickvn (organizacion KICK) para tareas de procesado de audio: separacion de bateria en cuatro stems, separacion de bateria a partir de forma de onda y deteccion de tiempos (beats y downbeats). Los modelos estan disenados para ser consumidos por el plugin DrumShip y se han validado en CPU con ONNX Runtime 1.17.3, lo que los hace adecuados para despliegues sin GPU.

El paquete no entrena modelos nuevos: empaqueta y convierte a ONNX modelos derivados de SCNet Small (23 MB, entrada espectrograma), HT-Demucs fine-tuned para bateria (89 MB, entrada forma de onda) y Beat This! small0 (8 MB, entrada audio mono a 22,05 kHz), todos ellos con licencia MIT. El pipeline combina los dos separadores con pesos 40 % / 60 %, obteniendo 11,4 dB de SDR en bateria sobre 14 clips de 12 segundos.

Su relevancia actual es practica: ofrece un pipeline de separacion de bateria y seguimiento de tiempos listo para integrar en aplicaciones de audio (DAW, plugins, herramientas de transcripcion ritmica) con un peso total de 120 MB y sin dependencias de GPU, algo poco habitual en este tipo de tareas. No hay informacion sobre idiomas ni ficha de pipeline en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de separacion de fuentes y seguimiento de tiempos convertidas a ONNX (SCNet Small, HT-Demucs fine-tuned, Beat This! small0); detalles internos no disponibles |
| Parametros totales | No disponible (tamanos de fichero: 23 MB, 89 MB y 8 MB en fp16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de audio); ventana de audio no disponible |
| Tipos de cuantizacion | Pesos almacenados en fp16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modalidad de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (fp16) |

## Arquitectura y entrenamiento

El repositorio agrupa tres modelos independientes. `drums.onnx` realiza separacion de bateria en cuatro stems a partir de un espectrograma y esta basado en SCNet Small (23 MB). `drums2.onnx` realiza separacion de bateria a partir de la forma de onda (`mix` a `stems`) y deriva de HT-Demucs fine-tuned para drums (89 MB). `beats.onnx` detecta beats y downbeats a partir de audio mono de 22,05 kHz y devuelve salidas `beat` y `down` a 50 fps, basado en Beat This! small0 (8 MB).

No se documentan en la model card los datos de entrenamiento, el numero de tokens o muestras, ni si hubo etapas de ajuste fino posteriores a los modelos originales. La innovacion practica del paquete es la combinacion ponderada de los dos separadores (40 % `drums.onnx`, 60 % `drums2.onnx`), que alcanza 11,4 dB de SDR en bateria sobre 14 clips de 12 segundos, y la conversion a ONNX con pesos en fp16 para ejecucion en CPU con ONNX Runtime 1.17.3.

## Capacidades

- Separacion de bateria en cuatro stems a partir de espectrograma (`drums.onnx`).
- Separacion de bateria a partir de forma de onda (`drums2.onnx`).
- Deteccion de beats y downbeats con salida a 50 fps sobre audio mono de 22,05 kHz (`beats.onnx`).
- Combinacion de ambos separadores con pesos fijos 40 % / 60 % para mejorar el SDR de bateria.
- Ejecucion en CPU mediante ONNX Runtime 1.17.3, sin requisito de GPU.
- No se documenta soporte de tool calling, agentes, vision, texto ni capacidades multilingues.

## Casos de uso

- Plugin de DAW para separacion de bateria: integrar `drums.onnx` y `drums2.onnx` con la mezcla 40/60 documentada permite obtener cuatro stems de bateria con 11,4 dB de SDR directamente en la estacion de trabajo del usuario, sin GPU.
- Extraccion de stems para remezclas y mashups: usar `drums2.onnx` sobre el fichero de mezcla completo para aislar la bateria y conservar el resto del audio para procesado posterior.
- Analisis ritmico y sincronizacion: emplear `beats.onnx` a 22,05 kHz mono para obtener marcas de beat y downbeat a 50 fps, utiles en herramientas de alineacion temporal de pistas o edicion asistida.
- Transcripcion y cuantizacion ritmica: combinar la separacion de bateria con la deteccion de beats para cuantizar patrones de percusion en editores MIDI o herramientas de notacion.
- Deteccion de tempo y estructura en catalogos musicales: procesar lotes de audio en CPU con ONNX Runtime para indexar BPM y compases en bibliotecas grandes sin coste de GPU.
- Aplicaciones web o moviles de bajo consumo: el paquete completo pesa unos 120 MB en fp16 y funciona en CPU, lo que permite desplegar separacion de bateria y beat tracking en entornos con recursos limitados.
- Preprocesado para modelos de transcripcion musical: aislar la bateria y obtener la rejilla ritmica antes de alimentar un sistema de transcripcion de percusion.

## Benchmarks y rendimiento

Unico dato publicado en la model card: 11,4 dB de SDR en bateria sobre 14 clips de 12 segundos, usando la mezcla 40 % `drums.onnx` + 60 % `drums2.onnx`. No se han publicado resultados de benchmarks adicionales (por ejemplo MOS, F-measure de beat tracking o comparativas con otros modelos) en la informacion disponible.

| Metrica | Valor | Condiciones |
|---|---|---|
| SDR bateria | 11,4 dB | Mezcla 40 % `drums.onnx` + 60 % `drums2.onnx`, 14 clips de 12 s |

## Requisitos de hardware

- Inferencia en CPU: validada con ONNX Runtime 1.17.3; no se especifica el hardware exacto.
- VRAM estimada: no disponible; los modelos estan pensados para ejecutarse en CPU y el mayor de ellos pesa 89 MB en fp16.
- GPU recomendadas: no disponible; al ser modelos ONNX pequenos, cualquier GPU consumer (por ejemplo RTX 3060 o superior) seria sobrada, pero no hay datos oficiales.
- Cabe en GPU consumer: si, por tamano (120 MB totales en fp16), aunque no se documenta rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (version probada 1.17.3); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de audio ONNX.
- Latencia y throughput: no disponibles; solo se indica que la inferencia se ha probado en CPU.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrumShip (este paquete) | 120 MB totales en fp16 (23 + 89 + 8 MB) | Audio; 22,05 kHz mono para `beats.onnx` | 11,4 dB SDR bateria | MIT | ONNX en Hugging Face |
| SCNet (modelo base de `drums.onnx`) | No disponible | Audio / espectrograma | No disponible | No disponible en la informacion | GitHub (starrytong/SCNet) |
| HT-Demucs fine-tuned drums (base de `drums2.onnx`) | No disponible | Forma de onda | No disponible | No disponible en la informacion | GitHub (facebookresearch/demucs) |
| Beat This! small0 (base de `beats.onnx`) | No disponible | Audio 22,05 kHz mono | No disponible | No disponible en la informacion | GitHub (CPJKU/beat_this) |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se documenta evaluacion en CPU con ONNX Runtime 1.17.3; no hay datos de rendimiento en GPU ni de latencia.
- El SDR de 11,4 dB procede de solo 14 clips de 12 segundos; la muestra es pequena y puede no representar generos musicales diversos.
- Los modelos estan especializados en bateria: no se documenta separacion de otras fuentes (voz, bajo, guitarra) ni transcripcion de notas.
- `beats.onnx` requiere audio mono a 22,05 kHz y produce salidas a 50 fps; no se documenta tolerancia a otras frecuencias de muestreo o formatos estereo.
- La mezcla 40/60 entre separadores es una eleccion fijada por el autor; no se documenta si es optima para todos los generos o condiciones.
- La model card remite a `NOTICE.txt` para las atribuciones de los tres modelos originales, todos MIT segun el autor; conviene verificar dicho fichero y las licencias de los repositorios base antes de uso comercial.
- Riesgo de alucinacion no aplica en el sentido de texto, pero si existe riesgo de artefactos de separacion o falsos positivos en la deteccion de beats en audio con percusion no convencional.
- No hay informacion sobre sesgos ni limitaciones por idioma o region.

## Enlaces

- Hugging Face: https://huggingface.co/kickvn/drumship
- SCNet (base de `drums.onnx`): https://github.com/starrytong/SCNet
- HT-Demucs / Demucs (base de `drums2.onnx`): https://github.com/facebookresearch/demucs
- Beat This! (base de `beats.onnx`): https://github.com/CPJKU/beat_this
