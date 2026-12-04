# Emin009/hassaniya-independence-day-scratch-tts-v2

## Resumen

Hassaniya Independence Day Speech Reader es un modelo acústico de síntesis de voz (text-to-speech) desarrollado por el usuario Emin009 para el Nouakchott AI Build 66th Independence Day AI Challenge. Se trata de un modelo FastSpeech2 de 11,67 millones de parámetros entrenado desde cero sobre una única grabación de estudio, con el objetivo concreto de leer las nueve frases en hassaniya incluidas en el fichero `speech.json` del repositorio. No es un modelo de propósito general: su ámbito de aplicación está deliberadamente acotado a ese conjunto de frases.

El modelo emplea una arquitectura acústica FastSpeech2 con LayerNorm y un checkpoint en FP32, y se combina en inferencia con el vocoder preentrenado Vocos de 24 kHz para generar audio WAV mono. La inferencia no requiere clip de referencia, lo que lo distingue de aproximaciones de clonación de voz zero-shot. El repositorio ocupa 0,1 GB y se distribuye bajo licencia MIT.

Su relevancia es principalmente lingüística y de preservación: el hassaniya es una variedad del árabe hablada en Mauritania y zonas del Sáhara, con escasa representación en recursos de TTS. El modelo demuestra que es posible construir un lector de voz funcional para un dominio muy restringido con una sola grabación, aunque su rendimiento fuera de las frases de entrenamiento es limitado (72,2 % de tasa de error de caracteres en la prueba de texto no visto).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acústico) con LayerNorm; vocoder Vocos 24 kHz |
| Parámetros totales | 11,67 M (modelo acústico) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantización | no disponible; checkpoint en FP32 |
| Idiomas soportados | hassaniya (etiquetado como `ar` en metadatos); árabe |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoint incluido en el repositorio; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un sistema TTS de dos etapas: un modelo acústico FastSpeech2 de 11,67 M de parámetros que predice representaciones mel desde texto, y el vocoder preentrenado Vocos de 24 kHz que convierte el mel en forma de onda de audio. El modelo acústico incorpora LayerNorm y se publica como checkpoint FP32. La inferencia se realiza mediante el script `read_speech.py`, que carga el checkpoint desde cero junto con el vocoder y genera un WAV mono a 24 kHz; admite selección de dispositivo (`--device cpu`).

El entrenamiento se realizó desde cero sobre una única grabación de estudio, con el objetivo explícito de leer las nueve frases hassaniya de `speech.json`. No se documenta en la model card el número de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO; tampoco se describen innovaciones técnicas adicionales más allá del uso de LayerNorm y del vocoder externo. La evaluación de liberación reporta, sobre los nueve segmentos de habla suministrados, un L1 medio de mel crudo de 0,0024 y cero fotogramas de deriva temporal; la lectura de comprobación REL8 midió 3,23 % CER y 11,9 % WER sobre ese mismo conjunto.

## Capacidades

- Síntesis de voz (text-to-speech) para hassaniya, limitada a las nueve frases de `speech.json`.
- Lectura sin clip de referencia en tiempo de inferencia (no es clonación zero-shot).
- Generación de audio WAV mono a 24 kHz mediante el vocoder Vocos.
- Ejecución en CPU o GPU según el flag `--device`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe: no disponible; el alcance es hassaniya/árabe.

## Casos de uso

- Demostración de preservación lingüística: leer las nueve frases hassaniya del repositorio para ilustrar la viabilidad de TTS en una variedad con pocos recursos, usando el script incluido y el vocoder Vocos.
- Evaluación acústica controlada: comparar el mel generado con la grabación de estudio original mediante la métrica L1 reportada (0,0024) para validar la fidelidad del modelo acústico en un entorno de investigación.
- Prueba de concepto para retos y hackathones: servir como base reproducible en el Nouakchott AI Build 66th Independence Day AI Challenge, dado que el entrenamiento parte de una sola grabación y el pipeline es ejecutable con `pip install -r requirements.txt`.
- Generación de audio de referencia para anotación: producir lecturas de las frases conocidas para etiquetar o comparar corpus hassaniya en proyectos de documentación lingüística.
- Validación de pipelines TTS de bajo coste: integrar el modelo acústico con Vocos en un flujo de dos etapas para medir latencia y calidad en CPU, útil para prototipos en hardware modesto.
- Estudio de degradación fuera de dominio: utilizar la prueba de texto no visto (72,2 % CER) como referencia para cuantificar cómo se comporta un modelo entrenado con datos mínimos ante entradas nuevas.

## Benchmarks y rendimiento

| Métrica | Conjunto evaluado | Resultado |
|---|---|---|
| CER (REL8 read-back) | Nueve segmentos de `speech.json` | 3,23 % |
| WER (REL8 read-back) | Nueve segmentos de `speech.json` | 11,9 % |
| L1 medio de mel crudo | Nueve segmentos de `speech.json` | 0,0024 |
| Deriva temporal | Nueve segmentos de `speech.json` | 0 fotogramas |
| CER en texto no visto | Prueba de texto no visto | 72,2 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint acústico es de 11,67 M de parámetros en FP32 (aproximadamente 47 MB de pesos) más el vocoder Vocos de 24 kHz.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, con amplio margen; también funciona en CPU mediante `--device cpu`.
- Opciones de despliegue: scripts propios del repositorio (`read_speech.py`) con Vocos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; el demo de referencia dura 43,89 segundos de audio en WAV mono a 24 kHz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hassaniya Independence Day Speech Reader (Emin009) | 11,67 M (acústico) | no aplica | 3,23 % CER en dominio; 72,2 % CER fuera de dominio | MIT | Hugging Face |
| Alternativas comparables de TTS para árabe/hassaniya | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (TTS para hassaniya o árabe con alcance restringido) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo solo está entrenado para leer las nueve frases de `speech.json`; su uso con cualquier otro texto produce resultados deficientes (72,2 % CER en la prueba de texto no visto).
- Riesgo alto de alucinación o audio ininteligible fuera del dominio de entrenamiento; no debe emplearse en producción con entradas libres.
- Entrenado con una única grabación de estudio, lo que limita la diversidad de hablantes, estilos y condiciones acústicas.
- Sesgos conocidos: no documentados en la model card; al derivarse de una sola voz, reproduce sus características y posibles particularidades dialectales.
- Limitaciones de idioma: alcance hassaniya/árabe; no hay soporte multilingüe documentado.
- Licencia MIT para el checkpoint, el código y los scripts; el vocoder Vocos upstream también es MIT, por lo que el uso comercial está permitido según la información disponible, sin restricciones adicionales documentadas.
- El rendimiento reportado (3,23 % CER) corresponde al conjunto de frases de entrenamiento y no es extrapolable a texto nuevo.
- No se especifica el formato exacto de los pesos ni la reproducibilidad completa del entrenamiento (datos, hiperparámetros).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emin009/hassaniya-independence-day-scratch-tts-v2
- Demo de audio (43,89 s, WAV mono 24 kHz): https://huggingface.co/Emin009/hassaniya-independence-day-scratch-tts-v2/blob/main/speech.wav
- Fichero de frases de entrenamiento: https://huggingface.co/Emin009/hassaniya-independence-day-scratch-tts-v2/blob/main/speech.json
- Vocoder Vocos 24 kHz: https://huggingface.co/charactr/vocos-mel-24khz
- Licencia MIT: https://spdx.org/licenses/MIT.html
