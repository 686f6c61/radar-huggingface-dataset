# AegonInfer/Granite-4.2-8B-M-aegon

## Resumen

Granite-4.2-8B-M-aegon es un paquete de pesos cuantizados en formato `.aegon` v1 del modelo base `ibm-granite/granite-4.2-8b` de IBM, preparado por AegonInfer para su motor de inferencia on-device Aegon, orientado a Android. No es un modelo nuevo: es una version empaquetada y cuantizada a 2,5 bits (Dense FITQ 2.0) en el nivel denominado Tier M, pensada para ejecutarse dentro de la ventana de direcciones de la NPU Hexagon de Qualcomm y, de forma alternativa, sobre GPU Vulkan y CPU.

El paquete ocupa 2,96 GB (2,76 GiB) en un unico fichero `Granite-4.2-8B-M.aegon`, lo que permite cargar un modelo de 8.000 millones de parametros en un movil con 12 GB de RAM con un pico de 2,93 GiB. Su relevancia radica en que demuestra inferencia de un LLM de 8B en hardware movil sin SDK adicional, con 27,5 tok/s de prefill y 5,3 tok/s de decode en la NPU Hexagon v75 de un Galaxy S24 Ultra.

La licencia heredada del modelo base es Apache 2.0, lo que facilita su uso comercial. Existe un hermano de mayor precision, Tier L (`AegonInfer/granite-4.2-8b-L-aegon`, 4,95 GB, 4 bits), para GPU y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de ibm-granite/granite-4.2-8b); empaquetado propietario `.aegon` v1 |
| Parametros totales | 8B (modelo base); no se detalla el recuento exacto en la informacion disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (valor usado en los benchmarks publicados) |
| Tipos de cuantizacion | Dense FITQ 2.0 a 2,5 bits (Tier M); existe Tier L a 4 bits en otro repositorio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (fichero unico `Granite-4.2-8B-M.aegon`, 2.963.978.816 bytes); origen BF16 safetensors |
| Libreria | aegon |
| Tarea | text-generation |
| SHA-256 del fichero | `dee10f5939f8ae36e8565553dea62e5520427a867888e47677f2e7bac25590f3` |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-4.2-8b`, un transformer denso de 8.000 millones de parametros. AegonInfer no ha reentrenado el modelo: ha tomado los safetensors BF16 oficiales de IBM y los ha convertido mediante su esquema Dense FITQ 2.0 a un unico archivo `.aegon` v1 con cuantizacion de 2,5 bits y carga zero-copy.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable de este paquete es el propio formato de empaquetado y el motor de inferencia Aegon, que permite ejecutar el modelo en la NPU Hexagon v75 dentro de una ventana de direcciones de 2,93 GiB, con respaldo en GPU Vulkan (Adreno 750) y CPU.

## Capacidades

- Generacion de texto en modo texto-a-texto (pipeline `text-generation`).
- Razonamiento y generacion de codigo y matematicas: capacidades heredadas del modelo base Granite 4.2 8B, aunque no se detallan en la model card del paquete cuantizado.
- Ejecucion on-device en Android sin SDK adicional (motor Aegon).
- Aceleracion por NPU Qualcomm Hexagon, GPU Vulkan y CPU.
- Contexto de hasta 4.096 tokens en los benchmarks publicados.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistentes locales en Android: el paquete cabe en 2,93 GiB de RAM y se ejecuta en la NPU Hexagon de un Galaxy S24 Ultra, lo que permite un asistente conversacional completamente offline sin enviar datos a la nube.
- Procesamiento de texto en el dispositivo con 4.096 tokens de contexto: resumenes de documentos, correos o notas que caben en esa ventana, con coste cero de red y sin fuga de datos.
- Modo avion o entornos sin conectividad: aplicaciones de campo, sanidad o industria donde no hay cobertura y se necesita generacion de texto local.
- Prototipado de funciones de IA generativa en apps Android: al no requerir SDK, se integra el fichero `.aegon` directamente en el motor Aegon para validar casos de uso antes de invertir en infraestructura en la nube.
- Autocompletado y redaccion asistida en editores moviles: la latencia de decode de 5,3 tok/s en NPU es suficiente para sugerencias de texto y autocompletado interactivo.
- Filtrado y clasificacion de texto en el borde: el modelo puede clasificar o etiquetar contenido localmente antes de decidir si se envia a un servidor, reduciendo trafico y exposicion de datos.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir la perdida de calidad entre el Tier M de 2,5 bits y el Tier L de 4 bits sobre el mismo modelo base.

## Benchmarks y rendimiento

Rendimiento medido en Samsung Galaxy S24 Ultra (12 GB de RAM, contexto de 4.096 tokens):

| Motor | Prefill (tok/s) | Decode (tok/s) | RAM pico (GiB) |
|---|---|---|---|
| Aegon NPU (Hexagon v75) | 27,5 | 5,3 | 2,93 |
| Aegon GPU (Adreno 750 Vulkan) | 7,3 | 1,0 | 3,01 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos son los de rendimiento y consumo de memoria anteriores.

## Requisitos de hardware

- VRAM/RAM para inferencia: 2,93 GiB en NPU Hexagon v75; 3,01 GiB en GPU Adreno 750; el fichero pesa 2,96 GB en disco.
- GPU/dispositivo recomendado: Qualcomm Snapdragon 8 Gen 3 con Hexagon v75 (Galaxy S24 Ultra es la referencia medida).
- Compatible con GPU Vulkan (Adreno 750) y CPU como alternativas.
- No esta pensado para GPU de escritorio (A100, H100, RTX 4090): es un empaquetado especifico para Android on-device.
- Despliegue: motor Aegon (`github.com/azaeldrm/aegon`), sin SDK adicional. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 27,5 tok/s prefill y 5,3 tok/s decode en NPU; 7,3 tok/s prefill y 1,0 tok/s decode en GPU Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.2-8B-M-aegon | 8B | 2,5 bits (FITQ 2.0) | 4.096 tokens | Apache 2.0 | Fichero `.aegon` v1 |
| Granite-4.2-8b-L-aegon (Tier L) | 8B | 4 bits | No disponible | Apache 2.0 | 4,95 GB, GPU y CPU |
| ibm-granite/granite-4.2-8b (base) | 8B | BF16 safetensors | No disponible | Apache 2.0 | Hugging Face oficial |

No se dispone de datos de rendimiento de calidad comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 2,5 bits: es previsible una perdida de calidad frente al modelo BF16 original y frente al Tier L de 4 bits; no hay benchmarks de calidad publicados que la cuantifiquen.
- Formato propietario `.aegon` v1: solo es utilizable con el motor Aegon; no hay interoperabilidad documentada con llama.cpp, vLLM ni otros runtimes.
- Contexto limitado a 4.096 tokens en los benchmarks; no se documenta una ventana mayor.
- Idioma y sesgos: no se especifican los idiomas soportados ni los sesgos conocidos del modelo base en esta ficha.
- Riesgo de alucinacion: inherente a los LLM de 8B; no hay evaluacion de hallucination rate disponible.
- Requisitos de hardware especificos: los benchmarks son de un unico dispositivo (Galaxy S24 Ultra); el rendimiento en otros chips Android no esta medido.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones tipicas de atribucion y aviso de licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria del paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AegonInfer/Granite-4.2-8B-M-aegon
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Variante Tier L (4 bits): https://huggingface.co/AegonInfer/granite-4.2-8b-L-aegon
- Motor Aegon: https://aegoninfer.dev
- Codigo del motor: https://github.com/azaeldrm/aegon
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
