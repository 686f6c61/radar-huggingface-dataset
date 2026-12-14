# jssaluja/sravaani-sggs-kirtan-kl-stems-8067-epochs-8-test-677-heads-base-first-v2

## Resumen

SraVaani SGG Kirtan KL Stems es un modelo de reconocimiento automatico del habla (ASR) especializado en kirtan, la tradicion devotional cantada del sijismo, y en paath, la recitacion hablada de las escrituras sikhs (Guru Granth Sahib). Lo desarrolla el usuario jssaluja y se distribuye en Hugging Face como un fine-tune del modelo base `sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first`, del mismo autor. El modelo resuelve un problema concreto: transcribir canto devotional con instrumentacion de fondo, un escenario donde los ASR genericos fallan por la mezcla de musica, reverb y melodia.

La arquitectura es un FastConformer con cabecera CTC y cabeceras auxiliares, con 433.489.503 parametros entrenables. La innovacion principal es el uso de destilacion por divergencia KL a nivel de frame desde un profesor congelado sobre voces limpiadas con BS-RoFormer, combinada con CTC supervisado sobre kirtan con instrumentos remezclados, replay de paath hablado limpio y replay de musica pura. El resultado es un modelo que mantiene una tasa de error muy baja en habla limpia (WER 1,40 % en validacion de paath) mientras reduce falsos positivos en musica instrumental a cero.

