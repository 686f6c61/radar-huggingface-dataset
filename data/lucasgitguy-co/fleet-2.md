# Lucasgitguy-co/Fleet-2

## Resumen

Fleet-2 es un modelo de reconocimiento automatico del habla (ASR) de muy pequeno tamano (30 MB) desarrollado por Lucasgitguy-co, pensado para inferencia en dispositivo (on-device). Se basa en la arquitectura Cactus Whistle y es un ajuste fino del modelo previo Fleet-1, del que hereda su adaptador LoRA y las filas de vocabulario coreano. Cubre ocho idiomas: ingles, aleman, frances, espanol, italiano, neerlandes, polaco y coreano.

La innovacion principal frente a Fleet-1 es la incorporacion de destilacion a nivel de secuencia desde openai/whisper-large-v3-turbo: Whisper transcribio audio nuevo (VoxPopuli para las siete lenguas europeas y Zeroth-Korean para el coreano) y Fleet-2 aprendio de esas transcripciones. Como Whisper y Whistle usan tokenizadores distintos, no se igualaron logits, solo el texto de salida. El entrenamiento se realizo con cuantizacion consciente (W4/A8) en CPU de un Apple M4.

El modelo es relevante para escenarios de ASR embebido y de baja latencia donde el tamano y el coste computacional son criticos. No obstante, sus propios autores advierten que la mejora sobre Fleet-1 no esta demostrada de forma global: gana en 4 de 8 idiomas y retrocede en otros, por lo que debe evaluarse por idioma antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cactus Whistle (modelo ASR compacto, no transformer generativo de gran escala) |
| Parametros totales | no disponible (repo de 0.0 GB; el modelo ocupa 30 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clips de entrenamiento y evaluacion de 12 s o menos) |
| Tipos de cuantizacion | entrenamiento con cuantizacion consciente W4/A8; pesos en formato nativo Cactus (`.cact`) |
| Idiomas soportados | en, de, fr, es, it, nl, pl, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | `.cact` (formato nativo del motor Cactus; no es un checkpoint de Transformers) |

## Arquitectura y entrenamiento

Fleet-2 emplea la arquitectura Whistle de Cactus Compute, un modelo ASR compacto disenado para ejecucion en dispositivo. Parte de Fleet-1, que a su vez incorpora un adaptador LoRA y filas de vocabulario coreano procedentes de Sky-Kim/whistle-finetuned-ko. El entrenamiento continuo ese adaptador con AdamW a una tasa de 2e-05, con calentamiento y decaimiento coseno, batch de 1, dos epocas (8652 pasos) y recorte de gradiente de 1.0, todo con cuantizacion consciente W4/A8 en CPU (Apple M4).

Los datos consisten en 4326 clips conservados de 6400 etiquetados por el profesor: 3014 clips nuevos de VoxPopuli y Zeroth-Korean mas 1312 clips de entrenamiento FLEURS de Fleet-1, todos de 12 segundos o menos. La decodificacion del profesor (whisper-large-v3-turbo en su conversion MLX) se hizo con idioma forzado, temperatura 0 y sin condicionamiento en texto previo. Se aplico un filtro estricto: ratio de compresion ≤ 2.4, log-probabilidad media ≥ -1.0, probabilidad de no-habla ≤ 0.6 y texto del profesor dentro del 10% de WER respecto a la transcripcion humana (CER en coreano). Se excluyeron los clips de validacion y test y cualquier transcripcion coincidente con las de evaluacion. El checkpoint final (paso 2163) se eligio por error macro de validacion (0.2212 frente a 0.2283 del modelo de partida).

## Capacidades

