# moonbox-dev/FireRedTTS3-ONNX

## Resumen
FireRedTTS3-ONNX es una conversión a formato ONNX del modelo base FireRedTTS3, desarrollada por Moonbox para su ejecución en dispositivo (on-device) mediante ONNX Runtime con soporte para CPU, CUDA y DirectML. El modelo original pertenece a FireRedTeam y es un sistema de síntesis de voz (text-to-speech) con capacidad de clonación de voz y soporte multilingüe. Esta versión empaqueta los grafos ONNX junto con un pequeño script `pipeline.py` que gestiona la extracción de características, la construcción del prompt y el bucle de muestreo.

La relevancia de esta conversión radica en que permite desplegar un sistema TTS de clonación de voz en entornos sin PyTorch, incluyendo aceleración por hardware mediante DirectML en Windows o CUDA en Linux, con dos precisiones disponibles: fp16 e int4. La versión int4 reduce el pico de memoria a 3,7 GB, lo que facilita su uso en GPUs de consumo, mientras que fp16 requiere 6,2 GB. El repositorio ocupa 7,1 GB e incluye los grafos separados por componente (embed, flow_step, heads, patch_encoder, redae_decoder, redae_encoder, speaker y el LLM backbone).

La licencia Apache 2.0 del modelo base se mantiene en esta conversión, lo que permite uso comercial sin restricciones adicionales conocidas. No se dispone de información sobre el número de parámetros totales ni sobre la longitud de contexto del modelo original en la información proporcionada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base FireRedTTS3, sistema TTS con clonación de voz; componentes ONNX separados: LLM backbone, flow matching, autoencoder RedAE, speaker encoder, patch encoder) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (bf16 en el backbone según benchmark) e int4 (4-bit con activaciones bf16) |
| Idiomas soportados | No disponible en la información proporcionada (la model card menciona evaluación en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `.onnx` con datos externos `.onnx.data`), más `tokenizer.json`, `istft_window.npy` y `pipeline.py` |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base FireRedTTS3 más allá de los componentes que aparecen empaquetados en la conversión ONNX: un backbone tipo LLM (`llm/model.onnx`), un módulo de flow matching (`flow_step.onnx`), un autoencoder denominado RedAE con encoder y decoder separados, un encoder de speaker (`speaker.onnx`), un patch encoder y cabezas de salida (`heads.onnx`), además de una ventana iSTFT para la reconstrucción de audio. Esta descomposición sugiere un pipeline de TTS neural que combina un modelo autorregresivo o de lenguaje para la generación de tokens acústicos con un modelo generativo basado en flow para la síntesis de la forma de onda o de representaciones latentes.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card de esta conversión se centra en los detalles de la build ONNX y en los benchmarks de calidad, no en el proceso de entrenamiento. La innovación técnica destacable de esta versión es la propia conversión a ONNX Runtime con soporte para `onnxruntime-genai` en el backbone LLM, lo que permite ejecución en CPU, CUDA y DirectML con dos niveles de precisión.

## Capacidades
- Síntesis de voz (text-to-speech) a partir de texto de entrada.
- Clonación de voz: el pipeline acepta un prompt de audio de referencia y genera habla con similitud al hablante de dicho prompt (similitud reportada de 0,975 en inglés y 0,959 en chino para fp16).
- Soporte multilingüe: la model card indica capacidad multilingüe y los benchmarks evalúan inglés y chino.
- Ejecución on-device mediante ONNX Runtime en CPU, CUDA y DirectML.
- Inferencia con precisión fp16 e int4, esta última con activaciones bf16.
- Integración con `onnxruntime-genai` para el componente LLM del pipeline.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión o audio de entrada más allá del prompt de voz para clonación.

## Casos de uso
- Clonación de voz para locución personalizada: el modelo permite generar habla con la voz de un hablante de referencia a partir de un prompt de audio, adecuado para crear locuciones con una identidad vocal concreta en inglés o chino.
- Síntesis de voz en aplicaciones de escritorio Windows: gracias al soporte de DirectML y a la build int4 con 3,7 GB de pico de memoria, puede integrarse en aplicaciones nativas que no dispongan de PyTorch ni de GPU dedicada de gran capacidad.
- Generación de audiolibros y contenido narrado: la calidad reportada (WER 0,0 % y CER 0,0 % en la evaluación con Whisper sobre el conjunto de Moonbox) indica una fidelidad alta al texto de entrada, lo que lo hace apto para narración de textos largos por fragmentos.
- Asistentes de voz embebidos: al ejecutarse con ONNX Runtime en CPU, puede desplegarse en servidores sin GPU o en entornos edge donde el consumo de memoria es crítico, usando la variante int4.
- Do-blaje y localización de contenido: la capacidad de clonar una voz de referencia y generar habla en inglés y chino permite producir pistas de voz localizadas manteniendo la identidad del hablante original.
- Pruebas de concepto y prototipado de TTS: el paquete incluye `pipeline.py` con la lógica de características, prompt y muestreo, lo que simplifica la integración en prototipos sin necesidad de reconstruir el pipeline desde cero.
- Evaluación comparativa de precisiones: las dos builds (fp16 e int4) permiten medir el compromiso entre calidad (DNSMOS 3,03/2,29 en fp16 frente a 2,89/2,56 en int4) y recursos (6,2 GB frente a 3,7 GB de pico) para elegir la variante adecuada en producción.

