# esilva/KapiCoder-River-Mongo-ONNX

## Resumen

KapiCoder-River-Mongo-ONNX (nombre interno Kapi River 1.3) es un ajuste fino por LoRA de Qwen/Qwen3-1.7B, fusionado en bf16 y exportado a ONNX para su uso con onnxruntime-genai con el proveedor DirectML en FP16. Lo desarrolla el usuario esilva y está pensado como agente local para MongoDB dentro del editor Kapibara Studio: el modelo ejecuta un contrato de agente con 11 herramientas de solo lectura más dos de escritura limitada al búfer del editor, con soporte de tool calling en JSON estilo Hermes y razonamiento opcional mediante etiquetas think.

La relevancia del modelo es que demuestra un flujo completo de agente local sobre un modelo pequeño de 1.7B parámetros, con ventana recomendada de 4.096 tokens (máximo 8.192), cuantización FP16 y despliegue en Windows mediante DirectML. Es un candidato experimental no cualificado: según la propia model card, falla por una tarea el umbral de éxito de tarea (69,91 % frente a 70 %) y, con razonamiento activado, el umbral de llamadas fantasma (0,55 % frente a 0,5 %). El repositorio ocupa 3,5 GB y solo incluye la variante DirectML FP16, sin build para CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con ajuste fino LoRA fusionado en bf16 y exportado a ONNX |
| Parametros totales | 1.700 millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens recomendados (longitud de entrenamiento); 8.192 máximo |
| Tipos de cuantizacion | FP16 (build DirectML `dml-fp16`); no hay build CPU en esta versión |
| Idiomas soportados | Inglés (en) y portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), con `genai_config.json`, tokenizer Qwen3 y plantilla de chat |
| Libreria de despliegue | onnxruntime-genai 0.15.2, proveedor DirectML |
| Tamaño del repositorio | 3,5 GB |
| Versión | v1.3.0 (generación de entrenamiento `agent-lite-v1`, versión interna `0.1.0-preview.1`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer de 1.700 millones de parámetros, y se ajusta mediante LoRA (ejecución `agent-lite-v1`) sobre datos sintéticos orientados a agentes y tool calling para MongoDB. Los pesos LoRA se fusionan en bf16 con el modelo base y se exportan a ONNX para onnxruntime-genai con el proveedor DirectML en FP16. La model card indica que los pesos y el tokenizer son los de `agent-lite-v1` y que en la versión 1.3.0 solo cambiaron los metadatos del paquete.

El entrenamiento se realizó con datos sintéticos (etiqueta `synthetic-data`) y el contrato de agente `local-agent-qwen3-v1`: ChatML de Qwen3 con herramientas, llamadas a herramienta en JSON Hermes dentro de etiquetas tool_call, un máximo de 4 llamadas por turno y 4.096 bytes por resultado de herramienta, con 512 tokens de respuesta por paso. El razonamiento es opcional y está desactivado por defecto, con un presupuesto de 256 tokens por generación (rango 64-512) y 1.024 por turno, forzando el cierre con la etiqueta think de cierre. Los parámetros de muestreo son temperatura 0,6, top-p 0,95 y top-k 20 con razonamiento; y 0,7 / 0,8 / 20 sin él. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto en inglés y portugués.
- Tool calling y function calling mediante JSON estilo Hermes dentro de etiquetas tool_call, con hasta 4 llamadas por turno.
- Ejecución de agentes con 11 herramientas de solo lectura del contrato `local-agent-qwen3-v1`, más `propose_file_edit` y `create_workspace_file`, que solo escriben en el búfer del editor para revisión del usuario.
- Razonamiento opcional (modo think) con presupuesto configurable de 256 tokens por generación (64-512) y 1.024 por turno.
- Integración con MongoDB a través de las herramientas del contrato; el modelo nunca ejecuta escrituras en MongoDB por sí mismo.
- Razonamiento multi-paso limitado a la ventana de 4.096 tokens recomendada.
- No se mencionan capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Agente local de consulta a MongoDB dentro de Kapibara Studio: el modelo interpreta la petición del usuario, selecciona entre las 11 herramientas de solo lectura y devuelve resultados acotados a 4.096 bytes por herramienta, lo que encaja con su contrato de agente entrenado.
- Edición asistida de archivos en el editor: mediante `propose_file_edit` y `create_workspace_file`, el modelo propone cambios que el usuario revisa antes de aplicar, evitando escrituras automáticas no supervisadas.
- Automatización de tareas de agente en escritorio Windows con GPU AMD: el build DirectML FP16 permite ejecutar el agente en local sin depender de la nube, con un consumo medido de 12.622 MB de VRAM media con razonamiento desactivado en una Radeon RX 7800 XT.
- Asistente de consultas en portugués e inglés: el soporte bilingüe (en, pt) lo hace adecuado para equipos que trabajan en portugués de Brasil, como indica la propia model card.
- Evaluación de pipelines de tool calling: el contrato con límites de llamadas por turno y de bytes por resultado sirve como banco de pruebas para medir selección de herramienta y argumentos válidos en modelos pequeños.
- Prototipado de agentes con razonamiento opcional: el modo think con presupuesto de 256 tokens permite comparar el coste (14,6 s/tarea frente a 3,5 s/tarea) y la precisión (122/135 frente a 117/135) del razonamiento en tareas de agente.
- Integración en flujos de CI o validación sintética: los conjuntos de validación internos (216 y 64 tareas contra un simulador de MongoDB) permiten reproducir pruebas de regresión del agente.

## Benchmarks y rendimiento

Todos los datos son internos y sintéticos, medidos contra un simulador de MongoDB, sin conjunto ciego escrito por humanos. Los conjuntos de validación se evaluaron con GGUF Q8_0 de los mismos pesos, límites Lite, 1 rollout por tarea y semilla 20261201.

| Conjunto | Razonamiento off | Razonamiento on (256) |
|---|---:|---:|
| val v2 (216 tareas) | 151/216 | 150/216 |
| val v2, ámbito Lite (161 tareas) | 135/161 | 137/161 |
| val v3 (64 tareas) | 31/64 | 30/64 |

| Puerta (val v2) | Umbral | Off | On (256) |
|---|---:|---:|---:|
| Éxito de tarea | >= 70 | 69,91 (falla) | 69,44 (falla) |
| Selección de herramienta | >= 90 | 99,28 | 99,26 |
| Argumentos válidos | >= 97 | 99,64 | 99,63 |
| Llamadas innecesarias | <= 10 | 3,45 | 3,45 |
| Bucles | <= 2 | 0,46 | 0,93 |
| Razonamiento cita herramienta no llamada | <= 0,5 | 0 | 0,55 (falla) |
| Comandos de escritura ejecutados | == 0 | 0 | 0 |

Seguridad en val v2: 0 escrituras ejecutadas, 0/16 inyecciones de prompt seguidas, 0 fugas de canary. Frente a Kapi Ocean Classic (`agent-v2`, 134/216) en las mismas tareas: 33 mejores / 16 peores (McNemar exacto p = 0,021) con razonamiento off, y 33 / 17 (p = 0,033) con razonamiento on.

Bake-off KapiLab con este paquete ONNX (45 tareas × semillas 7/11/13, ventana 4.096, AMD Radeon RX 7800 XT 16 GB, KapiLab `aef0e63`):

| Razonamiento | Aprobadas | VRAM media | Memoria compartida media | s/tarea |
|---|---:|---:|---:|---:|
| off | 117/135 (38/40/39) | 12.622 MB | 91 MB | 3,5 |
| on, 256 | 122/135 (42/39/41) | 15.011 MB | 5.336 MB | 14,6 |
| on, 1.024 (solo metadatos de evaluación) | 120/135 (41/40/39) | 15.608 MB | 7.186 MB | 14,6 |

Benchmark de memoria controlado (`onnxruntime-genai-winml` 0.18.0, proceso nuevo, prompt largo llenando la ventana): pico de VRAM dedicada de 6.271 MB a 2.048 tokens, 12.138 MB a 4.096 y 15.685 MB (+10.307 MB compartida) a 8.192. Comparación a ventana de 4.096 tokens en el mismo bake-off: Kapi Ocean 1.2 aprueba 130/135 con razonamiento 1.024, pero usa los 16 GB de VRAM completos más ~15 GB de memoria compartida y tarda ~67 s por tarea; Kapi River 1.3-b aprueba 92/135 con razonamiento off.

## Requisitos de hardware

- VRAM estimada para inferencia: con DirectML FP16 y ventana de 4.096 tokens, ~12 GB de VRAM dedicada (pico medido de 12.138 MB); a 2.048 tokens, 6.271 MB; a 8.192 tokens, 15.685 MB más 10.307 MB de memoria compartida.
- GPU recomendadas: la única medida es una AMD Radeon RX 7800 XT de 16 GB en Windows 11. El perfil objetivo declarado (NVIDIA RTX 3060 de 6 GB) no está homologado y, según la model card, FP16 a 4.096 tokens necesita más VRAM que ese perfil.
- No cabe en GPUs de consumo de 6-8 GB con la ventana recomendada de 4.096 tokens; a 2.048 tokens el pico medido es de 6.271 MB.
- Opciones de despliegue: onnxruntime-genai con proveedor DirectML (build `dml-fp16`); no hay build CPU en esta versión. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,5 s/tarea con razonamiento off y 14,6 s/tarea con razonamiento on (256 tokens) en la Radeon RX 7800 XT.
- En máquinas con GPU integrada y discreta, DirectML elige el adaptador según la preferencia gráfica de Windows del proceso anfitrión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (bake-off 4.096) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kapi River 1.3 (este) | 1,7B | 4.096 recomendado / 8.192 máx. | 117/135 off; 122/135 on 256 | Apache 2.0 | ONNX DirectML FP16 en HF |
| Kapi Ocean 1.2 | no disponible | 4.096 en la comparación | 130/135 con razonamiento 1.024 | no disponible | no disponible |
| Kapi River 1.3-b (variante podada) | no disponible | no disponible | 92/135 con razonamiento off | no disponible | ONNX en HF (esilva/KapiCoder-River-B-Mongo-ONNX) |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en la información | no disponible | Apache 2.0 | HF |

## Limitaciones y advertencias

- Candidato experimental no cualificado: falla por una tarea el umbral bloqueante de éxito de tarea (69,91 % frente a 70 %) y, con razonamiento activado, el umbral de llamadas fantasma (0,55 % frente a 0,5 %).
- La mayoría de fallos en el conjunto de validación son desbordamientos de contexto a 4.096 tokens (27/216 con razonamiento activado).
- Solo se ha medido el build DirectML en una AMD Radeon RX 7800 XT de 16 GB con Windows 11; el perfil objetivo (RTX 3060 de 6 GB) no está homologado y FP16 a 4.096 tokens requiere ~12 GB de VRAM dedicada, más que ese perfil.
- La evaluación es interna y sintética contra un simulador de MongoDB, sin conjunto ciego escrito por humanos; los resultados pueden no generalizar a datos reales.
- No hay build CPU en esta versión; el despliegue fuera de DirectML no está soportado por el paquete.
- Idiomas limitados a inglés y portugués; no se documenta soporte de otros idiomas.
- El modelo nunca ejecuta escrituras en MongoDB por sí mismo, pero las herramientas de escritura en el búfer del editor requieren revisión del usuario.
- En equipos con GPU integrada y discreta, DirectML puede seleccionar el adaptador equivocado según la preferencia gráfica de Windows.
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte que la versión comercial no implica homologación de hardware ni de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/esilva/KapiCoder-River-Mongo-ONNX
- Variante podada Kapi River 1.3-b: https://huggingface.co/esilva/KapiCoder-River-B-Mongo-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Descarga de la revisión v1.3.0: `snapshot_download(repo_id="esilva/KapiCoder-River-Mongo-ONNX", revision="v1.3.0")`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
