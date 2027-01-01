# cbassuarez/ContinuoNet

## Resumen

ContinuoNet 1.0.0 (build R183) es un sistema de generacion musical simbolica desarrollado por Seb Suarez (usuario cbassuarez) que improvisa la parte de teclado (mano derecha) sobre un bajo cifrado al estilo barroco. El modelo recibe una linea de bajo con cifrado armonico (figuras como `:4-3` para suspensiones) y produce datos de interpretacion simbolica: que teclas pulsar, cuando soltarlas, con que dedo y como se enlaza cada gesto con la armonia siguiente.

No es un modelo de lenguaje: es un sistema hibrido de aprendizaje por refuerzo y modelos recurrentes pequenos (redes GRU de 32 unidades y un predictor de 8.320 parametros) combinados con reglas explicitas de digitacion y verificacion. Se ejecuta localmente en CPU con Python 3.14 y NumPy 2.4.2, o en un worker de navegador, y exporta MIDI. La sintesis de sonido (clave y organo) la aporta el instrumento web por separado.

Su relevancia radica en que es un ejemplo poco comun de modelo de dominio musical interpretable y auditable: incluye registro detallado de contactos por tecla y dedo, verifica cada propuesta contra reglas de factibilidad y permite reproducir resultados de forma determinista mediante semilla y hash SHA-256 del MIDI. Es una release de investigacion con 0 descargas y 2 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: modelo condicional de pitch + red recurrente con compuertas (GRU) de 32 unidades + segundo modelo recurrente de agrupaciones ritmicas (8.320 parametros) + reglas explicitas de verificacion |
| Parametros totales | No disponible de forma consolidada; el predictor ritmico declara 8.320 parametros y la GRU de gestos 32 unidades |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No expresada en tokens; el reproductor consulta 8 compases completos y el prefijo actual; el predictor ritmico usa gradientes de 24 pulsos con estado arrastrado |
| Tipos de cuantizacion | Matrices de 8 bits con signo y escalas en coma flotante (predictor ritmico); no se detalla cuantizacion para el resto de componentes |
| Idiomas soportados | No aplica como modelo de lenguaje; la documentacion y el cifrado usan notacion musical estandar (ingles) |
| Licencia | Otra (component-specific-terms, con archivo LICENSE.md separado; terminos por componente) |
| Formato de pesos | Pesos numericos empaquetados en `player.zip` con codigo Python ejecutable; no se emplean safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema combina varios componentes aprendidos que proponen un gesto (que tecla pulsar, con que dedo, cuando soltarla) y una capa de comprobaciones explicitas que lo acepta o lo rechaza manteniendo la lectura anterior. El modelo condicional de pitch aprende a elegir el siguiente agarre a partir de interpretacion real de teclado, entrenado con una division original de cinco obras (tres para entrenamiento, una para seleccion de hiperparametros, una para prueba; un interprete puede aparecer en mas de una particion). Una GRU de 32 unidades con compuertas lee el historial de gestos emitidos y produce 24 puntuaciones de gesto; cuatro correcciones pequenas aprendidas ajustan decisiones de frase, hebra, gesto y toque.

El entrenamiento de refuerzo emplea REINFORCE historico: compara cada uno de siete rollouts con la media de los otros seis sobre la misma puntuacion, con una recompensa compuesta por forma de variacion, frecuencia de gestos, pares de gestos a varias distancias y ritmo de ejecucion. Las correcciones desplegadas usan la mitad de la actualizacion seleccionada. Un segundo modelo recurrente predice agrupaciones ritmicas y actividad de las manos: se entreno con 19.548 pulsos escritos procedentes de 60 grupos de obras y 7.991 pulsos interpretados de tres obras ACoRD, con el material interpretado ponderado al 35 %; los gradientes abarcan 24 pulsos con estado arrastrado, y almacena matrices de 8 bits con signo y escalas en coma flotante, mas bias.

## Capacidades

- Generacion de interpretacion de teclado simbolica (notas on/off, dedo asignado, contacto por tecla) sobre un bajo cifrado barroco.
- Interpretacion de cifrados, incluidas suspensiones como `:4-3`, con verificacion de la resolucion armonicamente.
- Control determinista por semilla y reproduccion exacta verificable mediante SHA-256 del MIDI resultante.
- Gestion de digitacion: sostenimiento de dedos durante acordes arpegiados, alcances amplios, cruces de manos y recuperacion de tiempo antes del siguiente pulso.
- Variacion sobre bajo repetido: el sistema puede retener material del primer enunciado, variarlo o dejar espacio, segun la semilla y el historial.
- Eleccion de tempo, instrumento (organo, clave) y compas dentro de la API `reader.chains`.
- Comprobacion de factibilidad previa a la emision: si un cambio no supera la verificacion de teclas sonantes, liberaciones y ruta hacia la siguiente figura, se mantiene la lectura anterior (puede lanzar `reader.NoReading`).
- Registro de interpretacion auditable: `reader.performance(take)["contacts"]` expone cada contacto individual.
- No dispone de capacidades de vision, audio, tool calling ni generacion de lenguaje natural; no sintetiza sonido.

## Casos de uso