- Reconocimiento automatico del habla en ocho idiomas: ingles, aleman, frances, espanol, italiano, neerlandes, polaco y coreano.
- Deteccion automatica de idioma en el motor Cactus nativo.
- Inferencia en dispositivo con un modelo de 30 MB, apto para entornos con recursos muy limitados.
- Procesamiento de clips cortos (12 segundos o menos) con alta eficiencia.
- Encadenamiento con Fleet-Clean-0.36B para limpieza de texto: eliminacion de muletillas, repeticiones y falsos arranques, y correccion de puntuacion.
- No dispone de tool calling, function calling, capacidades de agente ni vision.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Subtitulado en tiempo real en dispositivos moviles: el modelo puede transcribir clips cortos de audio de 12 segundos o menos directamente en el telefono, sin conexion a la nube, gracias a su tamano de 30 MB y su motor Cactus optimizado para CPU.
- Asistentes de voz embebidos: integracion en altavoces inteligentes o wearables para transcripcion local de comandos cortos en cualquiera de los ocho idiomas soportados, con deteccion automatica de idioma.
- Transcripcion de reuniones y actas parlamentarias: el modelo se entreno con VoxPopuli (discurso del Parlamento Europeo), por lo que es adecuado para transcribir intervenciones formales en las siete lenguas europeas cubiertas.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos en directo en aplicaciones de videollamada o streaming, donde el bajo consumo de recursos permite ejecucion en paralelo con otras tareas.
- Post-procesado de transcripciones con Fleet-Clean-0.36B: encadenar Fleet-2 con el modelo de limpieza para obtener texto limpio y puntuado en pipelines de gestion documental o archivo de audio.
- Prototipado rapido de ASR multilingue: investigadores pueden desplegar el modelo en un portatil o en un servidor modesto para experimentar con reconocimiento de voz en ocho idiomas sin necesidad de GPU dedicada.
- Integracion en aplicaciones de notas de voz: transcripcion local de mensajes de audio cortos en aplicaciones de mensajeria, preservando la privacidad al no enviar el audio a servidores externos.

## Benchmarks y rendimiento

Resultados en clips de test de FLEURS (100 clips cortos por idioma, 12 s o menos; menor es mejor). WER para las lenguas europeas y CER para coreano.

| Idioma | Metrica | Whistle | Sky-Kim | Fleet-1 | Fleet-2 |
|---|---|---:|---:|---:|---:|
| en | WER | 13.86% | 14.87% | 14.39% | 14.50% |
| de | WER | 22.45% | 22.71% | 22.18% | 22.02% |
| fr | WER | 22.15% | 25.73% | 25.18% | 24.93% |
| es | WER | 11.83% | 11.83% | 11.93% | 11.93% |
| it | WER | 17.44% | 16.60% | 16.32% | 16.66% |
| nl | WER | 32.95% | 29.39% | 29.53% | 30.06% |
| pl | WER | 45.38% | 43.68% | 43.13% | 41.62% |
| ko | CER | n/a | 33.68% | 52.35% | 42.80% |

Resultados fuera de dominio (VoxPopuli y Zeroth-Korean, 50 clips por idioma):

| Idioma | Fuente | Clips | Whistle | Sky-Kim | Fleet-1 | Fleet-2 |
|---|---|---:|---:|---:|---:|---:|
| en | VoxPopuli | 50 | 10.56% | 12.69% | 10.91% | 11.98% |
| de | VoxPopuli | 50 | 17.32% | 19.66% | 19.53% | 18.36% |
| fr | VoxPopuli | 50 | 13.06% | 12.24% | 12.04% | 13.57% |
| es | VoxPopuli | 50 | 9.99% | 11.89% | 11.70% | 11.04% |
| it | VoxPopuli | 50 | 34.45% | 40.21% | 38.22% | 33.19% |
| nl | VoxPopuli | 50 | 23.06% | 23.29% | 23.17% | 22.95% |
| pl | VoxPopuli | 50 | 22.02% | 23.53% | 22.98% | 23.53% |
| ko | Zeroth-Korean | 50 | n/a | 25.19% | 15.65% | 13.24% |

