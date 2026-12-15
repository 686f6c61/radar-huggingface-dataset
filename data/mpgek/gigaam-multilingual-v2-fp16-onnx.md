# MPGek/gigaam-multilingual-v2-fp16-onnx

## Resumen

GigaAM-Multilingual-v2 fp16 ONNX es una conversión a fp16 en formato ONNX del encoder del modelo de reconocimiento automático del habla GigaAM-Multilingual-v2, desarrollado originalmente por Salute Developers (ai-sage). El modelo base es un sistema ASR de tipo encoder-decoder con decodificador RNN-T, y esta variante empaqueta únicamente el encoder en un único fichero ONNX de 1,5 GB pensado para inferencia en GPU a través de Windows ML (OpenVINO en GPUs Intel, TensorRT for RTX en GPUs NVIDIA).

El propósito de esta conversión es habilitar la transcripción de voz en la aplicación de escritorio Meetily, que combina este encoder con el front-end mel, el decodificador RNN-T, el joint y el tokenizador distribuidos en el repositorio `ai-babai/gigaam-multilingual-v2-onnx`. La relevancia radica en que permite ejecutar un modelo ASR multilingüe de calidad en hardware de consumo con aceleración GPU, manteniendo la licencia MIT del proyecto original.

La ficha se centra en esta variante ONNX fp16, cuyos datos técnicos proceden de la model card del autor de la conversión; los datos de arquitectura y entrenamiento del modelo base no están detallados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de red neuronal para ASR (modelo base GigaAM-Multilingual-v2 con decodificador RNN-T); esta variante contiene solo el encoder en ONNX fp16 |
| Parametros totales | No disponible (el fichero ONNX fp16 pesa 1.548.787.252 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (esta variante); el repositorio base ofrece también int8 para CPU |
| Idiomas soportados | No disponibles en la ficha; el nombre del modelo indica soporte multilingüe |
| Licencia | MIT (partes del encoder upstream bajo Apache-2.0) |
| Formato de pesos | ONNX (fichero `encoder.fp16.ov.onnx`) |

## Arquitectura y entrenamiento

Esta variante es un encoder ONNX en fp16 derivado del fichero `encoder.onnx` de `ai-babai/gigaam-multilingual-v2-onnx` en la revisión `a9885c32af82df8fc72f0659c9bab5599e566290`. La conversión aplica dos cambios: la conversión de fp32 a fp16 manteniendo entradas y salidas en fp32, y la reescritura de `conv_module.weighted_mean` para dividir las filas de la máscara antes del MatMul, lo que corrige un cálculo erróneo en el plugin GPU de OpenVINO sin alterar el resultado numérico.

El modelo base GigaAM-Multilingual-v2 es un sistema ASR de Salute Developers con decodificador RNN-T; esta variante solo incluye el encoder, por lo que debe combinarse con el front-end mel, el decodificador, el joint y el tokenizador del repositorio `ai-babai/gigaam-multilingual-v2-onnx` para funcionar de extremo a extremo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o ajuste por preferencias.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe mediante el modelo base GigaAM-Multilingual-v2.
- Inferencia acelerada en GPU mediante Windows ML: OpenVINO en GPUs Intel y TensorRT for RTX en GPUs NVIDIA.
- Integración en aplicaciones de escritorio (la app Meetily es el caso de uso documentado).
- Ejecución en fp16 con entradas y salidas en fp32 para mantener precisión en los interfaces.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; el modelo es exclusivamente un encoder ASR.

## Casos de uso

- Transcripción de reuniones en tiempo real o diferida: el encoder procesa el audio y, junto con el decodificador RNN-T y el joint del repositorio base, produce transcripciones; la model card reporta errores de palabra (WER) de 12,8 y 12,0 en dos reuniones en ruso con referencia propia.
- Aplicaciones de escritorio con transcripción local: la integración con Windows ML permite usar GPUs Intel (OpenVINO) y NVIDIA (TensorRT for RTX) sin depender de la nube, adecuado para herramientas como Meetily.
- Subtitulado y actas automáticas: el modelo base está orientado a reconocimiento de voz multilingüe, por lo que puede emplearse para generar subtítulos o actas de reuniones y conferencias.
- Dictado por voz: el encoder puede alimentar un pipeline de dictado que convierta audio en texto para editores o formularios.
- Análisis de grabaciones de llamadas: transcripción de audio almacenado para extracción de información posterior, aprovechando la inferencia en GPU para lotes grandes.
- Investigación en ASR: el formato ONNX fp16 facilita la evaluación y el despliegue del encoder en entornos Windows ML y la comparación con la variante int8 para CPU.

## Benchmarks y rendimiento

La model card proporciona únicamente tasas de error de palabra (WER) sobre dos reuniones en ruso con transcripciones de referencia propias, usando la misma decodificación que la aplicación:

| Escenario | WER (encoder fp16 en GPU Intel/NVIDIA) | WER (encoder int8 en CPU) |
|---|---|---|
| Reunión 1 | 12,8 | 13,4 |
| Reunión 2 | 12,0 | 12,4 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, Common Voice, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero ONNX fp16 ocupa 1,5 GB; la VRAM necesaria para inferencia será algo superior al tamaño del encoder más el estado del decodificador RNN-T y los tensores intermedios, aunque no se da una cifra oficial.
- GPU recomendadas: GPUs Intel con OpenVINO y GPUs NVIDIA con TensorRT for RTX, según la model card; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: el tamaño del fichero (1,5 GB) sugiere que cabe en GPUs de consumo con al menos 2-4 GB de VRAM libres, pero no hay confirmación oficial de modelos concretos.
- Opciones de despliegue: Windows ML (OpenVINO en Intel, TensorRT for RTX en NVIDIA); también existe una variante int8 para CPU en el repositorio `ai-babai/gigaam-multilingual-v2-onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder ASR.
- Latencia y throughput: no disponibles; solo se reporta el WER comparativo entre fp16 en GPU e int8 en CPU.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas (por ejemplo, Whisper de OpenAI u otros modelos ASR multilingües). La única comparación documentada es interna, entre esta variante fp16 en GPU y la variante int8 en CPU del mismo modelo base, con los WER indicados en la sección de benchmarks.

## Limitaciones y advertencias

- Esta variante contiene solo el encoder; no es funcional por sí sola y requiere el front-end mel, el decodificador RNN-T, el joint y el tokenizador del repositorio `ai-babai/gigaam-multilingual-v2-onnx`.
- Los únicos datos de precisión publicados son WER sobre dos reuniones en ruso con transcripciones propias; no hay evaluación en otros idiomas ni en benchmarks estándar.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al ser un modelo ASR los errores de transcripción pueden propagarse a aplicaciones posteriores.
- La licencia es MIT, con partes del encoder upstream bajo Apache-2.0; es necesario conservar `LICENSE` y `NOTICE` y citar los artículos de GigaAM indicados en la página del modelo base.
- El despliegue está orientado a Windows ML; no se documenta soporte para otros runtimes ONNX (por ejemplo, ONNX Runtime en Linux) en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/MPGek/gigaam-multilingual-v2-fp16-onnx
- Modelo base GigaAM-Multilingual-v2: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio ONNX del modelo base: https://huggingface.co/ai-babai/gigaam-multilingual-v2-onnx
