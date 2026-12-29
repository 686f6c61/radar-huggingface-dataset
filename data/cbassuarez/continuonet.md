# cbassuarez/ContinuoNet

## Resumen

ContinuoNet (build R183) es un modelo de generacion musical simbolica desarrollado por Seb Suarez (cbassuarez) que improvisa la parte de teclado superior sobre un bajo cifrado (figured bass). El usuario introduce una linea de bajo, anade cifras donde quiere intervalos concretos y elige tempo e instrumento (clave u organo); el sistema decide que teclas pulsar y soltar, con que dedos y como prolongar un gesto hacia la siguiente armonia.

Se trata de un sistema hibrido compuesto por varios modulos aprendidos: un modelo condicional de alturas, una red recurrente con compuertas de 32 unidades que produce 24 puntuaciones de gesto, un predictor de agrupaciones ritmicas y actividad de manos de 8.320 parametros (con pesos int8 y escalas/biases en coma flotante), junto con solucionadores de digitacion y comprobaciones explicitas que rechazan propuestas invalidas. No es un transformer de lenguaje: es un sistema numerico en NumPy que se ejecuta en CPU, en Python 3.14 o en un worker del navegador, y genera datos simbolicos de interpretacion (MIDI), no audio.

Es relevante porque ocupa un nicho poco cubierto en IA musical simbolica: la realizacion de bajo continuo con fidelidad de digitacion y control gestual verificable, reproducido bit a bit (el ejemplo del README fija un SHA-256 de MIDI concreto para una cadencia de sustitucion de 32 contactos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido de modelos recurrentes aprendidos (GRU de 32 unidades, predictor ritmico recurrente de 8.320 parametros) mas modelo condicional de alturas, solucionadores de mano y comprobaciones explicitas |
| Parametros totales | No disponible (el predictor ritmico tiene 8.320 parametros; el resto de modulos no publica cifra) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana consultable de 8 compases completos mas el prefijo actual; gradientes sobre 24 pulsos con arrastre de estado |
| Tipos de cuantizacion | No disponible (pesos del predictor ritmico almacenados en int8 con escalas y biases en coma flotante) |
| Idiomas soportados | Ingles (documentacion del modelo) |
| Licencia | Component-specific terms (other), con `LICENSE.md` en el repositorio |
| Formato de pesos | Pesos numericos dentro de un archivo zip (`player.zip`) con codigo Python ejecutable; el modelo produce salida MIDI |

## Arquitectura y entrenamiento

El sistema combina tres componentes aprendidos y una capa de reglas explicitas. El modelo condicional de alturas elige el siguiente "grip" a partir de interpretacion observada de teclado; su particion original de cinco obras entreno con tres, selecciono ajustes en una cuarta y evaluo en la quinta, permitiendo que un mismo interprete aparezca en mas de una particion. La red recurrente con compuertas de 32 unidades lee el historial de gestos emitidos y produce 24 puntuaciones de gesto; cuatro pequenas correcciones aprendidas afectan a fraseo, hebra, gesto y tacto. El entrenamiento historico de REINFORCE comparaba cada una de siete rollouts con la media de las otras seis sobre la misma partitura, con una recompensa que sumaba forma de variacion, frecuencia de gestos, pares de gestos a varias distancias y ritmo. Las correcciones desplegadas usan la mitad del actualizacion seleccionada.

El segundo modelo recurrente predice agrupaciones ritmicas y actividad de manos. Se entreno con 19.548 pulsos escritos procedentes de 60 grupos de obras y 7.991 pulsos interpretados de tres obras ACoRD; el material interpretado supuso el 35 % del peso de entrenamiento. Los gradientes cubrian 24 pulsos por vez con estado arrastrado. Todo cambio propuesto se rehersea y se comprueba contra las teclas que suenan, la otra mano y el movimiento siguiente; si falla, se mantiene la lectura anterior. El paquete incluye ademas gestos indexados, datos de calibracion, solucionadores de mano y reglas generales de interpretacion; los ajustes personales y las grabaciones de estudios de escucha no se publican.

## Capacidades

- Generacion de interpretacion musical simbolica: decide pulsacion y suelta, digitacion y continuidad de gesto sobre un bajo cifrado.
- Soporte de cifrado armonico (figured bass) con indicaciones de intervalos como `:4-3` para suspensorios.
- Control de instrumento (clave, organo), tonalidad, compas, tempo (BPM) y semilla para variacion reproducible.
- Eleccion de digitacion y solucion de manos mediante solucionadores dedicados.
- Comprobaciones explicitas de viabilidad (teclas sonando, otra mano, ruta hacia la siguiente figura) con rechazo y conservacion de la lectura previa.
- Modo de improvisacion con variacion: ante un bajo repetido puede mantener material, variar la respuesta o dejar espacio.
- Registro de interpretacion (`reader.performance(take)["contacts"]`) con detalle hasta contactos individuales de tecla.
- Salida en MIDI verificable con digest SHA-256 (`reader.verified24(take)`).
- Ejecucion local en CPU en Python 3.14 o en worker del navegador; no requiere GPU.
- No hay capacidades de texto general, razonamiento, codigo, vision ni audio: el modelo no sintetiza sonido, el instrumento web aporta las muestras de clave y organo.

## Casos de uso

- Practica de bajo continuo para organistas y clavecinistas: se introduce un bajo de Bach (por ejemplo la Passacaglia BWV 582, ocho compases) y el modelo improvisa la parte superior con digitacion realista, util para estudiar realizaciones alternativas de una misma linea.
- Composicion asistida con variacion controlada: repetir el mismo bajo con semillas distintas permite comparar lecturas (un acorde mantenido frente a una voz que baja a G y vuelve) y exportar cada toma a MIDI para editarla en un DAW.
- Estudio de reglas de digitacion: el campo `contacts` expone que dedo pulsa y suelta cada tecla, lo que permite analizar cruces de dedos, tiempos de recuperacion y alcances en material didactico.
- Investigacion en IA musical simbolica: los modulos publicados (GRU de 32 unidades, predictor de 8.320 parametros, entrenamiento REINFORCE con siete rollouts) ofrecen una referencia reproducible y ligera en CPU para experimentar con recompensas multiobjetivo.
- Generacion de material de evaluacion reproducible: el script de ejemplo comprueba el SHA-256 del archivo y reproduce un digest MIDI concreto, util para pruebas de regresion en pipelines de investigacion.
- Educacion armonica interactiva: el instrumento web enlazado permite probar suspensiones (como `G3:4-3`) en el navegador y comparar la version con y sin cifra (32 contactos frente a la version plana en B).
- Demos ligeras en entornos sin GPU: al ejecutarse en NumPy puro sobre CPU o en un worker del navegador, es desplegable en entornos web o portatiles modestos, aunque no dispone de servidores de inferencia estandar (vLLM, TGI, llama.cpp, Ollama).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un archivo `evaluation.json` y datos de estudio de escucha, pero no se reportan cifras de MMLU, HumanEval, GSM8K ni equivalentes musicales en la model card suministrada.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia se ejecuta en CPU con NumPy (el predictor ritmico tiene 8.320 parametros en int8), sin dependencia de GPU.
- GPU recomendadas: ninguna; no se requiere GPU, ni siquiera consumer.
- Ejecucion en consumer: si, en cualquier CPU con Python 3.14 y `numpy==2.4.2`, o en un worker del navegador.
- Opciones de despliegue: script Python local (`player.zip` descomprimido, con `reader.chains(...)`) y demo web en `cbassuarez.com/labs/continuonet/`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; solo se verifica que el ejemplo de suspension genera 32 contactos y un MIDI con SHA-256 `1777c55801f3a4f24208932f15e77d31fea1fc4c9a9e71a8dac9044b99bc3a92`.

## Comparativa con modelos similares

No disponible con datos en la informacion proporcionada; la ficha original no cita modelos comparables de generacion simbolica sobre bajo cifrado con digitacion aprendida y ejecucion en CPU.

## Limitaciones y advertencias

- Alcance estrecho: solo genera la parte superior sobre bajo cifrado; no es un modelo de lenguaje, no responde a prompts de texto ni cubre otras tareas de IA.
- Salida simbolica, no audio: el instrumento web aporta las muestras de clave y organo por separado; el MIDI no suena por si solo en el modelo.
- Riesgo de fallo controlado: una llamada puede lanzar `reader.NoReading` si no logra verificar una interpretacion; las comprobaciones explicitas pueden rechazar propuestas y devolver una lectura anterior.
- Contexto limitado: ocho compases completos mas el prefijo actual y gradientes de 24 pulsos; no hay indicacion de manejo de obras de gran extension ni de movimientos de digitacion fuera de ese horizonte.
- Datos de entrenamiento reducidos: 60 grupos de obras y tres obras ACoRD para el predictor ritmico, con un interprete presente en varias particiones (posible fuga entre particiones).
- Idioma: documentacion en ingles; no hay capacidades multilingues.
- Licencia: terminos especificos por componente (`component-specific-terms`, `LICENSE.md`); verificar los terminos antes de uso comercial o redistribucion, y tener en cuenta que `player.zip` contiene codigo Python ejecutable, motivo por el que el README recomienda Python 3.14 con assertions activadas y comprobacion de SHA-256.
- Versionado: es una version de investigacion (R183) de un autor individual con 0 descargas y 1 like en el momento de la ficha; no hay garantia de soporte ni de mantenimiento.
- Sesgos y alucinacion: no se documentan sesgos especificos, pero el material de entrenamiento procede de un conjunto reducido de obras e interpretaciones y puede condicionar el estilo generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbassuarez/ContinuoNet
- Demo en el navegador: https://cbassuarez.com/labs/continuonet/
- Descarga del reproductor y pesos: https://huggingface.co/cbassuarez/ContinuoNet/blob/main/player.zip
- Creditos y fuentes: https://huggingface.co/cbassuarez/ContinuoNet/blob/main/SOURCES.md
- Evaluacion: https://huggingface.co/cbassuarez/ContinuoNet/blob/main/evaluation.json
- Licencia: https://huggingface.co/cbassuarez/ContinuoNet/blob/main/LICENSE.md
- Sumas de verificacion: https://huggingface.co/cbassuarez/ContinuoNet/blob/main/SHA256SUMS
- Script de ejemplo: https://huggingface.co/cbassuarez/ContinuoNet/blob/main/example.py
- Repositorio del autor: https://github.com/cbassuarez/continuonet
- Video de demostracion (Passacaglia BWV 582): https://huggingface.co/cbassuarez/ContinuoNet/resolve/main/passacaglia-r183.mp4
