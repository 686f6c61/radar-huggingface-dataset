# bitsbyteslab/Magpie-TTS-Multilingual-357M-CoreML

## Resumen

Magpie-TTS-Multilingual-357M-CoreML es una conversion a CoreML de los modelos `nvidia/magpie_tts_multilingual_357m` (sintesis de voz) y `nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps` (códec neuronal de audio) realizada por el usuario `bitsbyteslab`. El paquete está diseñado para ejecutarse de forma nativa en el Apple Neural Engine (ANE) mediante `Accelerate.BNNSGraph`, con soporte para iOS 18 o superior y macOS 15 o superior.

El problema que resuelve es la sintesis de voz multilingüe completamente en dispositivo en hardware Apple, sin conexión a red. El bundle ocupa 360,62 MB e incluye el modelo TTS (357 M de parámetros) junto con el códec de audio, con pesos preconpilados en formato `.mlmodelc` de tipo `MLProgram` que emplean intercambio de pesos entre funciones (MultiFunction weight sharing) y una unica cache KV en `MLState`.

Es relevante porque demuestra una ejecución práctica de TTS neuronal sobre ANE sin GPU dedicada: en un iPhone 17 Pro (A19 Pro) el autor reporta 4,09 veces tiempo real, 136,5 ms de tiempo hasta el primer audio (TTFA) sobre un primer fragmento de 371,5 ms y un pico de RAM de 587,2 MB, con 0 NaN/Inf y una coincidencia Top-5 del 100 % frente a ejecución en GPU sobre 640 pasos de codebook.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS neuronal (base NeMo) acoplado a codec neuronal NeMo NanoCodec; en esta version convertido a CoreML `MLProgram` con `Accelerate.BNNSGraph` para Apple Neural Engine |
| Parametros totales | 357 M (modelo TTS); parametros del codec no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W16A32 (pesos de 16 bits, activaciones de 32 bits) en la conversion CoreML |
| Idiomas soportados | en, zh, es, de, fr, it, pt, ja, ko, vi, hi, ar (14 tokenizadores de idioma/dialecto mencionados, 5 altavoces multilingües predefinidos) |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | CoreML `.mlmodelc` (`MLProgram`, preconpilado) con MultiFunction weight sharing; modelo base en formato NeMo |

Datos adicionales del bundle: audio de salida a 22,05 kHz, 8 codebooks y `frame_stacking_factor=2`; tamano total del repositorio en Hugging Face 0,4 GB; tamano total del bundle 360,62 MB.

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base en la informacion disponible. Se conoce que es un modelo de sintesis de voz de 357 M de parametros del ecosistema NeMo de NVIDIA, acoplado a un códec neuronal (`nemo-nano-codec-22khz-1.89kbps-21.5fps`) que trabaja a 22,05 kHz sobre 8 codebooks con factor de apilado de tramas 2 y una tasa de 1,89 kbps.

La aportacion de esta version concreta es la conversion a CoreML orientada al Apple Neural Engine: grafo `MLProgram` preconpilado, uso de `Accelerate.BNNSGraph`, intercambio de pesos entre funciones (`MultiFunction`) y una unica cache KV almacenada en `MLState`. La inferencia se realiza con temperatura 0,6, `topk` 80, `cfg_scale` 2,5 y el Attention Prior de NeMo activado. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Sintesis de voz multilingüe en 12 idiomas: ingles, chino, español, aleman, frances, italiano, portugues, japones, coreano, vietnamita, hindi y arabe.
- 5 voces multilingües predefinidas en el bundle; las demostraciones usan las voces Aria, Leo y Sofia.
- Generacion de audio a 22,05 kHz en formato PCM WAV; el códec trabaja a 1,89 kbps con 8 codebooks.
- Inferencia completamente en dispositivo sobre ANE, sin conexion a red.
- Soporte de guia por Attention Prior de NeMo y ajuste de parametros de muestreo (`temperature`, `topk`, `cfg_scale`).
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo exclusivamente TTS).
- No dispone de modo de pensamiento, vision, audio de entrada ni clonacion de voz segun la informacion disponible.

## Casos de uso

