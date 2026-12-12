# chmjkb/bielik-11b-v3.1-runntime-int4

## Resumen

Bielik 11B v3.1 Instruct en formato int4 para ruNNtime es una redistribución de los pesos del modelo original de SpeakLeash y ACK Cyfronet AGH, cuantizados específicamente para ejecutarse en el navegador mediante WebGPU a través del motor ruNNtime de Software Mansion. No se trata de un modelo nuevo ni de un fine-tuning: el autor, chmjkb, solo modifica el formato de almacenamiento de los pesos, manteniendo intactos arquitectura, tokenizador y comportamiento del checkpoint original. El objetivo es hacer viable la inferencia local de un modelo de 11B parámetros en hardware de consumo sin servidor dedicado.

El modelo base es un transformer decoder-only de 11.000 millones de parámetros entrenado principalmente en polaco, lo que lo convierte en una de las pocas alternativas abiertas de este tamaño con cobertura nativa del polaco. La cuantización int4 reduce el repositorio a 6,5 GB, un tamaño que cabe en la memoria de muchas GPU integradas y discretas modernas, y que permite cargar el modelo completo desde el navegador. La licencia Apache 2.0 del modelo original se mantiene.

Es relevante ahora porque demuestra una vía práctica para desplegar LLMs de escala media directamente en el cliente, sin infraestructura de servidor, con las implicaciones de privacidad y latencia que ello conlleva. El propio autor lo califica como un experimento y no como una release oficial de ruNNtime ni de SpeakLeash, lo que conviene tener en cuenta para cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Bielik 11B v3.1 Instruct) |
| Parametros totales | 11.000 millones (aprox., segun nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 simetrica en grupos de 32 entradas con una escala f16 por grupo; lm_head en int8; token embedding en f16 |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (head.int8.safetensors, layers-NN.int4.safetensors); formato de cuantizacion runntime quant v1 |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente al modelo base speakleash/Bielik-11B-v3.1-Instruct: un transformer decoder-only de aproximadamente 11B parámetros. Esta redistribución no altera la topología, el tokenizador ni los hiperparámetros; solo cambia la representación numérica de los pesos. Los detalles de entrenamiento del modelo original (número de tokens, composición del corpus, fases de RLHF o DPO) no se recogen en la información proporcionada y deben consultarse en la model card de SpeakLeash.

La innovación técnica de este repositorio es el esquema de cuantización de ruNNtime (quant format v1): cada peso 2D se cuantiza de forma simétrica en grupos de 32 entradas de entrada, con una única escala f16 por grupo. El origen en coma flotante fue el GGUF bf16 del modelo base, con las filas q y k reordenadas al orden de Hugging Face. La cabeza de salida (lm_head) se guarda en int8 y el embedding de tokens en f16, mientras que las diez capas del decodificador se distribuyen en archivos layers-NN.int4.safetensors. Los nombres y layouts de los tensores siguen el checkpoint de Hugging Face, lo que facilita la inspección y la conversión a otros formatos.

## Capacidades

- Generación de texto en polaco, con el comportamiento instruct del modelo base.
- Razonamiento y respuesta a instrucciones multi-turno, heredados del fine-tuning instruct de Bielik v3.1.
- Generación de código y tareas de matemáticas básicas, en la medida en que el modelo base las soporte (no se documentan evaluaciones específicas en esta información).
- Ejecución en navegador mediante WebGPU a través de ruNNtime, con inferencia local en el cliente.
- Capacidades multilingües limitadas: el tag de idioma declarado es únicamente polaco.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistentes en navegador con privacidad por diseño: al ejecutarse íntegramente en el cliente vía WebGPU, ninguna consulta del usuario abandona el dispositivo, lo que resulta adecuado para aplicaciones de productividad o atención al ciudadano con datos sensibles.
- Herramientas de escritura y corrección en polaco: el modelo puede integrarse en editores web para sugerencias de redacción, resumen y reescritura, aprovechando su entrenamiento nativo en polaco sin depender de una API externa.
- Demos interactivas y prototipado rápido: el espacio chmjkb/bielik-11b-webgpu muestra cómo desplegar un chat funcional sin backend, útil para validar ideas de producto antes de invertir en infraestructura.
- Educación y experimentación: permite a estudiantes e investigadores ejecutar un modelo de 11B en portátiles con GPU integrada compatible con WebGPU, sin clústeres ni cuentas en la nube.
- Procesamiento de documentos locales: clasificación, extracción y resumen de textos en polaco dentro de una aplicación de escritorio o web, manteniendo los documentos en el dispositivo.
- Aplicaciones offline o con conectividad intermitente: al no requerir servidor, el modelo puede empaquetarse en aplicaciones web progresivas que funcionen tras la primera carga de los 6,5 GB de pesos.
- Evaluación de cuantización int4: sirve como referencia para medir la degradación de calidad frente al modelo en bf16 en tareas concretas de polaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 6,5 GB solo para los pesos; con buffers de activaciones y contexto, conviene disponer de 8 GB o más de memoria de GPU.
- GPU recomendadas: GPU discretas con soporte WebGPU maduro (por ejemplo, arquitecturas AMD RDNA2/RDNA3, NVIDIA RTX serie 30 y 40, Intel Arc). En el entorno ruNNtime el requisito es un navegador con WebGPU habilitado.
- GPU de consumo: sí cabe en tarjetas con 8 GB o más de VRAM; en iGPU con memoria unificada (Apple Silicon, AMD APU) el límite práctico es la RAM del sistema.
- Opciones de despliegue: ruNNtime en navegador vía WebGPU; al conservar nombres y layouts de Hugging Face, los pesos pueden convertirse a otros formatos, aunque el esquema int4 propietario de ruNNtime no es directamente compatible con llama.cpp, vLLM, TGI u Ollama sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| chmjkb/bielik-11b-v3.1-runntime-int4 | ~11B | no disponible | Apache 2.0 | Hugging Face, ejecución en navegador | Cuantización int4 para WebGPU |
| speakleash/Bielik-11B-v3.1-Instruct | ~11B | no disponible | Apache 2.0 | Hugging Face | Modelo original en precisión completa |
| speakleash/Bielik-11B-v3.1-Instruct-GGUF | ~11B | no disponible | Apache 2.0 | Hugging Face | Versión GGUF para llama.cpp y derivados |

La comparación con modelos de otros ecosistemas (por ejemplo, Llama 3.1 8B o Mistral 7B) no se incluye porque la información proporcionada no aporta datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es un experimento del autor, no una release oficial de ruNNtime ni de SpeakLeash; no hay garantías de mantenimiento ni de soporte.
- La cuantización int4 en grupos de 32 introduce degradación de calidad respecto al modelo en bf16; no se documenta su magnitud.
- El modelo está orientado al polaco; su rendimiento en castellano u otros idiomas no está validado y probablemente sea limitado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base y del motor ruNNtime por separado.
- El esquema de cuantización runntime quant v1 no es estándar; migrar los pesos a otros runtimes requiere conversión manual.
- El tamaño de 6,5 GB implica una descarga inicial considerable para aplicaciones en navegador.
- No se dispone de datos sobre longitud de contexto efectiva, lo que limita la planificación de aplicaciones con documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chmjkb/bielik-11b-v3.1-runntime-int4
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.1-Instruct
- GGUF del modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.1-Instruct-GGUF
- Documentación de ruNNtime: https://docs.swmansion.com/runntime
- Demo en WebGPU: https://huggingface.co/spaces/chmjkb/bielik-11b-webgpu