Es relevante para la comunidad que trabaja en preservacion digital de patrimonio inmaterial, transcripcion de archivos de kirtan y sistemas de subtitulado para contenido religioso en punyabi. El checkpoint publicado corresponde a la epoca 1 de un entrenamiento de 8 epocas, con un WER de 24,69 % en el conjunto de test de kirtan no visto (677 clips) y un nCER de 11,81 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabecera CTC y cabeceras auxiliares (base_head, first_head) |
| Parametros totales | 433.489.503 parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de inferencia no documentada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pa (punyabi) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final/model.pt`); exportacion a ONNX y Core ML mencionada; artefacto `final/gurbani_512.model` |
| Tamano del repositorio | 7,0 GB |
| Modelo base | jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first |
| Tarea | automatic-speech-recognition |
| Etiquetas | gurbani, kirtan, sravaani, fastconformer, ctc, knowledge-distillation |

## Arquitectura y entrenamiento

El modelo parte de un FastConformer, la variante convolucional-aumentada del Conformer de NVIDIA que combina bloques de atencion con convoluciones profundas para capturar dependencias locales en el espectrograma. Sobre el encoder se situa una cabecera CTC principal y dos cabeceras auxiliares (base_head y first_head) que actuan como supervisiones intermedias. El entrenamiento utiliza destilacion por divergencia KL a nivel de frame desde un profesor congelado, aplicada sobre voces aisladas con BS-RoFormer, mas perdida CTC estandar sobre el audio original con instrumentos remezclados.

La composicion del dataset de entrenamiento es especifica: 2.067 stems de kirtan core y 6.000 clips de Sukhpal no-raag, con lotes balanceados 50/50 y ganancia instrumental `g` muestreada entre 0,0 y 1,8 para forzar robustez frente a distintos niveles de musica. Se anade un 25 % de replay de paath hablado limpio (3.000 clips, excluyendo paath cantado o instrumental) y un 2,5 % de replay de musica pura (379 clips) para ensenar al modelo a no alucinar texto sobre audio musical. Los pesos de perdida son `kl=1`, `ctc=1`, `enc=0.1`, `aux={'base_head': 0.3, 'first_head': 0.3}`. El optimizador es AdamW con `lr=1e-05`, calentamiento lineal del 10 % y decaimiento coseno, 8 epocas de 500 pasos cada una y batch de 8.

La innovacion tecnica destacable es la separacion de fuentes con BS-RoFormer para generar voces limpias de referencia que alimentan la destilacion KL, mientras la perdida CTC se calcula sobre la mezcla original. Esto permite al modelo aprender a transcribir canto con acompanamiento instrumental sin necesidad de separar fuentes en tiempo de inferencia. El checkpoint publicado corresponde a la epoca 1, no a la epoca final, lo que sugiere que el autor selecciono el mejor checkpoint por metricas de validacion en lugar de por numero de epocas.

## Capacidades

- Reconocimiento automatico del habla en punyabi (pa) sobre canto devotional (kirtan) con instrumentacion de fondo.
- Transcripcion de paath hablado limpio con WER de 1,40 % y nCER de 0,24 % en validacion.
- Robustez frente a niveles variables de musica: entrenado con ganancia instrumental entre 0,0 y 1,8.
- Rechazo de audio puramente musical: 0 falsos positivos en 179 clips de musica instrumental pura del conjunto held-out.
- Salida CTC a nivel de caracter o subpalabra, con cabeceras auxiliares que pueden aprovecharse para post-procesado o rescoring.
- Exportacion a ONNX y Core ML para despliegue en entornos sin PyTorch.
- No soporta tool calling, function calling, agentes, vision ni audio multimodal: es un modelo puramente ASR.
- Capacidad multilingue limitada al punyabi; no se documentan otros idiomas.

## Casos de uso

- Transcripcion de archivos de kirtan historicos: el modelo esta entrenado especificamente sobre kirtan con instrumentacion, por lo que puede procesar grabaciones de templos y archivos devocionales donde los ASR genericos fallan por la mezcla de musica y reverb.
- Subtitulado de retransmisiones de gurdwara: con WER de 24,69 % en kirtan no visto, es util para generar subtitulos preliminares que un revisor humano corrija, reduciendo el coste de transcripcion manual en directo.
- Indexacion y busqueda de contenido devocional: transcribir grandes volumenes de audio para construir indices buscables sobre gurbani cantado, permitiendo localizar versos o shabads concretos dentro de un archivo.
- Preservacion digital de patrimonio inmaterial: generar transcripciones de referencia para archivos de kirtan de valor historico, con la ventaja de que el modelo no alucina texto sobre pasajes puramente instrumentales (0/179 falsos positivos).
- Transcripcion de paath hablado: con WER de 1,40 % en validacion de paath limpio, es adecuado para digitalizar recitaciones habladas de las escrituras con alta fidelidad.
- Preprocesado para sistemas de traduccion o analisis: las transcripciones en punyabi pueden alimentar pipelines posteriores de traduccion, analisis de sentimiento o alineacion con texto canonico.
- Despliegue en dispositivos Apple: la exportacion a Core ML permite integrar el modelo en aplicaciones iOS o macOS para transcripcion local sin conexion.

## Benchmarks y rendimiento

| Metrica | Conjunto | Resultado |
|---|---|---|
| WER | Kirtan test no visto (677 clips) | 24,69 % |
| CER | Kirtan test no visto (677 clips) | 12,53 % |
| nCER | Kirtan test no visto (677 clips) | 11,81 % |
| WER | Paath hablado val (limpio) | 1,40 % |
| CER | Paath hablado val (limpio) | 0,38 % |
| nCER | Paath hablado val (limpio) | 0,24 % |
| Falsos positivos en musica pura | Held-out (179 clips) | 0/179 (0,0 %) |
| Train loss | Epoca 1 | 0,1656 |

No se han publicado resultados comparativos con otros modelos ASR en la informacion disponible. El historial de epocas solo incluye la epoca 1, por lo que no es posible evaluar la progresion del entrenamiento ni confirmar si checkpoints posteriores mejoran estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: con 433 millones de parametros, en precision FP32 el modelo ocupa aproximadamente 1,7 GB de pesos; en FP16 alrededor de 0,9 GB. La VRAM total depende del tamano de lote y de la longitud de audio procesada, pero deberia mantenerse por debajo de 4-6 GB en configuraciones tipicas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16. Una RTX 3060, RTX 4060 o superior es suficiente. Para procesamiento por lotes de archivos largos, se recomienda RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: PyTorch nativo con `final/model.pt`; exportacion a ONNX mediante `export_sravaani_onnx.py`; exportacion a Core ML para Apple Silicon; el artefacto `final/gurbani_512.model` sugiere compatibilidad con el formato de decodificacion de NVIDIA NeMo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un FastConformer de 433M, se espera un throughput alto en GPU moderna, pero no se documentan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SraVaani SGG Kirtan KL Stems (este) | 433.489.503 | no disponible | pa | no disponible | Hugging Face, 0 descargas |
| Modelo base: sravaani-sggs-ncer-train-211891 | no disponible | no disponible | pa | no disponible | Hugging Face |
| Whisper large-v3 (OpenAI) | 1.550 millones | 30 s por ventana | multilingue (incluye pa) | MIT | Ampliamente disponible |
| NVIDIA FastConformer-CTC (NeMo) | variable por tamano | variable | multilingue | Apache 2.0 (tipicamente) | NGC / NeMo |

La comparacion con Whisper large-v3 es la mas relevante: Whisper es un ASR generico multilingue con 1.550 millones de parametros, mientras que este modelo es 3,6 veces mas pequeno y esta especializado en kirtan y paath en punyabi. No se dispone de datos de WER de Whisper sobre el mismo conjunto de test para comparar directamente. Frente al modelo base del que parte, este fine-tune anade robustez a instrumentacion y reduce falsos positivos en musica, segun la model card. No se conocen otros modelos ASR publicos especializados en gurbani o kirtan en la informacion disponible.

## Limitaciones y advertencias

- El checkpoint publicado corresponde a la epoca 1 de 8; no se documenta si existen checkpoints posteriores con mejores metricas ni por que se selecciono este.
- WER de 24,69 % en kirtan no visto: es un resultado util para subtitulado asistido pero insuficiente para transcripcion automatica sin revision humana en produccion.
- El modelo solo soporta punyabi (pa); no se documenta capacidad multilingue ni code-switching.
- Riesgo de alucinacion en pasajes musicales no cubiertos por el entrenamiento: aunque se reportan 0 falsos positivos en 179 clips de musica pura, el conjunto es pequeno y no garantiza ausencia de alucinaciones en otros tipos de musica o instrumentacion.
- Sesgos potenciales hacia el estilo de recitacion y canto presente en el corpus de entrenamiento (Sukhpal y kirtan core); podria degradarse con otras tradiciones de kirtan, voces femeninas o estilos regionales no representados.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible contactar con el autor antes de desplegarlo en produccion.
- El modelo base del que deriva tambien tiene licencia no disponible, lo que anade incertidumbre sobre la cadena de derechos.
- No se documentan tipos de cuantizacion soportados ni el proceso de exportacion a GGUF; el despliegue en llama.cpp u Ollama no esta soportado al ser un modelo de audio, no de texto.
- El repositorio ocupa 7,0 GB, lo que sugiere que incluye multiples artefactos (checkpoints, exportaciones ONNX, Core ML) ademas de los pesos principales; conviene revisar el contenido antes de descargarlo completo.
- Sin descargas ni likes en Hugging Face en la fecha de creacion: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-kirtan-kl-stems-8067-epochs-8-test-677-heads-base-first-v2
- Modelo base: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first
- Perfil del autor: https://huggingface.co/jssaluja
