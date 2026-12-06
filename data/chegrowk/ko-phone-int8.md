# chegrowk/ko-phone-int8

## Resumen

ko-phone-int8 es una conversión a ONNX con cuantización int8 del modelo slplab/wav2vec2-xls-r-300m_phone-mfa_korean, un sistema de reconocimiento de fonemas (phone recognition) para coreano basado en el phoneset MFA. Lo publica el usuario chegrowk y su propósito declarado es servir como componente de CheGROW Studio Pro, una herramienta que detecta lecturas repetidas o añadidas en grabaciones de narración. No es un modelo de reconocimiento de voz a texto convencional: su salida es una secuencia de fonemas, no de palabras.

El modelo original es un fine-tuning de facebook/wav2vec2-xls-r-300m sobre el corpus Phonetically Balanced Native Korean Read-speech Corpus, según indica la model card del autor original. La contribución de esta versión es puramente de despliegue: conversión a ONNX (opset 17) y cuantización dinámica int8 con ONNX Runtime (per-channel, solo operadores MatMul), lo que reduce el tamaño del repositorio a 0,4 GB y permite ejecución en el navegador mediante Transformers.js.

Es relevante para desarrolladores que necesiten transcripción fonética de coreano en entornos ligeros (web, edge), por ejemplo en aplicaciones de evaluación de pronunciación o análisis de fluidez lectora, donde un modelo de 300M de parámetros cuantizado a int8 resulta viable sin infraestructura GPU dedicada. La licencia Apache-2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer CTC), base facebook/wav2vec2-xls-r-300m |
| Parametros totales | aproximadamente 300M (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; ventana no especificada en la información) |
| Tipos de cuantizacion | int8 dinámica (ONNX Runtime, per-channel, solo MatMul); pesos originales en FP32 no incluidos en este repo |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), archivo `onnx/model_quantized.onnx` |

## Arquitectura y entrenamiento

La arquitectura subyacente es wav2vec2, un transformer con cabecera CTC para reconocimiento de secuencias de audio. El modelo base facebook/wav2vec2-xls-r-300m fue preentrenado de forma autosupervisada sobre audio multilingüe; slplab lo fine-tuneó para transcripción fonética de coreano usando el phoneset MFA (Montreal Forced Aligner). La model card original no detalla el número de tokens de audio ni la composición exacta del corpus más allá de describirlo como Phonetically Balanced Native Korean Read-speech Corpus.

Esta versión concreta no introduce cambios arquitectónicos ni de entrenamiento: solo convierte los pesos PyTorch (revisión `e26ff9dfb62169acf445d0060ef56863c018b20e`) a ONNX y aplica cuantización dinámica int8. Los archivos de configuración y tokenizador (`config.json`, `preprocessor_config.json`, `vocab.json`, `tokenizer_config.json`, `special_tokens_map.json`, `added_tokens.json`) son copias sin modificar del original. La cuantización altera ligeramente las salidas numéricas respecto al modelo en punto flotante, según advierte el autor.

## Capacidades

- Reconocimiento de fonemas (phone recognition) de audio en coreano, con salida en el phoneset MFA.
- Reconocimiento automático de voz en modo CTC (pipeline `automatic-speech-recognition`), orientado a transcripción fonética y no a texto ortográfico.
- Entrada de audio a 16 kHz mono, normalizado a media cero y varianza unitaria.
- Ejecución en navegador y entornos JavaScript mediante Transformers.js (`AutoModelForCTC` con `dtype: 'q8'`).
- Detección de errores de lectura y repeticiones en narración (caso de uso declarado por el autor).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.
- Capacidad multilingüe: no; el modelo está entrenado específicamente para coreano.

## Casos de uso

