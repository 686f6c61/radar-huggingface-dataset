# ks46/CosyVoice-Vi

## Resumen

CosyVoice-Vi es un ajuste fino (fine-tuning) piloto del modelo de síntesis de voz Fun-CosyVoice3-0.5B-2512, desarrollado por el usuario ks46 sobre la base de FunAudioLLM. El objetivo es dotar a CosyVoice3 de capacidad de habla en vietnamita, idioma no cubierto por el checkpoint original. Se trata de un experimento de investigación, no de un modelo finalizado ni listo para producción, tal y como advierte el propio autor en la model card.

El ajuste se limita al módulo LLM del pipeline (el que transforma texto en tokens de habla); el modelo de flujo, el vocoder HiFT y el tokenizador de audio se heredan sin modificar del modelo base. El entrenamiento se realizó durante 2 épocas sobre el corpus InfoRe1 (unas 25 horas de audio de un único hablante, con licencia CC BY 4.0), empleando 2 GPUs RTX 3090, Adam con learning rate 1e-5 y precisión mixta.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de adaptación lingüística de un TTS open source de 0.5B parámetros; por otro, sirve de referencia metodológica (evaluación con CER sobre frases retenidas usando PhoWhisper-large) para quien quiera replicar el proceso con otros idiomas o hablantes. El modelo base es de tipo transformer con arquitectura CosyVoice3, aunque los detalles completos de la misma no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CosyVoice3 (pipeline TTS: LLM texto→tokens de habla, modelo de flujo, vocoder HiFT y tokenizador de audio); ajuste fino solo del módulo LLM |
| Parametros totales | 0.5B (modelo base Fun-CosyVoice3-0.5B-2512) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi); el modelo base no habla vietnamita segun la model card |
| Licencia | cc-by-4.0 (pesos derivados de un modelo base Apache-2.0 entrenado sobre datos CC BY 4.0) |
| Formato de pesos | checkpoints PyTorch (.pt); el checkpoint relevante es `llm/epoch_1_whole.pt` |
| Tamano del repositorio | 2.1 GB |
| Libreria | cosyvoice |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

CosyVoice3 es un sistema TTS compuesto por varias etapas: un módulo LLM que convierte texto en tokens de habla, un modelo de flujo (flow matching) que transforma esos tokens en mel-espectrogramas y un vocoder HiFT que genera la forma de onda final, además de un tokenizador de audio. En este ajuste solo se entrena el módulo LLM (texto → tokens de habla); el resto de componentes permanece congelado y se hereda del checkpoint Fun-CosyVoice3-0.5B-2512.

El entrenamiento se realizó durante 2 épocas sobre InfoRe1 (aproximadamente 25 horas de audio de un único hablante, licencia CC BY 4.0, dataset `doof-ferb/infore1_25hours`), con optimizador Adam, learning rate 1e-5, precisión mixta (AMP) y 2 GPUs RTX 3090. La evaluación se hizo con CER sobre 91 frases retenidas de InfoRe1 transcritas con PhoWhisper-large: el modelo base da CER 1.00 (no habla vietnamita), la época 0 da 0.046, el checkpoint `llm/epoch_1_whole.pt` da 0.029 y el suelo de ASR sobre las grabaciones reales es 0.006. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, RLHF/DPO) en la información disponible.

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita mediante inferencia zero-shot con un prompt de audio en vietnamita.
- Clonación de voz zero-shot: al usar `inference_zero_shot` con un prompt, el modelo condiciona el timbre y estilo al audio de referencia.
- Generación de habla a partir de texto normalizado a forma hablada (spoken-form) en vietnamita y codificación NFC; requiere `text_frontend=False`.
- Reemplazo del módulo LLM del modelo base, manteniendo flujo, vocoder y tokenizador originales.
- Evaluación de calidad mediante CER con ASR externo (PhoWhisper-large) sobre frases retenidas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá del prompt de voz.

## Casos de uso

- Investigación en adaptación lingüística de TTS: sirve como referencia reproducible para añadir un idioma nuevo a CosyVoice3 entrenando solo el módulo LLM durante pocas épocas y evaluando con CER sobre frases retenidas.
- Generación de voz para un único hablante en vietnamita: con las 25 horas de InfoRe1 y un prompt de audio, se puede sintetizar habla con el timbre del hablante de entrenamiento en prototipos de locución.
- Pruebas de concepto de doblaje o narración en vietnamita: el pipeline zero-shot permite generar borradores de audio para validar viabilidad antes de invertir en un modelo de producción.
- Evaluación comparativa de frontends de texto: al exigir texto normalizado a forma hablada, el modelo es útil para medir el impacto del preprocesado (normalización, NFC) en la inteligibilidad del TTS.
- Benchmarking de ASR para vietnamita: el conjunto `eval/` con frases sintetizadas y sus puntuaciones permite comparar sistemas ASR (por ejemplo, PhoWhisper-large) sobre habla generada.
- Docencia y experimentación con GPUs de consumo: al entrenarse en 2× RTX 3090, el flujo completo es replicable en hardware asequible para laboratorios pequeños.

## Benchmarks y rendimiento

| Checkpoint | CER en 91 frases retenidas de InfoRe1 (PhoWhisper-large) |
|---|---|
| Modelo base | 1.00 (no habla vietnamita) |
| Época 0 | 0.046 |
| `llm/epoch_1_whole.pt` | 0.029 |
| Suelo de ASR sobre grabaciones reales | 0.006 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo TTS y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 0.5B parámetros y el repositorio ocupa 2.1 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo, aunque no se detalla la VRAM exacta.
- GPU recomendadas: el entrenamiento se realizó en 2× RTX 3090; para inferencia se espera que una sola RTX 3090 o equivalente sea suficiente, si bien no se documenta.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090 y GPUs con VRAM similar; no se especifica el mínimo exacto.
- Opciones de despliegue: librería `cosyvoice` con `inference_zero_shot`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CosyVoice-Vi (ks46) | 0.5B | no disponible | vietnamita | cc-by-4.0 | Hugging Face (pilot) |
| Fun-CosyVoice3-0.5B-2512 (FunAudioLLM) | 0.5B | no disponible | no disponible (no habla vietnamita según la model card) | Apache-2.0 | Hugging Face |
| Otros TTS multilingües de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo piloto de investigación: el propio autor indica que no es un modelo terminado ni listo para producción.
- Entrenado sobre un único hablante (InfoRe1), por lo que la diversidad de voces y estilos es muy limitada.
- El modelo base no habla vietnamita; la calidad en otros idiomas no está garantizada tras el ajuste.
- Requiere texto normalizado a forma hablada en vietnamita y codificación NFC, además de `text_frontend=False`; un preprocesado incorrecto degrada la salida.
- La evaluación se basa en un único conjunto de 91 frases y un único ASR (PhoWhisper-large), lo que limita la generalización de las cifras de CER.
- Riesgo de alucinación acústica y artefactos propios de TTS zero-shot, especialmente con prompts de voz fuera de dominio.
- Licencia cc-by-4.0 sobre pesos derivados de un modelo base Apache-2.0 entrenado con datos CC BY 4.0; se exige atribución tanto al modelo base como al dataset InfoRe1. Verificar compatibilidad para uso comercial.
- Sin datos publicados sobre sesgos, latencia, throughput ni cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ks46/CosyVoice-Vi
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Dataset InfoRe1: https://huggingface.co/datasets/doof-ferb/infore1_25hours
