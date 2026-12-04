# lomasub/lomasub-open-onnx

## Resumen

Lomasub-open-onnx es la conversión a formato ONNX con cuantización int8 del modelo de reconocimiento automático del habla (ASR) lomasub/lomasub-open, desarrollado por Nawawit Kessaraphong. Se trata de una adaptación de la arquitectura Whisper orientada específicamente al idioma tailandés, con 165 millones de parámetros, 12 capas de encoder y 4 capas de decoder, además de un tokenizador tailandés personalizado de 4.000 palabras. Esta versión ONNX está empaquetada para su uso con el runtime sherpa-onnx, lo que permite ejecutar inferencia eficiente en CPU sin necesidad de GPU.

El modelo resuelve el problema de la transcripción de audio en tailandés en entornos con recursos limitados, ya que la cuantización int8 reduce el tamaño del encoder a 99 MB y el decoder a 187 MB, con un repositorio total de 0,3 GB. La relevancia actual radica en que facilita el despliegue en producción de ASR tailandés en máquinas modestas, como demuestran las evaluaciones realizadas en una VM Linux de 2 vCPU x86_64 con un factor de tiempo real (RTF) de 0,229 a 0,412.

La conversión preserva el tokenizador original mediante un archivo tokens.txt generado a partir del tokenizer.json del modelo base, evitando que los 4.000 tokens tailandeses reutilizados se decodifiquen incorrectamente como caracteres CJK. El modelo se distribuye bajo licencia Apache-2.0 y está pensado para pipelines de transcripción offline o de baja latencia en tailandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (12 capas encoder, 4 capas decoder, n_mels=80) |
| Parametros totales | 165 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int8 dinámica (MatMul) para encoder y decoder |
| Idiomas soportados | Tailandés (th) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx) y tokens.txt |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper, un transformer encoder-decoder diseñado originalmente para ASR multilingüe. En esta variante se han reducido las capas del decoder a 4 (frente a las 12 habituales en Whisper base) y se ha sustituido el tokenizador multilingüe por uno personalizado de 4.000 palabras tailandesas, con un vocabulario total de 51.865 tokens. El encoder procesa espectrogramas mel de 80 bandas y el decoder genera la transcripción condicionada al idioma tailandés.

La conversión a ONNX se realizó exportando el modelo original en bfloat16 a float32 y mapeando las claves de Hugging Face al formato de openai-whisper, con opset_version=17 y cuantización int8 dinámica en las operaciones MatMul. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base fue entrenado presumiblemente con el dataset lomasub/thai_asr_corrected, aunque no se detallan sus características en la información proporcionada.

## Capacidades

- Transcripción automática de audio en tailandés (ASR) con salida de texto.
- Reconocimiento de habla offline mediante el runtime sherpa-onnx.
- Ejecución eficiente en CPU con cuantización int8 y bajo consumo de memoria.
- Soporte de decodificación con idioma fijado a tailandés (`--whisper-language=th`) y tarea de transcripción.
- Manejo de vocabulario tailandés específico gracias al tokenizador personalizado de 4.000 palabras.
- No se ha documentado soporte de tool calling, agentes, visión, audio adicional ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y entrevistas en tailandés: el modelo puede procesar audio grabado y generar texto en una VM de 2 vCPU con un RTF de 0,229, lo que permite transcribir una hora de audio en aproximadamente 14 minutos en ese hardware.
- Subtitulado automático de vídeos en tailandés: al ejecutarse offline con sherpa-onnx, se puede integrar en pipelines de postproducción sin depender de servicios en la nube.
- Asistentes de voz para atención al cliente en tailandés: la baja latencia (RTF inferior a 0,5 en CPU) permite transcripciones casi en tiempo real en entornos con recursos limitados.
- Digitalización de archivos de audio históricos en tailandés: el tamaño reducido del modelo (0,3 GB) facilita el despliegue en servidores modestos o dispositivos edge.
- Investigación en ASR para lenguas de bajos recursos: sirve como punto de partida para fine-tuning o evaluación de técnicas de cuantización en tailandés.
- Integración en aplicaciones de notas de voz para dispositivos móviles o embebidos: el formato ONNX y la cuantización int8 permiten ejecución en CPU sin GPU dedicada.

