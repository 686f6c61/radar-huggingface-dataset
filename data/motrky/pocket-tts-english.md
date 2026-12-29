# motrky/pocket-tts-english

## Resumen

Pocket TTS English (ID `motrky/pocket-tts-english`) es una exportacion a ONNX en 8 bits de la familia de modelos de sintesis de voz Kyutai Pocket TTS, empaquetada por el autor motrky para la aplicacion Nitpicky. Incluye el modelo acustico, el codificador de texto, el decodificador Mimi y nueve voces predefinidas en archivos `safetensors`, todo en aproximadamente 180 MB. La model card indica explicitamente que es una copia sin modificaciones de archivos producidos por terceros.

El repo soluciona un problema de distribucion: reune en un unico lugar de descarga los pesos necesarios para leer texto en voz alta en ingles sin depender de GPU, con salida a 24 kHz y ejecucion en CPU. Es relevante ahora porque el formato ONNX int8 hace viable la locucion local en portatiles y entornos sin acelerador, y porque las licencias permiten redistribucion (CC BY 4.0) y las voces combinan VCTK, LibriVox (CC0) y una voz interpretada para Kyutai. No se dispone de datos de arquitectura interna ni de parametros totales en la informacion consultada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de Kyutai; exportacion ONNX int8 con decodificador Mimi) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (archivos ONNX `*_int8.onnx`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC BY 4.0 (modelo y exportacion ONNX); voces con detalle propio |
| Formato de pesos | ONNX (int8) y safetensors (voces) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna ni los datos de entrenamiento del modelo base `kyutai/pocket-tts`. Lo que si se documenta es la tuberia de inferencia resultante: `text_conditioner_int8.onnx` y `tokenizer.model` procesan el texto, `flow_lm_main_int8.onnx` y `flow_lm_flow_int8.onnx` generan la representacion acustica, y `mimi_decoder_int8.onnx` convierte esa representacion en audio. El paquete pesa unos 180 MB y produce audio a 24 kHz.

Las voces proceden de tres fuentes: el corpus VCTK (CSTR, Universidad de Edimburgo, CC BY 4.0) aporta siete voces (Anna, Vera, Fantine, Paul, Eponine, George y Jane); Alba fue locutada por Alba MacKenna para Kyutai bajo CC BY 4.0; y Bill Boerst proviene de LibriVox bajo CC0. No hay informacion disponible sobre regimen de entrenamiento, RLHF, datos ni innovaciones tecnicas del modelo original.

## Capacidades

- Sintesis de voz en ingles a 24 kHz a partir de texto.
- Nueve voces predefinidas incluidas en el formato `safetensors`, sin necesidad de clonacion de voz.
- Ejecucion en CPU mediante exportacion ONNX en int8.
- Paquete autocontenido con codificador de texto, modelo acustico y decodificador Mimi.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documentan modos especiales (thinking mode, vision, audio de entrada).

## Casos de uso

- Lectura en voz alta dentro de aplicaciones de escritorio o moviles: el paquete ONNX int8 de unos 180 MB permite integrar "read aloud" en una app sin GPU y sin red, usando las voces incluidas y salida a 24 kHz.
- Accesibilidad para personas con discapacidad visual en entornos sin acelerador: al ejecutarse en CPU, el modelo puede leerse el contenido textual de una interfaz local en portatiles modestos.
- Prototipado offline de asistentes por voz en ingles: sirve para validar el flujo texto-a-voz en una fase temprana con un solo artefacto y nueve timbres para pruebas de usuario.
- Educacion y aprendizaje de ingles: generacion de locuciones a partir de texto de ejercicios con voces variadas provenientes de VCTK, util para practicas de comprension auditiva.
- Generacion de avisos y notificaciones sonoras en aplicaciones internas: la ventana de contexto y la longitud de salida no estan documentadas, por lo que el uso adecuado se limita a frases y parrafos cortos que conviene validar.
- Contenido de narration de voz en proyectos con licencia compatible: al permitir CC BY 4.0 y CC0, puede usarse en audiolibros o microcontenidos siempre que se acredite a Kyutai, a la exportacion ONNX y a las fuentes de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos operativos: tamano aproximado de 180 MB, ejecucion en CPU, frecuencia de muestreo de 24 kHz y nueve voces. No hay latencia, throughput ni evaluaciones subjetivas (MOS) documentadas.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; para GPU no se proporciona estimacion. El repo de 0.2 GB y los archivos int8 de unos 180 MB permiten inferencia incluso en memoria de cualquier portatil actual.
- GPU recomendadas: no disponibles; el objetivo documentado es CPU.
- Compatibilidad con GPU de consumo: no documentada. Por tamano cabria en cualquier GPU de consumo si se dispone de un runtime ONNX compatible, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (formato del paquete); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no corresponden a un modelo TTS ONNX.
- Latencia y throughput estimados: no disponibles. La unica referencia de calidad de salida es la frecuencia de muestreo de 24 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `motrky/pocket-tts-english` | no disponible | no disponible | sin benchmarks publicados | CC BY 4.0 | Hugging Face, ONNX int8, 9 voces |
| `kyutai/pocket-tts` (base) | no disponible | no disponible | no disponible en esta informacion | CC BY 4.0 | Hugging Face |
| `kyutai/pocket-tts-without-voice-cloning` (voces) | no disponible | no disponible | no disponible en esta informacion | ver licencias de voces | Hugging Face |
| `KevinAHM/pocket-tts-onnx` (exportacion) | no disponible | no disponible | no disponible en esta informacion | CC BY 4.0 | Hugging Face, revision `58a6d00c` |

No se dispone de datos de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite ingles; no hay soporte multilingue documentado.
- No hay benchmarks ni metricas de calidad objetiva publicadas para evaluar fidelidad o naturalidad.
- Riesgo de alucinacion acustica, pronunciaciones erroneas y prosodia inestable no evaluado; conviene revisar manualmente antes de publicar audio.
- Restricciones de uso de Kyutai: prohibido el uso ilegal, danino, enganoso, fraudulento o no autorizado; en particular la suplantacion o clonacion de voz sin consentimiento explicito y licito, la desinformacion y la presentacion de contenido generado como grabaciones reales. El uso debe cumplir la normativa aplicable.
- La exportacion es una copia sin modificar de terceros; el repositorio de origen no garantiza actualizaciones ni soporte.
- Se requiere atribucion CC BY 4.0 para el modelo y la exportacion, y respetar las condiciones de cada voz (VCTK CC BY 4.0, LibriVox CC0, Alba CC BY 4.0).
- El autor del repositorio no publica informacion sobre longitud maxima de texto, latencia ni calidad por voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/motrky/pocket-tts-english
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Exportacion ONNX de referencia: https://huggingface.co/KevinAHM/pocket-tts-onnx (revision `58a6d00c`)
- Voces sin clonacion: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning (revision `a7056f50`)
- Aplicacion Nitpicky: https://github.com/nitpicky-app/nitpicky
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC0: https://creativecommons.org/publicdomain/zero/1.0/
