# chiakic/chiaki-utau

## Resumen

Chiaki UTAU es la version oficial para el motor UTAU del banco de voz Chiaki, originalmente publicado como fuente DiffSinger. Lo desarrolla el proyecto Chiaki (chiakic) y se distribuye como un paquete de muestras de audio grabadas, no como un modelo neuronal: no contiene pesos de red neuronal ni parametros entrenados, sino ficheros WAV con las muestras de voz y ficheros `oto.ini` con los metadatos de segmentacion. La voz pertenece al personaje Suzukaze Chiaki y la ilustracion asociada es obra de shONe.

El paquete se ofrece en dos variantes: una de sonido unico (CV, 114 muestras, 15 MB) y otra de sonido continuo (VCV, 174 grabaciones VCV mas 114 muestras CV para inicios de frase, 77 MB), ambas grabadas a una unica altura tonal de F4 (aproximadamente 349 Hz) y en japones. La version actual es la v1.2, publicada el 10 de diciembre de 2026, con ajustes de `oto.ini` orientados a mejorar los empalmes entre notas en la variante VCV.

Su relevancia es de nicho: sirve a la comunidad de sintesis vocal clasica (UTAU y OpenUtau) que necesita bancos de voz libres, ligeros y compatibles con flujos de trabajo heredados, donde el timbre final depende del resampler elegido y no de una inferencia neuronal. No es un modelo de lenguaje y no debe evaluarse con los criterios habituales de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: banco de muestras de audio para sintesis concatenativa (motor UTAU / OpenUtau clasico); no es una red neuronal |
| Parametros totales | No disponible (no existen pesos de modelo; el repo ocupa 0,5 GB) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica (audio PCM en WAV; no hay cuantizacion de pesos) |
| Idiomas soportados | Japones (ja) |
| Licencia | `chiaki-voicebank-terms` (licencia propia; texto completo en chiaki.ch y en `terms.txt` dentro de cada zip) |
| Formato de pesos | No disponible; se distribuyen archivos WAV y `oto.ini` (Shift-JIS) empaquetados en ZIP |

Datos adicionales del banco:

| Parametro | CV (単独音) | VCV (連続音) |
|---|---|---|
| Carpeta | `ChiakiCV_tandoku` | `ChiakiVCV_renzoku` |
| Alias | `か`, `きゃ`, `ふぁ`... | `a か`, `n で`, `- か`, `a R`... |
| Muestras | 114 | 174 VCV + 114 CV para inicios de frase |
| Lineas de `oto.ini` | 119 | 839 |
| Fonemizador en OpenUtau | Default | Japanese VCV |
| Altura tonal | F4 (aprox. 349 Hz) | F4 (aprox. 349 Hz) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni proceso de entrenamiento. Chiaki UTAU es un banco de voz concatenativo clasico: un conjunto de grabaciones de una cantante (la voz de Suzukaze Chiaki) segmentadas y etiquetadas mediante `oto.ini`, que define para cada muestra los puntos de desplazamiento, pre-utterance, overlap y cutoff. El motor (UTAU o OpenUtau en modo clasico) selecciona las muestras segun la letra en hiragana y las une, aplicando el resampler configurado para ajustar tono y duracion.

La innovacion tecnica es minima y deliberadamente retro: una unica altura tonal (F4) con todas las muestras, lo que obliga al resampler a estirar el tono fuera de ese registro y produce el timbre caracteristico del UTAU primigenio. La variante VCV incorpora contexto de vocal anterior (a, i, u, e, o, ん) y transiciones de inicio (`- CV`) y final (`V R`) de frase. En la v1.2 se amplio el overlap a 120 ms y se ajusto la fase de las muestras para reducir el efecto de voz duplicada en los empalmes; la v1.1 acorto los silencios previos a las oclusivas y reequilibro el volumen de las muestras. El banco cubre kana basicos, sonoros, semisonoros, combinaciones con kana pequena (きゃ, しゅ, ちょ...), ん, y las secuencias ふぁ/ふぃ/ふぇ/ふぉ, てぃ, でぃ, とぅ, どぅ, うぃ, うぇ, いぇ y つぁ; ぢ y づ son alias de じ y ず.

## Capacidades

- Sintesis de voz cantada en japones mediante concatenacion de muestras, no generacion neuronal.
- Soporte de letras en hiragana con conversion CV a VCV mediante plugin o escritura directa de alias.
- Cobertura de kana basicos, sonoros, semisonoros, combinaciones con kana pequena, ん y secuencias extendidas (ふぁ, てぃ, うぃ, つぁ, etc.).
- Compatibilidad con UTAU clasico y con OpenUtau en modo clasico, con seleccion automatica del fonemizador (Default para CV, Japanese VCV para VCV).
- El timbre resultante depende del resampler: `resampler.exe` produce el caracteristico zumbido del UTAU antiguo y los resamplers basados en WORLD (por ejemplo WORLDLINE-R en OpenUtau) dan un sonido mas limpio.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni procesamiento de vision o audio de entrada.

## Casos de uso

