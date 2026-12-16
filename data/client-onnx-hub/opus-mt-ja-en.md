# client-onnx-hub/opus-mt-ja-en

## Resumen

`client-onnx-hub/opus-mt-ja-en` es una exportación a ONNX del modelo de traducción japonés-inglés `Helsinki-NLP/opus-mt-ja-en`, empaquetada específicamente para su uso con `@huggingface/transformers` y Transformers.js. El modelo original pertenece a la familia OPUS-MT, desarrollada por el grupo Language Technology de la Universidad de Helsinki, basada en la arquitectura Marian NMT (transformer encoder-decoder) y entrenada sobre corpus paralelos de OPUS.

Este repositorio no contiene pesos PyTorch originales, sino únicamente artefactos de runtime ONNX y ficheros de tokenizador, con dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (para WebGPU). Su relevancia radica en que permite ejecutar traducción neuronal japonés-inglés directamente en el navegador o en entornos cliente sin necesidad de servidor, algo poco habitual en modelos de traducción de calidad.

El tamaño del repositorio es de aproximadamente 0,4 GB y la licencia es Apache 2.0, heredada del modelo base. No se dispone de información sobre número de parámetros, contexto o idiomas adicionales en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | japones a ingles (direccion ja->en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/` + `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-ja-en` emplea la arquitectura Marian NMT, un transformer encoder-decoder diseñado para traducción automática neuronal, entrenado sobre corpus paralelos del proyecto OPUS. La model card del repositorio exportado no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información debe consultarse en el repositorio upstream de Helsinki-NLP.

La modificación introducida por este repositorio consiste en la exportación a ONNX, la fusión y deduplicación de grafos del decodificador cuando aplica, y la cuantización para inferencia en cliente. Se ofrecen dos variantes: `q8` con cuantización INT8 pensada para ejecución en WASM/CPU, y `fp16` para aceleración por WebGPU. No se mencionan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática de texto de japonés a inglés.
- Ejecución en navegador mediante Transformers.js (`@huggingface/transformers`).
- Inferencia en cliente con dos precisiones seleccionables (INT8 para CPU/WASM, fp16 para WebGPU).
- Compatible con el pipeline `translation` de la librería transformers.js.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada a la dirección japonés-inglés.

## Casos de uso

- Traducción en navegador sin servidor: integración directa en aplicaciones web mediante Transformers.js para traducir texto japonés a inglés en el cliente, evitando enviar contenido a una API externa y reduciendo costes de infraestructura.
- Procesamiento de contenido generado por usuarios: traducción de comentarios, reseñas o mensajes en japonés a inglés antes de almacenarlos o analizarlos, con la ventaja de que la inferencia ocurre localmente en el dispositivo.
- Extensiones de navegador: traducción al vuelo de páginas o selecciones de texto en japonés usando la variante `q8` en WASM o `fp16` en WebGPU según el hardware disponible.
- Aplicaciones de escritorio Electron o Tauri: traducción offline de documentos o interfaces en japonés sin dependencia de red, aprovechando el empaquetado ONNX.
- Preprocesado en pipelines de datos: normalización de corpus japoneses a inglés en entornos sin GPU dedicada, usando la variante INT8 para ejecución en CPU.
- Prototipado educativo: demostración de traducción neuronal en el navegador para cursos o talleres sobre modelos de lenguaje, dado el reducido tamaño del repositorio (0,4 GB) y la licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, lo que sugiere requisitos muy reducidos en las variantes cuantizadas.
- GPU recomendadas: no disponible. La variante `fp16` está pensada para WebGPU; la variante `q8` para WASM/CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte WebGPU, dado el tamaño del artefacto, aunque no se aportan cifras concretas.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; runtime ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-ja-en | no disponible | no disponible | no disponible | apache-2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-ja-en | no disponible | no disponible | no disponible | apache-2.0 | PyTorch (upstream) |
| Otros modelos OPUS-MT ja-en | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa disponible es con el modelo upstream `Helsinki-NLP/opus-mt-ja-en`, del que este repositorio es una exportación cuantizada a ONNX. No se dispone de información sobre alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo traduce en la dirección japonés a inglés; no soporta la dirección inversa ni otros pares de idiomas.
- No se documentan sesgos conocidos, pero al tratarse de un modelo de traducción entrenado sobre corpus OPUS, es previsible que herede sesgos de dichos datos.
- Riesgo de alucinación en traducción: no se aportan métricas de calidad (BLEU, COMET) en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; debe consultarse el repositorio upstream para los términos completos.
- El repositorio no contiene los pesos PyTorch originales; solo artefactos ONNX y tokenizador, por lo que no es utilizable fuera de runtimes ONNX/Transformers.js.
- No se especifican límites de longitud de entrada ni de contexto.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; conviene verificar la integridad de los artefactos antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-ja-en
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-ja-en
