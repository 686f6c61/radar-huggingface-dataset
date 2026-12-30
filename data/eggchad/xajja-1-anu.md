# Eggchad/xajja-1-anu

## Resumen

Xajja 1 Anu (en tailandés, สัจจะ 1 อณู) es un modelo de síntesis de voz (text-to-speech) en tailandés desarrollado por Eggchad, autor independiente, y publicado en Hugging Face el 30 de diciembre de 2026. Se trata de una edición "micro" de una familia de voces sintéticas: el modelo pesa 245.605 parámetros y el binario de voz (`voice.bin`) ocupa 140.710 bytes, con lo que la inferencia completa cabe en unos 0,53 MB incluyendo el motor WebAssembly y el diccionario de pronunciación.

Su propuesta diferencial es la ejecución totalmente en dispositivo: funciona en navegador mediante WebAssembly o en Node.js a partir de la versión 18, sin GPU, sin instalación de dependencias y sin enviar el texto fuera del equipo. Ofrece una única voz masculina, compartida con la edición mayor Kangwan, con control de emoción seleccionable entre normal, triste, emocionado y regañón, además de dos estilos experimentales (voz alta y estilo asistente).

Es relevante ahora porque demuestra que la síntesis de voz expresiva en tailandés, un idioma con recursos limitados en TTS open source, puede comprimirse hasta tamaños propios de un componente web sin depender de servicios en la nube. La contrapartida es que la voz se entrenó sobre audio sintético generado con VoxCPM2 y que las evaluaciones de calidad provienen de un único oyente, el propio autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de voz compacta basada en TinyVoca-Vi (derivada de tiny-voca), con bloques repetidos y adaptadores propios por ronda; inferencia mediante motor WebAssembly |
| Parametros totales | 245.605 parámetros (archivo de voz `voice.bin` de 140.710 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de síntesis de voz; no se especifica longitud de entrada) |
| Tipos de cuantizacion | Pesos almacenados a 4 y 6 bits, tablas, controlador de emoción y ritmo a 8 bits, más compresión sin pérdida adicional |
| Idiomas soportados | Tailandés (código `th`) |
| Licencia | Apache 2.0 y CC BY-SA 4.0 combinadas (`apache-2.0-and-cc-by-sa-4.0`, marcada como `other`) |
| Formato de pesos | Binario propio (`voice.bin`), diccionario de pronunciación `words/words.bin` (59.345 palabras) y motores `tinyfront.wasm.gz` y `engine.wasm.gz` |

Otros datos: la salida de audio es mono a 24 kHz (estéreo si se activa el sistema de embellecimiento con reverberación), y el repositorio ocupa 0,0 GB según Hugging Face.

## Arquitectura y entrenamiento

La arquitectura sigue el linaje de TinyVoca-Vi, un diseño pensado para voces de tamaño mínimo: se repite un mismo bloque en varias rondas y cada ronda lleva sus propios adaptadores, de modo que el número de parámetros almacenados se reduce drásticamente. La síntesis se ejecuta en WebAssembly (`tinyfront.wasm` para el análisis del texto tailandés, sin separador de palabras explícito, y `engine.wasm` para la generación de audio). Gestiona automáticamente números, fechas, horas y préstamos del inglés (por ejemplo, upload file, website, email).

El entrenamiento se realizó sobre 9.853 clips que suman 11,15 horas de audio. De ellos, 4.460 provienen de VoxCPM2 leyendo frases escritas por un modelo de IA (Claude) para el proyecto, y 5.393 corresponden a la edición Kangwan leyendo frases de Mozilla Common Voice usando solo el texto, no las grabaciones humanas originales. La voz de referencia se creó con VoxCPM2 a partir de una descripción textual ("hombre tailandés de unos cuarenta años, actor de teatro y narrador de audiolibros, voz grave resonante...") sin usar la voz de ninguna persona real, y se limpió con Sidon v0.1. No se conoce la composición del dataset con el que se entrenó VoxCPM2.

## Capacidades

