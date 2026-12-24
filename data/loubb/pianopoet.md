# loubb/pianopoet

## Resumen

PianoPoet es un modelo conjunto para transcripcion (audio a MIDI) y renderizacion (MIDI a audio) de piano solista expresivo, desarrollado por Louis Bradshaw y colaboradores, con participacion de Sony. A diferencia de los enfoques habituales que abordan la transcripcion y la sintesis como tareas separadas, PianoPoet las unifica mediante modelado autorregresivo, lo que permite que la representacion aprendida sea compartida entre ambas direcciones.

El modelo se entrena sobre el dataset MAESTRO y la renderizacion puede condicionarse a una grabacion de referencia corta, lo que facilita la transferencia de estilo expresivo. Se distribuye en dos checkpoints: el modelo conjunto y un codec de audio neuronal propio (PianoPoet DAC). Su relevancia radica en que propone una arquitectura unificada para un problema clasico de la informatica musical, con aplicaciones directas en transcripcion automatica, edicion de interpretaciones y sintesis controlable.

La informacion publica disponible no detalla el numero de parametros ni la longitud de contexto; el repositorio ocupa 2,0 GB e incluye pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo autorregresivo conjunto para transcripcion y renderizacion de piano (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (pianopoet.safetensors y pianopoet-dac.safetensors) |

## Arquitectura y entrenamiento

PianoPoet emplea modelado autorregresivo para resolver conjuntamente la transcripcion de audio a MIDI y la renderizacion de MIDI a audio. La renderizacion admite condicionamiento sobre una grabacion de referencia breve, lo que permite controlar el estilo expresivo de la interpretacion sintetizada. El modelo se entrena sobre el dataset MAESTRO, un corpus estandar de interpretaciones de piano con alineacion MIDI.

El repositorio incluye un codec de audio neuronal propio, PianoPoet DAC, con pesos separados, asi como un paquete de assets (respuestas de impulso y grabaciones de ruido de fondo) utilizado para aumentacion de forma de onda durante el entrenamiento de transcripcion. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Transcripcion automatica de piano solista: convierte audio en representacion MIDI.
- Renderizacion de piano: sintetiza audio a partir de MIDI.
- Renderizacion condicionada a estilo: la sintesis puede guiarse mediante una grabacion de referencia corta.
- Modelado expresivo: captura matices de interpretacion (dinamica, articulacion) gracias al entrenamiento sobre MAESTRO.
- Codec de audio neuronal propio (PianoPoet DAC) para representacion y reconstruccion de audio.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto, al tratarse de un modelo de audio.

## Casos de uso

- Transcripcion de grabaciones de piano: convertir interpretaciones en directo o grabaciones historicas a MIDI para su posterior edicion en un DAW, aprovechando el entrenamiento sobre MAESTRO.
- Edicion y correccion de partituras: transcribir una interpretacion a MIDI, modificar notas o tempo y volver a renderizar el resultado con el mismo modelo.
- Transferencia de estilo expresivo: renderizar una partitura MIDI condicionando la sintesis a una grabacion de referencia para imitar la dinamica y el fraseo de un interprete concreto.
- Acompanamiento en produccion musical: generar versiones de piano con caracter expresivo a partir de MIDI compuesto por el usuario, sin necesidad de un pianista.
- Investigacion en informatica musical: utilizar el modelo conjunto como linea base para estudiar la relacion entre representaciones de audio y simbolicas en tareas de transcripcion y sintesis.
- Aumentacion de datos para entrenamiento: emplear el renderizador para generar variaciones expresivas de partituras MIDI y ampliar corpus de transcripcion.
- Restauracion y archivo: digitalizar grabaciones de piano en formato MIDI para preservacion y analisis musicologico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 2,0 GB, lo que sugiere que los pesos caben en GPU de consumo, aunque no se confirma el pico de memoria en ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamano del repositorio (2,0 GB), pero no confirmada en la documentacion.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el codigo de referencia esta en GitHub (sony/pianopoet-open).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia de categoria, existirian modelos especializados en transcripcion de piano (por ejemplo, enfoques basados en transformers para AMT) y modelos de sintesis de piano, pero no se incluyen metricas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- Entrenado exclusivamente sobre MAESTRO: el rendimiento fuera de piano solista o de estilos no representados en el corpus no esta garantizado.
- No se documentan sesgos especificos, pero el corpus de entrenamiento condiciona el estilo y la distribucion de interpretaciones.
- Riesgo de artefactos en la transcripcion y renderizacion ante grabaciones con ruido, reverberacion o instrumentacion distinta del piano solista.
- No hay informacion publica sobre latencia, requisitos de memoria en ejecucion ni precision numerica recomendada.
- El modelo no es de texto: no ofrece capacidades de razonamiento, codigo ni conversacion.
- Los assets de aumentacion (assets.tar.gz) deben descargarse y extraerse en la raiz del repositorio para reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/loubb/pianopoet
- Paper (arXiv): https://arxiv.org/abs/2612.11981
- Codigo en GitHub: https://github.com/sony/pianopoet-open
- Demo page: https://zzaudio.github.io/pianopoet-demopage/
- Pesos del modelo: https://huggingface.co/loubb/pianopoet/resolve/main/pianopoet.safetensors
- Pesos del codec DAC: https://huggingface.co/loubb/pianopoet/resolve/main/pianopoet-dac.safetensors
- Assets de entrenamiento: https://huggingface.co/loubb/pianopoet/resolve/main/assets.tar.gz
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
