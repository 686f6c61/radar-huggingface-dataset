# gianlucamazza/SmolLM2-360M-Instruct-ort-genai-int4-cpu

## Resumen

SmolLM2-360M-Instruct-ort-genai-int4-cpu es una exportación a ONNX Runtime GenAI, cuantizada a int4 y orientada al execution provider de CPU, del modelo instruct HuggingFaceTB/SmolLM2-360M-Instruct. No es un modelo nuevo ni un fine-tuning: todos los pesos y el entrenamiento original pertenecen al equipo SmolLM de Hugging Face, mientras que Gianluca Mazza firma únicamente la conversión y cuantización publicada en este repositorio.

El interés de esta ficha es práctico: ofrece un artefacto listo para ejecutar un modelo instruct de 360 millones de parámetros en una CPU convencional sin tener que realizar la conversión uno mismo. El autor lo describe explícitamente como un artefacto de prueba, no apto para producción, y advierte de que no ha publicado ninguna evaluación de calidad de esta cuantización concreta, por lo que cabe esperar cierta pérdida frente al modelo original en fp16/bf16.

El modelo hereda del original su naturaleza compacta (360M parámetros, arquitectura transformer densa, contexto configurado en 8192 tokens en el `genai_config.json`) y su enfoque principal en inglés. Es relevante para quien quiera validar pipelines de ONNX Runtime GenAI, prototipar en hardware modesto o experimentar con despliegues ligeros en CPU antes de escalar a modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredado de SmolLM2-360M-Instruct); exportado a ONNX Runtime GenAI |
| Parametros totales | 360 millones (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (según `genai_config.json`) |
| Tipos de cuantizacion | int4 (pesos); el repositorio solo publica esta variante |
| Idiomas soportados | Inglés (el modelo base "primarily understands and generates content in English") |
| Licencia | Apache-2.0 (igual que el modelo base) |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), con `genai_config.json`, `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja` (ChatML) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-360M-Instruct, un transformer denso de 360 millones de parámetros entrenado por el equipo SmolLM de Hugging Face (Allal et al., 2025, *SmolLM2: When Smol Goes Big*). Este repositorio no aporta información adicional sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni las fases de alineación (RLHF/DPO) del modelo original; esos detalles deben consultarse en la model card de HuggingFaceTB/SmolLM2-360M-Instruct.

La contribución técnica de este repositorio es la conversión a formato ONNX y la cuantización de los pesos a int4 para su ejecución con ONNX Runtime GenAI sobre el execution provider de CPU. El paquete incluye la configuración de generación (`genai_config.json`) con contexto de 8192 tokens y una plantilla de chat en formato ChatML. No se documenta ninguna innovación arquitectónica propia ni cambios en el proceso de decodificación; se trata de un artefacto de despliegue, no de investigación.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat ChatML (`<|im_start|>` / `<|im_end|>`).
- Instrucciones y respuestas multi-turno dentro de la ventana de contexto configurada (8192 tokens).
- Ejecución en CPU mediante ONNX Runtime GenAI, sin requisito de GPU.
- Generación por streaming token a token a través de la API `og.Generator` y `tokenizer.create_stream()`.
- Capacidades de razonamiento, código y matemáticas: no se documentan evaluaciones específicas para esta cuantización; deben asumirse las del modelo base con la pérdida adicional propia de int4.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes o razonamiento multi-paso: no documentado.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no documentado.

## Casos de uso