- Síntesis de voz en tailandés con una única voz masculina grave y expresiva, compartida con la edición Kangwan.
- Control de emoción por selector: `neutral`, `sad`, `excited` y `bark` (regañón); estilos experimentales `loud` (voz alta) y modos `storyteller` o `assistant`.
- Control de velocidad ajustable en un rango de 0,25 a 4.
- Procesamiento de números, fechas, horas y palabras en inglés dentro de frases tailandesas.
- Ejecución en dispositivo sin GPU en navegador (WebAssembly) y en Node.js 18 o superior.
- Sistema opcional de embellecimiento de voz: ajuste de tono, control de volumen y reverberación de habitación estéreo.
- Informes de omisión: si hay fragmentos que no puede leer, el programa indica qué se ha saltado.
- No es un modelo de generación de texto: no dispone de capacidades de razonamiento, código, visión ni tool calling.

## Casos de uso

- Lectura en voz alta en aplicaciones web: el motor WebAssembly y el voz de 140 KB permiten añadir una voz tailandesa en el navegador sin servidor ni GPU, con una carga total de página de unos 0,53 MB.
- Accesibilidad en interfaces tailandesas: lectura de avisos, resultados de búsqueda o mensajes con salida de audio a 24 kHz mono para usuarios con discapacidad visual.
- Aplicaciones offline en Node.js: generación de archivos WAV en pipeline local mediante `example/speak.mjs`, útil en entornos sin red o con requisitos de privacidad estrictos, ya que el texto no sale del equipo.
- Procesamiento por lotes de guiones cortos: locución de cientos de frases con control de emoción y velocidad, usando los estilos `neutral`, `sad`, `excited` y `bark` para categorizar el tono.
- Narración de cuentos y micropódcast: el modo `storyteller`, desactivado por defecto en el sistema de embellecimiento, está pensado para relatos, aunque el autor advierte de que no se ha validado con escucha.
- Integración en prototipos de asistentes conversacionales: el modo `assistant` (experimental) genera avisos breves como recordatorios de agenda; debe considerarse no validado.
- Demostraciones educativas de compresión de modelos: el repositorio documenta la cuantización a 4, 6 y 8 bits y la compresión sin pérdida, lo que lo convierte en un ejemplo práctico de empaquetado funcional.

## Benchmarks y rendimiento

El autor publica mediciones de escucha y de inteligibilidad del propio modelo, no comparativas con modelos externos. Las valoraciones de naturalidad y calidad (escala de 1 a 5) no son MOS.

| Medida | Resultado de Xajja 1 Anu | Referencia del autor | Limitación indicada |
|---|---|---|---|
| Claridad y naturalidad (mezcla de tres voces, escala 1 a 5) | 3,38 y 3,94 | Versión 0.1: 3,12 y 3,69; Kangwan: 3,69 y 4,19 | 16 frases, solo voz normal; no es un valor MOS |
| Frases con palabras ininteligibles | 1 de 16 | Versión 0.1 y Kangwan: ninguna | Mismo conjunto de frases |
| Adecuación de la emoción al contexto | Triste 5/5, emocionado 5/5, regañón 5/5; mejor que la voz normal en todas las frases | No disponible | 5 frases por emoción; el oyente conoce el contexto |
| Identificación de la emoción solo por el audio (frases neutras) | No supera el criterio: triste 2/3, emocionado 1/3, regañón 1/3, voz alta 1/3, normal 3/3 | No disponible | Emocionado, regañón y voz alta se confunden entre sí |
| Tasa de error de reconocimiento automático del audio (caracteres) | 2,31 % (175 de 7.563 caracteres en 160 frases) | Versión 0.1: 2,06 % en el mismo conjunto | Medido sobre este archivo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; al ser un modelo TTS, esas métricas no son aplicables.

## Requisitos de hardware

