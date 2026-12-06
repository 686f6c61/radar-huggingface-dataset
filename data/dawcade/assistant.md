# Dawcade/assistant

## Resumen

Dawcade/assistant no es un modelo de lenguaje completo, sino un paquete de artefactos auxiliares que la aplicacion movil Dawcade (Android e iOS) descarga para su asistente en dispositivo. El repositorio contiene principalmente un adaptador LoRA en formato GGUF (rango 16, precision f16) entrenado por Dawcade sobre conversaciones de herramientas de su propia app, pensado para aplicarse sobre el modelo base google/gemma-4-E4B-it-qat-q4_0-unquantized dentro del runtime llama.cpp que integra la aplicacion. Ademas incluye los ficheros de sintesis de voz: un modelo FastPitch de NVIDIA exportado a ONNX con pesos de 16 bits, el diccionario de pronunciacion CMU y una lista de heteronimos de NVIDIA NeMo.

El interes tecnico del repositorio no reside en un modelo nuevo, sino en el patron de distribucion: un adaptador pequeno (34,9 millones de parametros en safetensors, 0,3 GB de repositorio) que se aplica en tiempo de inferencia sobre un modelo base cuantizado con QAT, con cada fichero verificado por SHA-256 en la app. Es un ejemplo de despliegue de asistente local con personalizacion ligera y TTS concatenativo.

Conviene subrayar que la ficha del pipeline "text-to-speech" corresponde al componente FastPitch, no al LoRA, y que el modelo base (Gemma 4 E4B) no forma parte de este repositorio ni se distribuye aqui. Toda la informacion procede de la model card del autor y de los metadatos de Hugging Face; no hay datos de entrenamiento, benchmarks ni evaluaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Gemma 4 E4B; componente TTS FastPitch (transformer no autorregresivo) |
| Parametros totales | 34.881.536 (adaptador LoRA en safetensors); FastPitch: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | LoRA en f16 (GGUF); FastPitch con pesos de 16 bits (ONNX) |
| Idiomas soportados | no disponible en metadatos; FastPitch entrenado en en-US |
| Licencia | Mixta: Apache 2.0 (LoRA), CC-BY 4.0 (FastPitch), BSD (CMUdict), Apache 2.0 (heteronimos NeMo) |
| Formato de pesos | GGUF (LoRA), ONNX (TTS), TXT (diccionarios) |

## Arquitectura y entrenamiento

El adaptador `dawcade_lora.gguf` es un LoRA de rango 16 en precision f16 entrenado por Dawcade sobre las conversaciones de herramientas (tool conversations) generadas por su propia aplicacion. Se aplica despues del turno de sistema mediante el runtime llama.cpp de la app, sobre el modelo base Gemma 4 E4B en su variante QAT Q4_0 sin cuantizar adicionalmente. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineacion. El rango 16 y el formato f16 son coherentes con un adaptador ligero orientado a personalizar el comportamiento de uso de herramientas sin reentrenar el modelo base.

El componente de voz es FastPitch, un modelo de sintesis no autorregresivo entrenado por NVIDIA sobre LJSpeech (dominio publico, voces de Keith Ito y Linda Johnson), exportado a ONNX con pesos de 16 bits y adaptado por Dawcade para producir una "voz robotica". El pipeline de pronunciacion se apoya en el diccionario CMU Pronouncing Dictionary (revision NeMo 22.01) y en una lista de heteronimos de NVIDIA NeMo. No hay innovaciones tecnicas declaradas mas alla del empaquetado ONNX y la verificacion SHA-256 de cada artefacto.

## Capacidades

- Personalizacion del uso de herramientas del modelo base Gemma 4 E4B mediante un adaptador LoRA entrenado sobre conversaciones de herramientas de la app Dawcade.
- Generacion de voz en ingles estadounidense (en-US) mediante FastPitch, con salida transformada en voz robotica por la aplicacion.
- Conversion de texto a fonemas y resolucion de heteronimos mediante CMUdict y la lista de NeMo.
- Verificacion de integridad de cada fichero por SHA-256 en el momento de la descarga.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponibles en este repositorio; dependen integramente del modelo base Gemma 4 E4B, que no se distribuye aqui.
- Capacidades multilingues: no disponibles; el TTS esta limitado a en-US.

## Casos de uso

- Asistente conversacional en dispositivo dentro de la app Dawcade: el LoRA ajusta el comportamiento del modelo base para las conversaciones de herramientas de la aplicacion, aplicandose tras el turno de sistema en llama.cpp.
- Personalizacion ligera de un modelo cuantizado sin reentrenar: el adaptador de rango 16 permite ajustar el estilo y las llamadas a herramientas manteniendo el modelo base QAT Q4_0 intacto y reduciendo el tamano de descarga a 0,3 GB.
- Sintesis de voz para respuestas del asistente: FastPitch en ONNX genera audio en en-US que la app procesa para producir una voz robotica, adecuada para interfaces de asistente con identidad sonora propia.
- Pronunciacion controlada de terminos tecnicos y nombres propios: el pipeline CMUdict mas heteronimos permite resolver pronunciaciones ambiguas antes de la sintesis.
- Distribucion verificable de artefactos en movil: el esquema de ficheros fijados y comprobados por SHA-256 sirve como referencia para empaquetar adaptadores y modelos TTS en aplicaciones Android e iOS.
- Prototipado de asistentes locales con TTS concatenativo: combinacion de un LLM cuantizado con un sintetizador no autorregresivo ligero para entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco; su VRAM adicional en inferencia es marginal respecto al modelo base.
- El modelo base Gemma 4 E4B en QAT Q4_0 no se distribuye en este repositorio; sus requisitos de VRAM dependen de su implementacion y no estan declarados aqui.
- GPU recomendadas: no disponibles para el conjunto; el destino declarado es inferencia en dispositivo movil mediante llama.cpp.
- FastPitch en ONNX con pesos de 16 bits esta pensado para ejecucion en CPU en dispositivos moviles; no se declaran latencias ni throughput.
- Opciones de despliegue: llama.cpp (runtime de la app) para el LoRA; ONNX Runtime para el TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA empaquetados para apps moviles con TTS integrado).

## Limitaciones y advertencias

- No es un modelo autonomo: el LoRA requiere el modelo base google/gemma-4-E4B-it-qat-q4_0-unquantized, que no se incluye en el repositorio.
- No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion; es imposible evaluar sesgos o calidad del ajuste.
- El TTS esta limitado a ingles estadounidense (en-US); no hay soporte multilingue declarado.
- La licencia es mixta y condicionada por componente: Apache 2.0 para el LoRA (derivado de Gemma 4), CC-BY 4.0 para FastPitch (requiere atribucion a NVIDIA), BSD para CMUdict y Apache 2.0 para los heteronimos. El uso comercial exige cumplir cada una por separado.
- El LoRA es un derivado de Gemma 4 y queda sujeto a los terminos de la licencia de Gemma, no solo a Apache 2.0.
- Riesgo de alucinacion y sesgos: no evaluados; dependen del modelo base y del ajuste, sin datos publicados.
- El repositorio tiene 73 descargas y 0 likes; no hay evidencia de validacion externa ni de uso en produccion fuera de la app del autor.
- Los ficheros estan pensados para la app Dawcade y su runtime concreto; su reutilizacion fuera de ese contexto no esta soportada ni documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dawcade/assistant
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- FastPitch de NVIDIA: https://huggingface.co/nvidia/tts_en_fastpitch
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
