# FunAudioLLM/Search-ASR

## Resumen

Search-ASR es un modelo de reconocimiento automatico del habla (ASR) desarrollado por FunAudioLLM (equipo vinculado a QwenAudio) que reformula la tarea de transcripcion como un problema de agente con capacidad de busqueda web. En lugar de transcribir directamente, el modelo aprende a "escuchar, buscar y verificar": detecta entidades inciertas o de cola larga (nombres propios, productos emergentes, toponimos poco frecuentes), lanza consultas a un motor de busqueda web y usa la evidencia recuperada para fijar la grafia correcta antes de emitir la transcripcion final.

El modelo se construye como un fine-tuning de Qwen3-Omni-30B-A3B-Instruct, un transformer multimodal con arquitectura MoE (30B parametros totales, 3B activos) y capacidades de audio, texto y vision. Search-ASR conserva esa base y anade un comportamiento de tool calling orientado a busqueda, con hasta 7 turnos de interaccion y hasta 3 llamadas por herramienta. Los pesos se distribuyen en safetensors (31.719.205.488 parametros, repo de 63,5 GB) bajo licencia Apache-2.0, con soporte de ingles y chino.

Su relevancia actual reside en atacar el problema de las entidades emergentes y de cola larga en ASR, donde los sistemas clasicos fallan por no tener la grafia en el vocabulario o en el modelo de lenguaje. Segun la model card, el modelo reduce el WER en ingles un 53,1% y el CER en chino un 25,5% respecto a Qwen3-Omni sobre 498 y 395 enunciados respectivamente. Es, por tanto, una propuesta de "ASR aumentado por recuperacion" que combina reconocimiento acustico con verificacion externa en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MoE (base Qwen3-Omni-30B-A3B-Instruct) |
| Parametros totales | 31.719.205.488 (~31,7B) |
| Parametros activos | ~3B (hereda la configuracion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publica checkpoint BF16) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (pesos); codigo Apache-2.0; benchmarks CC BY 4.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

Search-ASR parte de Qwen3-Omni-30B-A3B-Instruct, un modelo multimodal con mezcla de expertos en el que solo se activan aproximadamente 3B parametros por token, lo que reduce el coste de inferencia frente a un denso del mismo tamano total. Sobre esa base, el fine-tuning ensena al modelo a comportarse como un agente de ASR: recibe audio y contexto, decide si necesita buscar, formula consultas web, interpreta los resultados y consolida la transcripcion. La model card describe un protocolo de evaluacion con hasta 7 turnos y un maximo de 3 llamadas por herramienta, lo que indica entrenamiento con trayectorias multi-turno de tool use.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card indica explicitamente que los datos de entrenamiento privados, los plugins de recompensa, los pipelines de sintesis y el RAG interno no se incluyen en la release. La innovacion tecnica destacable es el bucle "listen, search, verify": el modelo usa senales acusticas y contexto para detectar entidades inciertas y resuelve su grafia con evidencia recuperada de la web, algo que un ASR convencional no puede hacer sin un lexico externo actualizado.

## Capacidades

- Reconocimiento automatico del habla en ingles y chino con foco en entidades nombradas y vocabulario de cola larga.
- Tool calling orientado a busqueda web: el modelo genera consultas, consume resultados y verifica grafias.
- Razonamiento multi-turno y multi-paso (hasta 7 turnos, hasta 3 llamadas por herramienta en el protocolo del paper).
- Verificacion de entidades basada en pistas acusticas, contexto y evidencia recuperada.
- Entrada de audio (heredada de Qwen3-Omni) y salida de texto.
- Capacidades multimodales del modelo base (vision y audio) potencialmente disponibles, aunque no documentadas especificamente para esta variante.
- No se documenta modo thinking explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y entrevistas con nombres propios: el modelo detecta apellidos o cargos poco frecuentes, busca su grafia y evita errores sistematicos en actas y resumenes.
- Subtitulado de contenido tecnologico: productos y modelos recien anunciados (por ejemplo, variantes de modelos de IA) se resuelven consultando la web en lugar de depender de un vocabulario estatico.
- Atencion al cliente con transcripcion de llamadas: la verificacion de nombres de producto, referencias o direcciones reduce correcciones manuales en CRM y tickets.
- Investigacion periodistica y entrevistas: transcripcion fiable de nombres de instituciones, cargos y toponimos poco comunes, con trazabilidad de la busqueda realizada.
- Dominio medico y legal: verificacion de terminos especializados y nombres de pacientes o entidades en entornos donde la exactitud de la grafia es critica.
- Pipeline de datos para entrenamiento de ASR: generacion de transcripciones de alta calidad sobre corpus con entidades emergentes, utiles como pseudoetiquetas.
- Integracion en asistentes de voz con acceso a herramientas: el modelo puede encadenar reconocimiento y busqueda dentro de un agente mayor que ya disponga de infraestructura de tool calling.