- VRAM: ninguna, el modelo no requiere GPU. El conjunto de archivos es de aproximadamente 533.000 bytes (0,53 MB) en total, incluidos voz, diccionario y dos motores WebAssembly.
- GPU recomendadas: no procede. Sirve cualquier CPU que ejecute un navegador moderno con WebAssembly o Node.js 18 o superior.
- GPU de consumo: no se necesita; cabe en cualquier dispositivo, incluidos móviles, por tamaño.
- Opciones de despliegue: página de demostración en Hugging Face Spaces, navegador vía WebAssembly, o Node.js 18 o superior con el script `example/speak.mjs` (descarga con `hf download Eggchad/xajja-1-anu`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. La única referencia indirecta es el tamaño del motor (`engine.wasm.gz` de 31.552 bytes), que no permite estimar tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xajja 1 Anu | TTS en dispositivo (WebAssembly) | 245.605 parámetros, 140.710 bytes de voz | Tailandés | Apache 2.0 + CC BY-SA 4.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Xajja 1 Kangwan | TTS, edición mayor de la misma familia | No disponible en la información proporcionada; archivo mayor | Tailandés | No disponible en la información proporcionada | Hugging Face |
| Xajja TTS 0.1 | TTS, versión anterior | No disponible | Tailandés | No disponible en la información proporcionada | Hugging Face |
| VoxCPM2 | TTS empleado para generar la voz sintética y los datos de entrenamiento | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face (openbmb/VoxCPM2) |

No hay en la información proporcionada datos suficientes para comparar parámetros, contexto ni rendimiento frente a alternativas externas de TTS en tailandés.

## Limitaciones y advertencias

- La voz es sintética y se entrenó a partir de audio generado con VoxCPM2; no se usaron grabaciones de personas reales, pero los creadores de VoxCPM2 no han publicado con qué audio se entrenó su modelo.
- Todas las valoraciones de escucha proceden de una única persona, el autor del proyecto (hablante nativo de tailandés); no hay pruebas con varios oyentes ni mediciones MOS formales.
- Los estilos `loud` y `assistant` son experimentales: la voz alta se confunde con las emociones emocionado y regañón, y el modo asistente no se ha probado mediante escucha.
- Riesgo de errores de pronunciación en nombres propios y palabras extranjeras.
- Riesgo de desambiguación incorrecta en palabras tailandesas que comparten forma escrita pero difieren en uso coloquial (เขา/เค้า, ไหม/มั้ย, ฉัน/ชั้น), especialmente en compuestos como ภูเขา, ผ้าไหม o nombres de persona.
- Solo cubre tailandés; no hay soporte de otros idiomas, ni de clonación de voz, ni de ajuste de hablante.
- Licencia dual Apache 2.0 y CC BY-SA 4.0: el uso comercial exige revisar qué componentes quedan bajo la parte CC BY-SA (que Impone condiciones de atribución y compartición), dado que la etiqueta de Hugging Face figura como `other`. No hay más detalle en el archivo LICENSE en la información disponible.
- Los datos de entrenamiento (frases y clips) no se publican, lo que limita la auditabilidad y la reproducción.
- La cuantización a 4 y 6 bits y la compresión sin pérdida afectan a la fidelidad del audio comparado con la edición mayor Kangwan, que obtiene mejores puntuaciones en claridad y naturalidad.
- El sistema de embellecimiento (tono, volumen, reverberación) viene desactivado por defecto; los resultados publicados corresponden al audio sin procesar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eggchad/xajja-1-anu
- Demostración en Hugging Face Spaces: https://huggingface.co/spaces/Eggchad/xajja-1-anu
- Edición mayor Kangwan: https://huggingface.co/Eggchad/xajja-1-kangwan
- Versión 0.1: https://huggingface.co/Eggchad/xajja-tts
- VoxCPM2 (generador de la voz y de datos de entrenamiento): https://huggingface.co/openbmb/VoxCPM2
- Sidon v0.1 (limpieza de clips de referencia): https://huggingface.co/sarulab-speech/sidon-v0.1
- TinyVoca-Vi (arquitectura base): https://github.com/datmt/tiny-voca-vi
- tiny-voca (proyecto original): https://github.com/n4ze3m/tiny-voca
