# mouthfool/wav2vec2-large-lv60-korean-phone-coreml

## Resumen

`mouthfool/wav2vec2-large-lv60-korean-phone-coreml` es una conversion a Core ML (formato ML Program, precision fp16) del modelo de reconocimiento de fonemas en coreano `mouthfool/wav2vec2-large-lv60-korean-phone`, a su vez un fine-tuning de `wav2vec2-large-lv60` de Facebook AI sobre audio en coreano. El modelo toma una forma de onda de audio a 16 kHz y devuelve una secuencia de logits por fotograma (uno cada 20 ms) que se decodifican con CTC para obtener la secuencia de fonemas reconocidos.

La relevancia practica del artefacto es su empaquetado para inferencia en dispositivo: se distribuye ya compilado como `model.mlmodelc` (602 MB) para ejecutarse en iPhone dentro del juego de pronunciacion Mouthful, con una mascara de padding explicita en el tensor de entrada y un mapeo de salida documentado. El autor reporta paridad funcional con la version ONNX fp16 en 1222 clips de prueba y tiempos de inferencia de entre 22 y 101 ms para audios de 2 a 12 segundos en un iPhone 17 usando la GPU.

Es un modelo de nicho, orientado a un caso de uso concreto (evaluacion de pronunciacion en coreano en movil) y no a generacion de texto ni a tareas generales de IA. Su interes para desarrolladores radica en ser un ejemplo completo de pipeline ASR/fonemas convertido a Core ML con notas de precision numerica y de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer convolucional + encoder de auto-atencion), fine-tuning de `wav2vec2-large-lv60` |
| Parametros totales | no disponible (el repo ocupa 0,6 GB en fp16; el modelo base es de la familia "large" de wav2vec2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de entrada de 2, 4, 6, 8 o 12 s (32000, 64000, 96000, 128000 o 192000 muestras a 16 kHz) |
| Tipos de cuantizacion | fp16 (Core ML ML Program); el modelo base se distribuye tambien en ONNX fp16 segun la model card |
| Idiomas soportados | coreano (modelo especifico de fonemas en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`model.mlmodelc` compilado, ML Program, fp16); `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2: un extractor de caracteristicas convolucional que reduce la senal de audio a una secuencia de representaciones latentes, seguido de un encoder de transformer con auto-atencion que produce una representacion contextual por fotograma. La cabeza de salida emite logits sobre el vocabulario de fonemas, y la decodificacion se realiza con CTC (el `pad_token_id` de `config.json` corresponde al token blank de CTC). El paso de convolucion del extractor impone el salto temporal de 20 ms por fotograma, de modo que para una entrada de `len` muestras deben conservarse los primeros `(len - 400) // 320 + 1` fotogramas de la salida.

El fine-tuning sobre coreano se realizo a partir de `wav2vec2-large-lv60`, el checkpoint preentrenado de Facebook AI con 60 000 horas de audio no etiquetado (LV-60k). No se dispone en la informacion proporcionada de detalles sobre el dataset de fine-tuning, el numero de tokens de audio, el uso de RLHF/DPO (no aplica a un modelo CTC) ni del procedimiento de conversion a Core ML mas alla de que se uso `coremltools` con formato ML Program en fp16. La model card si documenta una decision tecnica relevante: la inferencia debe ejecutarse en GPU (`MLComputeUnitsCPUAndGPU`) y no en el Neural Engine, porque la aritmetica en media precision del Neural Engine altera los logits aproximadamente 9 veces mas.

## Capacidades

- Reconocimiento de fonemas en coreano a partir de audio a 16 kHz, con salida de logits por fotograma cada 20 ms y decodificacion CTC.
- Entrada con mascara de padding: canal 0 con la forma de onda normalizada (media cero, varianza unitaria) y canal 1 con indicador de muestra real frente a padding.
- Longitudes de audio soportadas de forma nativa: 2, 4, 6, 8 y 12 segundos.
- Inferencia en dispositivo en iPhone mediante Core ML, con ejecucion en GPU.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento extendido.
- Capacidad multilingue: no disponible; el modelo esta especializado en coreano.

## Casos de uso

- Evaluacion de pronunciacion en aplicaciones moviles: el modelo convierte la locucion del usuario en una secuencia de fonemas que se compara con la transcripcion esperada para emitir un veredicto de aprobado/suspenso, tal como hace el juego Mouthful en iPhone.
- Correccion de pronunciacion en tiempo casi real: con latencias de 22 a 101 ms para audios de 2 a 12 s en iPhone 17 (GPU), es viable dar retroalimentacion inmediata tras cada intento de pronunciacion.
- Aplicaciones de aprendizaje de coreano: permite puntuar la articulacion de fonemas concretos y detectar errores sistematicos del estudiante sin enviar audio a un servidor.
- Procesamiento de audio sin conexion y con privacidad: al ejecutarse en el dispositivo via Core ML, el audio del usuario no sale del telefono, lo que simplifica el cumplimiento de normativa de proteccion de datos.
- Etiquetado de corpus de audio en coreano: puede usarse para generar transcripciones foneticas automaticas de grabaciones de 2 a 12 s como paso previo a entrenar otros modelos.
- Filtrado y control de calidad de grabaciones: comparar la secuencia de fonemas reconocida con la esperada permite descartar clips mal grabados o con ruido antes de incorporarlos a un dataset.
- Integracion en pipelines de evaluacion de ASR: al estar disponible tambien en ONNX fp16, sirve como referencia para validar conversiones y medir divergencias numericas entre backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER, PER, MMLU, etc.) en la informacion disponible. La model card solo aporta metricas de paridad y velocidad:

