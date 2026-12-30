# joanfabregat/parakeet-quill

## Resumen

Parakeet Quill es un modelo de reconocimiento automático del habla (ASR) desarrollado por joanfabregat, derivado mediante ajuste fino (finetune) de `moondream/parakeet-ultra`, que a su vez se apoya en la arquitectura TDT (Token-and-Duration Transducer) de `nvidia/parakeet-tdt-0.6b-v3`. El modelo no solo transcribe audio: aplica de forma nativa un estilo de escritura (Standard, Casual o Formal) directamente sobre la salida, sin postprocesado externo. Fue creado para SpillQuill, una aplicación de dictado para macOS, iPhone y iPad, cuyo código es abierto.

El paso a Casual omite puntuación menor (el punto final en frases cortas, comas tras "yeah"), mientras que Formal expande contracciones y formas coloquiales ("gonna" → "going to", "don't" → "do not") y restaura el "ne" francés en negaciones. Es relevante porque demuestra cómo un ajuste fino sobre un encoder congelado puede alterar el estilo de la salida de un ASR sin degradar la precisión: el encoder 8-bit del modelo mantiene 4,2 % de errores de palabra en las pruebas propias del autor, idéntico a la versión en precisión completa.

El repo ocupa 1,0 GB y contiene pesos Core ML (encoder 8-bit de 590 MB, decodificadores de 36 MB por estilo), pesos safetensors en precisión completa (73 MB por estilo) y scripts de entrenamiento (8 MB). Soporta inglés y francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), encoder congelado de Parakeet Ultra + decoder y joint ajustados |
| Parametros totales | No disponible (base: `moondream/parakeet-ultra`, derivada de `nvidia/parakeet-tdt-0.6b-v3`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio; se mencionan grabaciones "largas" sin cifra exacta) |
| Tipos de cuantizacion | 8-bit por canal (encoder, solo Core ML) y precisión completa (float32 en PyTorch) |
| Idiomas soportados | Ingles y frances (en, fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML (`*.mlmodelc`) y safetensors (`casual.safetensors`, `formal.safetensors`) |

## Arquitectura y entrenamiento

El modelo se basa en Parakeet TDT: un encoder de audio seguido de componetes de decodificación (decoder y joint) que producen tokens de texto y duraciones. En este ajuste fino solo se entrenaron `encoder_projector` (la capa posterior al encoder), el decoder y el joint; el encoder de Parakeet Ultra no se modificó. Los estilos Standard, Casual y Formal comparten el mismo encoder y difieren únicamente en los pesos del decoder y del joint.

Los datos de entrenamiento provienen de `espnet/yodas-granary` (inglés y francés). El autor filtró las grabaciones donde Parakeet Ultra coincidía con la transcripción publicada y reescribió los textos en cada estilo mediante reglas sencillas; esas reglas solo se usaron para preparar el corpus, no en inferencia. La variante Formal es el promedio de dos versiones entrenadas, la segunda de las cuales vio unas 24.600 grabaciones adicionales de habla informal para aprender a restaurar el "ne" francés. No se indica uso de RLHF ni DPO. Los scripts, textos y el generador de grabaciones de prueba están en la carpeta `training/`.

## Capacidades

- Reconocimiento automático del habla en inglés y francés con transcripción de audio a texto.
- Estilo de escritura nativo seleccionable: Standard (transcripción estándar), Casual (puntuación reducida en mensajes cortos) y Formal (expansión de contracciones y formas coloquiales; restauración del "ne" francés).
- Aplicación automática de puntuación y mayúsculas, con `?` conservado en preguntas y puntuación completa en textos largos.
- Ejecución en dispositivos Apple (Mac, iPhone, iPad) mediante Core ML.
- Inferencia en PyTorch con Transformers (probado con Transformers 5.27.1) cargando pesos safetensors sobre Parakeet Ultra.
- No se documentan tool calling, agentes, visión, audio distinto de ASR ni modo de razonamiento.

## Casos de uso

- Dictado en aplicaciones de escritura: integrar el modelo en una app de notas o correo para transcribir voz y entregar directamente el estilo (Casual para mensajes rápidos, Formal para correos), evitando postprocesado de texto.
- Atención al cliente por voz: transcribir grabaciones con puntuación correcta y estilo formal para actas o resúmenes, manteniendo la fidelidad de la cita.
- Mensajería instantánea dictada: usar Casual para mensajes de chat donde se omite puntuación innecesaria, recreando el modo natural de escribir en mensajería.
- Accesibilidad y productividad: sustituir el teclado por dictado en Mac, iPhone o iPad aprovechando Core ML y la ejecución local en Apple Silicon.
- Transcripción de reuniones en inglés y francés: procesar grabaciones largas (el autor reporta 3,49 % y 4,88 % de errores de palabra en inglés y francés, respectivamente) con estilo Standard o Formal.
- Investigación y evaluación en ASR: usar los scripts de `training/fleurs.py` para reproducir la evaluación sobre FLEURS y medir el impacto de la cuantización o del estilo aplicado.

## Benchmarks y rendimiento

Los datos disponibles miden errores de palabra (word error rate) de la comparación entre precisión completa y encoder 8-bit:

| Conjunto de prueba | Precisión completa | 8-bit |
|---|---:|---:|
| 100 grabaciones propias (en + fr, con ruido parcial) | 4,2 % | 4,2 % |
| 44 grabaciones largas en inglés | 3,49 % | 3,48 % |
| 44 grabaciones largas en francés | 4,88 % | 4,92 % |
| FLEURS inglés (647 grabaciones) | 4,80 % | 4,82 % |
| FLEURS francés (676 grabaciones) | 4,59 % | 4,58 % |

Medido también con el motor de SpillQuill sobre Core ML en un Mac M6: 4,95 % de errores en FLEURS inglés, 4,60 % en FLEURS francés y 4,1 % en las 100 grabaciones propias. No se publican comparativas de estilo Casual/Formal frente a Standard con cifras de error; solo se indica que la salida difiere ligeramente entre estilos y que las grabaciones propias son voces sintéticas.

## Requisitos de hardware

- VRAM estimada: no disponible con cifra explícita. Los pesos ocupan 590 MB (encoder 8-bit en Core ML), 36 MB por decodificador Core ML y 73 MB por safetensors de estilo en precisión completa.
- GPU recomendadas: Apple Silicon (Mac, iPhone, iPad con Core ML); GPUs convencionales no documentadas.
- Cabe en GPU de consumo: no hay información; en Apple Silicon la inferencia es local y cabe en los modelos de bajo consumo según el autor (ifone y iPad lo ejecutan).
- Opciones de despliegue: motor de SpillQuill (`ParakeetCore`), Core ML; en Python, `transformers` (AutoModelForTDT) con PyTorch GPU o CPU.
- Latencia y throughput: no disponibles; solo se indica la tasa de errores, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|---|
| Parakeet Quill | No disponible (derivado de 0,6B) | No disponible | en, fr | CC-BY-4.0 | Hugging Face + app SpillQuill | Estilos de escritura nativos; Core ML y safetensors |
| Parakeet Ultra (`moondream/parakeet-ultra`) | No disponible | No disponible | en, fr | No disponible | Hugging Face | Modelo base; equivalente al estilo Standard |
| Parakeet TDT 0.6B v3 (`nvidia/...`) | 0,6B | No disponible | No disponible en la ficha | No disponible | Hugging Face | Origen de la arquitectura TDT; sin estilos de escritura |
| Whisper (familia OpenAI) | No disponible | No disponible | Multilingüe | No disponible | Múltiple | No comparado en la información disponible |

Los datos de comparación con alternativas son limitados: no hay cifras de benchmark de Whisper u otros ASR en la información proporcionada.

## Limitaciones y advertencias

- Los pesos Core ML están diseñados para el motor propio de SpillQuill; otras herramientas que ejecuten Parakeet en Core ML pueden no aceptar estos archivos.
- Las grabaciones propias del autor están leídas por voces sintéticas; solo FLEURS usa habla humana real.
- El conjunto de prueba se usó para elegir entre varias versiones entrenadas, por lo que cabe esperar resultados ligeramente peores en habla no vista.
- Solo se soportan inglés y francés; no hay evidencia para otros idiomas.
- No se documenta el tamaño del encoder ni la ventana de contexto en tokens ni segundos.
- Riesgo de alucinación y sesgos no evaluados en la ficha; no hay análisis de sesgo ni límites de uso específicos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene verificar los términos del modelo base `moondream/parakeet-ultra` y de `nvidia/parakeet-tdt-0.6b-v3` antes de producción.
- La variante Formal se promedió a partir de dos entrenamientos y la segunda usó datos no publicados en `training/`, lo que reduce la reproducibilidad exacta del estilo Formal.
- El ajuste no aplica reescritura semántica: Formal solo expande formas y restaura el "ne" francés, no cambia el tono ni reescribe frases.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/joanfabregat/parakeet-quill)
- [Modelo base Parakeet Ultra](https://huggingface.co/moondream/parakeet-ultra)
- [Parakeet TDT 0.6B v3 (NVIDIA)](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
- [Dataset YODAS-Granary](https://huggingface.co/datasets/espnet/yodas-granary)
- [Dataset FLEURS](https://huggingface.co/datasets/google/fleurs)
- [Repositorio SpillQuill en GitHub](https://github.com/joanfabregat/spillquill)
- [Motor ParakeetCore de SpillQuill](https://github.com/joanfabregat/spillquill/tree/main/ParakeetCore)
- [Web de SpillQuill](https://spillquill.joanfabregat.com/)
