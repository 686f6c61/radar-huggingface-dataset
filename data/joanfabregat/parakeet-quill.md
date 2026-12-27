# joanfabregat/parakeet-quill

## Resumen

Parakeet Quill es un modelo de reconocimiento automático del habla (ASR) desarrollado por joanfabregat, derivado mediante fine-tuning de moondream/parakeet-ultra, que a su vez parte de nvidia/parakeet-tdt-0.6b-v3. Su particularidad es que no solo transcribe audio, sino que aplica estilos de escritura sobre la transcripción: un estilo **Standard** (idéntico a Parakeet Ultra), un estilo **Casual** (mensajes breves con menos puntuación, al modo en que la gente escribe en un chat) y un estilo **Formal** (expande contracciones y formas coloquiales, incluye el «ne» francés). Todo lo hace el propio modelo, sin postprocesado externo.

El modelo está empaquetado para Core ML, con el codificador cuantizado a 8 bits, y es la versión que ejecuta la aplicación de dictado SpillQuill en Mac, iPhone e iPad. El repositorio ocupa 0,9 GB y los pesos del estilo en precisión completa se distribuyen también en safetensors para PyTorch. Soporta inglés y francés, y se publica bajo licencia CC-BY-4.0.

Su relevancia actual es doble: por un lado demuestra que un ajuste fino acotado (solo decodificador y proyección, sin tocar el codificador) puede añadir control de estilo de escritura a un ASR sin degradación medible de error de palabra; por otro, ofrece un caso real de despliegue de ASR en dispositivo con Core ML y cuantización a 8 bits por canal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR de tipo TDT (Token-and-Duration Transducer) basado en nvidia/parakeet-tdt-0.6b-v3, vía moondream/parakeet-ultra; codificador congelado y decodificador/joint ajustados |
| Parametros totales | No disponible de forma explícita; el modelo base es parakeet-tdt-0.6b-v3 (0,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Codificador en 8 bits por canal (Core ML); pesos de estilos en precisión completa (safetensors, float32) |
| Idiomas soportados | Inglés y francés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML (.mlmodelc) y safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura TDT (Token-and-Duration Transducer) de la familia NeMo Parakeet. El repositorio desglosa los componentes: preprocesadores de 15 y 30 (Preprocessor_15.mlmodelc, Preprocessor_30.mlmodelc), un codificador (Encoder.mlmodelc, 590 MB), un decodificador (Decoder.mlmodelc) y el módulo de decisión conjunta (JointDecisionv3.mlmodelc), junto con el vocabulario parakeet_v3_vocab.json. Hay dos variantes adicionales de decodificador y joint, en coreml/casual/ y coreml/formal/, de 36 MB cada una.

El entrenamiento solo afectó a las partes que generan texto: encoder_projector, el decodificador y el joint. El codificador no se modificó. Los datos provienen de espnet/yodas-granary (inglés y francés): se conservaron las grabaciones en las que Parakeet Ultra coincide con la transcripción publicada y se reescribieron los textos a cada estilo mediante reglas simples, usadas únicamente para preparar el entrenamiento. Los scripts, textos y el generador de grabaciones de prueba están en training/. No se documenta en la información disponible el uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en inglés y francés, con salida en tres estilos de escritura: Standard, Casual y Formal.
- El estilo Casual omite el punto final en frases cortas únicas y ciertas comas (por ejemplo, tras «yeah»), conservando el signo de interrogación y la puntuación en textos largos.
- El estilo Formal expande contracciones («do not» por «don't», «going to» por «gonna») y restituye el «ne» francés; no reformula ni cambia el registro más allá de esas formas.
- El control de estilo lo realiza el propio modelo, sin edición posterior del texto.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades especiales adicionales.

## Casos de uso

- Dictado en dispositivo para aplicaciones de notas: el modelo corre en Core ML dentro de SpillQuill en Mac, iPhone y iPad, y permite transcribir dictado sin conexión gracias a un repositorio de 0,9 GB con codificador a 8 bits.
- Mensajería instantánea por voz: con el estilo Casual, el usuario dicta y obtiene mensajes cortos sin punto final y con menos comas, adecuados para chats de texto.
- Redacción de correos y documentos formales por voz: con el estilo Formal se expanden contracciones y formas coloquiales en inglés y se restituye el «ne» en francés, lo que reduce la edición posterior en textos profesionales.
- Transcripción de reuniones y notas largas: el estilo Standard (Parakeet Ultra sin modificaciones) mantiene la puntuación completa y resulta adecuado para actas y textos extensos en inglés y francés.
- Subtitulado y transcripción de contenido en inglés y francés: sobre las 647 grabaciones de lectura de FLEURS en inglés el error de palabra medido es del 4,80 % (precisión completa) y 4,82 % (8 bits), y en francés 4,59 % y 4,58 % respectivamente.
- Integración en pipelines de Python con PyTorch: los pesos de los estilos (casual.safetensors y formal.safetensors, 73 MB cada uno) se cargan sobre Parakeet Ultra con Transformers 5.27.1 y librosa a 16 kHz, lo que permite transcribir audio por lotes en servidor.

## Benchmarks y rendimiento

Tasa de errores de palabra (WER) medida en SpillQuill en un Mac con M6. Los valores se presentan tal como aparecen en la información disponible; la tabla de estilos Casual y Formal sobre FLEURS aparece truncada en la model card.

| Conjunto | Precisión | WER |
|---|---|---|
| 100 grabaciones propias, inglés y francés | Precisión completa | 4,2 % |
| 100 grabaciones propias, inglés y francés | 8 bits | 4,2 % |
| 44 grabaciones largas, inglés | Precisión completa | 3,49 % |
| 44 grabaciones largas, inglés | 8 bits | 3,48 % |
| 44 grabaciones largas, francés | Precisión completa | 4,88 % |
| 44 grabaciones largas, francés | 8 bits | 4,92 % |
| FLEURS, 647 grabaciones, inglés | Precisión completa | 4,80 % |
| FLEURS, 647 grabaciones, inglés | 8 bits | 4,82 % |
| FLEURS, 676 grabaciones, francés | Precisión completa | 4,59 % |
| FLEURS, 676 grabaciones, francés | 8 bits | 4,58 % |
| FLEURS, inglés, motor Core ML en Mac | Core ML | 4,95 % |
| FLEURS, francés, motor Core ML en Mac | Core ML | 4,60 % |
| 100 grabaciones propias, motor Core ML en Mac | Core ML | 4,1 % |

En las grabaciones largas, de unas 26.500 palabras, 83 difieren entre la versión en precisión completa y la de 8 bits. Las grabaciones propias se generaron con voces de ordenador; FLEURS contiene lecturas de personas reales y la prueba es reproducible con training/fleurs.py.

No se han publicado en la información disponible resultados comparativos de Casual y Formal frente a Standard sobre FLEURS más allá de la tabla truncada.

## Requisitos de hardware

- Tamaño del repositorio: 0,9 GB; codificador Core ML de 590 MB y decodificador/joint de 36 MB por estilo.
- VRAM/RAM estimada: no disponible de forma explícita; el paquete completo en 8 bits ocupa alrededor de 0,7 GB en los archivos principales, compatible con dispositivos de memoria limitada.
- Despliegue validado en Mac, iPhone e iPad mediante Core ML y el motor propio de SpillQuill (ParakeetCore).
- En PyTorch, los pesos de estilo en float32 ocupan 73 MB cada uno y requieren cargar además Parakeet Ultra completo; no se especifican requisitos de GPU.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato de despliegue | Licencia | Control de estilo |
|---|---|---|---|---|---|
| Parakeet Quill | Base de 0,6 B | Inglés, francés | Core ML y safetensors (PyTorch) | CC-BY-4.0 | Casual, Formal, Standard |
| moondream/parakeet-ultra (modelo base) | No disponible | No disponible | No disponible | No disponible | No |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | No disponible | PyTorch/NeMo | No disponible | No |

No se dispone en la información proporcionada de datos de rendimiento de los modelos comparables.

## Limitaciones y advertencias

- Los archivos Core ML están organizados para el motor propio de SpillQuill (ParakeetCore); otras aplicaciones que ejecuten Parakeet en Core ML podrían no aceptarlos.
- La versión de 8 bits es solo para Core ML; en Python debe usarse la carga de pesos en precisión completa sobre Parakeet Ultra.
- Los textos no son siempre idénticos entre precisión completa y 8 bits: difieren 83 palabras de unas 26.500 en las grabaciones largas.
- El estilo Formal no reformula ni hace más amable el texto; solo expande contracciones y formas coloquiales y restituye el «ne» francés.
- El estilo Casual omite el punto final solo en frases cortas únicas y ciertas comas; la puntuación en textos largos se conserva.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo de ASR, conviene validar transcripciones en entornos ruidosos.
- Las grabaciones propias de evaluación se generaron con voces sintéticas; FLEURS usa locución humana. Parte de las pruebas se empleó para elegir entre versiones, por lo que cabe esperar resultados algo peores en habla distinta.
- No se documentan limitaciones de longitud de contexto.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige indicar la autoría y la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/joanfabregat/parakeet-quill
- Aplicación SpillQuill: https://github.com/joanfabregat/spillquill
- Motor ParakeetCore: https://github.com/joanfabregat/spillquill/tree/main/ParakeetCore
- Modelo base moondream/parakeet-ultra: https://huggingface.co/moondream/parakeet-ultra
- Dataset espnet/yodas-granary: https://huggingface.co/datasets/espnet/yodas-granary
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
