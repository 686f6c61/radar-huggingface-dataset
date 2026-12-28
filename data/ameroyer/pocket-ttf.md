# ameroyer/pocket-ttf

## Resumen

Pocket TTF es un proyecto experimental publicado por el usuario ameroyer que convierte una red de síntesis de voz en una fuente tipográfica TrueType (TTF) funcional. Parte de Pocket TTS, el modelo de text-to-speech de Kyutai, y lo incrusta junto a las letras en una tabla de fuente propietaria llamada `PTTS`, acompañada de dos voces (Anna y George), un tokenizador y un motor WebAssembly de 25 KB. El resultado es un archivo de fuente que, al cargarse en una página web mediante un script auxiliar (`voice.js`), genera audio en tiempo real mientras se escribe.

La familia incluye tres fuentes con la red completa (Light con 1,9 millones de parámetros en 2,5 MB, Regular con 6,9 millones en 7,9 MB y Bold con 18,2 millones en 21 MB) y dos fuentes denominadas Tall, compatibles con WebFont estándar, que en lugar de audio producen información de volumen y duración codificada como altura y anchura de glifo mediante reglas `GSUB`. Estas últimas usan redes recurrentes destiladas de apenas 14.753 y 25.818 parámetros, lo que permite que cualquier editor de texto aplique efectos tipográficos basados en cómo sonaría la palabra sin necesidad de ejecutar código.

