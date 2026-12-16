# jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first

## Resumen

SraVaani SGGS NCER es un modelo de reconocimiento automático del habla (ASR) especializado en la recitación de Gurbani (escrituras sij) en panyabí. Se trata de un fine-tuning con cabeza CTC del encoder FastConformer preentrenado SraVaani-1.0 de ARTPARK-IISc, al que se le ha añadido un vocabulario SentencePiece (BPE) de 512 piezas específico para Gurbani y una nueva cabeza CTC. El modelo fue entrenado sobre un corpus privado de audio de Gurbani en panyabí y publicado por el usuario jssaluja en Hugging Face.

El modelo resuelve un problema muy concreto: la transcripción precisa de textos religiosos sijs, donde el vocabulario estándar de ASR falla por la presencia de términos arcaicos, nombres propios y formas ortográficas particulares. La versión publicada es el promedio de los checkpoints de las épocas 17 a 21, decodificada con CTC greedy, lo que reduce la varianza respecto a un único checkpoint.

Con un WER global de 0,1303 sobre 2.246 clips de evaluación (0,1213 en Paath y 0,1839 en Kirtan), el modelo resulta relevante para proyectos de digitalización, accesibilidad y análisis de grabaciones litúrgicas en panyabí, un dominio con muy pocos recursos ASR públicos de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) con cabeza CTC; librería NeMo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | panyabí (código `pan`) |
| Licencia | no disponible |
| Formato de pesos | NeMo (`.nemo`); repositorio de 116,2 GB |
| Modelo base | ARTPARK-IISc/SraVaani-1.0 |
| Vocabulario | SentencePiece BPE de 512 piezas (Gurbani) |
| Cabezas adicionales | cabezas extra de letras (base y primera letra) |
| Decodificacion | CTC greedy |
| Checkpoint publicado | media de épocas 17, 18, 19, 20 y 21 |

## Arquitectura y entrenamiento

El modelo parte del encoder FastConformer de SraVaani-1.0 (ARTPARK-IISc), una arquitectura Conformer con downsampling agresivo pensada para ASR de alta eficiencia. Sobre ese encoder se ha sustituido el vocabulario original por uno nuevo de 512 piezas SentencePiece (BPE) orientado a Gurbani, y se ha entrenado una cabeza CTC nueva junto con el ajuste del encoder. El entrenamiento se realizó sobre un corpus privado de audio de Gurbani en panyabí durante 21 épocas, con evaluación por época sobre los splits Paath (recitación), Kirtan (canto) y Music (clips solo musicales, donde el modelo debería no emitir texto).

Además de la cabeza CTC principal, el modelo incorpora cabezas extra para letras base y primeras letras, cuyas CER se reportan por separado. La versión final promedia los pesos de las épocas 17 a 21 para estabilizar el rendimiento. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos o regularización más allá del promedio de checkpoints.

## Capacidades

- Reconocimiento automático del habla en panyabí, con especialización en recitación de Gurbani (Paath) y canto (Kirtan).
- Transcripción con vocabulario específico de Gurbani mediante SentencePiece BPE de 512 piezas.
- Decodificación CTC greedy, adecuada para inferencia de baja latencia.
- Cabezas auxiliares para letras base y primeras letras, útiles para tareas de normalización o corrección ortográfica.
- Detección implícita de clips musicales sin voz: en evaluación, solo 2 de 117 clips musicales generaron texto (1,71 %).
- No se declaran capacidades de traducción, diálogo, tool calling ni agentes; es un modelo puramente ASR.

## Casos de uso

- Digitalización de grabaciones litúrgicas: transcripción automática de recitaciones de Paath y Kirtan para archivos y bibliotecas digitales, aprovechando el WER de 0,1213 en Paath y 0,1839 en Kirtan.
- Accesibilidad para comunidades sij: generación de subtítulos en panyabí para vídeos de ceremonias y discursos religiosos, con la ventaja de un vocabulario adaptado a Gurbani.
- Indexación y búsqueda de audio: convertir horas de grabaciones en texto buscable para localizar versos o pasajes concretos mediante búsqueda por palabras clave.
- Análisis de contenido musical religioso: filtrar clips solo musicales (el modelo evita emitir texto en el 98,29 % de los clips de música evaluados) antes de pasar el audio a otros pipelines.
- Herramientas de estudio y educación: asistencia a estudiantes de Gurbani para verificar la pronunciación y la transcripción de pasajes recitados.
- Investigación en ASR de bajos recursos: punto de partida para fine-tuning en otras variedades de panyabí o en dominios religiosos similares, gracias a la base FastConformer y al vocabulario BPE de 512 piezas.
- Corrección ortográfica asistida: las cabezas extra de letras base y primeras letras permiten comparar la salida principal con la de las cabezas auxiliares para detectar errores sistemáticos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (fracciones; menor es mejor). El modelo final es la media de las épocas 17 a 21.

