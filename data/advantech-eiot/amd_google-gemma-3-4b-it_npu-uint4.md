# Advantech-EIOT/AMD_google-gemma-3-4b-it_NPU-UINT4

## Resumen

Este repositorio distribuye la build para NPU de Ryzen AI del modelo Gemma 3 4B instruction-tuned de Google, empaquetada para ONNX Runtime GenAI y orientada a despliegue en la NPU integrada de los procesadores AMD Ryzen AI. El autor del repositorio es Advantech-EIOT, pero no ha entrenado ni cuantizado el modelo: los ficheros son identicos byte a byte a los de `amd/Gemma-3-4b-it-mm-onnx-ryzenai-npu`, la build oficial de AMD. Su relevancia practica es que permite ejecutar un modelo multimodal (texto e imagen) de 4B parametros en la NPU de un portatil o mini-PC con Ryzen AI, sin depender de GPU dedicada.

El modelo base es `google/gemma-3-4b-it`, un transformer de 34 capas con hidden size 2560, 8 cabezas de atencion y 4 cabezas KV, con una ventana de contexto declarada de 131.072 tokens en `genai_config.json`. El decodificador esta cuantizado a UINT4 mediante AWQ (group size 128, asimetrico) con activaciones en BF16, y se separa en tres componentes ONNX: decodificador de lenguaje, embeddings de token e imagen, y encoder de vision que acepta imagenes redimensionadas a 896x896 píxeles.

