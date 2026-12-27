# JilapiAi/Blocklight-Story-Shorts-Kit

## Resumen

Blocklight Story Kit es un kit de herramientas publicado por JilapiAi que convierte una historia escrita en un video corto vertical con animacion 3D de personajes con aspecto de juguete de bloques, movimientos de camara y subtitulos incrustados. No es un modelo de pesos: es un repositorio con un renderizador propio, documentacion, prompts y un ejemplo completo. El renderizado se ejecuta en local mediante un navegador headless y three.js r170 (MIT), de modo que no requiere software de animacion, motor de juegos ni generadores de video de pago.

El repositorio aparece etiquetado en Hugging Face con la pipeline `text-to-speech`, pero la funcionalidad descrita en la model card es la generacion de video 3D a partir de guiones en `story.json`; la voz se genera aparte con Piper o con grabacion propia. No hay pesos, parametros ni arquitectura de red neuronal que evaluar. Su relevancia actual es practica: ofrece un flujo reproducible y gratuito para producir shorts verticales de forma local, con ejemplo incluido (video de 28 segundos, 8 planos, 720 x 1280).

La informacion disponible no incluye datos de entrenamiento, benchmarks ni especificaciones de modelo, porque el artefacto no es un modelo entrenado. Esta ficha documenta el kit tal como lo describe el autor y marca como "no disponible" todo lo que no figura en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (kit de herramientas: renderizador 3D con three.js r170 sobre navegador headless; no es una red neuronal) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (no hay pesos; el kit se distribuye como codigo, scripts y documentacion, con un zip descargable) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo ni proceso de entrenamiento: el kit no contiene pesos ni red neuronal entrenada. El componente principal es `renderer/render.py`, que orquesta la generacion de fotogramas, y `renderer/scene.html`, que define la escena 3D (escenarios, personajes, caras y camaras) usando three.js r170, incluido en `vendor/` con licencia MIT para evitar descargas en tiempo de renderizado. El flujo de trabajo parte de un archivo `story.json` con personajes, planos, camara y subtitulos; opcionalmente `tools/make_voice.py` genera un clip de voz por plano con Piper y ajusta la duracion de cada plano a la locucion; finalmente se unen voz y video con ffmpeg.

Las innovaciones destacables son de caracter de ingenieria y de soporte al flujo de trabajo: un formato de guion declarativo documentado en `STORY-FORMAT.md`, un archivo `SKILL.md` con instrucciones que un asistente de IA puede seguir para construir el `story.json`, y una bateria de prompts reutilizables en `PROMPTS.md` para ideas, guiones, personajes y listas de planos. No se mencionan datos de entrenamiento, RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de video 3D vertical (720 x 1280) o ancho (1280 x 720) a partir de un guion en `story.json`.
- Animacion de personajes de bloques con acciones limitadas: caminar, correr, saludar, hablar, saltar, vitorear, sentarse, mirar alrededor y mostrar miedo.
- Movimientos de camara y cuatro escenarios predefinidos: aldea, pradera, orilla y habitacion, con posibilidad de anadir props simples.
- Subtitulos incrustados en el video.
- Generacion de locucion por plano mediante Piper (texto a voz offline) o grabacion de voz propia, con ajuste automatico de la duracion de los planos a la voz.
- Modo de previsualizacion (`--preview`) para generar imagenes fijas antes del render final.
- Soporte para asistentes de IA: `SKILL.md` describe las instrucciones que un asistente puede seguir para redactar el guion.
- No incluye sincronizacion labial ni animacion de dedos; no incluye musica de fondo.

## Casos de uso

