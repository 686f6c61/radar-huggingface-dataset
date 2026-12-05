# cashield/kaptune-models-v2

## Resumen

Kaptune-models-v2 es un repositorio de artefactos de inferencia offline publicados por el usuario cashield bajo licencia Apache-2.0, orientado a ejecutarse en CPU sobre equipos modestos (objetivo declarado: 8 GB de RAM y un procesador Core i3). No se trata de un unico modelo monolítico, sino de un paquete de pesos especializados que combina componentes de reconocimiento automatico del habla (ASR) basados en Whisper, adaptadores LoRA en formato GGUF para correccion de transcripciones y generacion de actas de reunion, y un detector de informacion personal identificable (PII) basado en GLiNER.

El repositorio esta etiquetado con las librerias gliner y gguf, y su tamano total es de aproximadamente 0,6 GB, lo que lo hace manejable para despliegues en entornos con recursos limitados y sin conectividad. La relevancia actual reside en la demanda de pipelines de transcripcion y anonimizacion que funcionen integramente en local, sin depender de APIs en la nube, por motivos de privacidad y coste.

El dato de parametros reportado por la plataforma (30.228.480) corresponde a los pesos en safetensors del componente compatible con GLiNER, no al conjunto completo de artefactos. No se dispone de informacion publica sobre volumenes de entrenamiento, composicion detallada de los datasets ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixta: encoder tipo GLiNER para extraccion de entidades, Whisper (ggml-small) para ASR y adaptadores LoRA sobre modelos base no especificados |
| Parametros totales | 30.228.480 (solo el componente GLiNER en safetensors); el resto de artefactos no declara recuento |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (adaptadores LoRA y pesos ggml-small); el detector PII se distribuye como zip sin cuantizacion declarada |
| Idiomas soportados | No disponible (los datasets upstream incluyen material multilingue: FLEURS, VoxPopuli, AMI) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, ggml binario, safetensors y zip |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro artefactos con funciones distintas. `ggml-small.bin` (167,09 MB) es una conversion al formato ggml del modelo Whisper small, pensada para transcripcion en CPU. `asr-corrector-lora.gguf` y `meeting-notes-lora.gguf` (57,69 MB cada uno) son adaptadores LoRA en GGUF que ajustan un modelo base no identificado en la model card: el primero para corregir errores de transcripcion ASR y el segundo para generar actas de reunion. `gliner-pii-edge-v1.0.zip` (253,32 MB) contiene un modelo GLiNER afinado para deteccion de PII en el borde.

Los datos de entrenamiento se derivan de fuentes publicas citadas por el autor: AMI (edinburghcstr/ami, CC BY 4.0), VoxPopuli (CC0 1.0), LibriSpeech (CC BY 4.0), FLEURS (CC BY 4.0), Nemotron-PII (CC BY 4.0), un dataset sintetico de PII financiera multilingue de gretelai (Apache-2.0) y Robust-HyPoradise (Apache-2.0). No se especifican numero de tokens, epochs, hiperparametros ni si hubo alineacion por preferencias (RLHF/DPO). La innovacion principal es la optimizacion para inferencia en CPU con presupuesto de 8 GB de RAM, lo que implica eleccion de modelos pequenos y cuantizacion agresiva.

## Capacidades

- Transcripcion de audio a texto mediante Whisper small en formato ggml, ejecutable en CPU.
- Correccion de transcripciones ASR mediante un adaptador LoRA especializado.
- Generacion de actas y resumenes de reunion a partir de transcripciones, mediante un segundo adaptador LoRA.
- Deteccion de informacion personal identificable (PII) con GLiNER, incluyendo escenarios financieros multilingues segun los datasets de entrenamiento.
- Ejecucion completamente offline, sin llamadas a servicios externos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion local de reuniones: el pipeline combina Whisper small con el adaptador de correccion para producir transcripciones en equipos sin GPU, util en entornos con requisitos de privacidad.
- Generacion automatica de actas: el adaptador meeting-notes-lora transforma transcripciones en resumenes estructurados de reunion, reduciendo el trabajo manual posterior.
- Anonimizacion de documentos y transcripciones: el detector GLiNER de PII permite enmascarar nombres, datos financieros y otras entidades sensibles antes de almacenar o compartir el texto.
- Cumplimiento normativo en el borde: al ejecutarse offline en hardware de bajo coste, encaja en despliegues donde los datos no pueden salir del dispositivo (RGPD, sectores regulados).
- Procesamiento por lotes de audio archivado: con 0,6 GB de artefactos, se puede desplegar en servidores modestos o contenedores ligeros para transcribir grandes volumenes de grabaciones.
- Preprocesado para pipelines de datos: la salida corregida y anonimizada sirve como entrada limpia para sistemas posteriores de analitica o busqueda sobre texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Objetivo declarado por el autor: 8 GB de RAM y CPU Core i3, sin GPU.
- VRAM estimada para inferencia: no aplica en el escenario objetivo (CPU); no se documenta despliegue en GPU.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; los artefactos son pequenos (0,6 GB en total), por lo que en principio caben en cualquier GPU moderna, pero no hay validacion publicada.
- Opciones de despliegue: llama.cpp u otros runtimes compatibles con GGUF/ggml para los adaptadores y Whisper; el componente GLiNER requiere su propia libreria (gliner). No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cashield/kaptune-models-v2 | 30,2 M (solo GLiNER) + artefactos ASR | No disponible | Suite offline CPU (ASR + PII + LoRA) | Apache-2.0 | Hugging Face |
| Whisper small (OpenAI) | 244 M | 30 s de audio por ventana | ASR multilingue | MIT | Amplia |
| GLiNER base | ~200 M (variantes) | No disponible | Extraccion de entidades zero-shot | Apache-2.0 | Hugging Face |

La comparativa es orientativa: kaptune-models-v2 no es un modelo unico sino un empaquetado de artefactos derivados, por lo que la comparacion directa con modelos individuales resulta imperfecta. No se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- No hay resultados de evaluacion publicados: se desconoce la calidad real de la correccion ASR, la generacion de actas y la deteccion de PII.
- El modelo base sobre el que se aplican los adaptadores LoRA no se identifica en la model card, lo que dificulta la reproducibilidad.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta; no hay validacion por parte de la comunidad.
- Riesgo de alucinacion en la generacion de actas y en la correccion de transcripciones, especialmente con audio ruidoso o dominios no cubiertos.
- La deteccion de PII puede producir falsos negativos y falsos positivos; no debe usarse como unico control en flujos con requisitos regulatorios estrictos.
- No se declaran idiomas soportados; el rendimiento multilingue es incierto pese a que los datasets upstream incluyen material en varios idiomas.
- La licencia Apache-2.0 permite uso comercial, pero las licencias de los datasets upstream (CC BY 4.0, CC0, Apache-2.0) imponen obligaciones de atribucion que conviene revisar.
- El objetivo de hardware (8 GB de RAM, Core i3) limita el tamano de los modelos y, por tanto, la calidad maxima alcanzable.

## Enlaces

- Hugging Face: https://huggingface.co/cashield/kaptune-models-v2
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Synthetic PII Finance Multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset Robust-HyPoradise: https://huggingface.co/datasets/PeacefulData/Robust-HyPoradise
