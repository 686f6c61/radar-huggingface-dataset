# chiakic/chiaki-utau

## Resumen

Chiaki UTAU es un banco de voces (voicebank) para los sintetizadores de canto UTAU y OpenUtau, publicado por el creador chiakic bajo el identificador `chiakic/chiaki-utau`. No se trata de un modelo de lenguaje ni de una red neuronal lista para inferencia: es un conjunto de muestras de audio pregrabadas, junto con los ficheros de configuración `oto.ini` y los alias correspondientes, que permiten a los motores UTAU y OpenUtau sintetizar voz cantada en japones. Las muestras se generaron haciendo cantar nota a nota al banco de voces DiffSinger Chiaki v1.7 y recortando cada unidad resultante.

El paquete se distribuye en dos variantes: una de sonidos aislados o CV (単独音), con 114 muestras y 119 entradas en `oto.ini`, y otra de fonemas encadenados o VCV (連続音), con 174 grabaciones VCV mas las 114 muestras aisladas para los ataques de frase, sumando 839 entradas en `oto.ini`. Ambas estan grabadas a una unica altura tonal, F4 (aproximadamente 349 Hz), y cubren kana basicos, sonidos sonoros y semisonoros, combinaciones de kana pequenos, ん y secuencias como ふぁ, てぃ, とぅ, うぃ o つぁ.