- Composicion musical amateur: un usuario escribe la melodia y la letra en hiragana en UTAU u OpenUtau y el banco sintetiza la voz cantada; la licencia permite publicar y vender las canciones resultantes con la atribucion "Vocal: Chiaki".
- Encargos comerciales de voz cantada: la licencia autoriza explicitamente trabajos por encargo, videojuegos, anuncios y contenido monetizado, siempre que se acredite la voz.
- Integracion en videojuegos y aplicaciones: el banco puede incrustarse y distribuirse junto con la obra (por ejemplo, un juego con un personaje cantante), con la restriccion de no cobrar por el banco en si.
- Produccion de covers y arreglos: la variante VCV, con contexto de vocal anterior y transiciones de inicio y fin de frase, ofrece empalmes mas naturales en frases largas que la variante CV.
- Creacion de contenido y merchandising de personaje: la licencia permite obras derivadas con el ajuste de personaje de Chiaki y el uso de la ilustracion de shONe en paginas y obras relacionadas.
- Flujos de trabajo con OpenUtau: el fonemizador Japanese VCV se selecciona automaticamente al elegir el banco VCV, lo que simplifica la configuracion en proyectos nuevos.
- Experimentacion con resamplers: al estar grabado a una sola altura tonal, el banco sirve para comparar el comportamiento de distintos resamplers (resampler.exe frente a WORLD) sobre el mismo material.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo neuronal, no existen metricas como MMLU, HumanEval o GSM8K aplicables; la evaluacion relevante es subjetiva (calidad percibida de los empalmes y del timbre segun el resampler).

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia de red neuronal. El consumo de memoria es el propio del motor UTAU u OpenUtau, que carga muestras de audio en RAM.
- GPU: no se requiere GPU. Cualquier equipo capaz de ejecutar UTAU u OpenUtau es suficiente.
- Tamano en disco: 15 MB el zip CV y 77 MB el zip VCV; el repositorio completo ocupa 0,5 GB.
- Despliegue: UTAU (arrastrando el zip a la ventana o copiando la carpeta a `voice/`) y OpenUtau (arrastrando el zip o mediante Herramientas > Instalar cantante). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; dependen del resampler y del motor, no del banco.
- Nota de entorno: `oto.ini` y los alias estan en Shift-JIS con hiragana; en Windows con configuracion regional distinta de la japonesa hay que ejecutar UTAU con Locale Emulator u equivalente para evitar caracteres corruptos.

## Comparativa con modelos similares

No se dispone de datos de otros bancos de voz UTAU en la informacion proporcionada para establecer una comparativa cuantitativa. Como referencia cualitativa, la propia model card menciona la version DiffSinger del mismo personaje (chiakic/chiaki-diffsinger), que es un modelo neuronal de sintesis cantada con la misma licencia y voz, frente a la cual Chiaki UTAU se posiciona como la variante clasica de muestras concatenadas.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chiaki UTAU (CV/VCV) | Banco de muestras concatenativo | No aplica | No aplica | `chiaki-voicebank-terms` | Hugging Face (chiakic/chiaki-utau) |
| Chiaki DiffSinger | Modelo neuronal de sintesis cantada | No disponible | No disponible | Misma licencia de Chiaki | Hugging Face (chiakic/chiaki-diffsinger) |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento; cualquier evaluacion con benchmarks de LLM carece de sentido.
- Altura tonal unica (F4): fuera de aproximadamente una octava alrededor de F4 el timbre se degrada de forma perceptible; la propia documentacion recomienda centrarse en ese rango.
- Calidad dependiente del resampler: el resultado cambia mucho entre `resampler.exe` y los resamplers WORLD, lo que dificulta garantizar una calidad uniforme en produccion.
- `oto.ini` de la variante VCV generado automaticamente: los empalmes problematicos requieren ajuste manual en el editor de configuracion de muestras de UTAU.
- Problemas de codificacion: los alias en Shift-JIS pueden corromperse en Windows no japones sin Locale Emulator.
- Restricciones de licencia: se permite uso comercial de las obras con atribucion ("Vocal: Chiaki"), pero se prohibe vender o redistribuir el banco en si mismo, hacerse pasar por Chiaki o el autor, y usar la ilustracion de shONe fuera del contexto del banco. En caso de discrepancia entre traducciones de los terminos prevalece la version en chino.
- Si se cobra a usuarios por una obra que incorpora el banco, debe notificarse a voice@chiaki.ch.
- La licencia no es una licencia open source estandar (es una licencia propia de tipo "other"), por lo que conviene revisar el texto completo antes de integrarla en productos.
- No se han publicado metricas objetivas de calidad ni comparativas con otros bancos UTAU.

## Enlaces

- Hugging Face: https://huggingface.co/chiakic/chiaki-utau
- Pagina oficial y terminos de uso: https://chiaki.ch/character/chiaki
- Terminos (ancla): https://chiaki.ch/character/chiaki#chiaki-terms
- Version DiffSinger de Chiaki: https://huggingface.co/chiakic/chiaki-diffsinger
- Descarga CV v1.2: `Chiaki_UTAU_CV_tandoku_v1.2.zip` (en el repositorio de Hugging Face)
- Descarga VCV v1.2: `Chiaki_UTAU_VCV_renzoku_v1.2.zip` (en el repositorio de Hugging Face)
- Contacto: voice@chiaki.ch
