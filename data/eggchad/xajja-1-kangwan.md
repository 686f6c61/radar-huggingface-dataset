# Eggchad/xajja-1-kangwan

## Resumen

Xajja 1 Kangwan (สัจจะ 1 กังวาน) es un modelo de síntesis de voz (text-to-speech) en tailandés desarrollado por el usuario Eggchad, publicado el 30 de diciembre de 2026. Genera audio en tailandés con una única voz masculina y cuatro emociones seleccionables (neutral, triste, emocionado y regañón), más dos estilos experimentales (narrador y asistente) y control de velocidad entre 0.25 y 4. Su rasgo diferencial es el despliegue: el modelo completo cabe en unos 3,80 MB e incluye motor de texto y motor de síntesis compilados a WebAssembly, por lo que funciona en navegador o en Node.js 18 o superior sin GPU.

La arquitectura deriva de TinyVoca-Vi, a la que se añaden tonos tailandeses, controles de emoción, estilo de habla y un módulo de generación de ruido de fricción. El modelo de voz tiene 4.871.690 parámetros almacenados en `voice.bin` (3,41 MB), acompañado de un diccionario de pronunciación de 59.345 entradas (255.885 bytes) y dos módulos WASM comprimidos con gzip (59 KB y 31 KB). La salida es a 24 kHz en mono, o estéreo si se activa el sistema de realce de voz.

Es relevante porque demuestra que una síntesis de voz expresiva mínimamente viable para un idioma de bajos recursos puede ejecutarse íntegramente en el dispositivo sin salida de datos a terceros y con una huella de menos de 4 MB, lo que abre la puerta a integraciones en aplicaciones web, lectura accesible y automatización local. La contrapartida es un respaldo de calidad limitado: los resultados subjetivos provienen de un único oyente (el propio autor) y la voz se entrenó con datos generados sintéticamente por VoxCPM2, no con grabaciones humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal derivada de TinyVoca-Vi (desarrollada sobre tiny-voca), con tonos tailandeses, control de emoción y estilo, y módulo de generación de ruido de fricción |
| Parametros totales | 4.871.690 (voice.bin) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-speech por frase) |
| Tipos de cuantizacion | Pesos guardados a 8 bits para el control de ritmo y tono, y a 4 bits para la generación de forma de onda; no se documentan otras cuantizaciones |
| Idiomas soportados | Tailandés (th); incluye pronunciación de palabras inglesas embebidas en texto tailandés |
| Licencia | Dual: Apache-2.0 y CC-BY-SA-4.0 |
| Formato de pesos | `voice.bin` (binario propietario), `words/words.bin`, módulos `js/tinyfront.wasm.gz` y `js/engine.wasm.gz` |

Otros datos del repositorio: 24 kHz de frecuencia de muestreo, salida mono (estéreo con el realce de voz activado), tamaño total del paquete aproximado de 3,80 MB y 59.345 entradas en el diccionario de pronunciación.

## Arquitectura y entrenamiento

El modelo parte de la arquitectura TinyVoca-Vi, una variante de tiny-voca, sobre la que el autor añadió modelado explícito de los tonos tailandeses, entradas de control para la emoción y el estilo de habla, y un componente nuevo para generar ruido de fricción en las consonantes. La inferencia se reparte entre dos módulos WebAssembly: `tinyfront.wasm.gz` (59.078 bytes) hace el front-end de texto a fonemas y `engine.wasm.gz` (31.552 bytes) sintetiza el audio. Los pesos se empaquetan en 8 bits para los componentes de ritmo y tono y en 4 bits para la generación de onda, una decisión que reduce el paquete por debajo de 4 MB a cambio de la nitidez observada en la comparación con el modelo anterior.

El entrenamiento se hizo con 4.824 clips (6,95 horas) de voz tailandesa masculina generada por VoxCPM2 a partir de la descripción "A Thai man in his forties, stage actor and audiobook narrator, deep resonant voice, highly expressive performance, very wide pitch range, dramatic pauses, hushed whispers that burst into loud excitement". Los clips se limpiaron con Sidon antes de usarse como referencia y se filtraron con un programa automático que descartó los problemáticos, sin revisión humana de todos ellos. Las frases de entrenamiento las escribió el asistente Claude para este proyecto y no se han publicado. La evaluación subjetiva la realizó exclusivamente el autor con oído nativo de tailandés, a ciegas respecto al origen de cada clip.

## Capacidades

