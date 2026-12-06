# Lucasgitguy-co/RE-USE-Lite-Inworld

## Resumen

RE-USE-Lite-Inworld es un modelo de mejora de voz (speech enhancement) de tipo audio-a-audio, desarrollado por el usuario Lucasgitguy-co como un ajuste fino del checkpoint publicado RE-USE Lite. Su proposito es limpiar grabaciones de voz eliminando ruido de fondo y artefactos, con un enfasis adicional en el aislamiento de voz gracias a objetivos auxiliares generados por Inworld Voice Isolator durante el entrenamiento. Con solo 2.382.659 parametros, es un modelo extremadamente ligero pensado para inferencia offline en CPU, CUDA o Apple MPS.

El modelo se apoya en una arquitectura basada en Mamba (segun las etiquetas del repositorio) organizada en cuatro bloques, heredada del modelo base. El ajuste fino se realizo sobre el dataset VoiceBank-DEMAND a 16 kHz, con ejemplos adicionales remuestreados a 8, 24 y 48 kHz, y emplea tanto el profesor original de RE-USE como el profesor de Inworld en la funcion de perdida. La relevancia actual radica en que demuestra que un modelo de menos de 2,4 millones de parametros puede lograr mejoras medibles en PESQ y SI-SDR frente a su version base, lo que lo hace viable para despliegue en dispositivos con recursos muy limitados.

La licencia es openmdw-1.1 (no estandar), con componentes Apache 2.0 identificados en el fichero NOTICE. El modelo solo declara soporte para ingles y esta orientado a la mejora de voz, no a la generacion de texto ni a tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Mamba, cuatro bloques (heredada de RE-USE Lite) |
| Parametros totales | 2.382.659 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por canales y tramas, no texto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; existe repo GGUF y repo MLX |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (con componentes Apache 2.0 indicados en NOTICE) |
| Formato de pesos | safetensors (original), GGUF, MLX |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base RE-USE Lite: una red de cuatro bloques basada en Mamba orientada a la mejora de voz, que procesa cada canal de audio de forma independiente y preserva la frecuencia de muestreo y el numero de canales de la entrada (soporta grabaciones de 8 a 48 kHz). El modelo no es un transformer de lenguaje ni un modelo generativo de texto; es un modelo audio-a-audio que transforma una senal degradada en una version limpia.

El ajuste fino se realizo en una GPU NVIDIA L4 en Modal durante 1.600 pasos de AdamW con tamano de lote de dos. Los objetivos de entrenamiento combinaron: (1) objetivos generados offline por Inworld v1 para 1.024 recortes de entrenamiento de VoiceBank-DEMAND a 16 kHz con ruido de fondo, usados en una de cada cuatro iteraciones y emparejados con objetivos limpios e Inworld; (2) el resto de lotes con voz limpia emparejada y el profesor original de RE-USE a 8 y 16 kHz; y (3) el profesor original a 24 y 48 kHz con ejemplos remuestreados. El checkpoint del paso 1.600 fue el de menor perdida de validacion de los cuatro guardados. No se realizo una ablacion solo con datos limpios para aislar la contribucion de Inworld, por lo que el experimento mide el efecto combinado del ajuste fino, la nueva perdida y ambos profesores.

## Capacidades

- Mejora de voz (speech enhancement): elimina ruido de fondo y artefactos de grabaciones de voz.
- Aislamiento de voz: los objetivos auxiliares de Inworld refuerzan la separacion de la voz respecto al ruido.
- Procesamiento audio-a-audio offline: recibe un fichero o directorio de audio y escribe WAV en coma flotante.
- Preservacion de frecuencia de muestreo y canales: soporta entradas de 8 a 48 kHz y procesa cada canal de forma independiente.
- Seleccion automatica de dispositivo: CUDA, Apple MPS o CPU.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es exclusivamente un modelo de audio.
- Capacidad multilingue: no disponible; solo declara ingles.

## Casos de uso

- Limpieza de grabaciones de podcast y entrevistas: el modelo procesa ficheros WAV completos y devuelve audio en coma flotante con la misma frecuencia y canales, adecuado para postproduccion de voz hablada en ingles.
- Preprocesado para pipelines de reconocimiento automatico del habla (ASR): al mejorar la relacion senal-ruido (SI-SDR) y PESQ, reduce errores de transcripcion en grabaciones ruidosas antes de pasarlas a un motor ASR.
- Videollamadas y VoIP en dispositivos de borde: con 2,38 millones de parametros y soporte de CPU y Apple MPS, puede ejecutarse en portatiles o dispositivos sin GPU dedicada para suprimir ruido en tiempo casi real por tramas.
- Restauracion de archivos historicos o de baja calidad: el modelo mantiene calidad en 8 kHz (PESQ 3,7267 en la evaluacion), util para digitalizar grabaciones telefonicas o de banda estrecha.
- Aislamiento de voz para doblaje y produccion audiovisual: la supervision adicional de Inworld orienta el modelo a separar voz de ruido de fondo, util para extraer locuciones antes de mezclar.
- Investigacion en modelos ligeros de audio: sirve como referencia reproducible de ajuste fino con profesores multiples y como base para experimentos de destilacion en speech enhancement.

