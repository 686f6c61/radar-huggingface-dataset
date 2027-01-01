# LiZesheng/ShiKuang

## Resumen

ShiKuang es un generador de musica simbolica en formato MIDI desarrollado por LiZesheng, publicado en diciembre de 2026 junto con su articulo tecnico. Su propuesta es jerarquica: el modelo es autoregresivo a lo largo del tiempo (predice los ataques o *onsets* musicales uno tras otro) pero genera en paralelo, mediante difusion discreta enmascarada, las notas polifonicas que suenan simultaneamente. Esta combinacion reduce el coste de generar acordes densos frente a los modelos secuenciales puros de la familia REMI, Compound Word, MMT o NMT.

El repositorio publica cinco checkpoints de inferencia en FP32: cuatro modelos de 127M de parametros entrenados de forma incondicional sobre corpus distintos (SOD, LakhClean, POP909 y Pop1k7) y un modelo texto-a-MIDI de 164M parametros, Text-ShiKuang, condicionado por texto natural y entrenado sobre la parte de entrenamiento de MidiCaps (151.000 ejemplos) con Flan-T5-Base congelado como codificador de texto.

Su relevancia inmediata es que el checkpoint texto-a-MIDI obtiene 82,30 % de F1 de instrumentos y 68,0 % de cobertura exacta sobre MidiCaps, y encabeza en defensa a ciegas por LLM-as-a-Judge (180 ejecuciones, tres familias de jueces) tanto en alineacion textual como en calidad musical frente a AMADEUS-S y Text2midi. Los pesos son de licencia MIT y de uso directo con PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Jerarquica: autoregresiva por onsets temporales (stream unico) combinada con difusion discreta enmascarada en paralelo para las notas simultaneas de polifonia; generador de tokens simbolicos MIDI |
| Parametros totales | 127M (checkpoints incondicionales SOD, LakhClean, POP909, Pop1k7); 164M en text-shikuang-midicaps-164m, mas Flan-T5-Base congelado codificador de texto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los checkpoints se publican en FP32 sin estado de optimizador |
| Idiomas soportados | No disponible (la salida es simbolica en MIDI; el promotor textual de Text-ShiKuang usa Flan-T5-Base) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`best.pt` por checkpoint), mas ficheros de vocabulario JSON (`vocab_SOD_nb5.json`) y `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

ShiKuang separa la prediccion musical en dos ejes. En el eje temporal es un modelo autoregresivo que emite token a token los eventos de onset con un vocabulario simbolico estilo MIDI (se distribuye un vocabulario propio por checkpoint, por ejemplo `vocab_SOD_nb5.json`). En el eje de polifonia, las notas que comparten un mismo instante se generan a la vez mediante difusion discreta enmascarada, en un numero reducido de pasos paralelos (la model card reporta configuraciones con T=1, T=2 y T=4). El resultado es una decodificacion paralela de acordes en lugar de una descomposicion secuencial de cada voz.

El entrenamiento se divide en dos regímenes. Los cuatro checkpoints de 127M se entrenan de forma incondicional sobre corpus academicos (SOD orquestal, LakhClean multitrack limpio, POP909 y Pop1k7 de piano pop), con presupuestos entre 6.000 y 16.000 actualizaciones. Text-ShiKuang-MidiCaps (164M) se entrena durante 40.000 actualizaciones sobre la parte de entrenamiento de MidiCaps (151.000 ejemplos), condicionando un codificador de texto Flan-T5-Base congelado por texto. No se documentan en la ficha datos sobre composicion exacta del dataset, tecnicas de RLHF/DPO ni regimen de decodificacion especulativa.

La innovacion decisiva es la reduction del numero de pasos de difusion: con T=4, Text-ShiKuang iguala o supera a AMADEUS-S en ocho pasos de difusion, es decir, la mitad de pasadas, con una tasa de generacion de 111,9-132,8 notas por segundo segun checkpoint.

## Capacidades

- Generacion de musica simbolica MIDI polifonica (piano solo, multiplayer y orquestal segun checkpoint).
- Generacion incondicional: muestreo libre de piezas de musica en dominios especificos (orquestal SOD, multitrack LakhClean, piano pop POP909 y Pop1k7).
- Generacion condicionada por texto natural (text-shikuang-midicaps-164m) hacia MIDI, con el texto codificado por Flan-T5-Base congelado.
- Control de la difusion paralela por pasos (T=1, T=2, T=4) con distinto balance cobertura/consistencia (consistencia y cobertura reportadas en la model card).
- Generacion multitrack con 1 a N pistas, con rotulacion de instrumentos (F1 de instrumentos del 82,30 % en MidiCaps T=1 y 81,55 % en T=4).
- Coherencia tonal: 0,9716 de SC y 73,5 % de Key en MidiCaps T=4.
- Salida en MIDI estandar, lo que permite renderizar audio posterior con cualquier sintetizador (la model card no describe renderizador propio).
- No se declara soporte de tool calling, function calling, agentes, vision ni audio de entrada.

## Casos de uso

- Generacion de musica de fondo para prototipos y demos: el checkpoint SOD 127M permite muestrear piezas orquestales con 0,9000 de OA y 111,9 n/s en un solo stream, suficiente para animar maquetas interactivas sin muestreo lento.
- Generacion de pistas MIDI condicionadas por descripcion textual: en un editor musical o plugin, Text-ShiKuang traduce una descripcion de instrumentacion y estilo a MIDI con 82,30 % de F1 de instrumentos y 68,0 % de cobertura exacta, listo para arrastrar a un DAW.
- Composicion asistida para piano pop: los checkpoints POP909 y Pop1k7 reproducen el estilo de pop para piano (OA 0,9174 y 0,9143 respectivamente), utiles para generar bocetos de acompañamiento y armonizacion.
- Investigacion en generacion simbolica: el modelo proporciona una lineabase abierta (MIT) para comparar estrategias jerarquicas frente a modelos REMI, Compound Word, MMT, NMT y Amadeus con los mismos indicadores OA, FMD y Cons.
- Evaluacion de sistemas texto-a-audio mediante MIDI intermedio: integrar Text-ShiKuang como primer paso de un pipeline de texto a audio, validando con SC y Key que la armonia y la tonalidad son correctas antes de renderizar.
- Aumento de datos musicales: generar variantes MIDI de un corpus para tareas de transcripcion, recuperacion musical o entrenamiento de modelos de audio.
- Educacion musical y prototipado rapido: partir de Text-ShiKuang con prompts de descripcion para ejemplos de orquestacion y polifonia, revisando manualmente las salidas por la alta cobertura exacta pero no exenta de alucinacion tonal.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (checkpoint seleccionado en `best.pt`):

| Checkpoint | OA | FMD | Cons | Otros |
|---|---:|---:|---:|---|
| shikuang-sod-127m | 0,9000 (T=1) | 4,46 (T=2) | 0,9240 (T=4) | 111,9 n/s |
| shikuang-lakhclean-127m | 0,8800 (T=4) | 3,30 (T=1) | 0,8804 (T=4) | No disponible |
| shikuang-pop909-127m | 0,9174 (T=2) | 7,29 (T=2) | No disponible | No disponible |
| shikuang-pop1k7-127m | 0,9143 (T=1) | 2,58 (T=4) | No disponible | No disponible |
| text-shikuang-midicaps-164m | No disponible | No disponible | No disponible | Inst F1 82,30 % (T=1) y 81,55 % (T=4); Exact Cov 68,0 % (T=1); SC 0,9716 (T=4); Key 73,5 % (T=4); 132,8 n/s (T=1) |

Comparativa de media 4-corpus de ShiKuang incondicional (tabla 1 del articulo):

| Modelo | OA medio (T=1) | FMD medio (T=2) |
|---|---:|---:|
| ShiKuang | 0,8968 | 4,56 |
| REMI | 0,8664 | 6,40 |
| Compound Word | 0,8539 | 9,96 |
| MMT | 0,7852 | 67,14 |
| NMT | 0,8718 | 7,08 |
| Amadeus | 0,8743 | 14,02 |

Evaluacion a ciegas con LLM-as-a-Judge (MidiCaps, 5 vias, 12 prompts x 5 rotaciones x 3 jueces = 180 ejecuciones): Text-ShiKuang (T=4) obtiene el primer puesto en alineacion textual y calidad musical con los tres jueces (Gemini Neon, GPT-6.3 Astra, Qwen2.5-Omni-7B), con puntuaciones 3,61/3,47 frente a 3,13/3,12 de AMADEUS-S (T=8), 41,1 % de tasa de victoria en solitario y 63,3 % combinado (T=1+T=4) frente a 31,1 % de AMADEUS-S y 2,2 % de Text2midi.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint mayor (text-shikuang-midicaps-164m) son 637 MB en FP32; el resto ronda 486-488 MB. Cabe holgadamente en GPU consumer, con margen amplio.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM para el checkpoint incondicional de 127M; para Text-ShiKuang, se suma Flan-T5-Base descargado por `transformers` (~1 GB de pesos en su version estandar). GPUs de referencia: RTX 3060/4060 o superiores, A100 y H100 sobran.
- GPU consumer: si, en practicamente todas desde hace una decada.
- Opciones de despliegue: los pesos son `.pt` con el backend oficial de PyTorch (repositorio https://github.com/LIZESHENG13/ShiKuang). No se declaran runners vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo de tokens MIDI con difusion paralela fuera del esquema estandar de transformers.
- Latencia y throughput: 111,9 n/s en SOD con 127M y 132,8 n/s en Text-ShiKuang (T=1). Tiempo total depende del numero de eventos y pasos de difusion (T=1,2,4); la model card no reporta latencia en milisegundos ni throughput con hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Actuacion (OA/FMD medio) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ShiKuang | 127M / 164M | No disponible | 0,8968 / 4,56 | MIT | Pesos en HF + repo GitHub |
| REMI | No disponible | No disponible | 0,8664 / 6,40 | No disponible | Implementaciones abiertas |
| Compound Word | No disponible | No disponible | 0,8539 / 9,96 | No disponible | Implementaciones abiertas |
| MMT | No disponible | No disponible | 0,7852 / 67,14 | No disponible | Implementaciones abiertas |
| NMT | No disponible | No disponible | 0,8718 / 7,08 | No disponible | Implementaciones abiertas |
| Amadeus | No disponible | No disponible | 0,8743 / 14,02 | No disponible | Implementaciones abiertas |
| AMADEUS-S / Text2midi | No disponible | No disponible | 3,13/3,12 y 2,2 % victorias en juez ciego | No disponible | No disponible |

ShiKuang aventaja a estos modelos de representacion secuencial en OA y FMD medios y en velocidad de generacion (1,6-4,3 x respecto a los modelos de stream unico).

## Limitaciones y advertencias

- Licencia MIT sobre los pesos, pero los corpus de entrenamiento (SOD, LakhClean, POP909, Pop1k7, MidiCaps) tienen licencias academicas propias; el uso comercial de los modelos derivados puede requerir revisar esos terminos.
- La model card no documenta sesgos de generacion (estilo, instrumentacion, tonalidad) ni evaluaciones fuera de los corpus de entrenamiento.
- Riesgo de alucinacion simbolica: aunque SC y Key indiquen coherencia tonal, la evaluacion no cubre notas fuera de vocabulario, compases mal formados ni instrumentos incoherentes; el F1 de instrumentos del 81,55-82,30 % deja un 17-18 % de desviacion.
- La cobertura exacta de 68,0 % en Text-ShiKuang implica que aproximadamente un tercio de la instrumentacion pedida no se reproduce de forma exacta.
- No hay informacion de contexto maximo de texto en Flan-T5-Base ni de longitud maxima de piezas; piezas muy largas pueden degradar la consistencia.
- La evaluacion por LLM-as-a-Judge es subjetiva y procede de los propios autores; los jueces son LLMs de terceros y su fiabilidad depende de la version.
- Los cinco pesos se publican solo en FP32 y sin cuantizaciones; en despliegues con requisitos de latencia pueden requerir conversion manual.
- No se declara soporte para inferencia por lotes, servidor HTTP ni streaming, por lo que en produccion habria que implementarlo sobre el repo de referencia.
- La ausencia de datos de contexto o ventana limita el uso en piezas largas sin particionado manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LiZesheng/ShiKuang
- Articulo (papers HF): https://huggingface.co/papers/2612.39052
- Codigo: https://github.com/LIZESHENG13/ShiKuang
- Demos interactivas de audio: https://lizesheng13.github.io/ShiKuang/
- Dataset de texto a MIDI: https://huggingface.co/datasets/amaai-lab/MidiCaps
- Codificador de texto: https://huggingface.co/google/flan-t5-base