- Síntesis de voz en tailandés con una única voz masculina de registro profundo.
- Control de emoción: las etiquetas `neutral`, `sad`, `excited` y `bark` (regañón).
- Estilos de habla experimentales: `storyteller` (narrador) y `assistant` (asistente), no validados con pruebas auditivas.
- Variante `loud` (voz alta), marcada como experimental y también sin pruebas auditivas.
- Control de velocidad ajustable entre 0.25 y 4.
- Realce de voz desactivado por defecto: ajuste de tono, control de volumen y añadido de reverberación estéreo de sala pequeña.
- Durante la inferencia, el programa informa de los fragmentos que no puede procesar y los omite.
- Ejecución íntegra en navegador o en Node.js 18 o superior, sin GPU y sin envío de texto a servidores externos.
- Generación de archivos WAV a partir de línea de comandos con `node example/speak.mjs`.
- Normalización de números, fechas y horas (ponderación, fechas y hora) y diccionario específico para 99 palabras inglesas embebidas en texto tailandés.

## Casos de uso

- Lectura accesible en aplicaciones web: los 3,80 MB totales y la ejecución mediante WebAssembly permiten ofrecer lectura en voz alta en el navegador sin descargas pesadas ni dependencias de red, y sin enviar el texto del usuario a un servidor.
- Automatización y herramientas para desarrolladores en Node.js: los scripts `speak.mjs` permiten generar audios WAV en procesos por lotes (avisos, notificaciones, resúmenes) en entornos sin GPU.
- Notificaciones e interfaces para usuarios tailandeses: la normalización de números, fechas y horas (por ejemplo, "3 cajas, 9.45 h") hace al modelo apto para avisos de logística, recordatorios y mensajes del sistema con cifras.
- Creación de contenido breve con tono definido: las emociones `sad`, `excited` y `bark` permiten narrar clips de audio para vídeos cortos, avisos de tienda o anuncios donde el matiz emocional importa.
- Narración de historias y audiolibros de forma local: el estilo `storyteller` y el control de velocidad habilitan lectura de cuentos o fragmentos narrativos en dispositivos de bajos recursos, aunque sin pruebas auditivas de calidad todavía.
- Lectura de texto mixto tailandés-inglés: el diccionario de pronunciación cubre palabras como "upload", "website", "email" y "marketing", útil para transcripciones técnicas o mensajes de correo donde el inglés aparece sin traducir.
- Integración en asistentes y kioscos offline: el estilo `assistant` y la ausencia de tráfico de salida permiten usar el modelo en dispositivos aislados o en empresas con restricciones de privacidad.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones subjetivas del autor, no valores MOS, y se obtuvieron antes de comprimir el modelo salvo donde se indica.

| Medida | Resultado | Condiciones y límites |
|---|---|---|
| Tonos pronunciados incorrectamente | 0 de 286 sílabas (20 frases); el profesor de referencia cometió 5 errores | Solo voz neutral |
| Ajuste emocional a la situación | Triste 5/5, emocionado 5/5, regañón 5/5 | 5 frases por emoción, el oyente veía el contexto antes |
| Preferencia entre Kangwan y versión 0.1 | Kangwan elegido en 40 de 40 pares | Voz neutral, el oyente conocía ambas voces |
| Claridad y naturalidad (escala 1-5) | 4,42 y 4,58; la voz de referencia obtuvo 4,58 y 4,75 | 12 frases, audición antes de la compresión; no es MOS |
| Claridad y naturalidad del archivo final mezclado con la versión 0.1 | 3,69 y 4,19 frente a 3,12 y 3,69 de la versión 0.1 | 16 frases nuevas, voz neutral; las puntuaciones de conjuntos distintos no son comparables |
| 24 palabras inglesas, pronunciación original frente a nueva | La nueva gana en 12, la original en 5 y ambas sirven en 7 | 99 entradas en el diccionario nuevo, solo 12 escuchadas; las 87 restantes no se han probado |
| Caracteres mal transcodificados | 2,37 % (179 de 7.563 caracteres en 160 frases); la versión 0.1 obtuvo 2,06 % en el mismo conjunto | Solo voz neutral, transcodificado con Qwen3-ASR que también puede equivocarse; frases fuera del entrenamiento, sin números ni letras inglesas |

## Requisitos de hardware

