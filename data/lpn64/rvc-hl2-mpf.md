# LPN64/rvc-hl2-mpf

## Resumen

rvc-hl2-mpf es un modelo de conversion de voz (voice-to-voice) basado en Retrieval-based Voice Conversion v2 (RVC v2) que reproduce la voz del Metrocop (Civil Protection) del videojuego Half-Life 2. Lo desarrolla LPN64 como proyecto de fan no oficial, entrenado con la herramienta Applio sobre 278 de las 318 lineas de dialogo del personaje presentes en el juego, lo que equivale a unos cinco minutos de audio. El modelo toma cualquier habla de entrada y la transforma en la voz amortiguada de mascara y radio del Metrocop.

El modelo no genera texto ni razona: es un conversor acustico que opera en el dominio del audio. Su relevancia es acotada y de nicho: sirve para mods, doblajes de fan y experimentos creativos con la identidad sonora del personaje. No es un modelo de lenguaje y no debe evaluarse como tal.

El repositorio ocupa 0,1 GB e incluye los pesos en formato .pth junto con un indice de recuperacion (.index). La licencia es de tipo fan-use, con derechos sobre la voz y las grabaciones originales reservados a Valve Corporation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion), encoder de contenido ContentVec con estimacion de tono RMVPE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | other / fan-use (derechos de la voz y grabaciones: Valve Corporation) |
| Formato de pesos | .pth (modelo) + .index (indice de recuperacion) |
| Frecuencia de muestreo | 40 kHz |
| Epocas de entrenamiento | 800 |
| Herramienta de entrenamiento | Applio |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RVC v2, un esquema de conversion de voz que separa el contenido linguistico del habla de entrada (mediante el encoder ContentVec) de las caracteristicas del hablante objetivo, y reconstruye la senal con la identidad vocal aprendida. La estimacion de tono se realiza con RMVPE y el modelo opera a 40 kHz. Incluye un indice de recuperacion (.index) que debe usarse con index rate 1.0, lo que permite al sistema recuperar fragmentos acusticos del hablante objetivo durante la inferencia para mejorar la fidelidad del timbre.

El entrenamiento se realizo con Applio sobre 278 de las 318 lineas del Metrocop en Half-Life 2 (aproximadamente cinco minutos de audio). Las 40 lineas restantes se reservaron como conjunto de validacion para comparar checkpoints; segun el autor, 800 epocas produjeron el error mas bajo sobre ese conjunto. No se documentan datos sobre composicion del dataset mas alla de las lineas del juego, ni sobre tecnicas de aumento de datos o regularizacion.

## Capacidades

- Conversion de voz de audio a audio: transforma cualquier habla de entrada en la voz del Metrocop.
- Reproduccion del timbre caracteristico del personaje, con el efecto de mascara y radio del juego.
- Control de velocidad de conversion mediante el parametro `--speed` de la herramienta de inferencia (el ejemplo de la model card usa `--speed 1.5`).
- Uso de indice de recuperacion para mejorar la similitud con el hablante objetivo (index rate 1.0).
- Integracion con el repositorio rvc-hl2 mediante la opcion `--voice mpf`.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No soporta vision ni audio de entrada mas alla de la propia senal de voz a convertir.

## Casos de uso

- Mods de Half-Life 2: sustituir o ampliar las lineas de voz de los Metrocops en mods y mapas personalizados, convirtiendo grabaciones nuevas a la voz del personaje para mantener coherencia con el doblaje original.
- Doblaje de fan para cortometrajes o machinima: convertir las voces de los actores a la del Metrocop para producciones no oficiales ambientadas en el universo de Half-Life.
- Contenido para streaming y videos: generar frases del personaje para sketches, parodias o videos de YouTube, usando la herramienta rvc-hl2 con `--voice mpf`.
- Pruebas de doblaje y localizacion: evaluar como suenan dialogos nuevos o traducidos con la identidad vocal del personaje antes de comprometer una produccion.
- Experimentacion con conversion de voz: estudiar el comportamiento de RVC v2 con un dataset muy pequeno (cinco minutos) y el efecto del indice de recuperacion en la fidelidad del timbre.
- Proyectos educativos de sintesis y conversion de voz: usar el modelo como ejemplo practico de un pipeline RVC v2 completo (ContentVec, RMVPE, indice de recuperacion) en un caso con identidad sonora conocida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente indica que 800 epocas produjeron el error mas bajo sobre las 40 lineas reservadas, sin aportar metricas objetivas (MCD, MOS, similitud de hablante) ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; los modelos RVC v2 suelen ejecutarse con varios GB de VRAM, pero no se confirma ninguna cifra para este modelo concreto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: la herramienta oficial es el repositorio rvc-hl2 (https://github.com/ExtReMLapin/rvc-hl2) con la opcion `--voice mpf`; el modelo se entreno con Applio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rvc-hl2-mpf | RVC v2, voz Metrocop | en | 278 lineas (unos 5 min), 800 epocas, Applio | fan-use | Hugging Face (LPN64/rvc-hl2-mpf) |
| rvc-hl2-ota | RVC v2, voz soldado Combine | en | no disponible | fan-use | Hugging Face (LPN64/rvc-hl2-ota) |
| RVC v2 generico | RVC v2, conversion de voz | multilingue | variable | variable | Amplia disponibilidad en la comunidad |

La comparacion se limita al modelo hermano del mismo autor (rvc-hl2-ota, voz del soldado Combine) y a la familia generica RVC v2. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Proyecto de fan no oficial: no esta afiliado ni respaldado por Valve Corporation.
- La voz y las grabaciones originales pertenecen a Valve Corporation; la licencia fan-use restringe el uso a mods, contenido de fan y entretenimiento.
- El uso comercial no esta permitido segun los terminos de la licencia y la referencia de derechos del autor.
- Dataset muy pequeno (unos cinco minutos de audio): puede generalizar mal a voces de entrada muy distintas o a estilos de habla alejados de las lineas del juego.
- Solo soporta ingles como idioma de referencia; el comportamiento con otros idiomas no esta documentado.
- Riesgo de artefactos acusticos en entradas ruidosas o con caracteristicas muy diferentes al hablante objetivo.
- No es un modelo de lenguaje: no genera texto, no razona y no admite tool calling.
- No se han publicado metricas objetivas de calidad ni benchmarks de similitud de hablante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LPN64/rvc-hl2-mpf
- Modelo hermano (soldado Combine): https://huggingface.co/LPN64/rvc-hl2-ota
- Repositorio de la herramienta de inferencia: https://github.com/ExtReMLapin/rvc-hl2
- Creditos y derechos: https://github.com/ExtReMLapin/rvc-hl2#credits-and-rights
