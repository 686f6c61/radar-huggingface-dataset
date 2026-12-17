# gianlucamazza/SmolLM2-360M-Instruct-ort-genai-int4-cpu

## Resumen

SmolLM2-360M-Instruct-ort-genai-int4-cpu es una exportación a ONNX Runtime GenAI en cuantización int4 del modelo instruct SmolLM2-360M-Instruct de Hugging Face, preparada por Gianluca Mazza para ejecutarse en CPU mediante el execution provider de CPU de ONNX Runtime GenAI. No es un modelo nuevo ni ha sido afinado: todos los pesos y el entrenamiento corresponden al equipo SmolLM de Hugging Face, y este repositorio contiene únicamente una copia convertida y cuantizada.

El interés del artefacto es práctico: permite probar un modelo instruct pequeño sobre CPU sin realizar la conversión a ONNX ni la cuantización. Con 360 millones de parámetros en int4 y un repositorio de 0,4 GB, el modelo cabe en prácticamente cualquier máquina y se integra mediante la librería `onnxruntime-genai` con una configuración de contexto de 8192 tokens en `genai_config.json`.

El propio autor lo califica como artefacto experimental de prueba, no apto para producción: no publica evaluación de calidad de esta cuantización y advierte de que puede haber pérdida de calidad frente al modelo original en fp16/bf16. El modelo base está orientado principalmente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2), exportado a ONNX Runtime GenAI |
| Parametros totales | 360 millones (modelo base SmolLM2-360M-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor configurado en `genai_config.json`) |
| Tipos de cuantizacion | int4 (pesos en `model.onnx` + `model.onnx.data`) |
| Idiomas soportados | Inglés (según la model card del modelo base) |
| Licencia | Apache-2.0 (la misma que el modelo base) |
| Formato de pesos | ONNX (`model.onnx`, `model.onnx.data`) con runtime `onnxruntime-genai` |
| Tamano del repositorio | 0,4 GB |
| Libreria | onnxruntime-genai |
| Pipeline | text-generation |
| Plantilla de chat | ChatML (`chat_template.jinja`) |
| Modelo base | HuggingFaceTB/SmolLM2-360M-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros desarrollado por el equipo SmolLM de Hugging Face (Allal et al., 2025, *SmolLM2: When Smol Goes Big*). Este repositorio no modifica ni reentrena el modelo: el autor indica explícitamente que todos los pesos y el entrenamiento son del equipo de Hugging Face y que el repositorio solo contiene una copia convertida y cuantizada, sin fine-tuning posterior.

La conversión consiste en exportar el modelo a formato ONNX para el runtime ONNX Runtime GenAI y cuantizar los pesos a int4 para ejecución en el execution provider de CPU. Los ficheros incluidos son `model.onnx` y `model.onnx.data` (pesos int4), `genai_config.json`, `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja` con plantilla ChatML. No se publican detalles sobre el proceso de cuantización (calibración, método exacto, número de tokens empleados) ni sobre el dataset de entrenamiento del modelo base en la información disponible.