- Acceso por voz en aplicaciones iOS: sintetizar respuestas de un asistente dentro de la app usando CoreML sobre ANE, con 136,5 ms de TTFA y 4,09 veces tiempo real medidos en iPhone 17 Pro, sin enviar texto a servidores externos.
- Lectura de contenido en segundo plano en macOS: narrar articulos, correos o notificaciones con 587,2 MB de RAM pico, evitando coste de GPU y consumo de red.
- Cartelera o locuciones multilingües en aplicaciones de viaje: generar avisos en español, ingles, aleman, frances, chino y arabe con las cinco voces integradas.
- Sistemas de navegacion y conduccion: instrucciones habladas con latencia baja (TTFA de 136 ms) y ejecución local que no depende de conectividad.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla con voces naturales en 12 idiomas y procesado 100 % local en el dispositivo.
- Aprendizaje de idiomas: reproduccion de frases en distintos idiomas y dialectos con un mismo bundle de 360,62 MB, útil para apps de preguntas y respuestas sin red.
- Kioscos o dispositivos sin conectividad: integracion en apps de iOS 18 que requieren funcionar sin acceso a internet manteniendo el tamano del paquete bajo control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de calidad subjetiva).

Datos de rendimiento medidos por el autor en iPhone 17 Pro (A19 Pro):

| Metrica | Valor |
|---|---|
| Factor de tiempo real | 4,09x |
| Tiempo por paso apilado | 22,71 ms (paso de 92,88 ms) |
| TTFA (time to first audio) | 136,5 ms (primer fragmento de 371,5 ms) |
| RAM pico | 587,2 MB |
| Valores NaN/Inf | 0 |
| Precision frente a GPU (640 pasos de codebook) | Top-5 100,00 %, Top-1 98,91 %, 0 cambios no minima |
| Tamano del bundle | 360,62 MB |

## Requisitos de hardware

- Ejecución en el Apple Neural Engine (ANE) mediante `Accelerate.BNNSGraph`; requiere iOS 18 o superior y macOS 15 o superior.
- Pico de RAM medido: 587,2 MB en iPhone 17 Pro (A19 Pro).
- No requiere GPU dedicada; el modelo está pensado para hardware Apple con ANE (iPhone, iPad, Mac con chip Apple Silicon).
- Despliegue exclusivamente mediante CoreML (`MLProgram` preconpilado `.mlmodelc`); no se mencionan opciones vLLM, llama.cpp, Ollama o TGI, que no aplican a este bundle.
- Latencia reportada: 136,5 ms hasta el primer audio y 22,71 ms por paso apilado en iPhone 17 Pro.
- No se dispone de datos de velocidad en modelos de iPhone anteriores al A19 Pro ni en Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| `bitsbyteslab/Magpie-TTS-Multilingual-357M-CoreML` | 357 M | 12 | CoreML ANE (iOS 18+, macOS 15+) | NVIDIA Open Model License | Medido a 4,09x tiempo real en iPhone 17 Pro; 360,62 MB |
| `nvidia/magpie_tts_multilingual_357m` | 357 M | 12 | NeMo (GPU/CPU) | NVIDIA Open Model License | Modelo base en PyTorch; no optimizado para ANE |
| `nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps` | No disponible | No aplica (códec) | NeMo | NVIDIA Open Model License | Códec de audio emparejado, 22,05 kHz, 8 codebooks |
| Otras alternativas TTS en dispositivo | No disponible | No disponible | No disponible | No disponible | No se han identificado comparativas en la informacion proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinación y artefactos de pronunciacion en idiomas con poca representacion en el modelo; no se reportan evaluaciones subjetivas de calidad (MOS) en la informacion disponible.
- Limitado a 5 voces multilingües predefinidas; no se documenta soporte para clonacion de voz ni control de emocion.
- La licencia NVIDIA Open Model License puede imponer condiciones adicionales al uso comercial; es necesario consultar el enlace oficial antes de desplegar en produccion.
- Dependencia estricta de plataforma: solo funciona en dispositivos con ANE compatible (iOS 18 o superior, macOS 15 o superior); no es portable a Android, Linux ni navegadores.
- El bundle es una conversion del modelo base y sus resultados de rendimiento se midieron en un unico dispositivo (iPhone 17 Pro con A19 Pro); no hay datos de latencia o consumo en dispositivos de gama anterior.
- No se detallan los datos de entrenamiento ni el comportamiento fuera del conjunto de pruebas del autor, lo que limita evaluar sesgos y cobertura idiomatica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una conversion reciente (creada el 25 de diciembre de 2026) y sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/bitsbyteslab/Magpie-TTS-Multilingual-357M-CoreML
- Modelo base TTS: https://huggingface.co/nvidia/magpie_tts_multilingual_357m
- Códec base: https://huggingface.co/nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-services/nvidia-open-model-license/
- Muestras de audio de demostracion: https://huggingface.co/bitsbyteslab/Magpie-TTS-Multilingual-357M-CoreML/resolve/main/demos/
- Paper, blog, repositorio de codigo o demo adicionales: no disponible en la informacion proporcionada.