- Produccion de shorts verticales para redes sociales: el kit renderiza en local a 720 x 1280, formato nativo de plataformas de video corto, y el ajuste automatico de duraciones con Piper acelera la iteracion sobre el guion.
- Prototipado rapido de guiones: con `--preview` se generan imagenes fijas de los planos antes de lanzar el render completo, lo que permite validar encuadres y camaras sin esperar el video entero.
- Automatizacion con asistentes de IA: `SKILL.md` y `PROMPTS.md` permiten que un chatbot genere ideas, guiones, personajes y listas de planos, y que el resultado se plasme en un `story.json` listo para renderizar.
- Educacion y talleres: el flujo completo (guion, voz, render, union con ffmpeg) es gratuito y local, por lo que sirve para ensenar conceptos basicos de animacion 3D y produccion de video sin licencias de software.
- Generacion de contenido multilingue: el texto de los subtitulos y la locucion dependen del guion y de la voz de Piper elegida; el autor advierte de que hay que comprobar la licencia de la voz descargada.
- Integracion en pipelines de contenido: `render.py` y `make_voice.py` son scripts de linea de comandos sobre `story.json`, por lo que pueden encadenarse en un flujo automatizado con ffmpeg para producir lotes de videos con el mismo estilo.
- Creacion de videos explicativos o narrativos breves: el ejemplo incluido, "The Lantern That Would Not Go Out", demuestra un corto de 28 segundos con 8 planos y 3 personajes originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Como referencia de rendimiento de ingenieria, el autor indica que el renderizado se ejecuta en el procesador a traves de un navegador headless y que en su maquina de pruebas dibujaba unos 6 fotogramas por segundo, de modo que un video de 30 segundos a 24 fps tardo aproximadamente 2 minutos.

## Requisitos de hardware

- VRAM: no aplica; el renderizado se ejecuta en CPU mediante un navegador headless, sin GPU dedicada.
- GPU recomendadas: no disponibles; no se documenta requisito de GPU.
- GPU de consumo: no es necesaria ninguna GPU para el render; el cuello de botella es la CPU.
- Despliegue: ejecucion local con Python (renderer/render.py, tools/make_voice.py), three.js r170 incluido en vendor/, ffmpeg para la union de audio y video, y Piper para la locucion offline.
- Sistemas operativos: scripts de instalacion para Windows (setup-windows.bat) y para macOS y Linux (setup-mac-linux.sh).
- Latencia y throughput: aproximadamente 6 fps en CPU en la maquina de pruebas del autor; unos 2 minutos para 30 segundos de video a 24 fps.
- Resolucion de salida: 720 x 1280 en vertical y 1280 x 720 en ancho.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion disponible. El artefacto es un kit de herramientas de codigo abierto, no un modelo de pesos, por lo que las comparativas habituales de parametros, contexto y benchmarks no aplican.

| Criterio | Blocklight Story Kit | Alternativas |
|---|---|---|
| Tipo de artefacto | Kit de renderizado y guion (sin pesos) | No disponible |
| Licencia | MIT | No disponible |
| Ejecucion | Local, CPU, navegador headless | No disponible |
| Coste de uso | Gratuito; no requiere generadores de video de pago | No disponible |

## Limitaciones y advertencias

- Los personajes son figuras de bloques simples; no hay animacion de dedos ni sincronizacion labial.
- Solo hay cuatro escenarios predefinidos (aldea, pradera, orilla y habitacion), ampliables con props simples.
- El render es lento en CPU (unos 6 fps en la maquina de pruebas del autor); videos mas largos o mas resolucion implican tiempos proporcionalmente mayores.
- No se incluye musica de fondo; el autor advierte de que solo deben usarse musicas y efectos de sonido con derechos de uso.
- Las voces de Piper descargadas deben revisarse por licencia antes de su uso.
- Los planes gratuitos de chatbots para generar guiones tienen limites diarios de mensajes.
- No consta riesgo de alucinacion en el sentido habitual de un modelo generativo, ya que la generacion textual la realiza el chatbot o el usuario, no el kit.
- No se especifican idiomas soportados en la informacion disponible; la salida depende del texto del guion y de la voz elegida.
- La licencia MIT del kit no cubre necesariamente assets de terceros; three.js se distribuye bajo MIT con su propio LICENSE en vendor/.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit
- Guia de inicio (A to Z): https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/GUIDE.md
- Instrucciones para asistentes de IA: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/SKILL.md
- Prompts: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/PROMPTS.md
- Referencia del formato de historia: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/STORY-FORMAT.md
- Solucion de problemas: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/TROUBLESHOOTING.md
- Video de ejemplo (28 s): https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/resolve/main/examples/lantern-rule/sample.mp4
- Descarga del kit completo en zip: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/resolve/main/blocklight-story-kit.zip
- Ejemplo de historia: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/examples/lantern-rule/story.json
- Renderizador: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/renderer/render.py
- Escena 3D: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/renderer/scene.html
- Generador de voz: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/tools/make_voice.py
- three.js incluido: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/vendor/three.module.js
- Licencia del kit: https://huggingface.co/JilapiAi/Blocklight-Story-Shorts-Kit/blob/main/LICENSE
