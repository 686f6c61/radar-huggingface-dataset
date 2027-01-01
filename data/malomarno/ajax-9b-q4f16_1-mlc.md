# Malomarno/Ajax-9B-q4f16_1-MLC

## Resumen

Ajax-9B-q4f16_1-MLC es una conversión a formato MLC del modelo Ajax-9B (fine-tune de Qwen 3.5 9B desarrollado por la cuenta `pewdsiepie`), cuantizada en q4f16_1 y empaquetada para ejecutarse en el navegador mediante WebLLM sobre WebGPU. El modelo base está entrenado para tareas de búsqueda web y uso de herramientas (agente) dentro de la aplicación Odysseus, e incluye una fusión de un LoRA sobre los pesos originales.

El paquete resultante mantiene la misma estructura de 581 parámetros (términos del formato MLC), formas tensoriales y configuración que la build oficial `mlc-ai/Qwen3.5-9B-q4f16_1-MLC`, por lo que reutiliza su biblioteca WebGPU. Se han eliminado la torre de visión, la cabeza de multi-token prediction y el router de herramientas del modelo original, de modo que la conversión funciona como un modelo puramente textual.

Su relevancia radica en que permite desplegar un modelo de 9B con capacidades de agente y tool calling directamente en el cliente, sin servidor, a través de WebGPU, con un requisito de memoria gráfica de aproximadamente 6,5 GB. El autor advierte de que la conversión no se ha probado aún en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5 9B), sin torre de visión ni cabeza MTP |
| Parametros totales | No disponible (el modelo base es de 9B; la conversión reporta 581 tensores/parámetros en formato MLC) |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | 4096 (valor sobrescrito en la configuración de WebLLM; contexto nativo del base no disponible) |
| Tipos de cuantizacion | q4f16_1 (4 bits de pesos, activaciones/computo en fp16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (binarios WebGPU / wasm para WebLLM); tamaño del repo 5,1 GB |

## Arquitectura y entrenamiento

La conversión se realizó en cuatro pasos documentados por el autor: descarga de `pewdsiepie/Ajax-9B` en BF16 con verificación mediante `SHA256SUMS`; fusión del adaptador LoRA `ajax-adapter` sobre los pesos mediante W + (64 / 32) · B·A en float32 y retorno a BF16 en los 248 pesos adaptados; eliminación de la torre de visión, la cabeza de multi-token prediction y el router de herramientas; y conversión con `mlc_llm convert_weight --quantization q4f16_1 --model-type qwen3_5` y `gen_config --conv-template qwen2`.

El modelo base Ajax 9B, según su model card original, es un fine-tune de Qwen 3.5 9B entrenado por `pewdsiepie` para búsqueda web y tareas de agente en la aplicación Odysseus. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada. La validación de la conversión se limitó a checksums, fusión y correspondencia de layout con la build oficial de Qwen 3.5 9B; no se ejecutó en GPU.

## Capacidades

- Generación de texto: el paquete funciona como modelo textual tras eliminar la torre de visión.
- Uso de herramientas (tool calling / function calling): etiquetado y entrenado en el modelo base para uso de herramientas, aunque el router de herramientas se eliminó en la conversión.
- Comportamiento de agente: entrenado para tareas de agente y búsqueda web en el ecosistema Odysseus.
- Razonamiento multi-paso: derivado del entrenamiento para tareas de agente del modelo base.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión: eliminadas en la conversión (solo texto).
- Modo de razonamiento tipo "thinking": no disponible en la información proporcionada.
- Compatibilidad con contexto configurable: ventana sobrescrita a 4096 tokens y tokens de parada personalizados (`248046`, `248044`).

## Casos de uso

- Chat en navegador sin servidor: ejecución local en el cliente mediante WebLLM y WebGPU, con un requisito de ~6,5 GB de memoria gráfica, adecuado para aplicaciones web donde no se quiere enviar datos a un backend.
- Aplicaciones de agente web: el modelo base está entrenado para búsqueda web y uso de herramientas, por lo que puede integrarse en asistentes que consulten APIs o busquen información desde el navegador.
- Asistente integrado en apps de escritorio/chat local: el autor lo empaqueta para el proyecto `bad-chat` ("Local LLM"), permitiendo conversaciones privadas sin conexión a un servidor remoto.
- Prototipado de tool calling en front-end: útil para probar flujos de function calling en demos web antes de pasar a un despliegue en servidor.
- Generación de texto y resumen en el cliente: para casos donde la privacidad y la ausencia de coste de inferencia en la nube son prioritarios.
- Evaluación de cuantización q4f16_1 sobre Qwen 3.5 9B: sirve como referencia para medir el impacto de la cuantización MLC en tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6433 MB de memoria gráfica según la configuración de WebLLM (`vram_required_MB: 6433.01`), es decir, ~6,5 GB.
- GPU recomendadas: cualquier GPU con soporte de shaders de 16 bits (`shader-f16`) y WebGPU; no se especifican modelos concretos en la información disponible.
- ¿Cabe en GPU de consumo? Sí, siempre que la GPU soporte WebGPU con `shader-f16` y disponga de al menos ~6,5 GB de memoria gráfica; el autor no detalla qué modelos de consumo concretos.
- Opciones de despliegue: WebLLM (navegador, WebGPU); el paquete reutiliza la librería WASM `Qwen3.5-9B-q4f16_1_cs1k-webgpu.wasm` de MLC. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no están indicados en la información disponible.
- Latencia y throughput: no disponibles. El autor indica que la conversión no se ha probado en navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Ajax-9B-q4f16_1-MLC | 9B (base) | 4096 (sobrescrito) | MLC / WebLLM (WebGPU) | Apache 2.0 | Conversión de Ajax-9B, sin visión ni router; no probado en navegador |
| pewdsiepie/Ajax-9B | 9B | No disponible | Pesos originales (BF16) | Apache 2.0 (indizado como apache-2.0 en la conversión) | Modelo base con LoRA, visión y router; entrenado para Odysseus |
| mlc-ai/Qwen3.5-9B-q4f16_1-MLC | 9B | No disponible | MLC / WebLLM | Según build oficial (no disponible) | Build oficial con el mismo layout de 581 parámetros y shapes |

## Limitaciones y advertencias

- No se ha probado en navegador: la conversión se validó solo por checksums, fusión y correspondencia de layout, no mediante ejecución real en GPU.
- Modelo base entrenado para un ecosistema específico: la model card original indica que está entrenado para las herramientas de Odysseus y no se recomienda en otras aplicaciones.
- Refusals eliminados: la model card original señala que se eliminaron los rechazos del modelo, lo que implica un riesgo elevado de generar contenido inapropiado y de ausencia de salvaguardas.
- Capacidades recortadas: la conversión elimina visión, multi-token prediction y router de herramientas; no es apta para tareas multimodales ni para routing automático de herramientas.
- Idioma y contexto: no hay información sobre idiomas soportados; el contexto se fija a 4096 tokens, menor que el de muchos modelos de su tamaño.
- Sesgos: no disponibles en la información proporcionada, pero hereda los sesgos del modelo base Qwen 3.5 9B y del fine-tune.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados para esta conversión.
- Licencia: Apache 2.0, lo que permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento antes de producción.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/Malomarno/Ajax-9B-q4f16_1-MLC
- Modelo base: https://huggingface.co/pewdsiepie/Ajax-9B
- Build oficial de referencia: https://huggingface.co/mlc-ai/Qwen3.5-9B-q4f16_1-MLC
- WebLLM: https://github.com/mlc-ai/web-llm
- Proyecto Local LLM (bad-chat): https://github.com/Jac-ckie/bad-chat
