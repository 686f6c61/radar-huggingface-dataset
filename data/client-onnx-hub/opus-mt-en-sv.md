# client-onnx-hub/opus-mt-en-sv

## Resumen

`client-onnx-hub/opus-mt-en-sv` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-sv`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce texto de inglés a sueco y está empaquetado específicamente para su uso con `@huggingface/transformers` y Transformers.js, lo que permite ejecutar la inferencia directamente en el navegador o en entornos Node.js sin necesidad de un servidor backend.

La relevancia de esta ficha radica en que el repositorio no contiene pesos PyTorch originales, sino únicamente artefactos de runtime ONNX (variantes `q8` y `fp16`) junto con el tokenizador, con un tamaño total de repositorio de 0,4 GB. Esto lo convierte en una opción práctica para aplicaciones web de traducción en cliente, donde el coste de servidor y la latencia de red son críticos. La arquitectura subyacente es Marian (transformer encoder-decoder), típica de la familia OPUS-MT, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8 para WASM/CPU), fp16 (para WebGPU) |
| Idiomas soportados | ingles a sueco (par de traduccion) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/` con `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-sv` emplea la arquitectura Marian, un transformer encoder-decoder diseñado específicamente para traducción automática neuronal. Esta familia de modelos se entrenó sobre corpus paralelos del proyecto OPUS, aunque los detalles concretos sobre el número de tokens, la composición del dataset y si se aplicaron técnicas de RLHF o DPO no están disponibles en la información proporcionada.

La contribución específica de este repositorio es la exportación a ONNX con grafos de decodificador fusionados y deduplicados, junto con la cuantización a INT8 (`q8`) y fp16. Esta optimización permite la ejecución en navegadores mediante Transformers.js, usando WebAssembly para CPU o WebGPU para aceleración. No se dispone de información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática de texto de inglés a sueco.
- Generación de texto secuencial mediante el decodificador Marian.
- Ejecución en cliente (navegador o Node.js) mediante Transformers.js y ONNX Runtime.
- Inferencia cuantizada en INT8 para CPU/WASM y en fp16 para WebGPU.
- Soporte de tokenización integrada mediante `tokenizer.json`.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del par inglés-sueco.

## Casos de uso

- Traducción en el navegador sin backend: integrar el modelo en una aplicación web mediante Transformers.js para traducir texto ingresado por el usuario de inglés a sueco localmente, eliminando la latencia de red y los costes de servidor.
- Procesamiento por lotes en el cliente: traducir documentos o fragmentos de texto en aplicaciones de escritorio basadas en Electron o en extensiones de navegador usando la variante `q8` en WASM.
- Prototipado rápido de pipelines de traducción: usar el modelo como componente en un flujo de trabajo de NLP en Node.js para validar la calidad de traducción antes de escalar a un modelo mayor.
- Traducción de contenido dinámico en aplicaciones offline: en escenarios sin conectividad, el modelo puede ejecutarse localmente en dispositivos con recursos limitados gracias a la cuantización INT8.
- Evaluación de calidad de traducción en entornos de desarrollo: servir como referencia ligera para comparar salidas con modelos más grandes o para generar datos sintéticos de entrenamiento.
- Integración en herramientas de accesibilidad: traducir etiquetas de interfaz o mensajes de sistema en tiempo real dentro de una aplicación web multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,4 GB, lo que sugiere que la variante `q8` ocupa aproximadamente 0,2-0,3 GB y la `fp16` alrededor de 0,4 GB, pero no se proporcionan cifras exactas.
- GPU recomendadas: no disponible. La variante `fp16` está pensada para WebGPU, lo que implica compatibilidad con GPUs integradas o dedicadas en navegadores modernos.
- Cabe en GPU de consumo: sí, por el tamaño del repositorio (0,4 GB) es plausible que quepa en cualquier GPU de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), ONNX Runtime (WASM/CPU y WebGPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-sv | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (ONNX) |
| Helsinki-NLP/opus-mt-en-sv | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (PyTorch) |
| Helsinki-NLP/opus-mt-en-de | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (PyTorch) |
| Helsinki-NLP/opus-mt-sv-en | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (PyTorch) |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparativa cuantitativa. La diferencia principal entre este repositorio y el modelo base es el formato (ONNX cuantizado frente a PyTorch) y el público objetivo (Transformers.js frente a frameworks Python).

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos del modelo base ni de la exportación.
- Riesgo de alucinación: no se dispone de información específica; en modelos de traducción neuronal el riesgo se manifiesta como traducciones incorrectas o inventadas en segmentos ambiguos.
- Limitaciones de contexto o idioma: el modelo solo cubre el par inglés-sueco; no se especifica la longitud máxima de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se mantenga la atribución y el aviso de licencia.
- Caveats para producción: el repositorio no incluye pesos PyTorch, solo artefactos ONNX; la calidad de la cuantización INT8 puede degradar ligeramente la fidelidad de la traducción frente a fp16 o fp32. No se proporcionan métricas de calidad (BLEU, chrF) para validar el impacto de la cuantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-sv
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-sv
- Transformers.js: https://github.com/huggingface/transformers.js
