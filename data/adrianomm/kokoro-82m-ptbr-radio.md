# adrianomm/kokoro-82m-ptbr-radio

## Resumen

Kokoro-82M en su variante para portugues de Brasil, publicada por el usuario adrianomm como `adrianomm/kokoro-82m-ptbr-radio`. Se trata de una copia modificada de Kokoro-82M v1.0 (licencia Apache 2.0) que parte de la exportacion ONNX de sherpa-onnx denominada `kokoro-multi-lang-v1_0`. El modelo realiza sintesis de voz (text-to-speech) a partir de fonemas ya generados, con salida de audio mono a 24 kHz.

La modificacion principal consiste en una cuantizacion dinamica de 8 bits (ONNX Runtime, por canal) aplicada a las partes del grafo situadas fuera del generador de sonido, mientras que las convoluciones del generador permanecen en precision completa. Ademas, se incluye un fichero `voices.bin` con diez voces, la mayoria mezclas ponderadas de las voces originales de Kokoro, orientadas a un registro de locucion radiofonica en portugues brasileno.

El interes practico reside en que ofrece un TTS ligero (82 millones de parametros, repo de 0,2 GB) para portugues de Brasil con voces listas para usar y un formato ONNX directamente desplegable en entornos de inferencia sin GPU dedicada. Es relevante para quienes necesitan sintesis de voz local en aplicaciones en portugues con requisitos moderados de latencia y recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M v1.0 exportado a ONNX (texto-fonemas a audio; generador de sonido con convoluciones) |
| Parametros totales | 82 millones (heredados de Kokoro-82M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (numero de tokens foneticos por sentencia; la ventana de estilo es de 510 entradas) |
| Tipos de cuantizacion | Cuantizacion dinamica de 8 bits por canal (ONNX Runtime) fuera del generador; convoluciones del generador en precision completa |
| Idiomas soportados | Portugues (pt), orientado a portugues de Brasil |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`), voces en `voices.bin` (float32 little-endian, forma (10, 510, 256)), `tokens.txt` |

Datos adicionales de la model card: entradas del modelo `tokens` (int64, [1, n], con 0 en ambos extremos), `style` (float32, [1, 256]) y `speed` (float32, [1]); salida de audio mono a 24 kHz. El texto debe convertirse previamente a fonemas.

## Arquitectura y entrenamiento

El modelo es una adaptacion de Kokoro-82M v1.0, un TTS de 82 millones de parametros. La arquitectura heredada combina un mapeo de tokens foneticos a representaciones y un generador de sonido convolutional que produce audio a 24 kHz. La model card no detalla los datos de entrenamiento originales ni si hubo fases de RLHF o DPO; esa informacion no esta disponible en el material proporcionado.

La innovacion de esta variante es de optimizacion y empaquetado, no de entrenamiento: se parte del export ONNX `kokoro-multi-lang-v1_0` de sherpa-onnx y se aplica cuantizacion dinamica de 8 bits por canal (ONNX Runtime) a todo el grafo excepto el generador, cuyas convoluciones se mantienen en precision completa para preservar la calidad del audio. Como resultado, el repo ocupa 0,2 GB. El estilo por sentencia se selecciona indexando `voices[speaker][numero de tokens de sonido]` sobre `voices.bin`, que contiene diez voces: mezclas ponderadas como dora 60% + bella 40% (voz 0), dora sola (voz 1), dora 60% + aoede/kore/nicole 40% (voces 2-4), alex 60% + michael/fenrir/george/eric 40% (voces 5-8) y santa 50% + onyx 50% (voz 9).

## Capacidades

- Sintesis de voz (text-to-speech) en portugues de Brasil a partir de texto fonemizado.
- Diez voces predefinidas, con identidades derivadas de mezclas de voces originales de Kokoro y un perfil orientado a locucion radiofonica.
- Control de velocidad mediante la entrada `speed`.
- Salida de audio mono a 24 kHz.
- Ejecucion mediante ONNX Runtime con partes del modelo cuantizadas a 8 bits.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras modalidades: el pipeline es exclusivamente text-to-speech.
- No se documentan capacidades de clonacion de voz ni de control de emocion mas alla de la seleccion de voz y velocidad.

## Casos de uso

- Locucion y doblaje de contenido radiofonico en portugues de Brasil: las voces son mezclas derivadas de Kokoro con un conjunto pensado para registro de radio, de modo que permiten generar narraciones con una voz estable seleccionando el indice de hablante y el estilo por longitud de secuencia.
- Audiolibros y narracion automatizada: el modelo genera audio a 24 kHz a partir de fonemas, y el control de `speed` permite ajustar el ritmo de lectura en aplicaciones de lectura en voz alta.
- Sintesis de voz en dispositivos sin GPU: al ser un export ONNX de 82 millones de parametros con cuantizacion de 8 bits, puede ejecutarse con ONNX Runtime en CPU, lo que encaja en aplicaciones locales o embebidas.
- Asistentes de voz en portugues: la integracion en un pipeline TTS requiere un front-end de fonemizacion en portugues y ONNX Runtime como runtime de inferencia.
- Generacion de avisos y locuciones para servicios automatizados (television, transporte, megafonia): un TTS ligero y desplegable localmente permite generar mensajes repetibles sin depender de servicios en la nube.
- Creacion de entornos de prueba y evaluacion de sistemas TTS: al exponer diez voces y permitir mezclas ponderadas, sirve para comparar calidad percibida y latencia en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; con 82 millones de parametros y cuantizacion parcial a 8 bits en un repo de 0,2 GB, el modelo cabe con holgadura en memoria de sistema o GPU de gama baja.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no se especifican modelos concretos, aunque el tamano (0,2 GB de repo, 82 M de parametros) es compatible con tarjetas de consumo.
- Opciones de despliegue: ONNX Runtime (runtime explicito de la cuantizacion) y sherpa-onnx, del que procede el export original.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adrianomm/kokoro-82m-ptbr-radio | 82 M | ONNX, ventana de estilo 510, 24 kHz | Portugues (pt) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes en la fecha de la ficha |
| hexgrad/Kokoro-82M | 82 M | Original multilingue; formato original (PyTorch/ONNX segun export) | Multilingue (original) | Apache 2.0 | Hugging Face |
| kokoro-multi-lang-v1_0 (sherpa-onnx) | 82 M | ONNX, multilingue | Multilingue | Apache 2.0 (segun Kokoro) | Export de sherpa-onnx |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no acepta texto directamente: requiere un front-end de conversioI a fonemas en portugues de Brasil; la calidad final depende tambien de esa conversion.
- La licencia es Apache 2.0, por lo que el uso comercial esta permitido con las obligaciones de la licencia (atribucion y aviso de cambios), heredadas del modelo base y de la modificacion.
- La model card indica que el habla generada por maquina debe presentarse como tal; hay que senalarlo en productos y contenidos.
- No hay informacion sobre sesgos de las voces, riesgo de alucinacion o artefactos de audio en la informacion proporcionada.
- Las voces son mezclas ponderadas de voces del modelo original; no hay datos publicados sobre fidelidad, prosodia ni estabilidad en textos largos.
- El repo registra 0 descargas y 0 likes, sin fecha de validacion de calidad ni evaluaciones publicadas: conviene validar la salida en el caso de uso concreto antes de produccion.
- La cuantizacion no afecta al generador de sonido, pero si a las partes restantes del grafo, lo que puede introducir diferencias de calidad frente al modelo original no documentadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adrianomm/kokoro-82m-ptbr-radio
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Export sherpa-onnx de origen: `kokoro-multi-lang-v1_0` (sin URL proporcionada en la informacion disponible)