Su relevancia es acotada pero clara para la comunidad de síntesis vocal japonesa: ofrece una voz gratuita, con uso comercial permitido bajo credito, compatible con los motores clasicos UTAU y OpenUtau, y derivada de un voicebank DiffSinger moderno. El repositorio ocupa 0,3 GB y la ultima version es la v1.1, fechada el 3 de diciembre de 2026. El modelo no incluye pipeline declarado ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: banco de muestras de audio para sintesis concatenativa (UTAU/OpenUtau), no es un modelo neuronal |
| Parametros totales | No disponible (no es un modelo con parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica (muestras de audio; no hay pesos cuantizables) |
| Idiomas soportados | Japones (ja) |
| Licencia | `chiaki-voicebank-terms` (terminos propios, enlazados en chiaki.ch; uso comercial de obras permitido con credito) |
| Formato de pesos | ZIP con muestras de audio, `oto.ini`, alias y `terms.txt`; no hay safetensors ni GGUF |
| Motor compatible | UTAU y OpenUtau (clasico) |
| Variantes | CV (単独音) y VCV (連続音) |
| Altura tonal | Unica, F4 (aprox. 349 Hz) |
| Muestras | CV: 114; VCV: 174 mas 114 de ataque |
| Entradas `oto.ini` | CV: 119; VCV: 839 |
| Tamano del repositorio | 0,3 GB |
| Version actual | v1.1 (2026-12-03) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal en este repositorio. Chiaki UTAU es un voicebank de sintesis concatenativa: cada muestra de audio corresponde a una unidad de canto recortada y etiquetada, y el motor (UTAU o OpenUtau) selecciona, estira y une esas muestras en tiempo de sintesis. La calidad final depende en gran medida del resampler elegido: con `resampler.exe` clasico se obtiene el timbre caracteristico y algo ruidoso del UTAU primitivo, mientras que con resamplers basados en WORLD, como WORLDLINE-R de OpenUtau, el resultado es mas limpio.

El origen de las muestras si es un sistema neuronal: se generaron con el voicebank DiffSinger Chiaki v1.7, haciendo cantar al modelo nota a nota y recortando despues cada unidad. Los tiempos de los fonemas del `oto.ini` de la variante VCV se generaron automaticamente a partir de la alineacion de fonemas de DiffSinger, y en la v1.1 se acortaron los silencios previos a las oclusivas y se reajusto el `oto.ini`, ademas de igualar el volumen de las muestras. No se documentan datos de entrenamiento propios, numero de tokens ni fases de RLHF o DPO, porque no aplican a este artefacto.

## Capacidades

- Sintesis de voz cantada en japones sobre los motores UTAU y OpenUtau.
- Dos modos de articulacion: sonidos aislados (CV) y fonemas encadenados (VCV) con transiciones mas naturales entre silabas.
- Cobertura de kana basicos, sonidos sonoros y semisonoros, combinaciones de kana pequeno (きゃ, しゅ, ちょ), ん y secuencias extendidas (ふぁ, ふぃ, ふぇ, ふぉ, てぃ, でぃ, とぅ, どぅ, うぃ, うぇ, いぇ, つぁ).
- Alias de ぢ y づ mapeados a じ y ず.
- En la variante VCV, prefijos vocales a, i, u, e, o y ん, ataque `- CV` para inicio de frase y cierre `V R` para final de frase.
- Instalacion mediante arrastrar y soltar el ZIP en la ventana de UTAU o OpenUtau, con `install.txt` que coloca el banco en `voice/ChiakiCV_tandoku` o `voice/ChiakiVCV_renzoku`.
- Seleccion automatica del fonemizador en OpenUtau (Default para CV, Japanese VCV para VCV).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada: no es un modelo de lenguaje.

## Casos de uso

- Produccion musical amateur: un usuario de UTAU o OpenUtau puede escribir una melodia y letra en hiragana y obtener una pista vocal japonesa sin coste, usando el banco CV para frases sencillas o el VCV para lineas mas fluidas.
- Maquetas de canciones antes de grabar voz humana: sirve para validar melodia, prosodia y estructura de una cancion con una voz sintetica inteligible y con caracter retro, antes de contratar a un cantante.
- Videojuegos y aplicaciones con personajes cantantes: los terminos permiten incorporar el banco dentro de un juego o aplicacion y distribuirlo con la obra, siempre que no se cobre especificamente por el voicebank.
- Dobles y coros sinteticos: al estar grabado a F4, puede usarse como capa de armonia o coro en un rango de aproximadamente una octava alrededor de F4, combinado con otras pistas.
- Contenido para creadores (covers, MV, jingles): la licencia autoriza obras comerciales con credito "Vocal: Chiaki", lo que permite publicar covers o anuncios musicales con atribucion.
- Investigacion y docencia sobre sintesis concatenativa: util para comparar el comportamiento de resamplers clasicos frente a WORLD y para estudiar la conversion CV a VCV con plugins de UTAU.
- Pruebas de integracion en OpenUtau: sirve como banco de referencia para validar el flujo de instalacion, fonemizacion y renderizado en pipelines de generacion musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un banco de muestras de audio y no de un modelo con parametros, no aplican metricas como MMLU, HumanEval o GSM8K. La model card tampoco incluye evaluaciones subjetivas de calidad vocal (MOS) ni comparativas objetivas con otros voicebanks.

## Requisitos de hardware

- VRAM: no aplica; la sintesis concatenativa con UTAU u OpenUtau se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: ninguna imprescindible. Cualquier GPU moderna (RTX 4090, A100, H100) solo aportaria ventaja si el resampler o el motor concreto aprovecha aceleracion, algo que no se documenta.
- Compatibilidad con GPU de consumo: irrelevante para el funcionamiento basico; el cuello de botella es la CPU y el resampler elegido.
- Almacenamiento: el repositorio ocupa 0,3 GB; los ZIP individuales pesan 15 MB (CV) y 77 MB (VCV).
- Despliegue: UTAU (Windows) y OpenUtau. En UTAU sobre Windows con configuracion regional no japonesa se recomienda Locale Emulator, porque `oto.ini` y los alias estan en Shift-JIS y de lo contrario se corrompen.
- Latencia y throughput: no disponibles. Dependen del resampler y de la longitud del proyecto; con resamplers WORLD el renderizado suele ser mas lento que con `resampler.exe`, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Altura tonal | Licencia | Uso comercial | Disponibilidad |
|---|---|---|---|---|---|---|
| Chiaki UTAU | Banco UTAU/OpenUtau (CV y VCV) | Japones | Unica, F4 | Terminos propios (`chiaki-voicebank-terms`) | Si, con credito | Hugging Face, gratis |
| Chiaki DiffSinger v1.7 | Voicebank DiffSinger (neuronal) | Japones | No disponible | Terminos propios de Chiaki | Si, con credito | Hugging Face, gratis |
| Voicebanks UTAU genericos de la comunidad | Banco UTAU (CV/VCV) | Japones | Variable, a menudo multipitch | Variables, frecuentemente restrictivas | Depende de cada autor | Distribucion dispersa |
| Voicebanks DiffSinger de OpenVPI | Voicebank DiffSinger | Japones, chino, ingles | No disponible | Variable | Depende de cada modelo | Hugging Face y repos de OpenVPI |

La comparativa con voicebanks UTAU genericos es aproximada: no se dispone de datos de calidad objetivos ni de cifras de rendimiento que permitan una comparacion cuantitativa. Frente al DiffSinger Chiaki v1.7 del que deriva, este banco UTAU pierde naturalidad y flexibilidad de altura tonal, pero gana compatibilidad con los motores clasicos y un comportamiento mas predecible en proyectos UTAU existentes.

## Limitaciones y advertencias

- Altura tonal unica en F4: alejarse de F4 cambia el timbre de forma apreciable. Para resultados limpios se recomienda mantenerse en un rango de aproximadamente una octava alrededor de F4.
- Solo japones: no hay soporte para otros idiomas ni para fonemas ajenos al japones.
- Calidad dependiente del resampler: el resultado varia mucho entre `resampler.exe` y resamplers WORLD; no hay garantia de calidad homogenea entre configuraciones.
- Ajuste manual necesario: los tiempos del `oto.ini` VCV se generaron automaticamente desde DiffSinger y el propio autor recomienda retocar las transiciones problematicas en el editor de configuracion de UTAU.
- Problemas de codificacion en Windows no japones: `oto.ini` y alias en Shift-JIS; sin Locale Emulator los alias se corrompen.
- Licencia no estandar: no es una licencia OSI; se rige por los terminos de Chiaki, con texto completo en chiaki.ch y en `terms.txt` dentro de cada ZIP. En caso de discrepancia entre traducciones prevalece la version en chino.
- Restricciones de la licencia: prohibido suplantar a Chiaki o al creador, usarla para difamarles, vender o redistribuir el voicebank por separado, o usar la ilustracion de shONe fuera del ambito del voicebank. Si se cobra a los usuarios por una obra que lo incorpora, hay que notificarlo a voice@chiaki.ch.
- Obligacion de credito: las obras deben indicar "Vocal: Chiaki".
- Sin benchmarks ni evaluaciones publicadas: no hay datos objetivos de calidad, latencia ni comparativas con otros voicebanks.
- Riesgo de confusion con un modelo de IA: no es un modelo de lenguaje ni acepta prompts; no debe evaluarse con criterios de LLM.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/chiakic/chiaki-utau
- Pagina oficial y terminos completos: https://chiaki.ch/character/chiaki
- Terminos (ancla): https://chiaki.ch/character/chiaki#chiaki-terms
- Voicebank DiffSinger de origen (Chiaki v1.7): https://huggingface.co/chiakic/chiaki-diffsinger
- Descarga CV v1.1: https://huggingface.co/chiakic/chiaki-utau/resolve/main/Chiaki_UTAU_CV_tandoku_v1.1.zip
- Descarga VCV v1.1: https://huggingface.co/chiakic/chiaki-utau/resolve/main/Chiaki_UTAU_VCV_renzoku_v1.1.zip
- Contacto del autor: voice@chiaki.ch
- OpenUtau: no disponible en la informacion proporcionada
- DiffSinger (OpenVPI): no disponible en la informacion proporcionada
