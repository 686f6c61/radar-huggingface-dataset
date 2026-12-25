# Allinsama/gradium__phonon-31m-en

## Resumen

phonon-31m-en es un modelo de texto a voz (text-to-speech) en ingles desarrollado por Gradium, presentado bajo el alias de repositorio `Allinsama/gradium__phonon-31m-en` en Hugging Face. Convierte texto en audio mono a 24 kHz con una calidad descrita por el autor como alta y un enfoque claro: ejecucion en dispositivo, incluido navegador, movil o CPU de portatil. Forma parte de la familia Phonon y se distribuye con licencia Apache 2.0, lo que lo hace directamente utilizable en productos comerciales.

Tecnicamente, el modelo no es un transformer autoregresivo de texto clasico: es un transformer de flow matching que predice latentes de audio a partir del texto, un fotograma de 80 ms cada vez, y delega la sintesis final en el decodificador del codec Mimi de Kyutai. Segun la model card, el modelo tiene 31 millones de parametros (sin contar el tokenizador de audio), aunque los metadatos del Hub registran 41.096.035 parametros en los pesos completos. Su relevancia actual radica en que permite streaming de audio mientras se genera y cabe en 64,5 MB en cuantizacion de 8 bits, algo poco habitual en TTS de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching que predice latentes de audio por fotogramas de 80 ms, con decodificador del codec Mimi |
| Parametros totales | 31M segun la model card; 41.096.035 segun los metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (archivo `model.q8.gguf`, 64,5 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (`model.q8.gguf`); repo de 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la linea de Pocket TTS y el codec Mimi de Kyutai. Un transformer de flow matching genera latentes de audio condicionados por el texto, avanzando en fotogramas de 80 ms, y el decodificador de Mimi transforma esos latentes en forma de onda a 24 kHz en mono. Este diseno por fotogramas es lo que habilita el streaming: el audio puede empezar a reproducirse antes de que termine la generacion completa.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco documenta innovaciones adicionales como decodificacion especulativa o atencion lineal. Si se documenta el mecanismo de voces: las voces se cargan como latentes de hablante (`speaker_wavs`, con forma de fotogramas por 512) desde el repositorio `gradium/phonon-voices`, y el repo incluye un `default-voice.safetensors` con el mismo formato.

## Capacidades

- Sintesis de voz en ingles con salida mono a 24 kHz.
- Streaming de audio: los fragmentos llegan mientras el resto se sigue generando.
- Ejecucion en dispositivo: navegador (WASM), iPhone/iPad/Mac via Core ML, Android y vista previa para NPU de Snapdragon.
- Control de voz mediante latentes de hablante; el ejemplo de la model card usa la voz "Easton" (en-US).
- Normalizacion de texto dependiente del idioma en el runtime `ptts` (numeros, simbolos, fechas); en la ruta de Transformers el tokenizador no expande numeros, importes, simbolos ni direcciones.
- Integracion con Transformers (v5.21 o superior) mediante `GradiumPhononTTSForConditionalGeneration` y `AutoProcessor`.
- No se documentan capacidades de vision, audio de entrada, razonamiento, codigo ni tool calling, por lo que no estan disponibles.

## Casos de uso

- Lectura por voz en aplicaciones web: el paquete `phonon-tts` de npm permite sintetizar en el navegador con WebAssembly y empezar a reproducir audio antes de completar la frase, adecuado para articulos, notificaciones o asistencia en pagina.
- Asistentes de voz en movil sin conexion: con Core ML en iOS/macOS o la guia de Android, el modelo puede generar respuestas habladas localmente sin depender de la nube, util en escenarios de privacidad o conectividad limitada.
- Accesibilidad en aplicaciones de escritorio: en CPU de portatil, un modelo de 31M en q8 (64,5 MB) ofrece lectura de texto a voz para lectores de pantalla o avisos del sistema sin GPU dedicada.
- Generacion de audiolibros y boletines: la API de Python (`ptts`) permite sintetizar textos largos a WAV con una voz fija; para textos extensos en la ruta de Transformers hay que dividir con `processor.split_text`.
- Interfaces conversacionales de baja latencia: el streaming por fotogramas de 80 ms reduce el tiempo hasta el primer audio, lo que encaja en agentes de voz que necesitan respuesta inmediata.
- Pruebas A/B de voces en producto: las voces se almacenan como latentes independientes en `gradium/phonon-voices`, de modo que cambiar de voz no requiere reentrenar ni descargar otro modelo.
- Prototipado de narracion multiuso en pipelines de contenido: la licencia Apache 2.0 permite integrar la sintesis en herramientas comerciales de generacion de video o podcast sin restricciones no comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos q8 ocupan 64,5 MB y el repo completo 0,2 GB, por lo que el consumo es propio de un modelo de decenas de millones de parametros.
- GPU recomendadas: no se especifican; el diseno apunta a ejecucion en CPU de portatil, navegador, movil y NPU de Snapdragon, no a GPU de datacenter.
- Cabe en GPU de consumo: si, aunque no es su caso de uso principal; conviene ejecutarlo en CPU o aceleradores integrados.
- Opciones de despliegue: runtime `ptts` (Python, CLI y binario standalone via Homebrew o GitHub Releases), `phonon-tts` en npm para navegador, Core ML en Apple, guia Android y vista previa QNN para NPU de Snapdragon; tambien Transformers 5.21 o superior.
- Latencia y throughput estimados: no disponibles; el streaming emite audio en fotogramas de 80 ms, pero no se publican cifras de tiempo hasta el primer audio ni de factor de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos q8 | Idiomas | Licencia |
|---|---|---|---|---|
| phonon-31m-en | 31M | 64,5 MB | Ingles | Apache 2.0 |
| phonon-40m-en | 40M | 74,6 MB | Ingles | CC BY-NC 4.0 |
| phonon-40m-multilingual | 40M | 74,6 MB | 5 idiomas | CC BY-NC 4.0 |
| phonon-40m-es | 40M | 74,6 MB | Espanol | CC BY-NC 4.0 |

Todos comparten runtime y estructura de archivos, de modo que cambiar de modelo equivale a cambiar el repo ID. La diferencia clave de phonon-31m-en es la licencia Apache 2.0 frente a CC BY-NC 4.0 del resto de la familia, lo que lo convierte en la unica opcion de la familia apta para uso comercial. No se dispone de datos de benchmarks ni de comparativas con modelos TTS de otros autores.

## Limitaciones y advertencias

- Solo soporta ingles; no hay version en espanol con licencia Apache 2.0 dentro de la familia (la variante `phonon-40m-es` es CC BY-NC 4.0).
- La model card no documenta sesgos, riesgo de alucinacion acustica ni calidad subjetiva medida (MOS), por lo que conviene evaluarlos antes de produccion.
- En la ruta de Transformers el tokenizador no expande numeros, importes, simbolos ni direcciones; si se necesita esa normalizacion hay que usar el runtime `ptts` con `lang` o preprocesar el texto.
- Los textos largos deben dividirse manualmente con `processor.split_text` en Transformers; el runtime `ptts` gestiona el streaming.
- El repositorio figura bajo el alias `Allinsama/gradium__phonon-31m-en`, mientras que la model card y el runtime referencian `gradium/phonon-31m-en`; hay que verificar que el repo ID usado en produccion exista y sea el correcto.
- No se documentan requisitos de atribucion adicionales mas alla de Apache 2.0, pero el modelo se apoya en Pocket TTS y el codec Mimi de Kyutai, cuyas licencias conviene revisar.
- El registro en el Hub muestra 0 descargas, 0 likes y una creacion en 2026-12-25, por lo que es un artefacto reciente y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Allinsama/gradium__phonon-31m-en
- Modelo original referenciado en la model card: https://huggingface.co/gradium/phonon-31m-en
- Pagina del producto Phonon: https://gradium.ai/phonon
- Repositorio de voces: https://huggingface.co/gradium/phonon-voices
- Coleccion de la familia Phonon: https://huggingface.co/collections/gradium/phonon
- Demo en el navegador: https://huggingface.co/spaces/gradium/phonon
- Runtime en GitHub: https://github.com/gradium-ai/xn-ptts
- Paquete Python: https://pypi.org/project/ptts/
- Paquete npm para navegador: https://www.npmjs.com/package/phonon-tts
- Documentacion de Transformers: https://huggingface.co/docs/transformers/model_doc/gradium_phonon_tts
- Pocket TTS (Kyutai): https://github.com/kyutai-labs/pocket-tts
- Comunidad en Discord: https://discord.gg/T85yt8kD33