- Pruebas de integración con ONNX Runtime GenAI: sirve para validar la API `og.Model`, `og.GeneratorParams` y el streaming en un pipeline propio antes de invertir en modelos mayores, gracias a su tamaño reducido y a que ya está en formato ONNX.
- Prototipado en CPU sin GPU: permite levantar un chatbot instruct básico en una máquina sin acelerador, útil para demos internas o entornos de desarrollo con recursos limitados.
- Evaluación de la pérdida por cuantización int4: al ser una conversión de un modelo conocido, permite comparar salidas frente al original fp16/bf16 en la tarea propia y decidir si la degradación es aceptable.
- Generación de texto auxiliar de bajo coste: tareas como resúmenes cortos, reformulación de frases o clasificación simple en inglés, donde un modelo de 360M puede bastar y el coste de inferencia en CPU es mínimo.
- Base para experimentos de despliegue en entornos Windows: el autor documenta trabajo en xllama sobre ONNX Runtime en Windows (incluido Xbox en Developer Mode), lo que hace de este artefacto un punto de partida para pruebas en ese ecosistema, aunque el autor aclara que esta conversión de CPU no se ha ejecutado en una Xbox.
- Docencia y aprendizaje: un modelo pequeño, con licencia Apache-2.0 y formato ONNX, es adecuado para explicar el ciclo completo de cuantización, exportación y ejecución de un LLM sin requerir hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no ha publicado ninguna evaluación de calidad de esta cuantización y que no ha medido su velocidad; tampoco se aportan cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal (ejecución en CPU); el repositorio ocupa 0,4 GB, lo que da una idea del orden de magnitud de los pesos int4 más ficheros auxiliares.
- GPU recomendadas: no documentadas; el artefacto está orientado al execution provider de CPU de ONNX Runtime GenAI.
- Compatibilidad con GPU de consumo: no documentada para esta conversión concreta.
- Opciones de despliegue: ONNX Runtime GenAI (`pip install onnxruntime-genai`), con descarga vía `huggingface_hub` (`hf download`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput estimados: no disponibles. El autor advierte que las cifras de throughput de xllama no describen este repositorio, ya que no es el fichero que xllama distribuye.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-ort-genai-int4-cpu (este) | 360M | 8192 | ONNX int4, ORT GenAI CPU | Apache-2.0 | Conversión experimental, sin evaluación de calidad publicada |
| HuggingFaceTB/SmolLM2-360M-Instruct (base) | 360M | No disponible en esta ficha | Safetensors (formato original de HF) | Apache-2.0 | Modelo original en fp16/bf16; referencia de calidad frente a la cuantización |
| SmolLM2-135M-Instruct | 135M | No disponible en esta ficha | Safetensors | Apache-2.0 | Variante más pequeña de la misma familia, para comparar coste y capacidad |
| SmolLM2-1.7B-Instruct | 1.7B | No disponible en esta ficha | Safetensors | Apache-2.0 | Variante mayor de la familia, con más capacidad a cambio de más recursos |

Los datos de contexto de las variantes 135M y 1.7B no se han verificado en la información proporcionada y se marcan como no disponibles para no inventar cifras.

## Limitaciones y advertencias

- Artefacto experimental: el autor lo califica como "test artifact, not a model for production use" y no publica evaluación de calidad de la cuantización int4.
- Pérdida de calidad esperable frente al modelo original fp16/bf16 por la cuantización a int4; hay que validar las salidas en la tarea propia antes de confiar en ellas.
- Sesgos y alucinaciones: el modelo base advierte de que su salida puede ser inexacta o sesgada; esta conversión hereda esas limitaciones sin mitigación adicional.
- Idioma: el modelo base está orientado principalmente al inglés; el rendimiento en castellano no está documentado y probablemente sea limitado.
- Contexto: la ventana está fijada en 8192 tokens en `genai_config.json`; no se documenta comportamiento más allá de ese límite.
- Licencia: Apache-2.0 permite uso comercial, pero exige mantener la atribución del modelo base al redistribuir.
- Alcance del repositorio: no se ha ejecutado en Xbox y su velocidad no se ha medido; las cifras de xllama no son aplicables a este fichero.
- Dependencia de ONNX Runtime GenAI: el artefacto solo es utilizable con esa librería y su execution provider de CPU; no se ofrece GGUF ni otros formatos.
- Los binarios `onnxruntime.dll` y `onnxruntime-genai.dll` que distribuye xllama están parcheados por ese proyecto y no son builds oficiales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gianlucamazza/SmolLM2-360M-Instruct-ort-genai-int4-cpu
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
- Proyecto xllama: https://github.com/gianlucamazza/xllama
- Web del autor: https://gianlucamazza.it
- GitHub del autor: https://github.com/gianlucamazza
- Pull request onnxruntime-genai #2280: https://github.com/microsoft/onnxruntime-genai/pull/2280
- Pull request onnxruntime-genai #2300: https://github.com/microsoft/onnxruntime-genai/pull/2300
- Pull request onnxruntime-genai #2316: https://github.com/microsoft/onnxruntime-genai/pull/2316
- Pull request onnxruntime #29732: https://github.com/microsoft/onnxruntime/pull/29732
- Issue onnxruntime #29739: https://github.com/microsoft/onnxruntime/issues/29739
- Issue onnxruntime #29730: https://github.com/microsoft/onnxruntime/issues/29730