## Benchmarks y rendimiento
Los datos de la model card corresponden al conjunto de benchmark de Moonbox para TTS (clonación de voz de frases en inglés y chino a partir de un prompt de LibriSpeech y otro de AISHELL-1), comparando contra el modelo original en PyTorch. Se reportan tasa de error de una transcripción Whisper contra el texto (WER/CER), similitud de hablante con el prompt y DNSMOS.

| Metrica | fp16 (ONNX) | int4 (ONNX) | Original PyTorch |
|---|---|---|---|
| WER (inglés) | 0,0 % | 0,0 % | 3,6 % (bf16 autocast) |
| CER (chino) | 0,0 % | 0,0 % | 0,0 % |
| Similitud de hablante (inglés) | 0,975 | 0,972 | 0,975 |
| Similitud de hablante (chino) | 0,959 | 0,959 | 0,964 |
| DNSMOS (inglés) | 3,03 | 2,89 | 3,02 |
| DNSMOS (chino) | 2,29 | 2,56 | 2,26 |
| RTF (CUDA, low_memory, carga incluida) | 4,2 | 3,4 | No disponible |
| Pico de memoria | 6,2 GB | 3,7 GB | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo TTS y no de un modelo de lenguaje general.

## Requisitos de hardware
- VRAM estimada: 6,2 GB de pico para la build fp16 y 3,7 GB de pico para la build int4 (medidos en CUDA con configuración `low_memory`, incluyendo la carga).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; la build fp16 requiere al menos 6,2 GB de memoria de GPU y la int4 al menos 3,7 GB.
- GPU de consumo: la build int4 (3,7 GB de pico) es compatible con GPUs de consumo con 4 GB o más de VRAM; la fp16 requiere GPUs con 6 GB o más.
- Opciones de despliegue: ONNX Runtime con ejecución en CPU, CUDA o DirectML; el backbone LLM usa `onnxruntime-genai` (configuración `genai_config.json`); el pipeline se ejecuta mediante el script `pipeline.py` incluido.
- Latencia y throughput: RTF de 4,2 en fp16 y 3,4 en int4 sobre CUDA con configuración `low_memory` y carga incluida. No se dispone de datos de throughput en CPU ni en DirectML.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card únicamente compara esta conversión ONNX con el modelo original FireRedTTS3 en PyTorch, que se incluye en la tabla de benchmarks anterior. No se han proporcionado datos de otros sistemas TTS con clonación de voz (parámetros, contexto, licencia o disponibilidad) para establecer una comparativa adicional.

## Limitaciones y advertencias
- No se dispone de información sobre sesgos del modelo base ni sobre sesgos introducidos por la cuantización; la model card no los documenta.
- Riesgo de alucinación: no se reporta explícitamente, pero en TTS la fidelidad al texto se mide con WER/CER (0,0 % en el benchmark de Moonbox); fuera de ese conjunto de evaluación el comportamiento no está garantizado.
- La cuantización int4 degrada ligeramente la calidad subjetiva: DNSMOS en inglés baja de 3,03 (fp16) a 2,89 (int4), aunque en chino sube de 2,29 a 2,56 en esta evaluación concreta.
- Idiomas soportados: no se detalla la lista completa; la evaluación se limita a inglés y chino, por lo que el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base FireRedTeam/FireRedTTS3, ya que esta conversión se declara como cuantizada del mismo.
- El repositorio no incluye datos de entrenamiento ni de contexto; no es posible evaluar limitaciones de longitud de contexto o de manejo de textos largos.
- La build depende de `onnxruntime-genai` para el backbone LLM; versiones incompatibles de ONNX Runtime pueden impedir la ejecución.
- El rendimiento medido (RTF 4,2 y 3,4) corresponde a CUDA con configuración `low_memory`; en CPU o DirectML la latencia puede ser sustancialmente mayor y no está documentada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/moonbox-dev/FireRedTTS3-ONNX
- Modelo base: https://huggingface.co/FireRedTeam/FireRedTTS3
- Paper referenciado en los tags: arxiv:2608.17492 (no se dispone de URL verificada en la información proporcionada)
- Repositorio de archivos fp16: https://huggingface.co/moonbox-dev/FireRedTTS3-ONNX/tree/main/fp16
- Repositorio de archivos int4: https://huggingface.co/moonbox-dev/FireRedTTS3-ONNX/tree/main/int4