Es relevante como demostración de empaquetado de modelos generativos en formatos no convencionales y de destilación hacia sistemas de reglas estáticas: la red Tall evita la imposibilidad práctica de precomputar millones de sustituciones de una red de voz completa, reduciendo el problema a un autómata de 64 estados con memoria de 2 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de síntesis de voz de Pocket TTS incrustada en fuente TrueType (tabla `PTTS`); variantes Tall con redes recurrentes destiladas |
| Parametros totales | Light: 1,9 M; Regular: 6,9 M; Bold: 18,2 M; Tall: 14.753; Tall Bold: 25.818 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos redondeados a 8 bits en las fuentes completas; memoria de 2 bits por estado en las redes Tall destiladas |
| Idiomas soportados | Ingles (en) |
| Licencia | ofl-1.1-letters-cc-by-4.0-model (licencia dual/mixta: OFL 1.1 para las letras, CC BY 4.0 para el modelo) |
| Formato de pesos | TTF con tabla propietaria `PTTS`, motor WebAssembly de 25 KB (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Las fuentes Light, Regular y Bold contienen la red Pocket TTS completa (base: kyutai/pocket-tts) empaquetada en la tabla `PTTS`, junto con el tokenizador, las voces Anna y George y un motor WebAssembly. El audio se sintetiza bajo demanda en bloques de 80 ms (1.920 muestras a 24 kHz) conforme el usuario escribe. Los pesos están cuantizados a 8 bits para reducir el tamaño del archivo.

Las fuentes Tall no incluyen la red completa: son redes recurrentes pequeñas destiladas de Pocket TTS para predecir la intensidad y la duración de cada palabra. La red de altura usa 4 lectores recurrentes en paralelo y la Bold añade 3 más para la anchura. Cada lector procesa el texto letra a letra en dos pasadas (de derecha a izquierda y luego de izquierda a derecha), con un embedding de 12 números, memoria de 3 números cuantizados a 2 bits (64 estados posibles), capas `f` y `g` con 48 unidades ocultas y `h` con 32, totalizando 3.688 parámetros por lector. Como el espacio de entrada es finito (64 símbolos × 64 estados), las funciones se precomputan y se escriben como sustituciones `GSUB`: 266.240 por lector, lo que supone 1,1 millones en Tall y 1,9 millones en Tall Bold. Los glifos ocultos sin anchura almacenan las memorias y las reglas las actualizan.

El entrenamiento de Tall se hizo con 25.400 frases generadas: 20.000 con muchas comas, comillas y paréntesis, 2.400 con palabras estiradas ("sooooo") y 3.000 con palabras en mayúsculas. Los objetivos fueron la sonoridad por letra (altura) y el tiempo por palabra (anchura, para las 15.400 primeras). Se usó error cuadrático medio con estimador straight-through para el redondeo a 2 bits, AdamW, 2.400 pasos con lotes de 64. Todo el entrenamiento se realizó en una CPU Apple M4 (10 núcleos, 16 GB de RAM) sin usar la GPU.

## Capacidades

- Generación de audio text-to-speech en tiempo real a partir de texto escrito, con bloques de 80 ms a 24 kHz.
- Dos voces integradas: Anna y George.
- Motor WebAssembly de 25 KB empaquetado dentro del propio archivo TTF.
- Web worker (`voice.js`) que reproduce el audio generado por la fuente en el navegador.
- Variantes Tall compatibles con WebFont estándar: aplican reglas `calt`/`GSUB` en cualquier programa que use reglas tipográficas (editores de texto simples), sin ejecutar scripts.
- Efectos tipográficos: palabras más sonoras se muestran más altas; en Tall Bold, palabras más lentas se muestran más anchas (14 alturas y 9 anchuras predefinidas).
- Soporte de 64 símbolos de entrada: letras minúsculas, mayúsculas, espacio y puntuación; los acentos se ignoran.
- En las fuentes completas, capacidad de generar efectos de fuente basados en cómo sonaría la palabra según Pocket TTS.

## Casos de uso

- Demostraciones interactivas de TTS en navegador: cargar el TTF en una página web y reproducir el audio generado por la fuente mediante `voice.js`, sin desplegar un servidor de inferencia independiente.
- Tipografía expresiva para escaparates o títulos: usar la tabla `PTTS` para animar o amplificar palabras según su sonoridad percibida en el diseño gráfico.
- Efectos tipográficos en editores sin JavaScript: con las fuentes Tall y Tall Bold, cualquier editor que aplique reglas `GSUB` muestra palabras más altas cuanto más fuertes y más anchas cuanto más lentas, sin código adicional.
- Prototipado de interfaces de accesibilidad: mostrar información visual (altura/anchura) derivada de la pronunciación para personas con dificultades auditivas o para depurar el comportamiento de un modelo TTS.
- Investigación en empaquetado de modelos en formatos no convencionales: estudiar cómo incrustar pesos, tokenizador y motor en una fuente y comparar el coste (MB) frente a la calidad.
- Destilación de un modelo generativo a un autómata de reglas estáticas: replicar la técnica de precomputar un espacio finito de estados (64 símbolos × 64 estados) en una tabla `GSUB`, útil como referencia para otros proyectos de compresión extrema.
- Arte generativo y tipografía paramétrica: generar comentarios visuales sobre un texto en función del tiempo de lectura estimado por la red, por ejemplo en aplicaciones de lectura asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Al tratarse de una fuente TTF con un motor WebAssembly de 25 KB, la inferencia se ejecuta en el navegador del usuario; no requiere GPU dedicada.
- Tamaño de descarga por variante: Light 2,5 MB, Regular 7,9 MB, Bold 21 MB; Tall 573 KB; Tall Bold 1,5 MB.
- Los pesos de las fuentes completas están cuantizados a 8 bits y caben en dispositivos de consumo, móviles y navegadores sin servidor.
- El entrenamiento de las fuentes Tall se realizó íntegramente en CPU Apple M4 (10 núcleos, 16 GB), lo que indica que el coste de entrenamiento es asumible en hardware de consumo.
- Opciones de despliegue: página web con `voice.js` (Web Worker + WebAssembly), o simplemente instalar el TTF en un editor para las variantes Tall.
- No se dispone de medidas publicadas de latencia ni de throughput para las fuentes completas; el diseño genera bloques de 80 ms (1.920 muestras a 24 kHz) mientras se escribe.
- No se recomienda GPU específica porque el proyecto no expone inferencia fuera del navegador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket TTF (variantes completas) | Fuente TTF con red TTS incrustada | 1,9 M / 6,9 M / 18,2 M | no disponible | ofl-1.1-letters-cc-by-4.0-model | Hugging Face: ameroyer/pocket-ttf |
| Pocket TTF Tall / Tall Bold | Fuente TTF con reglas GSUB | 14.753 / 25.818 | no disponible | ofl-1.1-letters-cc-by-4.0-model | Hugging Face: ameroyer/pocket-ttf |
| Pocket TTS (base) | Modelo TTS | no disponible | no disponible | no disponible en la información proporcionada | kyutai/pocket-tts |
| Otros modelos TTS con arquitectura basada en fuentes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no hay evidencia de capacidades multilingües.
- La entrada está limitada a 64 símbolos (minúsculas, mayúsculas, espacio y puntuación); los acentos se ignoran.
- Las fuentes completas no funcionan solas en un editor: requieren una página web con `voice.js` y un Web Worker que abra el TTF y ejecute el motor WebAssembly.
- Las fuentes Tall no generan audio, solo altura y anchura de glifo; no sustituyen al TTS completo.
- Las redes Tall están entrenadas con 25.400 frases generadas y no tienen reglas específicas para palabras o signos concretos; el rango de alturas y anchuras se amplía artificialmente (factor 1,25 y 1,36) para evitar resultados planos, lo que puede exagerar el efecto.
- La licencia es mixta: OFL 1.1 para las letras y CC BY 4.0 para el modelo. Hay que cumplir ambas y revisar `LICENSES.md` antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto muy reciente (creado el 27 y actualizado el 28 de diciembre de 2026) y sin validación comunitaria.
- No se han publicado benchmarks ni evaluaciones de calidad de síntesis, por lo que no se puede comparar objetivamente con Pocket TTS original.
- Riesgo de artefactos en el audio en función de la carga del navegador y del coste de la inferencia en WebAssembly, sin métricas publicadas de latencia.
- Uso en producción desaconsejado hasta contar con pruebas de calidad, cobertura de navegadores y una auditoría de la licencia mixta.

## Enlaces

- Hugging Face: https://huggingface.co/ameroyer/pocket-ttf
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ameroyer/pocket-ttf
- Explicación detallada del autor: https://ameroyer.github.io/portfolio/2026-12-27-pocketttf/
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio de Pocket TTS: https://github.com/kyutai-labs/pocket-tts
- Licencias: https://huggingface.co/ameroyer/pocket-ttf/blob/main/LICENSES.md
- Vídeo demo: https://huggingface.co/ameroyer/pocket-ttf/resolve/main/demo.mp4
