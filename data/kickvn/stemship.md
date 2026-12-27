# kickvn/stemship

## Resumen

StemShip es un conjunto de tres modelos ONNX publicados por el usuario kickvn para la separacion de fuentes musicales (source separation) en pistas de audio: voz, bateria, bajo, guitarra, teclados, cuerdas y viento. Los modelos estan pensados para ser consumidos por el plugin StemShip de KICK y derivan de modelos de terceros: `vocal.onnx` parte del Mel-Band RoFormer Duality student de musetric, mientras que `band.onnx` e `inst.onnx` se derivan respectivamente de SCNet XL IHF y MVSep Mega 53, ambos de ZFTurbo.

El paquete es relevante porque empaqueta en formato ONNX un pipeline completo de separacion de stems ejecutable en CPU y en DirectML (Windows), con pesos en fp16 y operaciones reescritas para compatibilidad con ONNX Runtime 1.17.3. El repositorio ocupa aproximadamente 0,5 GB y cada fichero cubre una etapa distinta del pipeline: mascara vocal con STFT de 2048 puntos, espectros de bateria y bajo con FFT de 4096, y mascaras de cuatro instrumentos (guitarra, teclados, cuerdas frotadas y viento) con FFT de 2048.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica a un modelo de audio) ni los idiomas; la ficha se centra en las especificaciones de entrada/salida y en las metricas de separacion publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos derivados de RoFormer y SCNet, empaquetados en ONNX); sin detalle del autor |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo de audio; ventanas STFT de 2048 y 4096 puntos, hop de 441, 512 y 1024) |
| Tipos de cuantizacion | Pesos almacenados en fp16 y leidos como fp32 en `vocal.onnx`; computo en fp16 en `band.onnx` e `inst.onnx` |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | `apache-2.0-and-mit`: `vocal.onnx` bajo Apache 2.0; `band.onnx` e `inst.onnx` bajo MIT |
| Formato de pesos | ONNX (opset 18 con operadores `com.microsoft` en `vocal.onnx`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo, sino que reempaqueta y adapta pesos de tres modelos preexistentes. `vocal.onnx` (219 MB) se basa en el Mel-Band RoFormer Duality student de musetric; el autor reescribio el rotary embedding y los productos 5-D con operadores 4-D planos para que DirectML pueda ejecutarlos, bajo el opset 23 a opset 18 con operadores `com.microsoft` para ONNX Runtime 1.17.3, y almacena los pesos en fp16 leidos como fp32. `band.onnx` (111 MB) deriva de SCNet XL IHF y conserva solo las salidas de bateria y bajo, con la FFT interna expresada como productos matriciales y computo en fp16. `inst.onnx` (182 MB) deriva de MVSep Mega 53 y conserva solo las cabezas de guitarra, cuerdas frotadas y viento, con la atencion calculada en grupos de bandas y computo en fp16.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, algo esperable en modelos de separacion de audio. Tampoco se detalla el proceso de destilacion ni las condiciones de los conjuntos de evaluacion mas alla de las metricas reportadas.

## Capacidades

- Separacion de pista vocal y pista de acompañamiento (`beat = mix − vocal`) a partir de un espectrograma estereo de 44,1 kHz.
- Separacion de espectros de bateria y bajo mediante `band.onnx`.
- Generacion de mascaras complejas para guitarra (electrica y acustica), cuerdas frotadas y viento (incluido metal).
- Inferencia en CPU y en DirectML (Windows), con la advertencia de fijar `ep.dml.disable_graph_fusion` a `1`.
- Compatibilidad verificada con ONNX Runtime 1.17.3.
- Sin soporte de tool calling, agentes, vision, audio generativo ni capacidades multilingues: no es un LLM.

## Casos de uso

- Plugin de escritorio StemShip/KICK: integrar los tres ficheros ONNX en un plugin DAW para separar stems en tiempo de edicion sobre equipos sin GPU dedicada, aprovechando la ejecucion en CPU y DirectML.
- Produccion musical y remezclas: extraer voz, bateria y bajo de una mezcla ya masterizada para construir versiones instrumentales, acapellas o remixes con calidad medible (13,0 dB SDR en voz y 18,5 dB SDR en beat segun el autor).
- Karaoke y pistas de acompañamiento: usar `vocal.onnx` para obtener la mascara vocal y derivar la pista negativa como `mix − vocal`, con ventajas de simplicidad al ser una sola pasada.
- Transcripcion y analisis musical asistido: aislar bateria y bajo con `band.onnx` antes de alimentar herramientas de transcripcion ritmica o armonica, reduciendo interferencias del resto de instrumentos.
- Educacion musical y practica instrumental: generar pistas con la parte del instrumento del alumno atenuada usando `inst.onnx` para guitarra, cuerdas o viento y practicar sobre la mezcla resultante.
- Procesado por lotes en servidor Windows con DirectML: reutilizar los tres ONNX en un pipeline automatizado de catalogacion de audio, con la precaucion de aplicar `ep.dml.disable_graph_fusion=1` para evitar salidas incorrectas.
- Archivado y etiquetado de muestras: separar stems de grabaciones historicas para indexar fragmentos por instrumento antes de integrarlos en bibliotecas de samples.

## Benchmarks y rendimiento

El autor solo publica metricas de separacion para `vocal.onnx` sobre 12 clips de 12 segundos extraidos de canciones terminadas:

| Metrica | Resultado (mediana) |
|---|---|
| SDR voz | 13,0 dB |
| SDR beat | 18,5 dB |

No se han publicado resultados de benchmarks para `band.onnx` ni `inst.onnx` en la informacion disponible. Tampoco hay metricas de latencia, throughput ni comparaciones con otros sistemas de separacion.

## Requisitos de hardware

- Repositorio completo: aproximadamente 0,5 GB, con ficheros de 219 MB (`vocal.onnx`), 111 MB (`band.onnx`) y 182 MB (`inst.onnx`).
- VRAM: no disponible; al ejecutarse en CPU y DirectML no requiere GPU dedicada, aunque el consumo en DirectML depende del backend y no esta documentado.
- GPUs recomendadas: no disponible; el autor solo indica prueba en CPU y DirectML (Windows).
- Compatibilidad con GPU de consumo: probable en GPUs Windows con DirectML, aunque el tamaño de las entradas STFT (`[1, 2050, 1100, 2]`, `[1, 4098, 476, 2]`, `[1, 2050, 862, 2]`) implica picos de memoria no cuantificados.
- Opciones de despliegue: ONNX Runtime 1.17.3 con ejecucion en CPU y en DirectML; no se documentan vLLM, llama.cpp, Ollama ni TGI (son modelos de audio, no de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Tamano | Licencia | Observaciones |
|---|---|---|---|---|---|
| StemShip (este repo) | Conjunto de 3 ONNX | Stems voces, bateria, bajo, guitarra, teclados, cuerdas, viento | ~0,5 GB | Apache 2.0 + MIT | Requiere ONNX Runtime 1.17.3; probado en CPU y DirectML |
| Mel-Band RoFormer Duality student (`musetric/mel-band-roformer-duality-student-onnx`) | ONNX | Separacion vocal | No disponible | No disponible en la informacion | Modelo base directo de `vocal.onnx` |
| SCNet XL IHF (`ZFTurbo`, v1.0.15) | PyTorch/lanzamiento | Separacion multi-fuente | No disponible | No disponible en la informacion | Modelo base de `band.onnx` |
| MVSep Mega 53 (`ZFTurbo`, v1.0.21) | PyTorch/lanzamiento | Separacion multi-fuente | No disponible | No disponible en la informacion | Modelo base de `inst.onnx` |

## Limitaciones y advertencias

- En DirectML es obligatorio fijar `ep.dml.disable_graph_fusion` a `1`; en caso contrario las salidas son incorrectas segun el propio autor.
- `vocal.onnx` esta adaptado de opset 23 a opset 18 con operadores `com.microsoft`, por lo que puede no ejecutarse en runtimes ONNX que no soporten dichos operadores.
- El autor de `band.onnx` e `inst.onnx` no ofrece garantia alguna sobre los datos de entrenamiento de los modelos originales, lo que supone un riesgo de conformidad si se despliega en producto comercial.
- `vocal.onnx` se distribuye bajo Apache 2.0 y los otros dos bajo MIT; es necesario revisar `NOTICE.txt` para cumplir las condiciones de atribucion combinadas.
- `inst.onnx` agrupa guitarra (electrica y acustica) y no distingue entre ellas; la salida de viento incluye instrumentos de metal, y la salida de cuerdas cubre solo cuerdas frotadas.
- Las metricas (13,0 dB y 18,5 dB SDR) proceden de 12 clips de 12 segundos; no se aporta evaluacion en grabaciones largas ni en generos musicales variados.
- No se exponen parametros, arquitectura detallada ni contexto de inferencia, lo que dificulta estimar costes de despliegue y comparar frente a otros separadores.
- Riesgo de alucinacion, sesgos linguisticos y limitaciones de idioma no aplican del mismo modo que en un LLM, pero no se documenta el comportamiento del modelo ante audios fuera de la distribucion de entrenamiento.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que reduce la validacion externa disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kickvn/stemship
- Aviso de licencia: https://huggingface.co/kickvn/stemship/blob/main/NOTICE.txt
- Modelo base de `vocal.onnx`: https://huggingface.co/musetric/mel-band-roformer-duality-student-onnx
- Repositorio Music-Source-Separation-Training (ZFTurbo): https://github.com/ZFTurbo/Music-Source-Separation-Training
- Lanzamiento SCNet XL IHF v1.0.15: https://github.com/ZFTurbo/Music-Source-Separation-Training/releases/tag/v1.0.15
- Lanzamiento MVSep Mega 53 v1.0.21: https://github.com/ZFTurbo/Music-Source-Separation-Training/releases/tag/v1.0.21