El autor señala que la conversión se realizó mientras desarrollaba xllama, un proyecto MIT para ejecutar modelos pequeños en consola y en Xbox Series X|S en modo desarrollador. Este repositorio coincide con la entrada `smollm2-360m-cpu-int4` del catálogo de xllama en modelo base, precisión int4 y runtime ORT CPU, pero no es el fichero que xllama distribuye, por lo que las cifras de rendimiento de xllama no describen a este repositorio.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML.
- Instrucciones de formato chat mediante etiquetas de rol tipo ChatML (`<|im_start|>` / `<|im_end|>`), tal como muestra el ejemplo de la model card.
- Generación de texto autoregresiva con decodificación en streaming a través de `onnxruntime_genai`.
- Ejecución en CPU sin GPU mediante el execution provider de CPU de ONNX Runtime.
- Capacidad multilingüe limitada: el modelo base "entiende y genera contenido principalmente en inglés", según su model card.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Pruebas de integración de ONNX Runtime GenAI en CPU: permite validar el pipeline completo de carga de modelo, tokenización, generación y streaming sin necesidad de convertir ni cuantizar el modelo uno mismo.
- Prototipado de asistentes conversacionales ligeros: con plantilla ChatML y 8192 tokens de contexto, sirve para experimentar con diálogos multi-turno en entornos de desarrollo antes de escalar a un modelo mayor.
- Aplicaciones de escritorio o consola sin GPU: el repositorio ocupa 0,4 GB y se ejecuta en CPU, por lo que es adecuado para demos locales en máquinas modestas.
- Evaluación comparativa de cuantización: útil para medir la pérdida de calidad de int4 frente al modelo original en tareas concretas del usuario, tal como recomienda el autor.
- Educación y aprendizaje de runtimes de inferencia: el código de ejemplo de la model card (carga con `og.Model`, `GeneratorParams` y bucle de generación) sirve como referencia mínima de uso de `onnxruntime-genai`.
- Pruebas de portabilidad en entornos Windows/Xbox: el autor documenta que este trabajo surgió de xllama en Xbox Series X|S en modo desarrollador, aunque advierte de que esta conversión concreta para CPU no se ha ejecutado en una Xbox.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no hay evaluación de calidad publicada de esta cuantización y que la velocidad de este fichero no se ha medido.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; el repositorio ocupa 0,4 GB en disco con pesos int4.
- GPU recomendadas: no requiere GPU; está orientado al execution provider de CPU de ONNX Runtime GenAI.
- Cabe en cualquier equipo con CPU moderna y aproximadamente 0,5 GB de disco libre; no se especifican requisitos mínimos de RAM más allá de lo que implica cargar un modelo de 360M en int4.
- Opciones de despliegue: `onnxruntime-genai` (librería principal), con instalación vía `pip install onnxruntime-genai huggingface_hub` y descarga con `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles; el autor indica que la velocidad de este repositorio no se ha medido y que las cifras de xllama no son aplicables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-ort-genai-int4-cpu (este) | 360M | 8192 | ONNX int4, onnxruntime-genai CPU | Apache-2.0 | Hugging Face (60 descargas) |
| HuggingFaceTB/SmolLM2-360M-Instruct (base) | 360M | No disponible en la informacion | Safetensors (fp16/bf16), transformers | Apache-2.0 | Hugging Face |
| Modelos comparables de 360M en ONNX int4 | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al modelo base del que deriva: misma arquitectura y parámetros (360M), misma licencia Apache-2.0, pero este repositorio añade la conversión a ONNX int4 para CPU a costa de una posible pérdida de calidad no evaluada. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Experimental: el autor lo describe como artefacto de prueba, no para uso en producción.
- Sin evaluación de calidad publicada de la cuantización int4; se espera cierta pérdida de calidad frente al modelo original fp16/bf16 y debe verificarse en la tarea concreta.
- El modelo base "principalmente entiende y genera contenido en inglés"; el rendimiento en otros idiomas no está garantizado.
- El modelo base puede generar contenido inexacto o sesgado, según su model card.
- Licencia Apache-2.0: es obligatorio mantener la atribución del modelo base al redistribuir.
- No se ha ejecutado en Xbox ni medido su velocidad; las cifras de rendimiento de xllama no aplican a este repositorio.
- El autor no está afiliado ni respaldado por Microsoft ni por Hugging Face; Xbox es marca de Microsoft.
- Las DLL de `onnxruntime` y `onnxruntime-genai` que distribuye xllama están parcheadas y no son builds oficiales.
- La configuración de contexto en `genai_config.json` es de 8192 tokens; el comportamiento efectivo con contextos largos en CPU no está documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gianlucamazza/SmolLM2-360M-Instruct-ort-genai-int4-cpu
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- ONNX Runtime GenAI (GitHub): https://github.com/microsoft/onnxruntime-genai
- Proyecto xllama: https://github.com/gianlucamazza/xllama
- Web del autor: https://gianlucamazza.it
- GitHub del autor: https://github.com/gianlucamazza
- Pull request onnxruntime-genai #2280: https://github.com/microsoft/onnxruntime-genai/pull/2280
- Pull request onnxruntime-genai #2300: https://github.com/microsoft/onnxruntime-genai/pull/2300
- Pull request onnxruntime-genai #2316: https://github.com/microsoft/onnxruntime-genai/pull/2316
- Pull request onnxruntime #29732: https://github.com/microsoft/onnxruntime/pull/29732
- Issue onnxruntime #29739: https://github.com/microsoft/onnxruntime/issues/29739
- Issue onnxruntime #29730: https://github.com/microsoft/onnxruntime/issues/29730