## Benchmarks y rendimiento

| Subset | Clips | CER (dual-ref) | CER (corrected) | CER (original) | CER PyTorch referencia | RTF (2 hilos CPU) |
|---|---:|---:|---:|---:|---:|---:|
| FLEURS-th | 10 | 2,69% | 2,90% | 3,51% | 2,51% (495 clips) | 0,412 (2,43x RT) |
| TVSpeech | 20 | 4,87%* | 4,87%* | 9,09%* | 3,60% (570 clips) | 0,229 (4,36x RT) |

*Evaluado sin normalización completa de números hablados a dígitos en tailandés, por lo que el CER normalizado real es inferior. En los primeros 10 clips de TVSpeech, el decoder int8 igualó exactamente al decoder fp32 (5,70% vs 5,70% CER) sin bucles de repetición ni EOT prematuro en los 20 clips.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo está diseñado para ejecución en CPU; en GPU el consumo sería inferior a 1 GB.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU. Cualquier GPU con soporte ONNX Runtime podría usarse, pero no es el objetivo.
- Cabe en GPU consumer: sí, cualquier GPU con al menos 1 GB de memoria podría ejecutarlo, aunque no es necesario.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: RTF de 0,412 (2,43x tiempo real) en FLEURS-th y 0,229 (4,36x tiempo real) en TVSpeech, con 2 hilos de CPU en una VM x86_64 de 2 vCPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (FLEURS-th) | Licencia | Formato |
|---|---|---|---|---|---|
| lomasub-open-onnx (este) | 165M | No disponible | 2,69% (dual-ref) | Apache-2.0 | ONNX int8 |
| Whisper base (multilingüe) | 74M | 30 s audio | No disponible en la información | MIT | Safetensors, ONNX |
| Whisper small (multilingüe) | 244M | 30 s audio | No disponible en la información | MIT | Safetensors, ONNX |

No se dispone de datos de benchmarks comparativos con otros modelos ASR tailandeses en la información proporcionada. La comparación con Whisper base y small se ofrece a modo de referencia por tamaño y arquitectura, pero no se han publicado resultados de CER para tailandés en esta ficha.

## Limitaciones y advertencias

- El modelo solo soporta tailandés; no se ha entrenado para otros idiomas.
- El CER en TVSpeech (4,87%) es superior al de la referencia PyTorch (3,60%), aunque la evaluación se realizó sin normalización completa de números.
- Riesgo de alucinación y bucles de repetición en ASR: aunque la model card indica que no se observaron bucles en la evaluación, es un riesgo inherente a modelos Whisper.
- La licencia Apache-2.0 permite uso comercial, pero se debe atribuir al autor original (Nawawit Kessaraphong) y conservar el aviso de licencia.
- El tokenizador personalizado requiere usar el archivo tokens.txt proporcionado; usar el tokenizador multilingüe por defecto produciría decodificaciones incorrectas en tailandés.
- No se dispone de información sobre sesgos específicos, datos de entrenamiento detallados ni limitaciones de contexto (la longitud máxima de audio no se especifica).
- El rendimiento en hardware distinto al evaluado (2 vCPU x86_64) puede variar; no se han publicado pruebas en ARM, GPU u otras configuraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lomasub/lomasub-open-onnx
- Modelo base: https://huggingface.co/lomasub/lomasub-open
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset de evaluación: https://huggingface.co/datasets/lomasub/thai_asr_corrected
- Script de exportación ONNX: https://github.com/k2-fsa/sherpa-onnx/tree/master/scripts/whisper
