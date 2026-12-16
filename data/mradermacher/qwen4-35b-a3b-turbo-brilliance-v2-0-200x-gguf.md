# mradermacher/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-GGUF` es una coleccion de cuantizaciones GGUF estaticas generadas por mradermacher a partir del modelo base `DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x`. El modelo subyacente es un Mixture of Experts (MoE) de la familia Qwen4, con aproximadamente 56.380 millones de parametros totales segun los metadatos del Hub, y con una nomenclatura "35B-A3B" que sugiere del orden de 35.000 millones de parametros totales y unos 3.000 millones activos por token, aunque estos valores no aparecen confirmados de forma explicita en la informacion disponible.

El modelo base es un fine-tune de DavidAU orientado a razonamiento, instrucciones, generacion creativa, codigo y uso con agentes y herramientas. La model card declara 54 modos de instruccion, 54 modos de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento extra alto, ademas de un conjunto de "AI Constructs" (15 generales, 5 "Super", 21 "AGI", mas constructos especificos de brainstorming, negocio, ensenanza, agentes y programacion). Esta ficha describe la version GGUF, pensada para inferencia local con llama.cpp, Ollama y motores compatibles.

La relevancia practica es que permite ejecutar localmente un MoE de gran tamano con cuantizaciones desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), con licencia Apache 2.0 y soporte declarado de 16 idiomas, incluido el espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, familia Qwen4 (`qwen4_moe`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la nomenclatura del modelo indica ~35B-A3B, no confirmado en la informacion disponible |
| Parametros activos | No disponible de forma explicita; la nomenclatura "A3B" sugiere ~3B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ademas mmproj-Q8_0 y mmproj-f16 (multimodal) y versiones imatrix/i1 en repo separado |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers/bfloat16 |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts de la familia Qwen4, segun las etiquetas del repositorio (`Mixture of Experts`, `MOE`, `Qwen4`, `qwen4_moe`). El modelo base se distribuye en `bfloat16` y esta disenado para conversacion, razonamiento y uso con herramientas. No se dispone de informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o similar.

La model card del modelo base describe un esquema de "modos" (54 modos de instruccion, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento extra alto) y un conjunto de "AI Constructs" con perfiles especializados (brainstorming, negocio, ensenanza universal, agentes, programador). No se detalla en la informacion disponible como se implementan esos modos a nivel de prompt o de pesos. La cuantizacion GGUF anade ficheros `mmproj` (Q8_0 y f16) que indican soporte multimodal en el modelo base, aunque no se especifica el tipo exacto de modalidad.

## Capacidades

- Generacion de texto conversacional y de instrucciones en 16 idiomas, incluido el espanol.
- Razonamiento en varios niveles declarados: instruct, low reasoning, high reasoning y Xhigh reasoning (54 modos por nivel segun la model card).
- Generacion de codigo y perfil "Coder AI Construct".
- Escritura creativa, ficcion, narrativa y roleplaying (etiquetas `creative writing`, `story`, `fiction`, `roleplaying`).
- Soporte de tool calling y function calling (etiquetas `tools`, `harness`).
- Soporte de agentes y razonamiento multi-paso (etiqueta `agents` y "Agent AI Construct").
- Capacidades multimodales indicadas por los ficheros `mmproj` del repositorio GGUF; el detalle de modalidades no esta disponible.
- Perfiles especializados declarados: Brainstorm AI, Brainstorm Business AI, Universal Teacher AI, Agent AI y Coder AI.
- Modo thinking/reasoning (la model card menciona etiquetas think).

## Casos de uso

- Atencion al cliente multilingue: el modelo declara soporte de 16 idiomas, incluido espanol, y modos de instruccion conversacional, lo que permite construir asistentes multi-turno en varios idiomas con un unico despliegue local.
- Generacion de codigo en pipelines internos: con soporte de tool calling y un perfil Coder, puede integrarse en flujos de revision o generacion de codigo donde no se quiera enviar codigo propietario a APIs externas.
- Agentes autonomos locales: las etiquetas `agents`, `tools` y `harness`, junto con los modos de razonamiento alto y extra alto, lo hacen adecuado para tareas multi-paso con llamadas a herramientas en entornos con requisitos de privacidad.
- Escritura creativa y narrativa: los modos de escritura creativa, ficcion y roleplaying permiten usarlo como motor de generacion literaria o de personajes conversacionales.
- Asistente educativo: el "Universal Teacher AI Construct" y los modos de razonamiento permiten desplegar tutores locales que expliquen conceptos paso a paso.
- Brainstorming y apoyo a negocio: los constructos de brainstorming y negocio estan pensados para sesiones de ideacion y analisis empresarial asistido.
- Inferencia en equipos con GPU de consumo: las cuantizaciones Q2_K a Q4_K_M (25,7 a 36,7 GB) permiten ejecutar el modelo en estaciones de trabajo con 24-48 GB de VRAM o con descarga parcial a RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero, sin contar overhead de contexto):
  - Q2_K: 25,7 GB
  - Q3_K_S: 27,9 GB; Q3_K_M: 29,6 GB; Q3_K_L: 31,0 GB
  - IQ4_XS: 31,8 GB
  - Q4_K_S: 35,3 GB; Q4_K_M: 36,7 GB (recomendadas por el autor)
  - Q5_K_S: 40,8 GB; Q5_K_M: 41,6 GB
  - Q6_K: 51,8 GB
  - Q8_0: 60,4 GB
  - Ficheros mmproj: 0,7 GB (Q8_0) y 1,0 GB (f16)
- GPU recomendadas: no disponibles de forma explicita; por tamano, las cuantizaciones Q4_K_M y superiores requieren GPUs de 48 GB o mas (A6000, A100 80GB, H100) o configuraciones multi-GPU. Las cuantizaciones Q2_K a Q3_K pueden caber en GPUs de 24-32 GB (RTX 3090/4090, A5000) con contexto reducido.
- En GPU de consumo: si, con cuantizaciones bajas (Q2_K, Q3_K) en RTX 3090/4090 de 24 GB, o con offload parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros MoE de la familia Qwen de tamano similar, pero no hay datos verificables en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x (GGUF) | ~56,4B totales (metadatos) | No disponible | Apache 2.0 | GGUF |
| Alternativas Qwen MoE de tamano similar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo es un fine-tune de terceros (DavidAU) sobre la familia Qwen4; no se dispone de evaluacion independiente de calidad ni de benchmarks publicados.
- La nomenclatura "200x" y el conjunto de "AI Constructs" y "modos" no estan documentados tecnicamente en la informacion disponible; su comportamiento real en produccion no puede verificarse.
- Riesgo de alucinacion no cuantificado; al ser un modelo de razonamiento con modos "Xhigh", puede generar respuestas extensas y costosas en tokens.
- La longitud de contexto no esta disponible, lo que impide planificar cargas de contexto largo con seguridad.
- El repo GGUF ocupa 413 GB en total por incluir todas las cuantizaciones; el despliegue debe seleccionar un unico fichero.
- Aunque la licencia es Apache 2.0, el modelo base y los datos de entrenamiento del fine-tune no estan detallados; conviene revisar la licencia y procedencia del modelo base antes de uso comercial.
- Los modos de razonamiento y los constructos pueden requerir prompts especificos no documentados en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x
- Cuantizaciones imatrix/i1: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
