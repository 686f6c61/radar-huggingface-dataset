# khaledtin/dev-test-sound-match

## Resumen

`dev-test-sound-match` es un paquete de artefactos ONNX publicado por el usuario `khaledtin` en Hugging Face, no un modelo de lenguaje. Su propósito es servir de carga a una build de desarrollo de una herramienta llamada Sound Match studio: recibe audio y predice un patch de parámetros para el sintetizador Surge XT. El paquete contiene un modelo principal (`solve.onnx`, unos 166 MB) que toma cuatro segundos de audio estéreo a 44,1 kHz junto con ruido, número de pasos y fuerza de guiado, y devuelve una fila de parámetros; un segundo modelo (`events.onnx`, 9,4 kB) convierte esa fila en eventos de parámetros y notas CLAP; y un fichero de estado (`state.bin`, 52,6 kB) que actúa como estado inicial del patch.

El autor lo etiqueta explícitamente como "development test, not a release": los ficheros existen solo para que una build de desarrollo tenga algo que cargar y pueden sustituirse o eliminarse sin aviso. No hay licencia declarada, no hay idiomas, no hay pipeline asignado y el repositorio no tiene descargas ni likes. Su relevancia es, por tanto, puramente técnica y de nicho: ilustra un caso de uso de inferencia ONNX aplicada a síntesis de audio y a la generación automática de patches para un plugin concreto, Surge XT 1.4.0.1 (`org.surge-synth-team.surge-xt`), desarrollado por Surge Synth Team.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ONNX; el autor no describe la topología interna) |
| Parametros totales | No disponible (el artefacto principal `solve.onnx` ocupa 165.898.691 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica; la entrada es una ventana fija de 4 segundos de audio estéreo a 44,1 kHz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrada de audio, no de texto) |
| Licencia | No disponible; la model card indica que no se ha declarado licencia y que hay que preguntar antes de reutilizar los ficheros |
| Formato de pesos | ONNX (`solve.onnx`, `events.onnx`) más `state.bin`, `manifest.json` e `index.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, el número de parámetros ni el esquema de entrenamiento. Lo que sí detalla es la interfaz del bundle: `index.json` (297 B) lista los modelos del root con el digest de su manifiesto; `manifest.json` (2.745 B) describe el bundle, incluyendo los ficheros y sus digests, las entradas con sus etiquetas, tipos, formas y cotas, las columnas de eventos que devuelve y el plugin al que va dirigido.

El flujo de inferencia es en dos etapas. `solve.onnx` recibe cuatro segundos de audio estéreo a 44,1 kHz, ruido, un recuento de pasos y una fuerza de guiado (guidance strength), y devuelve una fila de parámetros. `events.onnx` transforma esa fila en eventos CLAP de parámetros y notas. `state.bin` es el estado de Surge XT desde el que parte el patch predicho. Según el autor, el modelo se entrenó con renders de Surge XT 1.3.4, y no se ha medido cómo de fieles suenan los resultados sobre 1.4.0.1. No se menciona RLHF, DPO ni ninguna innovación técnica adicional.

## Capacidades

- Predicción de patches para Surge XT a partir de audio: el modelo escucha una señal y devuelve una fila de parámetros del sintetizador.
- Conversión de la fila de parámetros en eventos CLAP de parámetros y notas mediante `events.onnx`.
- Inicialización del patch desde un estado de Surge XT predefinido (`state.bin`).
- Acepta controles de muestreo: número de pasos y fuerza de guiado, además de una entrada de ruido.
- Inferencia en formato ONNX, lo que permite ejecución con runtimes ONNX (CPU, GPU o aceleradores compatibles).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, modo agente ni capacidades multilingües, porque no es un modelo de lenguaje.

## Casos de uso

- Emparejamiento de sonido en un estudio de síntesis: dado un audio de referencia de cuatro segundos, el modelo propone un patch de Surge XT que aproxima ese timbre, evitando el ajuste manual de decenas de parámetros.
- Prototipado de presets en producción musical: un músico puede grabar una idea, pasarla por `solve.onnx` y obtener un punto de partida editable en Surge XT en lugar de partir de un preset genérico.
- Integración en una build de desarrollo de Sound Match studio: el bundle existe precisamente para que la herramienta tenga un modelo que cargar durante el desarrollo y las pruebas de integración.
- Investigación sobre inferencia de parámetros de sintetizadores: el par `solve.onnx` + `events.onnx` sirve como referencia reproducible de un pipeline audio-a-parámetros con separación entre estimación y generación de eventos.
- Automatización de bancos de pruebas de audio: al aceptar ruido, pasos y fuerza de guiado como entradas, permite barrer configuraciones de muestreo y comparar la variabilidad de los patches generados.
- Evaluación de compatibilidad entre versiones de plugin: el propio autor señala que el modelo se entrenó con renders de 1.3.4 y se usa sobre 1.4.0.1, lo que convierte al bundle en un caso de prueba para medir deriva entre versiones de Surge XT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto principal pesa unos 166 MB, por lo que el peso en memoria es moderado, pero el autor no publica cifras de consumo.
- GPU recomendadas: no disponible. Al ser un modelo ONNX, puede ejecutarse en CPU o en GPU mediante runtime ONNX; no hay recomendaciones del autor.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los ficheros, aunque no hay medición publicada que lo confirme.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en CPU o GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de predicción de patches de sintetizador en formato ONNX.

## Limitaciones y advertencias

- El autor declara explícitamente que es una prueba de desarrollo y no una release: los ficheros pueden reemplazarse o borrarse sin aviso y no deben usarse como dependencia.
- No hay licencia declarada; la model card pide preguntar antes de reutilizar los ficheros, lo que impide asumir uso comercial.
- El modelo se entrenó con renders de Surge XT 1.3.4 y se aplica sobre 1.4.0.1; la fidelidad del emparejamiento en esa versión no se ha medido.
- El plugin Surge XT no está incluido en el repositorio, por lo que el bundle no es autosuficiente.
- La entrada está fijada a cuatro segundos de audio estéreo a 44,1 kHz; no se documenta comportamiento fuera de esa ventana ni con otras frecuencias de muestreo.
- No hay información sobre sesgos, robustez frente a audio ruidoso o dominios musicales distintos de los usados en el entrenamiento.
- El repositorio no tiene descargas ni likes y no se ha publicado pipeline, lo que dificulta validar su funcionamiento sin probarlo directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khaledtin/dev-test-sound-match
- Plugin Surge XT (referenciado en la model card, no incluido en el repositorio): identificador `org.surge-synth-team.surge-xt`, Surge Synth Team. No se proporciona URL en la información disponible.
