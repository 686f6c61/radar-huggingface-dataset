# minpeter/koasr-live-1.5b

## Resumen

KoASR-Live-1.5B es un modelo de reconocimiento automatico del habla (ASR) con diarizacion de hablantes integrada, especializado en coreano y con soporte de ingles como lengua secundaria. Lo desarrolla el usuario minpeter como un fine-tuning del modelo `microsoft/VibeVoice-ASR-Streaming-1.5B`, del que hereda la arquitectura de streaming y el formateo de turnos de conversacion. Esta pensado para transcripcion en directo de reuniones multihablante en coreano, un escenario en el que los ASR genericos suelen degradarse por la superposicion de voces y la falta de etiquetado de hablante.

El modelo resuelve dos problemas a la vez: transcribir y atribuir cada segmento de audio a un hablante ("Speaker N") dentro de una misma pasada, sin necesidad de un pipeline separado de diarizacion. Su receta de entrenamiento combina LoRA con rango 32 y descongelacion de los conectores de audio, y se apoya exclusivamente en corpus con licencias permisivas (CC-BY, CC0), lo que lo hace apto para uso comercial segun el autor.

Con 2.580.742.625 parametros (aproximadamente 2,58 mil millones) y un repositorio de 5,2 GB, es un modelo de tamano medio que puede desplegarse en GPU de consumo con cuantizacion. Su relevancia actual radica en la escasez de modelos ASR abiertos con diarizacion end-to-end para coreano y en su licencia MIT, poco habitual en esta categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de VibeVoice-ASR-Streaming (transformer de audio a texto con conectores de audio); detalles internos no disponibles |
| Parametros totales | 2.580.742.625 (2,58 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/VibeVoice-ASR-Streaming-1.5B`, un ASR orientado a streaming, y se afina con una receta de LoRA de rango 32 combinada con la descongelacion de los conectores de audio. El formateo de turnos sigue el esquema de streaming de Microsoft con marcas de hablante del tipo "Speaker N:" dentro del flujo de transcripcion, lo que permite que la diarizacion emerja como parte de la salida de texto en lugar de como una tarea posterior independiente. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset.

Los datos de entrenamiento son exclusivamente corpus de habla abiertos con licencias permisivas: YODAS2 Korean (CC-BY-3.0), Zeroth-Korean (CC-BY-4.0), Google FLEURS ko_kr y en_us (CC-BY-4.0), Common Voice Korean (CC0-1.0), PolyAI MINDS-14 ko-KR (CC-BY-4.0) y Speech-MASSIVE ko-KR (CC-BY-4.0). Se aplica aumentacion acustica en tiempo de ejecucion: simulacion de codec telefonico G.711/μ-law a 8 kHz, ruido y reverberacion de sala, y SpecAugment. El autor declara cero uso de AI Hub y de datos CC-BY-NC. No se especifica si hubo RLHF, DPO u otra fase de alineacion.

## Capacidades

- Reconocimiento automatico del habla en coreano con salida de texto continuo.
- Diarizacion de hablantes integrada, con etiquetas de turno "Speaker N:" en la propia transcripcion.
- Procesamiento en streaming, pensado para audio en directo y no solo para ficheros cerrados.
- Soporte de ingles, incluyendo preservacion de cambios de codigo (code-switching) coreano-ingles segun la model card.
- Robustez ante audio telefonico de 8 kHz (G.711/μ-law) gracias a la aumentacion de entrenamiento.
- Manejo de dominios conversacionales variados: reuniones, podcasts, atencion al cliente, comandos de asistente de voz.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido; es un modelo puramente de ASR.

## Casos de uso

- Transcripcion de reuniones de empresa en coreano: el modelo genera actas con atribucion de hablante en una sola pasada, lo que elimina la necesidad de encadenar un ASR y un diarizador separados y reduce la latencia del pipeline.
- Subtitulado en directo de webinars y clases: su naturaleza de streaming permite emitir texto conforme llega el audio, con etiquetas de hablante utiles para subtitulos multicolor.
- Analisis de llamadas de atencion al cliente: el entrenamiento incluye el dominio bancario de MINDS-14 y simulacion de codec telefonico a 8 kHz, por lo que es adecuado para grabar y transcribir llamadas de call center con identificacion de agente y cliente.
- Generacion de notas de reunion y busqueda sobre transcripciones: al separar hablantes, facilita la indexacion por participante y la extraccion de action items.
- Investigacion en ASR coreano: sirve como linea base reproducible con licencia MIT para experimentos de diarizacion end-to-end y evaluacion con metricas cpCER.
- Prototipado de asistentes de voz en coreano: el corpus Speech-MASSIVE aporta comandos de asistente, lo que permite usar el modelo en demos de dictado o control por voz.
- Transcripcion de contenido de YouTube y podcasts en coreano: YODAS2 aporta este tipo de audio diverso, util para indexar o resumir contenido largo.

## Benchmarks y rendimiento

Resultados publicados por el autor en su benchmark de reuniones multihablante en coreano (cpCER = character-preserving CER; valores mas bajos son mejores):

| Variante | cpCER medio | cpCER limpio | cpCER telefonico 8 kHz | CER simple limpio | CER simple telefonico 8 kHz |
|---|---|---|---|---|---|
| Base zero-shot | 64,57 % | 51,17 % | 77,98 % | 40,10 % | 59,79 % |
| koasr-live-1.5b (exp5 Full) | 50,24 % (-14,3 pp) | 38,99 % | 61,49 % (-16,5 pp) | 21,49 % | 38,80 % (-21,0 pp) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para 2,58 B parametros, en FP16 rondaria los 5-6 GB de pesos, y en cuantizaciones de 8 o 4 bits podria bajar a unos 3 GB o 1,5-2 GB respectivamente, sin contar memoria para el procesador de audio y el estado de streaming.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100; las GPU de datacenter serian necesarias solo para alto throughput concurrente.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 8 GB o mas en FP16 y en GPUs de 4-6 GB con cuantizacion, aunque no hay cifras oficiales.
- Opciones de despliegue: la libreria indicada es `vibevoice`; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Diarizacion | Idiomas | Licencia |
|---|---|---|---|---|---|
| minpeter/koasr-live-1.5b | 2,58 B | no disponible | Si, integrada | ko, en | MIT |
| microsoft/VibeVoice-ASR-Streaming-1.5B (base) | ~1,5 B segun nombre | no disponible | Parcial (formato de turnos) | no disponible | MIT |
| Whisper large-v3 (referencia ASR generico) | ~1,5 B | 30 s por ventana | No nativa (requiere pipeline externo) | multilingue | MIT |

La comparativa con Whisper es orientativa por categoria; no se dispone de resultados de benchmarks cruzados en la informacion proporcionada. Frente al modelo base, la mejora declarada es de 14,3 puntos porcentuales en cpCER medio y 21,0 puntos en CER simple telefonico.

## Limitaciones y advertencias

- El CER sigue siendo alto en terminos absolutos (38,99 % en audio limpio y 61,49 % en telefonico con cpCER), por lo que no es adecuado para transcripcion de precision sin revision humana.
- El benchmark es propio del autor y de dominio especifico (reuniones multihablante en coreano); puede no generalizar a otros acentos, edades o condiciones acusticas.
- Solo cubre coreano e ingles; no hay soporte documentado de otras lenguas.
- No se detalla el comportamiento en audio muy ruidoso, solapamiento severo de voces o mas de un numero reducido de hablantes.
- Riesgo de alucinacion inherente a los modelos generativos de ASR: puede producir texto plausible no presente en el audio, especialmente en silencios o ruido.
- Aunque la licencia es MIT y los datos de entrenamiento se declaran comercialmente seguros, el autor no aporta una auditoria independiente de las licencias de los corpus; conviene verificar antes de un despliegue comercial.
- Modelo con muy pocas descargas (6) y sin likes en el momento de la consulta: madurez y soporte comunitario limitados.
- No se documentan sesgos especificos de genero, edad o dialecto del coreano.

## Enlaces

- Hugging Face: https://huggingface.co/minpeter/koasr-live-1.5b
- Modelo base: https://huggingface.co/microsoft/VibeVoice-ASR-Streaming-1.5B
- YODAS2 Korean: https://huggingface.co/datasets/espnet/yodas2
- Zeroth-Korean: https://huggingface.co/datasets/kresnik/zeroth_korean
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Common Voice Korean: https://huggingface.co/datasets/mozilla-foundation/common_voice
- PolyAI MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
- Speech-MASSIVE: https://huggingface.co/datasets/FBK-MT/Speech-MASSIVE
