# McK41/athena-1.5

## Resumen

Athena 1.5 es un ajuste fino del modelo Qwen3-1.7B, desarrollado por el equipo de Neumann AI (publicado en Hugging Face bajo el identificador McK41). Se trata de una adaptacion orientada a la conversacion general, la generacion de codigo web y la respuesta sobre hechos, realizada mediante LoRA sobre el modelo base de Qwen y posteriormente convertida a ONNX en cuantizacion de 4 bits para su ejecucion directamente en el navegador mediante transformers.js.

Su relevancia principal reside en el formato de despliegue: al distribuirse como ONNX de 4 bits compatible con WebGPU y WASM, permite inferencia local en el cliente sin servidor, con un tamano de repositorio de 1,7 GB. Esto lo situa en la categoria de modelos pequenos para aplicaciones web interactivas, asistentes embebidos y prototipado rapido.

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B y la licencia Apache 2.0 del modelo base, lo que facilita su uso comercial. No obstante, la informacion publicada por el autor es muy escasa: no se detallan el dataset de ajuste, el numero de tokens de entrenamiento ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada por el autor) |
| Tipos de cuantizacion | ONNX de 4 bits (unica variante publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

Athena 1.5 parte de Qwen3-1.7B, un transformer denso de 1,7 mil millones de parametros. Sobre este modelo base se aplico un ajuste fino con LoRA orientado a tres dominios declarados por el autor: codigo web, conversacion general y hechos. Posteriormente, el modelo resultante se convirtio a ONNX en cuantizacion de 4 bits para su ejecucion en navegador con transformers.js, con soporte para WebGPU y WASM.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, la configuracion del LoRA (rango, alpha, modulos objetivo) ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se detalla si el contexto del modelo base se preservo o se modifico durante el ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Generacion y asistencia en codigo web (HTML, CSS, JavaScript), segun el dominio declarado de ajuste.
- Respuesta sobre hechos generales, con advertencia explicita del autor sobre posibles errores.
- Inferencia en navegador mediante transformers.js con WebGPU o WASM.
- Ejecucion local en el cliente sin necesidad de servidor de inferencia.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades multimodales (vision, audio): no disponibles.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente conversacional embebido en una web: el modelo puede gestionar dialogos multi-turno directamente en el navegador del usuario mediante transformers.js, eliminando costes de servidor y manteniendo la privacidad de la conversacion en el cliente.
- Generacion de snippets de codigo web en herramientas de documentacion: util para autocompletar ejemplos de HTML, CSS o JavaScript en portales de desarrolladores sin backend de inferencia.
- Prototipado rapido de chatbots: al ser un ONNX de 4 bits de 1,7 GB, permite validar flujos conversacionales en local antes de invertir en infraestructura.
- Demos interactivas en WebGPU: adecuado para exhibir capacidades de IA generativa en el navegador en conferencias, cursos o landing pages.
- Asistencia offline en aplicaciones de escritorio basadas en web (Electron, Tauri): el modelo puede empaquetarse y ejecutarse sin conexion para tareas de ayuda contextual.
- Educacion y experimentacion: sirve como base para estudiar ajustes LoRA sobre Qwen3 y el pipeline de conversion a ONNX para despliegue web.
- Respuesta a preguntas frecuentes sobre productos: con validacion posterior, puede pregenerar borradores de respuestas factuales en interfaces de soporte ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en la variante ONNX de 4 bits publicada (1,7 GB de repositorio).
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU; en servidor, GPU con al menos 4 GB de VRAM para margen.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con WebGPU (incluidas integradas recientes) y en CPU mediante WASM.
- Opciones de despliegue: transformers.js (WebGPU/WASM) es el objetivo principal; al derivar de Qwen3-1.7B, teoricamente podria adaptarse a otros runners ONNX, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Athena 1.5 | 1,7 B | no disponible | ONNX 4 bits | Apache 2.0 | Inferencia en navegador |
| Qwen3-1.7B (base) | 1,7 B | no disponible | safetensors, GGUF | Apache 2.0 | Modelo generalista |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 tokens | safetensors, GGUF, ONNX | Apache 2.0 | Instrucciones generales |

La comparativa se limita al modelo base y a un modelo de tamano equivalente de la familia Qwen, dado que no se dispone de datos de rendimiento de Athena 1.5 para contrastar calidad.

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede equivocarse y recomienda verificar hechos y codigo importantes.
- Riesgo de alucinacion en respuestas factuales, agravado por el ajuste declarado sobre "hechos" sin evaluacion publicada.
- Cuantizacion de 4 bits: puede degradar la calidad respecto al modelo base en tareas de razonamiento o codigo complejo.
- No se documentan sesgos conocidos ni composicion del dataset de ajuste, lo que impide evaluar riesgos de sesgo.
- Cobertura de idiomas no declarada; el rendimiento fuera del ingles es incierto.
- Longitud de contexto no confirmada por el autor.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3-1.7B para uso comercial.
- Modelo con cero descargas y cero likes en el momento de la ficha: madurez y soporte comunitario practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/McK41/athena-1.5
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
- Repositorio de transformers.js: https://github.com/huggingface/transformers.js