## Benchmarks y rendimiento

Segun la model card, sobre 498 enunciados en ingles y 395 en chino:

| Metrica | Resultado relativo a Qwen3-Omni |
|---|---|
| WER en ingles | 53,1% menor |
| CER en chino | 25,5% menor |

La model card advierte de que se trata de los resultados originales del paper y no de una reevaluacion de esta subida, y que los sistemas de codigo cerrado se evaluaron en septiembre de 2026. No se proporcionan en la informacion disponible cifras absolutas de WER/CER, resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas detalladas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 64 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda un entorno con 80 GB o mas por GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; configuraciones multi-GPU para servir con comodidad.
- No cabe en GPU de consumo (RTX 4090 24 GB, RTX 3090 24 GB) en BF16. Requeriria cuantizacion, no documentada en la release.
- Opciones de despliegue: el repositorio de codigo (QwenAudio/Search-ASR) incluye una guia de despliegue; los pesos por si solos no habilitan la busqueda web, es necesario el codigo companion y una clave de Serper (la puesta en marcha realiza una peticion preflight facturable).
- Latencia y throughput: no disponibles. El bucle de busqueda anade latencia dependiente del motor externo y del numero de turnos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Search-ASR | ~31,7B (MoE, ~3B activos) | no disponible | ASR con busqueda web y verificacion de entidades | Apache-2.0 |
| Qwen3-Omni-30B-A3B-Instruct | ~31,7B (MoE, ~3B activos) | no disponible | Multimodal generalista (audio, texto, vision) | no disponible en esta ficha |
| Whisper large-v3 | ~1,55B | 30 s por ventana | ASR clasico, sin tool use | MIT (habitual) |
| Parakeet / Conformer ASR | variable | variable | ASR acustico sin recuperacion externa | variable |

La comparativa se limita a categorias: Search-ASR se distingue por incorporar busqueda web en el bucle de reconocimiento, algo que los ASR clasicos no hacen. No se dispone de datos numericos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre ingles y chino; no se documenta soporte de otras lenguas.
- Depende de un motor de busqueda externo (Serper en el protocolo del paper); los resultados en vivo pueden variar o ser incorrectos, y la calidad final depende de la calidad de la recuperacion.
- Requiere el codigo companion y una clave de API para funcionar como agente; los pesos por si solos no habilitan la busqueda.
- La puesta en marcha realiza una peticion preflight facturable en Serper.
- Riesgo de alucinacion en la verificacion de entidades si la evidencia recuperada es ambigua o contradictoria.
- No se publican datos de entrenamiento, plugins de recompensa ni RAG interno, lo que limita la reproducibilidad del fine-tuning.
- Los resultados del paper no han sido reevaluados sobre esta subida concreta.
- Licencia Apache-2.0 para pesos y codigo, permisiva para uso comercial, pero los componentes de terceros conservan sus propias licencias.
- El coste de inferencia en BF16 exige hardware de gama alta; no hay cuantizaciones oficiales publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/Search-ASR
- Codigo: https://github.com/QwenAudio/Search-ASR
- Guia de despliegue: https://github.com/QwenAudio/Search-ASR/blob/main/examples/search_asr/README.md
- Guia de evaluacion: https://github.com/QwenAudio/Search-ASR/blob/main/examples/search_asr/evaluation/PAPER_EVAL.md
- Demo interactiva de trayectoria: https://github.com/QwenAudio/Search-ASR/blob/main/examples/search_asr/docs/TRAJECTORY_DEMO.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