| Metrica | Valor |
|---|---|
| Paridad con ONNX fp16 | 0 discrepancias en el veredicto aprobado/suspenso sobre 1222 clips de prueba; diferencias de puntuacion de 0,1 o menos en la mayoria; cambio de mediana 0 |
| Latencia, audio de 2 s | ~22 ms (iPhone 17, GPU) |
| Latencia, audio de 4 s | ~42 ms (iPhone 17, GPU) |
| Latencia, audio de 6 s | ~54 ms (iPhone 17, GPU) |
| Latencia, audio de 8 s | ~75 ms (iPhone 17, GPU) |
| Latencia, audio de 12 s | ~101 ms (iPhone 17, GPU) |
| Impacto de usar Neural Engine | los logits cambian aproximadamente 9 veces mas que en GPU |

## Requisitos de hardware

- Inferencia prevista en iPhone con Core ML; el artefacto compilado ocupa 602 MB en disco.
- Ejecucion recomendada en GPU (`MLComputeUnitsCPUAndGPU`); el Neural Engine no se recomienda por perdida de precision numerica en los logits.
- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el tamano del artefacto (0,6 GB en fp16) da una cota inferior del espacio de pesos en memoria.
- GPU de escritorio recomendadas: no disponible; el modelo esta empaquetado para Core ML y no se documenta despliegue en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible para el formato Core ML; la variante ONNX fp16 mencionada en la model card podria ejecutarse en GPU de consumo, pero no se aportan requisitos.
- Opciones de despliegue: Core ML en dispositivos Apple; la model card menciona una version ONNX fp16 del mismo modelo base como referencia de paridad.
- Latencia y throughput: 22-101 ms por clip de 2-12 s en iPhone 17 con GPU (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mouthfool/wav2vec2-large-lv60-korean-phone-coreml` | no disponible (repo de 0,6 GB, fp16) | audio de 2-12 s a 16 kHz | sin benchmarks publicados; paridad con ONNX fp16 en 1222 clips | Apache 2.0 | Hugging Face (Core ML) |
| `mouthfool/wav2vec2-large-lv60-korean-phone` (modelo base) | no disponible | audio a 16 kHz | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| `wav2vec2-large-lv60` (Facebook AI) | ~317 M (familia large de wav2vec2) | audio a 16 kHz | benchmarks publicados por el autor original, no incluidos aqui | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos comparativos de rendimiento (PER/WER) entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en coreano: no es multilingue y no se debe esperar buen comportamiento con otros idiomas.
- Ventana de audio fija: solo acepta entradas de 2, 4, 6, 8 o 12 segundos; audios mas largos deben trocearse y audios mas cortos rellenarse con padding y usar la mascara del canal 1.
- Dependencia fuerte del backend: ejecutar en el Neural Engine degrada la precision de los logits (aproximadamente 9 veces mas de cambio), lo que puede alterar veredictos en casos limite.
- Riesgo de alucinacion en el sentido de transcripciones foneticas erroneas ante ruido, acentos no representados en el fine-tuning o audio de baja calidad; no hay datos publicados de tasas de error.
- No se documenta el dataset de fine-tuning ni su composicion, por lo que no se pueden evaluar sesgos demograficos o dialectales del modelo.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el modelo se distribuye "tal cual".
- El pipeline de Hugging Face no esta definido para este repo (es un artefacto Core ML, no un checkpoint estandar de transformers), lo que limita su uso directo con librerias como `transformers` o `vLLM`.
- El numero de descargas (10) y de likes (0) indica un modelo poco validado por la comunidad; conviene realizar pruebas propias antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mouthfool/wav2vec2-large-lv60-korean-phone-coreml
- Modelo base (fine-tuning en coreano): https://huggingface.co/mouthful/wav2vec2-large-lv60-korean-phone
- Modelo original wav2vec2-large-lv60 (Facebook AI): no disponible en la informacion proporcionada
- Paper de Wav2Vec2: no disponible en la informacion proporcionada
- Repositorio o demo del juego Mouthful: no disponible en la informacion proporcionada
