# cyttic/optionb-crnn-lc-hhdonly-aug-n100-o43-s43

## Resumen

`cyttic/optionb-crnn-lc-hhdonly-aug-n100-o43-s43` es un modelo de reconocimiento de texto manuscrito en linea (HTR) desarrollado por el usuario `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con entrenamiento CTC, diseñada para transcribir lineas de escritura manuscrita a partir de senales de trazos. El modelo se ha entrenado especificamente sobre una division experimental del conjunto de datos HHD (`cyttic/hhd-optionb-split`) con una curva de aprendizaje controlada de solo 100 lineas de entrenamiento pertenecientes a 5 escritores.

Arquitectonicamente combina 5 bloques convolucionales con una red BiLSTM de 3 capas, siguiendo un esquema de estilo PyLaia, y cuenta con 5.329.926 parametros totales en formato safetensors. Su interes no radica en el rendimiento absoluto (CER de 0.3413 y WER de 0.9299 en el conjunto de test de 955 lineas), sino en su valor como punto de referencia experimental para estudiar como escala un modelo desde muy pocos datos de entrenamiento, con data augmentation activa y sin fase de refinamiento posterior.

El modelo se publica bajo licencia MIT y esta pensado para investigacion sobre HTR, analisis de curvas de aprendizaje y validacion de estrategias de augmentation en escenarios de pocos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de transcripcion de lineas, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN para reconocimiento de secuencias con decodificacion CTC (Connectionist Temporal Classification). La parte convolucional esta compuesta por 5 bloques que extraen caracteristicas espaciales de la imagen de la linea de escritura, seguidos por una BiLSTM de 3 capas que modela la dependencia temporal de la secuencia. La decodificacion se realiza en modo greedy sobre la salida CTC, con entrada preprocesada mediante contrast stretching.

El entrenamiento se ha realizado desde cero (from scratch) sobre la division Option-B del dataset HHD, correspondiente a la ejecucion `lc_hhdonly_n100_o43_s43` con semilla 43. El conjunto de entrenamiento se limita a 100 lineas procedentes de 5 escritores, seleccionados mediante subconjuntos anidados de escritores con `SUBSET_SEED 43`. La mejor epoca ha sido la 40, evaluada sobre el 20% fijo de escritores reservados para desarrollo, sin fase 2 de entrenamiento. Se ha aplicado data augmentation en tiempo de entrenamiento segun el esquema `exp42_pinkas/pinkas_augment.py`.

## Capacidades

- Reconocimiento de escritura manuscrita en linea: transcripcion de lineas a texto mediante CRNN + CTC.
- Decodificacion greedy de secuencias de caracteres.
- Preprocesamiento de entrada mediante contrast stretching.
- Entrenamiento con data augmentation aplicada durante la fase de entrenamiento.
- Capacidad multilingue: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision generativa, audio o thinking mode: no disponibles.

## Casos de uso

- Investigacion sobre curvas de aprendizaje en HTR: el modelo sirve como punto de referencia con solo 100 lineas y 5 escritores para estudiar el efecto del tamano de muestra en el CER y el WER.
- Validacion de estrategias de data augmentation: al entrenar con `pinkas_augment.py`, permite comparar el impacto de la augmentacion frente a entrenamientos sin ella.
- Analisis de divisiones por escritor: su uso de subconjuntos anidados de escritores (SUBSET_SEED 43) facilita estudiar la generalizacion a escritores no vistos.
- Reproducibilidad experimental: las semillas fijas (43 y 40 de mejor epoca) permiten reproducir el experimento y comparar con otras configuraciones de la misma serie `lc_hhdonly_*`.
- Formacion y docencia en HTR: al estar bajo licencia MIT y pesar poco (5.3M de parametros, 0.0 GB en el repo), es adecuado como ejemplo didactico de pipeline PyLaia-style completo (CRNN, CTC, augmentation, evaluation).
- Generacion de transcripciones preliminares para HHD: en tareas de transcripcion donde el error es tolerable (CER ~0.34), puede servir como pre-relleno o borrador que luego se revisa manualmente.

## Benchmarks y rendimiento

| Conjunto | Lineas | Metrica | Valor |
|---|---|---|---|
| Test (greedy, contrast-stretched) | 955 | CER | 0.3413 |
| Test (greedy, contrast-stretched) | 955 | WER | 0.9299 |
| Dev (20% escritores, mejor epoca 40) | No disponible | Args | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque este modelo no es un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida dado el tamano de 5.329.926 parametros (del orden de decenas de MB en precision completa, menos en cuantizacion); no se proporciona cifra oficial.
- GPU recomendadas: no disponible en la informacion; por tamano cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, practicamente cualquiera, dado el bajo numero de parametros.
- Opciones de despliegue: no disponible en la informacion. El formato safetensors exige un runtime compatible con PyTorch; no hay pesos GGUF publicados en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n100-o43-s43 | CRNN CTC (5 conv + 3 BiLSTM) | 5.329.926 | No disponible | MIT | Hugging Face, 0 descargas, 0 likes |
| Otros modelos de la serie lc_hhdonly_* d | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos HTR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables documentados en la informacion proporcionada; los resultados de la serie `lc_hhdonly` con otros valores de n, o y s son las alternativas naturales, pero no se han detallado en las fuentes consultadas.

## Limitaciones y advertencias

- Rendimiento bajo en absoluto: CER 0.3413 y WER 0.9299 sobre 955 lineas de test; en muchos caracteres y palabras fallaria, por lo que no es apto para transcripcion sin post-edicion.
- Entrenado con solo 100 lineas y 5 escritores: la generalizacion a escritores nuevos fuera de ese subconjunto es muy limitada.
- Sin idiomaj especificado: no se puede asumir cobertura multilingue ni un alfabeto concreto.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni generacion libre; es exclusivamente un modelo de transcripcion de lineas.
- Datos de cuantizacion y despliegue no disponibles: no se garantiza compatibilidad con runtimes especificos sin conversion previa desde safetensors.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero puede producir transcripciones plausibles incorrectas en caracteres confundibles.
- Uso comercial: la licencia MIT lo permite, si bien su calidad actual limita su aplicacion en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en comunidad ni de soporte mantenido.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-o43-s43
- Dataset de la division: cyttic/hhd-optionb-split (referenciado en la model card, sin URL explicita)
- Script de augmentation: exp42_pinkas/pinkas_augment.py (referenciado en la model card, sin URL explicita)
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