- Inferencia sin GPU: el modelo se ejecuta en el navegador o en Node.js 18 o superior. No requiere tarjeta gráfica ni CUDA.
- Memoria: el paquete completo ocupa aproximadamente 3,80 MB en disco (3,41 MB de pesos de voz, 255 KB de diccionario y 90 KB de WASM comprimido), por lo que cabe en cualquier dispositivo, incluidos móviles y navegadores sin memoria destacada.
- GPU recomendadas: ninguna en particular; no se documenta aceleración con A100, H100, RTX 4090 ni otras GPU.
- Despliegue: Space de Hugging Face para pruebas en navegador, y el script `example/speak.mjs` en áreas locales de Node.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de estas características.
- Latencia y rendimiento: no disponibles. La salida se genera a 24 kHz en mono (estéreo con el realce de voz), pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Idiomas | Soporte on-device WASM | Voz | Notas |
|---|---|---|---|---|---|---|
| Xajja 1 Kangwan | 4,87 M | Apache-2.0 y CC-BY-SA-4.0 | Tailandés | Sí (3,80 MB totales) | Una voz masculina, 4 emociones | Modelo analizado |
| Xajja 1 Anu | No disponible | No disponible | Tailandés | No disponible | No disponible | Edición extra pequeña del mismo autor |
| Xajja versión 0.1 | No disponible | No disponible | Tailandés | No disponible | No disponible | Versión anterior; Kangwan la supera en 40 de 40 pares en preferencia |
| TinyVoca / TinyVoca-Vi | No disponible | No disponible | Vietnamita | No disponible | No disponible | Arquitectura base; no es un modelo de tailandés |
| VoxCPM2 | No disponible | No disponible | Múltiples | No | Generación desde descripción | Usado para crear los datos de entrenamiento, no como comparador directo |

Los modelos directamente comparables son las otras variantes del propio autor; no se dispone de datos de parámetros, contexto ni benchmarks de terceros de la misma categoría para completar la tabla.

## Limitaciones y advertencias

- Es voz sintetizada, no grabada: el entrenamiento se hizo con clips generados por VoxCPM2, y el autor de VoxCPM2 no ha publicado con qué datos lo entrenó. Las implicaciones legales o de atribución de esa cadena no están aclaradas.
- La evaluación auditiva completa la realizó una sola persona, el propietario del proyecto y hablante nativo de tailandés, sin oyentes múltiples ni pruebas ciegas estrictas.
- El estilo narrador, el estilo asistente y la variante de voz alta son experimentales y no han pasado pruebas auditivas.
- La evaluación de emociones se hizo mostrando la situación al oyente antes de escuchar; sin ese contexto, los resultados pueden ser peores.
- Riesgo de errores de pronunciación en nombres propios y palabras extranjeras; el diccionario solo tiene 99 entradas inglesas y 87 de ellas no se han probado.
- Las palabras เขา, ไหม y ฉัน se leen a menudo en registro coloquial (เค้า, มั้ย, ชั้น), lo que puede fallar en contextos formales, nombres de montañas o tipos de seda.
- En el archivo final, el carácter mal transcodificado sube respecto a la versión anterior (2,37 % frente a 2,06 %), aunque la diferencia es demasiado pequeña para afirmar que sea peor.
- No hay validación con datos numéricos ni con letras inglesas en la prueba de transcodificación; la medición se hizo con Qwen3-ASR, que introduce su propio margen de error.
- La licencia dual Apache-2.0 y CC-BY-SA-4.0 obliga a cumplir las condiciones de atribución y compartición de CC-BY-SA en determinados usos; conviene revisar el archivo `LICENSE` antes de desplegar en producción.
- No se publican los datos de entrenamiento ni los clips, por lo que no es posible auditar la composición del corpus.
- Al ser un modelo por frase, no está pensado para conversaciones con contexto largo; el control de velocidad y los estilos son opciones de inferencia, no mecanismos de memoria.
- El autor advierte de que, si hay fragmentos ilegibles, el programa los omite e informa de ello; en producción conviene registrar esos avisos para no perder contenido en silencio.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/Eggchad/xajja-1-kangwan
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Eggchad/xajja-1-kangwan
- Edición extra pequeña (Anu): https://huggingface.co/Eggchad/xajja-1-anu
- Versión 0.1: https://huggingface.co/Eggchad/xajja-tts
- VoxCPM2 (modelo usado para generar los datos): https://huggingface.co/openbmb/VoxCPM2
- Sidon (limpieza de clips): https://huggingface.co/sarulab-speech/sidon-v0.1
- Arquitectura base TinyVoca-Vi: https://github.com/datmt/tiny-voca-vi
- tiny-voca: https://github.com/n4ze3m/tiny-voca
