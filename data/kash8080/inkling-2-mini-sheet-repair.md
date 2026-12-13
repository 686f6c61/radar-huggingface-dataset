# kash8080/Inkling-2-Mini-sheet-repair

## Resumen

Inkling 2 Mini sheet repair es un ajuste fino (fine-tuning) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por el usuario kash8080. El modelo parte del checkpoint `5703cc2` del modelo base y le incorpora un LoRA de rango 16 (alpha 32) sobre las proyecciones de atención, fusionado en los pesos finales. El objetivo del ajuste es una tarea muy concreta: localizar y corregir una fórmula rota en un libro de cálculo (workbook) mediante llamadas a herramientas, es decir, un agente que inspecciona, escribe y finaliza sobre hojas de cálculo.

El ajuste se ha realizado con el framework Halo, en el contexto de la competición White Circle Halo Competition (pista `ft-inkling`). El modelo conserva la arquitectura del base (transformer multimodal con mezcla de expertos, según el backend `--moe-backend triton` que se usa en el servicio), con 26.388.646.440 parámetros totales y un peso en repositorio de 20,2 GB en formato safetensors. El contexto de servicio recomendado es de 16.384 tokens.

Su relevancia es acotada pero clara: demuestra que un LoRA pequeño sobre un modelo multimodal puede mejorar de forma medible una tarea de reparación de hojas de cálculo con tool calling, con una ganancia de +15,6 puntos en la métrica de episodios reparados frente al modelo base, manteniendo prácticamente intacto el rendimiento en una suite general. Es un modelo de nicho, pensado para investigación y evaluación de agentes sobre hojas de cálculo, no para uso general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos (MoE), según el backend de servicio `--moe-backend triton`; el ajuste es un LoRA de rango 16 sobre proyecciones de atención |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuración de servicio recomendada con `--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible (el repo se publica en el formato empaquetado del release; las etiquetas incluyen `8-bit` y `modelopt`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato empaquetado del release, solo modificadas las proyecciones de atención) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer multimodal de tipo image-text-to-text con mezcla de expertos, tal como se deduce del comando de servicio que requiere `--moe-backend triton` y de los parsers específicos `--reasoning-parser inkling` y `--tool-call-parser inkling`. El ajuste no altera la arquitectura: se aplica un LoRA de rango 16 (alpha 32) únicamente sobre las proyecciones de atención, con los expertos congelados, y se fusiona en los pesos finales. El resto de los pesos corresponde al checkpoint `5703cc2` del modelo base.

El entrenamiento es un SFT con Halo sobre 1.409 filas procedentes de 236 episodios verificados como correctos. La configuración es batch 1 × 8, optimizador coseno con tasa de aprendizaje 1e-4, dos épocas (354 actualizaciones) y semilla 211, ejecutado en una sola GPU H200. La tarea de entrenamiento consiste en encontrar y arreglar una fórmula rota en un libro de cálculo mediante tres herramientas (`inspect`, `write`, `finish`), con un máximo de 16 llamadas, esfuerzo de razonamiento bajo y temperatura 1. El dataset de entrenamiento está publicado en Hugging Face.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto), heredadas del modelo base.
- Reparación de hojas de cálculo: inspección de libros, detección de fórmulas defectuosas y escritura de correcciones mediante herramientas.
- Tool calling / function calling con tres herramientas específicas (`inspect`, `write`, `finish`) y un parser dedicado (`--tool-call-parser inkling`).
- Razonamiento agéntico multi-paso: hasta 16 llamadas a herramientas por episodio, con esfuerzo de razonamiento bajo configurable.
- Soporte de modo de razonamiento con parser específico (`--reasoning-parser inkling`), que procesa las etiquetas think del modelo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión: el pipeline es image-text-to-text, aunque la tarea de ajuste se centra en hojas de cálculo.

## Casos de uso

- Reparación automatizada de libros de cálculo financieros: el modelo inspecciona el workbook con la herramienta `inspect`, localiza la fórmula rota y la corrige con `write`, finalizando con `finish`. Es el caso para el que fue entrenado y donde muestra la ganancia medida.
- Auditoría de plantillas de presupuestos: dado un libro generado a partir de una plantilla con un defecto inyectado, el agente puede verificar fórmulas y proponer correcciones antes de la publicación.
- Validación en pipelines de datos financieros: integrado como paso de control de calidad que detecta y repara fórmulas inconsistentes en hojas generadas por otros sistemas.
- Investigación sobre agentes con tool calling: sirve como referencia reproducible para estudiar cómo un LoRA pequeño sobre atención afecta al comportamiento agéntico y a la tasa de correcciones erróneas.
- Evaluación de frameworks de servicio (vLLM): el modelo se distribuye con instrucciones concretas para el contenedor Halo Inkling 2 vLLM, útil para probar parsers de razonamiento y de tool calling.
- Generación de datos sintéticos de reparación: el dataset y la receta de entrenamiento permiten reentrenar y ampliar la familia de episodios con `python -m spreadsheets.train --out <dir>`.
- Docencia y demostraciones de fine-tuning eficiente: ejemplo completo de SFT con LoRA de rango 16, dataset verificado y métricas de evaluación con intervalos de confianza.

## Benchmarks y rendimiento

Resultados publicados en la model card: 96 libros finales de una plantilla nunca usada en entrenamiento ni selección, 3 semillas de inferencia, mismos ajustes para ambos modelos y una GPU H200.

| Metrica | Inkling 2 Mini | Este modelo |
|---|---:|---:|
| Libros reparados (de 288) | 129 | 174 |
| Suite general sellada (de 256) | 151 | 154 |

La ganancia es de +15,6 puntos, con intervalo de confianza del 95% de +8,7 a +22,9. La suite general cubre IFEval, MMLU-Pro, GSM8K y BFCL v3, con 64 ítems cada uno. No se han publicado resultados desagregados por benchmark en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 26.388 millones de parámetros y pesos en safetensors de 20,2 GB, la inferencia en precisión completa requiere varios aceleradores o cuantización. Las etiquetas del repo incluyen `8-bit` y `modelopt`, lo que sugiere soporte de cuantización de 8 bits.
- GPU recomendadas: la evaluación se realizó en una NVIDIA H200; el servicio de referencia está pensado para GPUs de centro de datos (H100/H200, A100).
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen; por tamaño (26,4B parámetros) no es esperable en GPUs de consumo sin cuantización agresiva, y no se documenta dicha configuración.
- Opciones de despliegue: vLLM con la imagen Halo Inkling 2 (`public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133-1.3.1`), con los flags `--max-model-len 16384 --moe-backend triton --reasoning-parser inkling --enable-auto-tool-choice --tool-call-parser inkling`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini sheet repair (este) | 26,4B | 16.384 | Reparación de hojas de cálculo con tool calling | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B (mismo checkpoint) | 16.384 (configuración de servicio) | Multimodal general | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es contra el modelo base, sobre el que mejora en reparación de libros (174 frente a 129 de 288) y en la suite general (154 frente a 151 de 256).

## Limitaciones y advertencias

- Entrenado y evaluado sobre una única familia de libros de cálculo financieros sintéticos, con como máximo un defecto por libro; no se ha probado en hojas de cálculo reales ni en benchmarks externos.
- El modelo termina muchos más episodios que el base, pero también comete más ediciones erróneas: 58 de 288 frente a 32. La tasa de falsos positivos en las correcciones es un riesgo directo en producción.
- La tarea está acotada a tres herramientas (`inspect`, `write`, `finish`), un máximo de 16 llamadas, esfuerzo de razonamiento bajo y temperatura 1; desviarse de esa configuración puede degradar el comportamiento.
- Riesgo de alucinación inherente al modelo base, no evaluado de forma específica en esta ficha.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial; aun así, el autor no ofrece garantías sobre el uso en producción.
- El despliegue requiere la imagen de vLLM específica de Halo y los parsers de razonamiento y tool calling de Inkling; no se documenta compatibilidad con otros motores de inferencia.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kash8080/Inkling-2-Mini-sheet-repair
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Dataset de entrenamiento: https://huggingface.co/datasets/kash8080/inkling-2-mini-sheet-repair
- Código (rama de trabajo de hojas de cálculo): https://github.com/kash8080/halo/tree/work/spreadsheets
- Framework Halo: https://github.com/whitecircle/halo
