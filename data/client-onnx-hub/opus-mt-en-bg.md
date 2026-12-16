# client-onnx-hub/opus-mt-en-bg

## Resumen

`client-onnx-hub/opus-mt-en-bg` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-bg`, empaquetada específicamente para su uso con Transformers.js (`@huggingface/transformers`). Resuelve la necesidad de ejecutar traducción inglés-búlgaro directamente en el navegador o en entornos cliente sin depender de un servidor de inferencia, gracias al formato ONNX y a las variantes cuantizadas incluidas.

El modelo subyacente es un Marian NMT (neural machine translation) desarrollado por el grupo de investigación de la Universidad de Helsinki (Helsinki-NLP), entrenado sobre el corpus OPUS. Esta réplica en `client-onnx-hub` no aporta pesos nuevos: solo redistribuye los artefactos de runtime ONNX y el tokenizador en la disposición `onnx/` esperada por Transformers.js, con variantes de precisión `q8` (INT8 para WASM/CPU) y `fp16` (para WebGPU).

Es relevante porque demuestra un patrón de despliegue habitual: tomar un modelo de traducción consolidado y publicarlo listo para inferencia en cliente, con un tamaño de repositorio de 0,4 GB y licencia Apache 2.0, lo que facilita su integración en aplicaciones web sin infraestructura backend dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder, seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | ingles y bulgaro (direccion en a bg) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (disposicion `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-bg` pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian NMT: un transformer encoder-decoder entrenado para traducción automática neuronal. El corpus de entrenamiento procede de la colección OPUS (datos paralelos multilingües), aunque los detalles concretos de número de tokens, composición del dataset y procesos de ajuste (RLHF/DPO) no se recogen en la información disponible.

La contribución de esta réplica es exclusivamente de empaquetado: exportación de los pesos a ONNX, fusión y deduplicación de grafos del decodificador cuando corresponde, y cuantización para inferencia en cliente. No se documenta ninguna innovación técnica adicional más allá de la conversión de formato y la disponibilidad de variantes de precisión para CPU/WASM (`q8`) y WebGPU (`fp16`).

## Capacidades

- Traducción automática de inglés a búlgaro (dirección única en → bg).
- Ejecución en navegador y entornos cliente mediante Transformers.js sobre ONNX Runtime.
- Inferencia en CPU/WASM con la variante cuantizada `q8` (INT8).
- Inferencia acelerada por GPU en navegador con la variante `fp16` sobre WebGPU.
- Integración con el pipeline `translation` de Transformers.js.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de contenido web en el navegador: el modelo puede traducir texto de inglés a búlgaro directamente en cliente con Transformers.js, sin enviar datos a un servidor, lo que reduce latencia y mejora la privacidad del usuario.
- Localización de interfaces y documentación: útil para traducir cadenas de UI o fragmentos de documentación en pipelines de build o en herramientas de edición, aprovechando la variante `q8` para entornos sin GPU.
- Traducción de correos o mensajes en aplicaciones de productividad: integrado en una app web o extensión, permite ofrecer traducción instantánea de mensajes en inglés a búlgaro sin backend.
- Procesamiento por lotes en cliente con WebGPU: la variante `fp16` permite traducir lotes de frases en el navegador con aceleración GPU, adecuada para visores de documentos o lectores RSS.
- Prototipado de sistemas multilingües: sirve como componente de traducción en demos y experimentos de Transformers.js sin necesidad de desplegar servicios de inferencia.
- Traducción offline en aplicaciones de escritorio basadas en web (Electron, Tauri): al ser un paquete ONNX autocontenido de 0,4 GB, puede embeberse en aplicaciones de escritorio que requieran traducción en → bg sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 0,4 GB; la variante `q8` (INT8) reduce el peso en memoria respecto a `fp16`, siendo adecuada para CPU/WASM con pocos cientos de MB de RAM.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU en navegador, por lo que funciona en GPUs integradas y dedicadas con soporte WebGPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con WebGPU habilitado; también en CPU mediante WASM.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) sobre ONNX Runtime Web (WASM y WebGPU). No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI para este paquete.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-bg | no disponible | no disponible | no disponible | apache-2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-en-bg | no disponible | no disponible | no disponible | apache-2.0 | PyTorch (upstream) |
| Helsinki-NLP/opus-mt-en-ru | no disponible | no disponible | no disponible | apache-2.0 | PyTorch (upstream) |
| Helsinki-NLP/opus-mt-en-de | no disponible | no disponible | no disponible | apache-2.0 | PyTorch (upstream) |

La comparativa se limita a modelos de la misma familia OPUS-MT y al modelo upstream; no se dispone de datos de parámetros, contexto ni benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Dirección de traducción única: solo inglés a búlgaro; no soporta la dirección inversa ni otros pares de idiomas.
- Sesgos conocidos: no documentados en la información disponible, pero al derivar de corpus OPUS puede heredar sesgos de los datos paralelos de origen.
- Riesgo de alucinación: propio de modelos NMT en textos ambiguos, nombres propios o dominios especializados; no cuantificado.
- Limitaciones de contexto o idioma: la longitud máxima de secuencia no está documentada; el modelo no cubre idiomas distintos de inglés y búlgaro.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; debe consultarse el repositorio upstream para los términos completos.
- Caveats para producción: el paquete está orientado a inferencia en cliente (navegador); no se documenta soporte para servidores de alta concurrencia, y el rendimiento en WebGPU depende del navegador y del hardware del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-bg
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-bg