- Edicion y ensayo de repertorio barroco: el musicologo introduce una linea de bajo con cifrado y obtiene una realizacion de mano derecha reproducible, con digitaciones explicitas que puede revisar contacto a contacto en el registro de interpretacion.
- Generacion de variaciones sobre un ostinato: sobre un mismo bajo, distintas semillas producen lecturas diferentes (retencion, variacion o silencio), lo que permite construir conjuntos de variaciones como las cuatro improvisaciones sobre la Passacaglia BWV 582 incluidas en la release.
- Investigacion en aprendizaje por refuerzo aplicado a musica simbolica: el pipeline REINFORCE, la recompensa compuesta y los modelos de tamano muy reducido (8.320 parametros el predictor ritmico) lo convierten en un banco de pruebas reproducible y ejecutable en CPU.
- Desarrollo de herramientas de escritura musical: la API Python con entrada textual de bajo cifrado (`"C3*4 | F3*4 | G3:4-3*4 | C3*4"`) y salida MIDI verificable facilita integrarlo en scripts de composicion asistida o en generadores de material para practica.
- Demostraciones interactivas en navegador: el reproductor web funciona en un worker sin backend, con clave y organo sintetizados aparte, ideal para experimentos de escucha comparativa con estudiantes de improvisacion al continuo.
- Docencia y evaluacion de instrumentacion: la suspension de ejemplo (que produce 32 contactos y un MIDI con hash SHA-256 `1777c558...bc3a92`) sirve como caso de referencia para comparar decisiones de digitacion entre interpretes humanos y el sistema.
- Auditoria de sistemas generativos musicales: el archivado de reglas de ejecucion, hashes de verificacion y registro de decisiones permite validar reproducibilidad en estudios de escucha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos comparativos (tipo MMLU, HumanEval o equivalentes) en la informacion disponible. La model card incluye un archivo `evaluation.json` y un caso de verificacion reproducible (suspension `:4-3` con 32 contactos y hash MIDI `1777c55801f3a4f24208932f15e77d31fea1fc4c9a9e71a8dac9044b99bc3a92`), pero no se detallan metricas cuantitativas de calidad musical ni comparaciones frente a otros sistemas.

## Requisitos de hardware

- Inferencia en CPU: el sistema esta disenado para ejecutarse localmente en CPU con Python 3.14 y NumPy 2.4.2 (requiere ejecucion con assertions habilitadas).
- VRAM estimada: no aplica; los componentes desplegados son pequenos (GRU de 32 unidades, predictor de 8.320 parametros con matrices de 8 bits).
- GPU recomendadas: no se requiere GPU; no se documenta ningun requisito de aceleracion.
- Cabe en cualquier GPU consumer y tambien en entornos sin GPU (portatil, contenedor, worker de navegador).
- Opciones de despliegue: paquete `player.zip` con codigo Python y pesos numericos; API `reader.chains` / `reader.verified24` / `reader.performance`; version web en el reproductor de cbassuarez.com. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: no se han identificado en la informacion proporcionada sistemas comparables de generacion simbolica de realizaciones de bajo cifrado con caracteristicas de despliegue equivalentes (NumPy puro en CPU y licencia por componente).

## Limitaciones y advertencias

- Modelo de dominio muy acotado: no es un modelo de lenguaje general ni genera texto, codigo o vision; fuera del bajo cifrado barroco no tiene aplicacion.
- Licencia restrictiva y fragmentada: `component-specific-terms` remite a `LICENSE.md`; los terminos varian por componente y las ediciones personales de interpretaciones concretas, sus listas de seleccion y las grabaciones de los estudios de escucha permanecen privadas, por lo que no se puede asumir uso comercial sin revisar el archivo de licencia.
- Release de investigacion con 0 descargas: no hay evidencia publica de uso en produccion ni de estabilidad a largo plazo.
- Tamanos de entrenamiento pequenos: 5 obras en la division original del modelo de pitch (un interprete puede aparecer en mas de una particion), 60 grupos de obras y 3 obras ACoRD para el predictor ritmico; esto limita la generalizacion a estilos, instrumentos y repertorios distintos.
- Puede rechazar peticiones: la verificacion explicita puede lanzar `reader.NoReading` si no consigue validar una interpretacion.
- La sintesis de audio no forma parte del modelo: el reproductor web aporta los sonidos de clave y organo por separado.
- Dependencia de una version concreta de Python (3.14 con assertions) y de NumPy 2.4.2; el archivo `player.zip` incluye codigo ejecutable, por lo que conviene verificar su SHA-256 contra `SHA256SUMS` antes de ejecutarlo.
- No se documentan sesgos, tasas de alucinacion (no aplica en sentido estricto) ni evaluaciones subjetivas de calidad musical en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cbassuarez/ContinuoNet
- DOI: https://doi.org/10.57967/hf/12854
- Demo en navegador: https://cbassuarez.com/labs/continuonet/
- Repositorio en GitHub: https://github.com/cbassuarez/continuonet/tree/v1.0.0
- Video de ejemplo (Passacaglia BWV 582): https://huggingface.co/cbassuarez/ContinuoNet/resolve/9214b75bd6535f211be1426ee34cb24a291f3249/passacaglia-r183.mp4
- Paquete del reproductor: ./player.zip (relativo al repositorio del modelo)
- Sumas de verificacion: ./SHA256SUMS
- Creditos de fuentes: ./SOURCES.md
- Evaluacion: ./evaluation.json
- Script de ejemplo: ./example.py
- Licencia: ./LICENSE.md
