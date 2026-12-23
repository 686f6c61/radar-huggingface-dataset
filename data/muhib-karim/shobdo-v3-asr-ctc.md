# muhib-karim/shobdo-v3-asr-ctc

## Resumen

Shobdo-ASR-v3-CTC es un modelo de reconocimiento automático del habla (ASR) en bengalí, desarrollado por Muhib Karim y publicado en Hugging Face. Se trata de un fine-tuning de `facebook/w2v-bert-2.0` (Meta) con una cabeza CTC, orientado a transcripción de voz en bengalí (bn) con soporte opcional de rescoring mediante un modelo de lenguaje KenLM de 5-gramas (`muhib-karim/shobdo-v3-rescorer`) y exportación dinámica a ONNX en INT8.

El modelo cuenta con 605.790.125 parámetros y se distribuye bajo licencia Apache-2.0, con un enfoque de "clean-room" respecto al corpus y los splits de evaluación. Es relevante porque cubre un idioma de bajos recursos como el bengalí con un checkpoint evaluado de forma explícita en cinco conjuntos held-out (FLEURS, SUBAK.KO, Ben-10 y Common Voice), incluyendo condiciones de ruido telefónico a 5 dB SNR y dialectos regionales de Bangladés.

La versión publicada corresponde a Shobdo v3.5.0 y el checkpoint evaluado es el step 2401, con un WER compuesto del 39,03 % sobre los cinco splits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT con cabeza CTC (`Wav2Vec2BertForCTC`) |
| Parametros totales | 605.790.125 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX INT8 dinamico (soporte de exportacion); no se detallan otras |
| Idiomas soportados | bengali (bn) |
| Licencia | Apache-2.0 (modelo y codigo Shobdo v3); modelo base MIT |
| Formato de pesos | safetensors (libreria transformers); exportacion ONNX disponible |

## Arquitectura y entrenamiento

El modelo parte de `facebook/w2v-bert-2.0`, un encoder de tipo Wav2Vec2-BERT que combina un front-end convolucional de extraccion de caracteristicas con un transformer sobre representaciones de audio, y anade una cabeza de clasificacion CTC (`Wav2Vec2BertForCTC`) para producir transcripciones sin necesidad de un decoder autorregresivo. El entrenamiento es un fine-tuning supervisado sobre datos de voz en bengalí, sin que la informacion disponible detalle el numero de tokens, horas de audio ni si se aplico RLHF o DPO (no aplica en un modelo CTC).

Los datasets citados en la model card son `muhib-karim/shobdo-v3-asr-corpus`, `amithm3/shrutilipi`, `SUST-CSE-Speech/SUBAK.KO`, `fsicoli/common_voice_22_0`, `bengaliAI/Ben-10` y `google/fleurs`. Como innovaciones tecnicas destacables, la model card menciona el rescoring opcional con un KenLM de 5-gramas (`muhib-karim/shobdo-v3-rescorer`) sobre la salida CTC y la exportacion a ONNX con cuantizacion INT8 dinamica. El checkpoint evaluado es el step 2401, con un WER compuesto del 39,03 % sobre los cinco splits held-out.

## Capacidades

- Reconocimiento automatico del habla en bengali (bn) mediante salida CTC.
- Transcripcion de audio limpio y de audio telefonico con ruido (evaluado a 5 dB SNR en SUBAK.KO).
- Rescoring opcional con modelo de lenguaje KenLM de 5-gramas para reducir errores de decodificacion.
- Exportacion a ONNX con cuantizacion INT8 dinamica para despliegue en entornos con recursos limitados.
- Evaluacion en dialectos regionales de Banglades (Ben-10), aunque con rendimiento degradado.
- No dispone de tool calling, function calling, modo agente, vision, audio generativo ni modo de razonamiento: es un modelo puramente ASR.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en bengali: el modelo puede procesar audio telefonico con ruido (evaluado a 5 dB SNR con WER del 41,51 %) y combinarse con el rescorer KenLM para mejorar la precision en produccion.
- Subtitulado y transcripcion de contenido audiovisual en bengali: adecuado para generar subtitulos automaticos sobre audio limpio, donde el WER en FLEURS bn es del 28,25 % y el CER del 6,94 %.
- Sistemas de dictado y voz a texto para usuarios bengali-parlantes: el modelo CTC permite inferencia de un solo paso sin decoder autorregresivo, lo que reduce la latencia frente a modelos seq2seq.
- Procesamiento de corpus de voz para investigacion linguistica: util para transcribir grabaciones de Common Voice y FLEURS y construir datasets etiquetados en bengali.
- Despliegue en dispositivos con recursos limitados: la exportacion ONNX INT8 dinamica permite ejecutar el modelo en CPU o hardware modesto sin GPU dedicada.
- Pipelines de analisis de audio en centros de contacto: integrable via `transformers` o runtime ONNX para alimentar sistemas de analitica de conversaciones en bengali.
- Evaluacion comparativa de ASR en bengali: los cinco splits held-out documentados permiten reproducir y comparar resultados frente a otros modelos del idioma.

