# client-onnx-hub/opus-mt-es-de

## Resumen

`client-onnx-hub/opus-mt-es-de` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-es-de` (familia Opus-MT, desarrollada por el grupo de investigación de la Universidad de Helsinki), empaquetada específicamente para su uso con Transformers.js (`@huggingface/transformers`). El modelo realiza traducción neuronal de español a alemán con la arquitectura Marian, un transformer encoder-decoder entrenado sobre corpus paralelos multilingües del proyecto OPUS.

La relevancia de esta ficha radica en que no se distribuyen pesos PyTorch, sino únicamente artefactos de runtime ONNX (variantes `q8` y `fp16`) junto con el tokenizador, lo que permite ejecutar la traducción íntegramente en el navegador o en el cliente sin backend de servidor. El repositorio ocupa 0,4 GB e incluye cuantización INT8 para CPU/WASM y FP16 para WebGPU.

Al tratarse de una exportación derivada, las capacidades, limitaciones y calidad de traducción son las del modelo upstream `Helsinki-NLP/opus-mt-es-de`; esta ficha documenta tanto los datos disponibles del export como las carencias de información del paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`, para WASM/CPU) y FP16 (`fp16`, para WebGPU) |
| Idiomas soportados | español (origen) y alemán (destino) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), más `tokenizer.json` |
| Librería de despliegue | transformers.js |
| Modelo base | Helsinki-NLP/opus-mt-es-de |
| Tamaño del repositorio | 0,4 GB |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian NMT, un transformer secuencia-a-secuencia con encoder y decoder separados, diseñado específicamente para traducción automática. La exportación a ONNX fusiona y deduplica los grafos del decoder cuando procede, y genera dos variantes de precisión: `q8` (cuantización INT8 pensada para ejecución en WASM/CPU) y `fp16` (media precisión para aceleración WebGPU).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO. Los datos de entrenamiento del modelo original provienen del proyecto OPUS (corpus paralelos multilingües), pero el repositorio exportado no detalla cifras concretas. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el export se limita a replicar la arquitectura Marian estándar en formato ONNX.

## Capacidades

- Traducción de texto de español a alemán, tarea única para la que está entrenado el pipeline.
- Ejecución en cliente mediante Transformers.js, sin necesidad de servidor de inferencia.
- Dos variantes de precisión seleccionables según el hardware: INT8 para CPU/WASM y FP16 para WebGPU.
- Integración con el ecosistema `@huggingface/transformers` mediante el layout `onnx/` y `tokenizer.json`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documentan capacidades multimodales (visión, audio) ni multilingües más allá del par es-de.

## Casos de uso

- Traducción en el navegador sin backend: la variante `q8` permite traducir texto español-alemán íntegramente en el cliente vía WASM, útil en aplicaciones web que deben funcionar offline o sin exponer datos a un servidor.
- Extensiones de navegador para lectura bilingüe: el modelo puede integrarse en una extensión que traduzca fragmentos de páginas en español a alemán bajo demanda, aprovechando la carga bajo demanda de Transformers.js.
- Procesamiento de formularios y documentos en el cliente: traducción de campos de texto introducidos por el usuario antes de enviarlos a un sistema alemán, manteniendo los datos en el dispositivo.
- Prototipado rápido de pipelines de traducción: al ser un export ONNX ligero (0,4 GB), sirve para validar flujos de traducción es-de en entornos de desarrollo sin montar infraestructura de GPU.
- Aplicaciones de escritorio Electron o Tauri: la variante `fp16` con WebGPU permite traducción local en aplicaciones de escritorio con aceleración gráfica.
- Evaluación comparativa de exports ONNX: útil como referencia para medir latencia y calidad de la cuantización INT8 frente a FP16 en el par es-de dentro de Transformers.js.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio exportado no incluye métricas BLEU, METEOR ni comparativas con el modelo upstream.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,4 GB, por lo que la variante `q8` debería caber holgadamente en memoria de CPU y la `fp16` en GPUs integradas o dedicadas modestas.
- GPU recomendadas: no disponible; al estar orientado a WebGPU, cualquier GPU con soporte WebGPU (integrada o dedicada) es candidata.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con WebGPU; la variante `q8` está pensada para CPU/WASM sin GPU.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-es-de | no disponible | no disponible | apache-2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-es-de | no disponible | no disponible | apache-2.0 | PyTorch (upstream) |
| Otros exports ONNX de Opus-MT es-de | no disponible | no disponible | apache-2.0 | ONNX |

La comparativa se limita al modelo upstream y a otros exports de la misma familia, ya que no se dispone de datos de rendimiento ni de parámetros para establecer comparaciones cuantitativas con alternativas como NLLB o M2M-100.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en el repositorio; al heredar del modelo upstream, pueden persistir sesgos de los corpus OPUS.
- Riesgo de alucinación: presente como en cualquier modelo NMT; no se han publicado evaluaciones específicas.
- Limitaciones de contexto o idioma: solo cubre el par español-alemán; no se documenta longitud máxima de secuencia.
- Restricciones de licencia: apache-2.0, permite uso comercial con atribución; el export modifica los pesos originales (cuantización y fusión de grafos), por lo que conviene revisar los términos del upstream.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción; la calidad de la cuantización INT8 frente al modelo original no está verificada.
- Al ser un export derivado, cualquier mejora o corrección debe hacerse en el modelo upstream y reexportarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-es-de
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-es-de