La ficha es relevante para quien necesite evaluar rapidamente si este artefacto encaja en un despliegue de inferencia local en hardware AMD con NPU, dado que el formato no es el habitual de Hugging Face Transformers sino un paquete ONNX Runtime GenAI con nombres de fichero fijados por configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer decoder-only), 34 capas, hidden size 2560, 8 cabezas de atencion, 4 cabezas KV |
| Parametros totales | 4B (heredados de `google/gemma-3-4b-it`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (`genai_config.json`) |
| Tipos de cuantizacion | UINT4 en pesos del decodificador (AWQ, group size 128, asimetrico), activaciones BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | ONNX (`model.onnx`, `model.onnx.data`, `model.pb.bin`), ONNX Runtime GenAI |
| Entrada | Texto e imagenes 896x896 (RGB, media 0.5, desviacion 0.5) |
| Salida | Texto |
| Tamano del repo | 6,7 GB |
| Libreria | onnxruntime-genai |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo Gemma 3 4B instruction-tuned de Google: transformer decoder-only de 34 capas, dimension oculta 2560, 8 cabezas de atencion y 4 cabezas KV (GQA), con un encoder de vision separado que procesa imagenes de 896x896. No hay cambios arquitectonicos por parte de Advantech ni de AMD respecto al modelo original en cuanto a estructura; la unica transformacion es la conversion a ONNX y la cuantizacion del decodificador.

El decodificador fue cuantizado, segun AMD, con AMD Quark a UINT4 mediante AWQ (group size 128, esquema asimetrico), conservando activaciones en BF16, y posteriormente construido con ONNX Runtime GenAI Model Builder y post-procesado para despliegue en NPU. No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni sobre si hubo RLHF o DPO; esos detalles pertenecen a la model card del modelo base de Google, que no se incluye aqui.

## Capacidades

- Generacion de texto conversacional en modo instruction-tuned, heredado de `google/gemma-3-4b-it`.
- Procesamiento de imagen: el paquete incluye un encoder de vision ONNX que acepta imagenes de 896x896 y las integra como embeddings en el flujo del modelo (pipeline `image-text-to-text`).
- Razonamiento y respuesta a instrucciones en formato chat, con plantilla `chat_template.jinja` incluida.
- Capacidad de contexto largo: hasta 131.072 tokens segun la configuracion de GenAI.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatiles o mini-PC con Ryzen AI: el modelo se ejecuta sobre la NPU integrada, liberando CPU y GPU, y permite conversaciones multi-turno con hasta 131.072 tokens de contexto sin salir del dispositivo.
- Descripcion y analisis de imagenes en el borde: el encoder de vision integrado permite enviar capturas o fotos de 896x896 y obtener descripciones o respuestas textuales, util en aplicaciones de inspeccion visual ligera o asistencia documental.
- Procesamiento de documentos largos con OCR previo: gracias a la ventana de contexto de 131.072 tokens, se pueden pasar transcripciones extensas o contratos completos para resumen, extraccion de clausulas o preguntas y respuestas sobre el contenido.
- Prototipado de asistentes de atencion al cliente en hardware de bajo consumo: al estar empaquetado como ONNX Runtime GenAI, se integra en aplicaciones de escritorio o servicios locales sin necesidad de infraestructura cloud.
- Evaluacion de despliegues ONNX en NPU AMD: sirve como referencia para medir latencia y viabilidad de modelos multimodales cuantizados a UINT4 en Ryzen AI antes de pasar a produccion.
- Educacion e investigacion en inferencia eficiente: el paquete permite estudiar el comportamiento de un modelo 4B cuantizado a 4 bits con encoder de vision en un runtime distinto de Transformers, comparando calidad frente a la version BF16.
- Automatizacion de tareas de escritorio con entrada multimodal: combinado con capturas de pantalla, puede generar resumenes o respuestas sobre la interfaz mostrada, siempre que la aplicacion gestione el preprocesado de imagen a 896x896.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 6,7 GB en total; el decodificador en UINT4 ocupa una fraccion sustancial de ese tamano, pero no se dispone de desglose exacto por fichero en la informacion proporcionada. Al ejecutarse en NPU, el consumo relevante es memoria del sistema compartida, no VRAM dedicada.
- GPU recomendadas: no aplica como requisito principal; el artefacto esta construido para NPU de AMD Ryzen AI. No se dispone de datos de rendimiento en GPU en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible. El paquete esta orientado a NPU; para GPU habria que usar otras builds (por ejemplo, las de ONNX Runtime GenAI para GPU o los pesos originales de Gemma 3).
- Opciones de despliegue: ONNX Runtime GenAI (libreria declarada), con los ficheros `model.onnx`, `gemma-3-embedding.onnx`, `gemma-3-vision-npu.onnx` y `genai_config.json`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| AMD_google-gemma-3-4b-it_NPU-UINT4 (este) | 4B | 131.072 | ONNX Runtime GenAI, UINT4 AWQ, NPU Ryzen AI | Gemma Terms of Use | Build identica a la de AMD, redistribuida por Advantech |
| `amd/Gemma-3-4b-it-mm-onnx-ryzenai-npu` | 4B | 131.072 | ONNX Runtime GenAI, UINT4, NPU Ryzen AI | Gemma Terms of Use | Origen exacto de los ficheros; misma funcionalidad |
| `google/gemma-3-4b-it` | 4B | 131.072 (declarado en el modelo base) | safetensors, Transformers | Gemma Terms of Use | Version BF16 sin cuantizar; requiere GPU o CPU con mas memoria |
| Otros modelos multimodales de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio no aporta ninguna mejora ni cambio respecto a la build de AMD; cualquier incidencia debe contrastarse con `amd/Gemma-3-4b-it-mm-onnx-ryzenai-npu` en la revision `ef8382f1cec8f21f9dadfac8a5a9c86956678d3e`.
- La cuantizacion UINT4 con AWQ puede degradar la calidad respecto al modelo BF16 original, especialmente en tareas de razonamiento complejo o generacion de codigo; no se han publicado evaluaciones de esa perdida en la informacion disponible.
- El modelo esta atado a la NPU de Ryzen AI y al runtime ONNX Runtime GenAI; no es portable directamente a otros backends sin reconvertir los pesos.
- Los nombres de fichero estan fijados por `genai_config.json` y no deben modificarse; cualquier renombrado rompe la carga.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B, agravado por la cuantizacion a 4 bits; conviene validar salidas en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base de Google, no documentados aqui.
- Idiomas soportados: no disponible; la model card no detalla cobertura linguistica.
- Uso comercial sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; es necesario revisar ambas antes de desplegar en produccion.
- El pipeline declarado es `image-text-to-text`, pero el soporte de tool calling, agentes o modo thinking no esta documentado en este paquete.
- El numero de descargas (71) y la ausencia de likes sugieren poca validacion comunitaria; conviene probar el artefacto antes de adoptarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Advantech-EIOT/AMD_google-gemma-3-4b-it_NPU-UINT4
- Build original de AMD: https://huggingface.co/amd/Gemma-3-4b-it-mm-onnx-ryzenai-npu
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