## Benchmarks y rendimiento

Resultados declarados por el autor (checkpoint step 2401, WER compuesto 39,03 %; no verificados de forma independiente):

| Split | WER | CER | N |
|---|---|---|---|
| `fleurs_bn_test` (google/fleurs) | 28,25 % | 6,94 % | 100 |
| `subakko_bd_test` (SUST-CSE-Speech/SUBAK.KO) | 31,32 % | 8,00 % | 100 |
| `subakko_noisy_5db` (SUBAK.KO, telefono 5 dB) | 41,51 % | 12,89 % | 100 |
| `ben10_dialect_test` (bengaliAI/Ben-10, dialecto regional BD) | 79,67 % | 37,96 % | 100 |
| `commonvoice_bn_test` (fsicoli/common_voice_22_0) | 31,94 % | 7,81 % | 100 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,4 GB solo para pesos (605,8 M de parametros), mas overhead de activaciones y del front-end convolucional; en la practica se recomienda reservar entre 3 y 5 GB de VRAM para audio de duracion moderada.
- En ONNX INT8 dinamico, el modelo puede ejecutarse en CPU sin GPU dedicada, con un consumo de memoria sensiblemente menor.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (por ejemplo RTX 3060, RTX 4070 o superiores) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100, aunque el modelo es pequeno para aprovecharlas.
- Cabe en GPU consumer: si, dado su tamano de 605,8 M de parametros.
- Opciones de despliegue: `transformers` (`Wav2Vec2BertForCTC` + `Wav2Vec2BertProcessor`), runtime ONNX con exportacion INT8 dinamica, y despliegue via endpoints compatibles con Hugging Face (el tag `endpoints_compatible` esta presente). No se menciona soporte explicito de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Shobdo-ASR-v3-CTC | 605,8 M | no disponible | Apache-2.0 | Fine-tuning de w2v-bert-2.0 para bengali, CTC + KenLM opcional, ONNX INT8 |
| `facebook/w2v-bert-2.0` | no disponible en la informacion | no disponible | MIT | Modelo base multilingue de Meta; no especializado en bengali |
| Shobdo-ASR-v3 (variante no CTC) | no disponible en la informacion | no disponible | Apache-2.0 (segun model card) | Mencionado como referencia en la model card; comparte los cinco splits held-out |

No se dispone de datos de otros modelos ASR especificos de bengali en la informacion proporcionada para una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Rendimiento degradado en dialectos regionales de Banglades: WER del 79,67 % y CER del 37,96 % en Ben-10, muy por encima de los splits estandar.
- El WER empeora notablemente en audio telefonico con ruido a 5 dB SNR (41,51 % frente a 31,32 % en limpio), por lo que en entornos ruidosos conviene aplicar el rescorer KenLM.
- Los resultados de los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- Modelo especializado unicamente en bengali (bn); no soporta otros idiomas.
- Es un modelo CTC sin decoder autorregresivo ni capacidades de razonamiento, tool calling o agentes.
- Riesgo de alucinacion en transcripciones con audio de baja calidad o fuera de dominio; no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache-2.0 para el modelo y el codigo Shobdo v3; el modelo base `facebook/w2v-bert-2.0` es MIT. No se indican restricciones adicionales de uso comercial.
- El tamano del repositorio es de 23,3 GB, lo que puede implicar descargas pesadas si se incluyen artefactos adicionales no detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-asr-ctc
- Rescorer KenLM: https://huggingface.co/muhib-karim/shobdo-v3-rescorer
- Codigo Shobdo: https://github.com/muhib-karim/shobdo
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset Shobdo v3 ASR Corpus: https://huggingface.co/datasets/muhib-karim/shobdo-v3-asr-corpus
- Datasets de evaluacion: https://huggingface.co/datasets/google/fleurs, https://huggingface.co/datasets/SUST-CSE-Speech/SUBAK.KO, https://huggingface.co/datasets/bengaliAI/Ben-10, https://huggingface.co/datasets/fsicoli/common_voice_22_0, https://huggingface.co/datasets/amithm3/shrutilipi