## Benchmarks y rendimiento

Resultados de la evaluacion retenida sobre 824 enunciados del test de VoiceBank-DEMAND, comparando el checkpoint publicado RE-USE Lite con el ajuste fino. PESQ en modo wideband a 16 kHz y narrowband a 8 kHz; puntuaciones mas altas son mejores.

| Condicion | Metrica | RE-USE Lite | Fine-tune | Cambio |
|---|---|---:|---:|---:|
| 16 kHz | PESQ | 2,8220 | 2,9603 | +0,1383 |
| 16 kHz | ESTOI | 0,8654 | 0,8652 | -0,0001 |
| 16 kHz | SI-SDR (dB) | 18,5040 | 18,8511 | +0,3471 |
| 16 kHz | DNSMOS overall | 3,2249 | 3,2277 | +0,0028 |
| 16 kHz | DNSMOS speech | 3,5008 | 3,4889 | -0,0119 |
| 16 kHz | DNSMOS background | 4,0507 | 4,0810 | +0,0303 |
| 8 kHz | PESQ | 3,6685 | 3,7267 | +0,0582 |
| 8 kHz | ESTOI | 0,8619 | 0,8628 | +0,0009 |
| 8 kHz | SI-SDR (dB) | 18,6405 | 18,7739 | +0,1334 |
| 8 kHz | DNSMOS overall | 3,2058 | 3,1999 | -0,0058 |
| 8 kHz | DNSMOS speech | 3,4734 | 3,4670 | -0,0064 |
| 8 kHz | DNSMOS background | 4,0681 | 4,0720 | +0,0039 |
| 16 kHz + degradacion | PESQ | 1,9940 | 2,0562 | +0,0623 |
| 16 kHz + degradacion | ESTOI | 0,7081 | 0,7076 | -0,0005 |
| 16 kHz + degradacion | SI-SDR (dB) | 0,6128 | 0,8329 | +0,2201 |
| 16 kHz + degradacion | DNSMOS overall | 3,1078 | 3,0952 | -0,0126 |
| 16 kHz + degradacion | DNSMOS speech | 3,3949 | 3,3696 | -0,0254 |
| 16 kHz + degradacion | DNSMOS background | 4,0306 | 4,0549 | +0,0243 |

La condicion "degradacion" aplica la receta determinista del proyecto original (reverberacion, filtrado paso bajo y clipping). Las pruebas cubren dos hablantes ingleses retenidos; no se midieron preferencias perceptuales en escucha, calidad a frecuencias altas ni la puerta de velocidad original en Apple M4.

## Requisitos de hardware

- VRAM estimada: muy baja; con 2,38 millones de parametros el modelo ocupa del orden de decenas de MB en precision completa, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU CUDA (el entrenamiento se hizo en NVIDIA L4); tambien funciona en Apple MPS y CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en iGPU, dado el tamano minimo.
- Opciones de despliegue: script de inferencia PyTorch incluido en el paquete; existen repos GGUF y MLX para otros runtimes.
- Latencia y throughput: no disponibles en la informacion proporcionada; no se midio la puerta de velocidad original en Apple M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PESQ 16 kHz | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| RE-USE-Lite-Inworld | 2.382.659 | no aplica | 2,9603 | openmdw-1.1 | Hugging Face (original, GGUF, MLX) |
| RE-USE Lite (base) | no disponible | no aplica | 2,8220 | no disponible | Hugging Face |
| Otros modelos de speech enhancement | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de otros modelos de mejora de voz comparables, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara ni evalua su comportamiento en otros idiomas.
- La evaluacion cubre unicamente dos hablantes ingleses retenidos; la generalizacion a otras voces, acentos o condiciones acusticas no esta medida.
- No se realizo una ablacion solo con datos limpios, por lo que no se puede aislar cuanto de la mejora se debe especificamente a la destilacion de Inworld.
- La licencia openmdw-1.1 no es una licencia estandar de codigo abierto; es necesario revisar el fichero LICENSE y NOTICE antes de uso comercial, ya que los terminos del modelo original y las atribuciones aplican.
- Riesgo de artefactos o sobre-suavizado en condiciones no vistas: el modelo se entreno con una receta de degradacion concreta y puede degradar la senal en escenarios fuera de distribucion.
- No se midieron preferencias perceptuales en pruebas de escucha ni la calidad a 24 y 48 kHz, aunque el modelo acepta esas frecuencias.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier expectativa en ese sentido es incorrecta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-Inworld
- Modelo base RE-USE Lite: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite
- Repo GGUF: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-Inworld-GGUF
- Repo MLX: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-Inworld-MLX
- Proyecto de entrenamiento original: https://github.com/Gitguy268/re-use-lite
- Codigo, entrenamiento y evaluacion: https://github.com/Gitguy268/re-use-lite-inworld
- Pesos de Inworld Voice Isolator: https://huggingface.co/inworld/voice-isolator
- Implementacion de Inworld: https://github.com/inworld-ai/voice-isolator
- Dataset VoiceBank-DEMAND 16k: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
