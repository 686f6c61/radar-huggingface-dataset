# mouthfool/japanese-hubert-base-phoneme-ctc-v4-onnx-fp16

## Resumen

`mouthfool/japanese-hubert-base-phoneme-ctc-v4-onnx-fp16` es una exportación a ONNX con pesos en float16 del reconocedor de fonemas en japonés `prj-beatrice/japanese-hubert-base-phoneme-ctc-v4`, a su vez derivado de `rinna/japanese-hubert-base`. No es un modelo nuevo: es una conversión de formato orientada a inferencia en dispositivos móviles para el juego de pronunciación Mouthful. El modelo recibe una forma de onda de audio a 16 kHz y emite logits por fotograma (uno cada 20 ms) para decodificación CTC sobre un vocabulario de fonemas japoneses.

La relevancia práctica está en el formato: al estar en ONNX con pesos fp16, el repositorio ocupa 0,2 GB y puede ejecutarse con ONNX Runtime en CPU, móvil o entornos sin PyTorch. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. El modelo base es un HuBERT base (arquitectura transformer de codificador de audio), aunque el número exacto de parámetros no está detallado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT (transformer codificador de audio) con cabeza CTC |
| Parametros totales | no disponible (HuBERT base, cifra exacta no indicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: forma de onda variable a 16 kHz) |
| Tipos de cuantizacion | float16 (pesos ONNX fp16) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`), más `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura HuBERT: un codificador transformer que procesa representaciones de audio y produce una secuencia de estados ocultos, sobre la que se aplica una cabeza de clasificación con pérdida CTC para reconocimiento de fonemas. El modelo original fue desarrollado por prj-beatrice sobre `rinna/japanese-hubert-base`, un modelo preentrenado en japonés. La conversión realizada por mouthfool no modifica la arquitectura ni los pesos en precisión: únicamente exporta a ONNX y almacena los pesos como float16.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste con RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia arquitectura HuBERT y la decodificación CTC.

## Capacidades

- Reconocimiento de fonemas en japonés a partir de audio de 16 kHz mono.
- Salida de logits por fotograma (uno cada 20 ms) compatible con decodificación CTC.
- Inferencia en formato ONNX, ejecutable con ONNX Runtime en CPU, móvil o entornos sin PyTorch.
- Entrada de longitud variable: forma de onda `(1, samples)` normalizada a media cero y varianza unitaria.
- No soporta generación de texto, tool calling, agentes, visión ni audio a la inversa (TTS).
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Evaluación de pronunciación en aplicaciones de aprendizaje de japonés: el modelo emite logits de fonemas cada 20 ms, lo que permite comparar la secuencia reconocida con la esperada y detectar errores de articulación.
- Juegos de pronunciación en móvil (caso de Mouthful): la exportación ONNX fp16 reduce el tamaño a 0,2 GB y permite ejecución en dispositivo sin servidor.
- Análisis fonético offline de grabaciones: al no requerir PyTorch, se integra en pipelines ligeros de procesamiento de audio en lote.
- Transcripción fonética para subtitulado o alineación forzada: los logits CTC sirven como base para alinear audio y texto a nivel de fonema.
- Investigación en fonética japonesa: permite extraer secuencias de fonemas de corpus de audio para estudios de variación o dialectología.
- Prototipado rápido en entornos sin GPU: ONNX Runtime en CPU es suficiente para inferencia de un modelo HuBERT base con pesos fp16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,2 GB en fp16; la inferencia en CPU es viable con unos pocos GB de RAM.
- GPU recomendadas: no disponible; el modelo es lo suficientemente pequeño para ejecutarse en CPU y en GPU consumer de gama baja.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~2 GB de memoria libre, aunque no se especifica un mínimo oficial.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, CoreML, NNAPI), integrable en aplicaciones móviles; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthfool/japanese-hubert-base-phoneme-ctc-v4-onnx-fp16 | no disponible (HuBERT base) | audio variable 16 kHz | Reconocimiento de fonemas japonés | Apache 2.0 | ONNX fp16 |
| prj-beatrice/japanese-hubert-base-phoneme-ctc-v4 | no disponible (HuBERT base) | audio variable 16 kHz | Reconocimiento de fonemas japonés | Apache 2.0 | PyTorch |
| rinna/japanese-hubert-base | no disponible (HuBERT base) | audio variable | Representaciones de audio japonés | no disponible | PyTorch |

La diferencia principal frente al modelo original es el formato (ONNX fp16 frente a PyTorch) y no el rendimiento. No se dispone de comparativas cuantitativas con otros reconocedores de fonemas japoneses en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo reconoce japonés; no es multilingüe.
- No se documentan sesgos específicos, pero al derivar de un corpus japonés puede presentar peor rendimiento en dialectos o habla no estándar.
- Riesgo de errores de reconocimiento fonético en audio con ruido, solapamiento de hablantes o baja calidad; no se han publicado métricas de precisión.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la conversión no ofrece garantías sobre el modelo base.
- Es una conversión de formato: cualquier limitación del modelo original se hereda sin cambios.
- No hay información sobre el vocabulario de fonemas ni sobre el comportamiento con entradas fuera de distribución.
- La fecha de creación del repositorio (2026-12-17) y el bajo número de descargas (35) indican que es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mouthfool/japanese-hubert-base-phoneme-ctc-v4-onnx-fp16
- Modelo base: https://huggingface.co/prj-beatrice/japanese-hubert-base-phoneme-ctc-v4
- Modelo preentrenado subyacente: https://huggingface.co/rinna/japanese-hubert-base
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
