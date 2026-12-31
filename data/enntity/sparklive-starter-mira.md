# Enntity/SparkLive-Starter-Mira

## Resumen

SparkLive-Starter-Mira es un avatar listo para usar del proyecto SparkLive, publicado por Enntity bajo licencia CC BY 4.0. No es un modelo de lenguaje en sentido estricto, sino un paquete de recursos multimodales que combina un retrato generado, 30 clips de movimiento grabados, una voz sintetizada y un manifiesto JSON con la persona y forma de hablar del avatar. Su funcion es proporcionar a una instalacion nueva de SparkLive un avatar con el que interactuar antes de que el usuario cree el suyo propio.

El paquete ocupa 0,2 GB y se integra en SparkLive 1.0 mediante el instalador `glitter`, que descarga el repositorio de Hugging Face y lo coloca en la carpeta de avatares del motor. Mira se describe como una amiga calida y rapida aficionada a la comida, la musica y los planes ajenos; su retrato, su movimiento y su voz fueron generados artificialmente, y la voz se sintetizo a partir de texto, no de la grabacion de una persona real.

Su relevancia ahora es practica: sirve como ejemplo de referencia y punto de partida para desarrolladores que despliegan SparkLive y necesitan un avatar funcional sin pasar por el proceso de creacion completo. El repositorio no incluye pesos de red neuronal ni ficha de modelo tradicional, por lo que la mayor parte de las especificaciones tipicas de un LLM no aplican o no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de recursos de avatar para SparkLive (retrato, clips de movimiento, voz y manifiesto); no es una red neuronal unica |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (la voz y el texto del manifiesto no declaran idiomas) |
| Licencia | CC BY 4.0, con condiciones adicionales de los modelos generadores segun `LICENSE.md` |
| Formato de pesos | No disponible (el repositorio contiene PNG, clips de video/audio, JSON (`manifest.json`, `sparkle.json`) y ficheros compilados en `bank/`) |

## Arquitectura y entrenamiento

SparkLive-Starter-Mira no es un modelo entrenado de forma convencional, sino un pack de assets para el motor SparkLive. Se organiza en cinco directorios: `identity/` con el retrato, la imagen de origen y una cara por estado de animo; `clips/` con 30 clips de movimiento (reposo, estados de animo y gestos); `voice/` con una linea de referencia y cinco estados de animo hablados; `bank/` con el retrato, los clips y la voz compilados para el motor; y los ficheros `manifest.json` (descripcion del avatar, persona y forma de hablar) y `sparkle.json` (tamano y SHA-256 de cada fichero para verificacion en la instalacion).

La model card indica que el retrato, el movimiento y la voz fueron generados, y que la voz se produjo a partir de texto sin grabacion de ninguna persona. No se especifican los modelos generadores concretos ni datos de entrenamiento en la informacion disponible; el fichero `LICENSE.md` del repositorio enumera los modelos usados en cada parte, cuyas condiciones se aplican adicionalmente a lo generado.

## Capacidades

- Representacion visual de un avatar con retrato y una cara por estado de animo.
- 30 clips de movimiento grabados que cubren reposo, estados de animo y gestos.
- Voz sintetizada con una linea de referencia y cinco estados de animo hablados.
- Persona y forma de hablar definidas en `manifest.json` para su uso dentro de SparkLive.
- Integracion directa con SparkLive 1.0: aparece en la primera pantalla y se invoca haciendo clic sobre ella.
- Verificacion de integridad de ficheros mediante `sparkle.json` (SHA-256) durante la instalacion.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Puesta en marcha de SparkLive: tras ejecutar `./bin/sparklive install`, el avatar queda disponible en la primera pantalla y permite probar el motor de conversacion con avatar sin crear uno propio.
- Pruebas de integracion del motor: los 30 clips y las cinco voces de estado de animo permiten validar la reproduccion de gestos, cambios de estado y sincronizacion de voz en SparkLive.
- Referencia de formato para creadores: el pack sirve como plantilla de estructura (`identity/`, `clips/`, `voice/`, `bank/`, `manifest.json`, `sparkle.json`) para empaquetar avatares propios y distribuirlos por Hugging Face con `glitter install hf:...`.
- Demostraciones y prototipos: al ser un avatar listo para usar con persona definida, se puede emplear en demos de interfaz conversacional con avatar antes de invertir en generacion propia.
- Verificacion de licencias en cadena: `LICENSE.md` permite a los equipos legales revisar que modelos generadores intervinieron y que terminos adicionales aplican a lo generado.
- Distribucion reproducible: el uso de `sparkle.json` con SHA-256 por fichero facilita despliegues auditables en entornos de desarrollo y produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se especifican requisitos de VRAM ni de GPU en la informacion disponible para este pack de avatares.
- El repositorio ocupa 0,2 GB, por lo que el almacenamiento necesario es reducido.
- No se detalla si SparkLive requiere GPU para la reproduccion de voz o de clips; la informacion no esta disponible.
- No se indican opciones de despliegue alternativas a SparkLive ni motores compatibles distintos del propio SparkLive 1.0.
- No se proporcionan datos de latencia ni de throughput.

## Comparativa con modelos similares

No disponible: no se han encontrado en la informacion proporcionada otros packs de avatar comparables ni alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; depende por completo de SparkLive 1.0 para funcionar.
- La version publicada requiere SparkLive 1.0; no se garantiza compatibilidad con versiones anteriores.
- La licencia CC BY 4.0 exige atribucion a Enntity y permite uso, modificacion y redistribucion con credito.
- Existen condiciones adicionales derivadas de los modelos que generaron retrato, movimiento y voz, detalladas en `LICENSE.md`; deben revisarse antes de uso comercial.
- La voz se genero a partir de texto y no de una grabacion real, pero el uso de voz sintetizada puede estar sujeto a requisitos de divulgacion en determinadas jurisdicciones.
- El avatar representa a una persona ficticia; la model card indica explicitamente que Mira no es una persona real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.
- No se declaran idiomas soportados; no se puede asumir que las lineas de voz o el manifiesto funcionen correctamente en castellano sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/Enntity/SparkLive-Starter-Mira
- Repositorio SparkLive: https://github.com/Enntity/sparklive
