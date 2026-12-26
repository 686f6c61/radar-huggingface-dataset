# knoguchi/music-llm

## Resumen

music-llm es un modelo generativo de musica simbolica desarrollado por el usuario knoguchi. Se trata de un GPT plano de aproximadamente 25 millones de parametros que compone partituras de piano nota a nota, trabajando sobre representaciones simbolicas (MIDI) en lugar de audio. El checkpoint principal, `gpt_plan.pt`, genera primero un plan armonico para toda la pieza y despues las notas, una innovacion estructural frente a los modelos que generan secuencias sin planificacion global.

El modelo se distribuye como checkpoints de PyTorch para el codigo del repositorio de GitHub del autor, no como un modelo compatible con `transformers`. El repositorio incluye varios checkpoints especializados: un analizador armonico (`analyse.pt`), un modelo de forma previo (`gpt_form.pt`), un modelo que escribe una pieza alrededor de una frase dada (`gpt_around.pt`), un modelo base preentrenado (`gpt_pretrain.pt`) y un modelo afinado sobre piezas muy valoradas y obras de Bach (`gpt_bach.pt`).

Es relevante como ejemplo de aplicacion de arquitecturas transformer pequenas a dominios simbolicos especializados, donde la planificacion jerarquica (plan armonico y luego notas) sustituye a la escala masiva de parametros. El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y el repositorio ocupa 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only) plano |
| Parametros totales | ~25 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en punto flotante) |
| Idiomas soportados | No disponibles (dominio musical simbolico; etiquetas en japones) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`); no compatible con `transformers` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT con aproximadamente 25 millones de parametros, entrenado para prediccion del siguiente token sobre una representacion simbolica de musica. El modelo principal, `gpt_plan.pt`, implementa una generacion en dos fases: primero produce un plan armonico para la pieza completa a partir de etiquetas y, opcionalmente, de una frase musical dada; despues genera las notas condicionadas por ese plan. El checkpoint `analyse.pt` lee la armonia de una partitura y se usa para verificar el resultado generado.

Los datos de entrenamiento provienen de dos fuentes: PDMX, con 47.937 partituras, y When in Rome, con 713 analisis armonicos humanos que se emplean para entrenar `analyse.pt` y como planes armonicos adicionales para `gpt_plan.pt`. No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Existen checkpoints derivados, como `gpt_bach.pt`, que continuan el entrenamiento del modelo base sobre piezas muy valoradas y obras de Bach.

## Capacidades

- Generacion de partituras de piano en formato simbolico (MIDI) nota a nota.
- Planificacion armonica global de la pieza antes de generar las notas (checkpoint `gpt_plan.pt`).
- Analisis armonico de partituras existentes mediante `analyse.pt`.
- Generacion condicionada por etiquetas en japones (por ejemplo, compositor y tipo de pieza) y por una frase musical opcional.
- Generacion de una pieza alrededor de una frase dada con `gpt_around.pt`.
- Renderizado de audio a partir del MIDI generado mediante FluidSynth, ffmpeg y el banco de sonidos FluidR3_GM.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multilingue.

## Casos de uso

- Generacion de bocetos de composicion para piano: el modelo produce un plan armonico y las notas correspondientes a partir de etiquetas como compositor o tipo de pieza, util como punto de partida para un compositor que luego edita la partitura.
- Estudio de armonia asistido: `analyse.pt` extrae la armonia de una partitura y `from_plan` comprueba el resultado, lo que permite verificar la coherencia armonica de composiciones propias.
- Generacion de variaciones alrededor de una frase musical: `gpt_around.pt` escribe una pieza completa que integra una frase dada, util para ejercicios de desarrollo tematico.
- Experimentacion en investigacion sobre modelos simbolicos: con 25 millones de parametros y checkpoints separados por fase (pretrain, forma, plan, Bach), el modelo sirve como banco de pruebas para estudiar planificacion jerarquica en generacion musical.
- Generacion de MIDI sintetico para pruebas de software musical: el pipeline produce archivos `.mid` y `.mp3` en `out/` que pueden usarse como datos de prueba en sintetizadores, secuenciadores o pipelines de analisis.
- Aprendizaje y docencia: el codigo y los checkpoints permiten reproducir el entrenamiento sobre PDMX y When in Rome para explorar tecnicas de representacion simbolica y modelado armonico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo requiere una GPU NVIDIA para su ejecucion segun la model card.
- Con aproximadamente 25 millones de parametros, la inferencia en punto flotante cabe con holgura en GPUs de consumo; no se especifica la VRAM exacta.
- No se detallan modelos de GPU recomendados ni opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; al no ser compatible con `transformers`, el despliegue se realiza ejecutando el codigo del repositorio de GitHub con PyTorch.
- Dependencias del pipeline: `torch`, `numpy`, `music21`, `symusic`, `huggingface_hub`, `fluidsynth` con el banco de sonidos `/usr/share/sounds/sf2/FluidR3_GM.sf2` y `ffmpeg`.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- No tiene forma a gran escala: las piezas raramente se desarrollan hacia un clímax y regresan.
- Produce rafagas de notas muy cortas similares a glissandos, especialmente en piezas de estilo Chopin.
- En `gpt_plan.pt`, la frase musical proporcionada a menudo se altera o se pierde.
- Algunas piezas se detienen antes de completar su plan.
- Los checkpoints son de PyTorch y no cargan con `transformers`, lo que limita su integracion en ecosistemas estandar.
- Las etiquetas de condicionamiento estan en japones, lo que exige consultar el README del repositorio de GitHub para conocerlas.
- La licencia no esta disponible, por lo que el uso comercial queda sin regularizar de forma explicita.
- El modelo solo genera musica simbolica de piano; no sintetiza audio directamente, sino que depende de FluidSynth para el renderizado.
- No se documentan idiomas soportados ni evaluaciones de sesgo; el riesgo de alucinacion se manifiesta como errores armonicos o estructurales en la partitura generada.

## Enlaces

- Hugging Face: https://huggingface.co/knoguchi/music-llm
- Repositorio de GitHub (codigo, notas de diseno y MIDI generados): https://github.com/knoguchi/music-llm
- PDMX (datos de entrenamiento): https://zenodo.org/records/15571083
- When in Rome (datos de entrenamiento): https://github.com/MarkGotham/When-in-Rome
