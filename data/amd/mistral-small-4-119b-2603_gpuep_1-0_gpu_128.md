# amd/Mistral-Small-4-119B-2603_gpuep_1.0_gpu_128

## Resumen

`amd/Mistral-Small-4-119B-2603_gpuep_1.0_gpu_128` es una version cuantizada y optimizada del modelo multimodal `mistralai/Mistral-Small-4-119B-2603`, publicada por AMD para su despliegue en hardware Ryzen AI mediante ONNX Runtime GenAI. El modelo base es un vision-language de Mistral AI con 119 000 millones de parametros en el nombre del checkpoint, orientado a tareas de image-text-to-text, conversacion y razonamiento multimodal.

La version de AMD aplica una estrategia de cuantizacion agresiva: el decoder de texto usa INT4 con grupos de 128 y activaciones FP16, los expertos MoE emplean QMoE INT4 con block size 128, la LM head usa INT4 MatMulNBits con grupos de 32, y tanto el encoder de vision como el modelo de embeddings se mantienen en FP16. El resultado es un repositorio de 64,3 GB en formato ONNX, gestionado con la libreria `onnxruntime-genai` y el backend `hip-ep` de AMD.

Es relevante porque muestra el patron actual de despliegue de modelos frontera en NPU/GPU integradas de PC: cuantizacion selectiva por componente (INT4 en pesos del decoder y expertos, FP16 en vision y embeddings) para encajar un modelo de escala 119B en memoria de dispositivo, manteniendo la torre visual sin perdida de precision. La licencia combina Apache 2.0 para el modelo base y MIT para las modificaciones de AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language con mezcla de expertos (MoE) en el decoder de texto, segun la nomenclatura del checkpoint y la estrategia QMoE declarada |
| Parametros totales | 119B (segun el identificador del checkpoint; desglose exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 RTN grupo 128 con activaciones FP16 (decoder); QMoE INT4 block size 128 (expertos MoE); INT4 MatMulNBits simetrico grupo 32, accuracy_level 4 (LM head); FP16 (encoder de vision y embeddings) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (modelo base) + MIT (modificaciones de AMD) |
| Formato de pesos | ONNX (libreria `onnxruntime-genai`), repositorio de 64,3 GB |

## Arquitectura y entrenamiento

El modelo base es `mistralai/Mistral-Small-4-119B-2603`, un vision-language de Mistral AI con pipeline `image-text-to-text`. La model card de AMD no detalla la arquitectura interna del base, pero la estrategia de cuantizacion confirma la presencia de una torre de vision separada (mantenida en FP16), un modelo de embeddings (FP16), un decoder de texto con expertos MoE (cuantizados con QMoE INT4) y una LM head independiente (INT4 MatMulNBits). No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion destacable de esta publicacion es la propia optimizacion de despliegue: AMD ha generado el modelo con Olive Mobius Builder y ha aplicado cuantizacion diferenciada por modulo para ejecutar en Ryzen AI mediante el backend `hip-ep` de ONNX Runtime. El uso de QMoE con block size 128 en los expertos y de MatMulNBits con accuracy_level 4 en la LM head es una eleccion tipica para preservar precision en las capas mas sensibles mientras se reduce el peso de los expertos. No se han documentado tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con contexto multimodal (imagen + texto).
- Comprension de imagenes y respuesta en formato image-text-to-text (pipeline declarado).
- Razonamiento multimodal: el modelo base es de la familia Mistral Small 4, orientada a tareas de razonamiento, aunque la model card de AMD no detalla capacidades especificas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun el campo `language`.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente visual en PC con Ryzen AI: el modelo se ejecuta en NPU/GPU integrada via ONNX Runtime GenAI y `hip-ep`, permitiendo consultas sobre imagenes locales (capturas, documentos escaneados, fotos) sin enviar datos a la nube.
- Analisis de documentos e imagenes en aplicaciones de escritorio: al mantener el encoder de vision en FP16, es adecuado para tareas de lectura de texto en imagen (OCR asistido), descripcion de capturas y resumen de contenido visual en herramientas ofimaticas.
- Automatizacion de soporte tecnico con entrada visual: el pipeline image-text-to-text permite recibir capturas de pantalla de errores y generar respuestas en ingles; la cuantizacion INT4 reduce el coste de memoria para despliegue en equipos de usuario final.
- Prototipado de agentes multimodales en local: el formato ONNX y la libreria `onnxruntime-genai` facilitan la integracion en pipelines C++/Python de bajo nivel para pruebas de concepto sin GPU de datacenter.
- Evaluacion de cuantizacion QMoE para investigadores: el checkpoint sirve como referencia para medir el impacto de INT4 con block size 128 en expertos MoE frente a FP16 en tareas de vision-lenguaje.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse en hardware local de AMD, encaja en escenarios donde no se permite salida a servicios en la nube, siempre que el caso de uso sea en ingles.
- Generacion de descripciones de producto a partir de imagenes en catalogos: el modelo puede producir texto en ingles a partir de fotos, util en pipelines de comercio electronico con procesamiento local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 64,3 GB en disco; con pesos INT4 en decoder, expertos y LM head y FP16 en vision y embeddings, el consumo en memoria de dispositivo sera del orden de decenas de GB, aunque no se proporciona una cifra oficial de VRAM.
- GPU recomendadas: hardware AMD Ryzen AI con soporte `hip-ep` (la model card indica explicitamente "optimized deployment on AMD Ryzen AI hardware"). No se especifican modelos concretos de GPU o NPU.
- Cabe en consumer GPU: no disponible; el tamaño del repositorio (64,3 GB) supera la VRAM de la mayoria de GPU de consumo, por lo que el despliegue previsto es en plataformas Ryzen AI con memoria unificada o en GPU profesionales.
- Opciones de despliegue: ONNX Runtime GenAI (`onnxruntime-genai`) con backend `hip-ep` de AMD. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| `amd/Mistral-Small-4-119B-2603_gpuep_1.0_gpu_128` | 119B (total) | no disponible | ONNX, `onnxruntime-genai`, backend `hip-ep` | Apache 2.0 + MIT | Cuantizado INT4/FP16 para Ryzen AI |
| `mistralai/Mistral-Small-4-119B-2603` | 119B (total) | no disponible | Pesos originales de Mistral AI | Apache 2.0 | Modelo base sin cuantizar de AMD |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo entrenado principalmente en ingles, es probable que el rendimiento en otros idiomas sea inferior.
- Riesgo de alucinacion: no se cuantifica; como modelo generativo multimodal, puede producir descripciones o respuestas incorrectas sobre imagenes, especialmente tras cuantizacion INT4.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles (`en`); la longitud de contexto no esta disponible, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: el modelo base es Apache 2.0 y las modificaciones de AMD son MIT, por lo que el uso comercial esta permitido con atribucion y conservacion de avisos; hay que revisar el archivo NOTICE para los ficheros modificados.
- Caveats para produccion: la cuantizacion INT4 en decoder, expertos y LM head puede degradar la precision respecto al modelo base; no hay benchmarks publicados que cuantifiquen esa perdida. El despliegue esta atado al stack ONNX Runtime GenAI y al backend `hip-ep` de AMD, lo que limita la portabilidad a otras plataformas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.
- El modelo se ha optimizado para Ryzen AI; no se garantiza su funcionamiento correcto en GPU NVIDIA u otras aceleradoras.

## Enlaces

- Hugging Face (version AMD): https://huggingface.co/amd/Mistral-Small-4-119B-2603_gpuep_1.0_gpu_128
- Modelo base en Hugging Face: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Libreria ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
- ONNX Runtime (backend AMD HIP EP): https://onnxruntime.ai/docs/execution-providers/ROCm-ExecutionProvider.html
