# bhanuprakashg/voice-amount-guard-whisper-lora

## Resumen

Voice-amount-guard-whisper-lora es un adaptador LoRA (r=32) sobre openai/whisper-small, desarrollado por bhanuprakashg, orientado a un nicho muy concreto: el reconocimiento de cantidades monetarias dictadas por voz en el contexto de banca (por ejemplo, "one fifty" para referirse a 150). El modelo no transcribe numeros como digitos, sino que emite la cantidad en palabras, de modo que un parser posterior del proyecto la convierte a valor numerico.

El adaptador se entrena sobre habla sintetica generada con Kokoro-82M usando voces de bolsa, complementada con 600 frases de Banking77 que no contienen importes, con el objetivo de que el modelo no invente cifras cuando no las hay. El proyecto se presenta explicitamente como investigacion y pieza de portafolio, no como un control de pagos en produccion.

La relevancia es acotada pero interesante como caso de estudio: muestra como un adaptador pequeno sobre un modelo base de 244 millones de parametros puede especializarse en un dominio estrecho (importes hablados) y mejorar la exactitud de extraccion frente al Whisper small original, a costa de cierta perdida de rendimiento en habla real. El repo ocupa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32) sobre openai/whisper-small (transformer encoder-decoder) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base whisper-small tiene unos 244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de whisper-small; la model card no la especifica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre habla sintetica en ingles y frases de Banking77 en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 aplicado sobre openai/whisper-small, un transformer encoder-decoder para reconocimiento automatico del habla. El adaptador se entrena con la libreria PEFT y se distribuye como pesos safetensors independientes del modelo base, que debe cargarse por separado.

Los datos de entrenamiento son habla sintetica generada con Kokoro-82M usando voces de bolsa, correspondiente a peticiones bancarias, mas 600 frases de Banking77 sin importes. La version v2 corrige problemas de la v1 (que se entrenaba solo con habla sintetica, con learning rate mas alto y 3 epocas, y que obtenia 0,81 en el conjunto held-out e inventaba palabras numericas en habla real con WER 0,334). La v2 reduce ese olvido, aunque el WER en habla real sigue por encima del modelo sin tocar. El modelo incorpora ademas un mecanismo de "confirmar cuando hay duda": un umbral sobre la probabilidad minima de los tokens numericos que solicita confirmacion al interlocutor en casos de baja confianza. No se documentan detalles sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla especializado en importes dictados en ingles, con salida en palabras ("one fifty").
- Extraccion de cantidades monetarias en peticiones bancarias de cinco intenciones plantilla.
- Discriminacion entre peticiones con importe y sin importe (entrenado con frases de Banking77 sin cifras para evitar invenciones).
- Mecanismo de confirmacion cuando la confianza en los tokens numericos es baja.
- No se documentan capacidades de tool calling, agentes, vision, audio adicional ni modo de razonamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipo de toma de datos de importes en banca telefonica: el adaptador transcribe la cantidad dictada en palabras y un parser la convierte a numero, reduciendo errores frente a la transcripcion directa.
- Investigacion sobre especializacion de ASR con LoRA: sirve como referencia reproducible para estudiar como un adaptador pequeno mejora la exactitud en un dominio estrecho.
- Evaluacion de estrategias de "confirmar cuando hay duda": el umbral de confianza sobre tokens numericos es un ejemplo practico de gestion de incertidumbre en ASR.
- Generacion de datos sinteticos para ASR: el pipeline con Kokoro-82M y Banking77 puede reutilizarse para crear conjuntos de entrenamiento en otros dominios verticales.
- Pruebas de regresion de pipelines de voz a texto en entornos de banca: permite comparar exactitud de importes entre versiones de adaptadores (v1 frente a v2).
- Docencia y portafolio: caso completo de entrenamiento, evaluacion y analisis de limitaciones con metricas concretas.

## Benchmarks y rendimiento

Resultados publicados en la model card (300 clips por conjunto, una semilla):

| Conjunto | Importe exacto (adaptador) | Whisper small sin tocar |
|---|---|---|
| test (voces y patrones familiares) | 0,997 | 0,85 |
| held-out (voces y beneficiarios no vistos, dos patrones de importe no vistos) | 0,973 | 0,88 |
| habla real, WER (numeros eliminados) | 0,240 | 0,202 |

Comportamiento del umbral de confirmacion:

| Conjunto | Peticiones que piden confirmacion | Importes erroneos silenciosos |
|---|---|---|
| test | 11,7 % | 0 % |
| held-out | 35,3 % | 1,7 % [0,5 %, 3,0 %] (2,7 % sin confirmacion) |

La version v1 obtenia 0,81 en held-out (0,33 en el patron no visto "one point five k") y WER de 0,334 en habla real.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un adaptador sobre whisper-small (unos 244 M de parametros), la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el modelo base en fp16; A100 o H100 no son necesarias.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre openai/whisper-small), vLLM no aplica a ASR; se puede servir con pipelines de transformers o con servidores de inferencia compatibles con PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voice-amount-guard-whisper-lora | Adaptador LoRA sobre whisper-small (~244 M) | No disponible | ASR especializado en importes bancarios | Apache 2.0 | Hugging Face |
| openai/whisper-small | ~244 M | No disponible | ASR general | Apache 2.0 | Hugging Face |
| openai/whisper-base | ~74 M | No disponible | ASR general | Apache 2.0 | Hugging Face |
| openai/whisper-medium | ~769 M | No disponible | ASR general | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores especializados en importes hablados en la informacion proporcionada.

## Limitaciones y advertencias

- Las voces sinteticas de entrenamiento son mas limpias que las de interlocutores reales; el rendimiento en habla real es peor (WER 0,240 frente a 0,202 del modelo sin tocar).
- Persiste cierto olvido catastrofico: el WER en habla real supera al del Whisper small original.
- Los clips reales publicos usados para evaluacion no tienen etiquetas de importe, por lo que solo se mide WER, no exactitud de cantidades.
- Solo cubre cinco intenciones plantilla y un unico idioma de entrenamiento (ingles).
- Los resultados se basan en una sola semilla y 300 clips por conjunto; la variabilidad estadistica no se documenta en detalle.
- La senal de confianza es "cruda" segun el propio autor y el umbral no ofrece garantias: en held-out quedan importes erroneos silenciosos en el 1,7 % de los casos.
- El proyecto es investigacion y portafolio; no debe usarse como control de pagos ni como unico mecanismo de validacion de importes.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no valida su idoneidad para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhanuprakashg/voice-amount-guard-whisper-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/bhanuprakashg/voice-amount-guard-data
- Modelo base: https://huggingface.co/openai/whisper-small
- Modelo de sintesis de voz usado: Kokoro-82M (referenciado en la model card; enlace no disponible)
- Dataset Banking77 (referenciado en la model card; enlace no disponible)
- PolyAI/minds14 y google/fleurs (usados solo para evaluacion; enlaces no disponibles)