Los propios autores advierten que Fleet-2 solo mejora a Fleet-1 en 4 de 8 idiomas (de, fr, pl, ko) y que la mejora global no esta demostrada. Los resultados de VoxPopuli/Zeroth-Korean corresponden a clips del mismo corpus usado en entrenamiento, por lo que reflejan generalizacion intra-corpus, no un test independiente.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo ocupa 30 MB, por lo que cabe en memoria de cualquier dispositivo moderno, incluidos moviles y microcontroladores de gama alta.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en CPU (Apple M4). Para inferencia, el motor Cactus esta optimizado para CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: motor Cactus (`cactus-compute`, revision `ee2ffc67fe0f9537d4928e158440c7d228a63100`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un checkpoint de Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Fleet-2 | 30 MB | 8 | clips ≤ 12 s | Apache 2.0 | `.cact` | Destilado de whisper-large-v3-turbo; mejora en 4/8 idiomas sobre Fleet-1 |
| Fleet-1 | no disponible | 8 | clips ≤ 12 s | Apache 2.0 | `.cact` | Modelo base; peor en de, fr, pl, ko, mejor en en, es, it, nl |
| Whistle (Cactus) | no disponible | 7 (sin coreano) | clips ≤ 12 s | no disponible | `.cact` | Arquitectura original; mejor WER en en, es, nl, fr |
| Sky-Kim whistle-finetuned-ko | no disponible | 8 (con coreano) | clips ≤ 12 s | no disponible | `.cact` | Ajuste coreano; CER 33.68% en FLEURS, 25.19% en Zeroth |
| whisper-large-v3-turbo | no disponible (modelo grande) | multilingue amplio | 30 s por ventana | MIT | safetensors | Profesor de destilacion; mucho mayor y no on-device |

## Limitaciones y advertencias

- La mejora sobre Fleet-1 no esta demostrada globalmente: Fleet-2 retrocede en ingles (14.50% frente a 14.39%), espanol (11.93% igual), italiano (16.66% frente a 16.32%) y neerlandes (30.06% frente a 29.53%). Debe evaluarse por idioma antes de adoptarlo.
- Los resultados provienen de clips cortos de 12 segundos o menos; no se midio la precision en audio largo, ruidoso o conversacional.
- Los clips de VoxPopuli y Zeroth-Korean usados en evaluacion pertenecen a los mismos corpus de entrenamiento, por lo que la tabla fuera de dominio refleja generalizacion intra-corpus, no un test completamente independiente.
- Los modelos upstream (Whisper) pueden haber visto datos de entrenamiento de FLEURS, lo que podria inflar ligeramente los resultados.
- El coreano presenta un CER alto (42.80% en FLEURS) pese a mejorar respecto a Fleet-1 (52.35%); sigue siendo el idioma con peor rendimiento relativo.
- El polaco y el neerlandes muestran WER elevados (41.62% y 30.06% en FLEURS), lo que limita su uso en produccion para esos idiomas sin post-procesado.
- No es un checkpoint de Transformers: requiere el motor Cactus y no funciona con las herramientas habituales (vLLM, llama.cpp, Ollama, TGI).
- No dispone de tool calling, agentes, vision, audio de entrada mas alla del propio ASR, ni modo de razonamiento.
- El modelo se publico con los resultados medidos, incluidas las regresiones; el autor advierte explicitamente de que algunos idiomas pueden empeorar.
- Licencia Apache 2.0 permite uso comercial, pero se mantiene la licencia original de Whistle y la atribucion a Cactus Compute, Sky-Kim y los datasets empleados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Fleet-2
- Modelo base Fleet-1: https://huggingface.co/Lucasgitguy-co/Fleet-1
- Modelo de limpieza Fleet-Clean-0.36B: https://huggingface.co/Lucasgitguy-co/Fleet-Clean-0.36B
- Version GGUF de Fleet-Clean: https://huggingface.co/Lucasgitguy-co/Fleet-Clean-0.36B-GGUF
- Coleccion de reconocimiento de voz: https://huggingface.co/collections/Lucasgitguy-co/speech-recognition-6aef2dcbe0ea208136b0ddc9
- Modelo profesor: https://huggingface.co/openai/whisper-large-v3-turbo
- Conversion MLX del profesor: https://huggingface.co/mlx-community/whisper-large-v3-turbo
- Ajuste coreano de referencia: https://huggingface.co/Sky-Kim/whistle-finetuned-ko
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset Zeroth-Korean: https://huggingface.co/datasets/Bingsu/zeroth-korean
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