| Split | Clips | WER | CER | NCER | CCER | Clips de música con texto |
|---|---:|---:|---:|---:|---:|---:|
| Overall | 2246 | 0,1303 | 0,0418 | 0,0281 | 0,0480 | - |
| Paath | 1569 | 0,1213 | 0,0358 | 0,0198 | 0,0412 | - |
| Kirtan | 677 | 0,1839 | 0,0778 | 0,0772 | 0,0881 | - |
| Music | 117 | - | - | - | - | 2 (1,71 %) |

Cabezas extra de letras (CER frente a las mismas letras extraídas de la salida principal):

| Split | CER letras base | Mismas, desde salida principal | CER primeras letras | Mismas, desde salida principal |
|---|---:|---:|---:|---:|
| Overall | 0,0269 | 0,0281 | 0,0262 | 0,0268 |
| Paath | 0,0186 | 0,0198 | 0,0184 | 0,0192 |
| Kirtan | 0,0759 | 0,0772 | 0,0726 | 0,0719 |

Evolución por época (Overall, WER / CER): época 1: 0,5444 / 0,1969; época 5: 0,2539 / 0,0780; época 10: 0,1908 / 0,0595; época 15: 0,1651 / 0,0531; época 17: 0,1423 / 0,0455; época 20: 0,1310 / 0,0421; época 21: 0,1325 / 0,0427. El mejor checkpoint individual en Overall es la época 20; el promedio de 17-21 queda en 0,1303.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 116,2 GB, lo que sugiere que incluye múltiples checkpoints o artefactos de entrenamiento; el tamaño del checkpoint individual no se detalla.
- GPU recomendadas: no disponible. Al ser un FastConformer con NeMo, se espera que pueda ejecutarse en GPUs NVIDIA con CUDA, pero no hay datos concretos en la ficha.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño real del checkpoint, que no se especifica.
- Opciones de despliegue: NeMo (librería declarada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR NeMo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base ARTPARK-IISc/SraVaani-1.0 es el único pariente directo citado, pero no se incluyen sus métricas para comparar. Cualquier comparación con otros ASR en panyabí (por ejemplo, modelos de Whisper o MMS) requeriría datos que no están en la ficha.

| Modelo | Parametros | Contexto | WER (Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SraVaani SGGS NCER (este) | no disponible | no disponible | 0,1303 | no disponible | Hugging Face |
| ARTPARK-IISc/SraVaani-1.0 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros ASR en panyabí | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- Entrenado sobre un corpus privado de Gurbani: el dominio es muy estrecho y el rendimiento fuera de ese dominio (panyabí conversacional, otros acentos, ruido ambiental) no está evaluado.
- WER sensiblemente peor en Kirtan (0,1839) que en Paath (0,1213), probablemente por la música de fondo y el canto; no se recomienda para transcripción musical sin revisión humana.
- Riesgo de alucinación en clips solo musicales: aunque bajo (2 de 117 clips), el modelo puede emitir texto donde no hay voz.
- Vocabulario BPE de 512 piezas: limitado para panyabí general; puede producir errores ortográficos fuera de Gurbani.
- Sin datos de sesgos, robustez ante acentos o comportamiento con audio de baja calidad.
- El repositorio de 116,2 GB y la falta de detalles sobre cuantización dificultan estimar requisitos de despliegue.
- No se declaran mecanismos de puntuación ni de detección de hablantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first
- Modelo base: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Librería NeMo (NVIDIA): no se incluye enlace en la información proporcionada.
- Paper, blog o demo: no disponibles en la información proporcionada.