- Evaluación de pronunciación en coreano: comparar la secuencia de fonemas producida por el modelo con la transcripción fonética esperada de un texto permite detectar sustituciones, omisiones y adiciones, útil en herramientas de aprendizaje de idiomas.
- Detección de repeticiones y lecturas añadidas en narración: es el caso de uso original del autor; el modelo permite alinear fonemas con el guion y señalar tramos repetidos en grabaciones de audiolibros o doblaje.
- Análisis de fluidez lectora: la salida fonética posibilita medir pausas, vacilaciones y errores en lectura en voz alta para investigación en fonética o logopedia.
- Aplicaciones web sin backend pesado: al estar en ONNX int8 y ser compatible con Transformers.js, puede ejecutarse en el navegador del usuario, lo que reduce costes de servidor y mejora la privacidad del audio.
- Preprocesado para pipelines de alineamiento forzado: la transcripción fonética sirve como entrada a herramientas de alineación (tipo MFA) en flujos de subtitulado o análisis acústico.
- Prototipado rápido en edge: con 0,4 GB de repositorio y cuantización int8, encaja en dispositivos con recursos limitados para experimentación con reconocimiento fonético coreano.
- Investigación en errores de pronunciación L2: el paper citado por los autores originales compara patrones de error de aprendices de coreano con cinco lenguas maternas distintas, y este modelo puede reproducir ese tipo de análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con cuantización int8 y aproximadamente 300M de parámetros, el peso de los pesos ronda los 300 MB, por lo que la huella de memoria es modesta.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 1-2 GB de memoria libre debería bastar, incluidas GTX 1650, RTX 3050 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas consumer actuales gracias a la cuantización int8.
- Opciones de despliegue: Transformers.js (soporte declarado), ONNX Runtime (formato nativo), y potencialmente otros runtimes compatibles con ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| chegrowk/ko-phone-int8 | ~300M | no disponible | coreano | Apache-2.0 | ONNX int8 |
| slplab/wav2vec2-xls-r-300m_phone-mfa_korean | ~300M | no disponible | coreano | Apache-2.0 | PyTorch (safetensors/bin) |
| facebook/wav2vec2-xls-r-300m | ~300M | no disponible | multilingüe (preentrenamiento) | Apache-2.0 | PyTorch |

La comparación principal es con su modelo de origen: misma arquitectura y licencia, pero esta versión ofrece cuantización int8 y formato ONNX para despliegue ligero, a cambio de una ligera pérdida de fidelidad numérica. Frente a wav2vec2-xls-r-300m genérico, este modelo está especializado en fonemas coreanos y no produce transcripción ortográfica. No se dispone de comparativas de rendimiento con otros modelos de reconocimiento fonético coreano en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un corpus de habla leída nativa, puede rendir peor con habla espontánea, acentos regionales o audio ruidoso.
- Riesgo de alucinación: en modelos CTC de reconocimiento fonético el riesgo se manifiesta como fonemas espurios o sustituciones, especialmente en segmentos de silencio o ruido.
- Limitación de idioma: solo coreano; no es un modelo multilingüe.
- Salida fonética, no textual: no debe usarse esperando palabras o frases ortográficas.
- La cuantización int8 modifica las salidas numéricas respecto al modelo original; para aplicaciones sensibles a la precisión conviene validar contra la versión en punto flotante.
- La model card original no especifica los términos de los datos de entrenamiento, lo que puede ser relevante para auditorías de procedencia.
- Licencia Apache-2.0 permite uso comercial, pero se distribuye "as is", sin garantías.
- No se documentan métricas de calidad (WER, PER) en esta versión, por lo que su rendimiento real debe evaluarse en el dominio de destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chegrowk/ko-phone-int8
- Modelo original: https://huggingface.co/slplab/wav2vec2-xls-r-300m_phone-mfa_korean
- Modelo base de preentrenamiento: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Perfil del autor del modelo original (gestión): https://huggingface.co/excalibur12
- Referencia citada (ICPhS 2023): Yeo, E., Ryu, H., Lee, J., Kim, S., & Chung, M. (2023). Comparison of L2 Korean pronunciation error patterns from five L1 backgrounds by using automatic phonetic transcription. Proceedings of the 20th International Congress of Phonetic Sciences, pp. 2696–2700.
