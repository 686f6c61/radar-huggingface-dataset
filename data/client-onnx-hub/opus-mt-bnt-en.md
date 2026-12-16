# client-onnx-hub/opus-mt-bnt-en

## Resumen

`client-onnx-hub/opus-mt-bnt-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-bnt-en`, un modelo Marian de tipo seq2seq desarrollado originalmente por el grupo Helsinki-NLP (Universidad de Helsinki) para traducir entre bnt (lenguas bantúes, según la convención de códigos de Helsinki-NLP) e inglés. El repositorio no contiene pesos PyTorch originales, sino únicamente artefactos de runtime ONNX y ficheros de tokenizador empaquetados para su uso con la librería `@huggingface/transformers` (Transformers.js).

El objetivo de esta réplica es habilitar la inferencia en cliente (navegador o Node.js) sin necesidad de un backend Python, con variantes de precisión cuantizadas: `q8` (INT8, pensada para WASM/CPU) y `fp16` (pensada para WebGPU). El tamaño total del repositorio es de aproximadamente 0,4 GB. Se publica bajo licencia Apache 2.0, heredada del modelo upstream.

Su relevancia práctica radica en que permite integrar traducción bnt-inglés en aplicaciones web, extensiones o entornos edge sin infraestructura GPU, a costa de una calidad inferior a la del modelo original en PyTorch y de una cobertura lingüística limitada al par bnt-en.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq, familia OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q8` (INT8, WASM/CPU) y `fp16` (WebGPU) |
| Idiomas soportados | bnt (lenguas bantúes) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/` + `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo upstream `Helsinki-NLP/opus-mt-bnt-en` pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian: un transformer encoder-decoder entrenado para traducción automática neuronal. Los modelos OPUS-MT se entrenan sobre corpus paralelos agregados del proyecto OPUS, con técnicas estándar de entrenamiento supervisado de traducción (sin datos públicos detallados en la información disponible sobre número exacto de tokens, composición del dataset ni si hubo ajuste con RLHF o DPO).

Esta réplica concreta no modifica el entrenamiento: se limita a exportar los grafos a ONNX, fusionar y deduplicar grafos del decodificador cuando aplica, y cuantizar para inferencia en cliente. La cuantización `q8` reduce el peso a INT8 para ejecución en WASM/CPU, mientras que `fp16` mantiene media precisión para aceleración por WebGPU. No se documentan innovaciones adicionales como decodificación especulativa ni attention lineal.

## Capacidades

- Traducción automática de texto de bnt (lenguas bantúes) a inglés, en modo texto a texto.
- Inferencia en navegador y en Node.js mediante Transformers.js, sin backend Python.
- Ejecución en CPU vía WASM con la variante `q8` y en GPU vía WebGPU con la variante `fp16`.
- Procesamiento por lotes de frases o párrafos cortos, sujeto a los límites de longitud del tokenizador Marian (no documentados en la información disponible).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al par bnt-inglés; no se declara soporte para otros pares.

## Casos de uso

- Traducción en el navegador para aplicaciones web: integrar el modelo con Transformers.js en una página que traduzca contenido bnt a inglés en el cliente, sin enviar texto a un servidor, usando la variante `q8` en WASM o `fp16` en WebGPU.
- Extensiones de navegador para lectura asistida: traducir fragmentos de texto bnt seleccionados por el usuario directamente en el dispositivo, aprovechando el tamaño reducido del repositorio (0,4 GB) y la ausencia de dependencias de backend.
- Procesamiento por lotes en entornos edge o sin GPU: desplegar el modelo en un servidor Node.js con CPU para traducir grandes volúmenes de documentos bnt a inglés en pipelines offline, usando la variante `q8`.
- Normalización de datos multilingües: convertir corpus o registros en lenguas bantúes a inglés antes de indexarlos en motores de búsqueda o sistemas de análisis, dentro de un pipeline de preprocesado.
- Aplicaciones móviles o de escritorio con Electron/Tauri: incrustar el modelo en una app de escritorio que ofrezca traducción bnt-inglés sin conexión, con la variante `fp16` si hay GPU disponible o `q8` en CPU.
- Prototipado rápido de sistemas de traducción: servir como baseline ligero para evaluar la viabilidad de un producto de traducción bnt-inglés antes de invertir en infraestructura con el modelo PyTorch original o modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la variante `q8` debería caber holgadamente en memoria de CPU y la `fp16` en GPUs integradas o dedicadas modestas.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU, por lo que cualquier GPU con soporte WebGPU (integradas modernas, RTX serie 30/40, Apple Silicon) es candidata. No se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con WebGPU por el tamaño reducido del modelo, aunque no se publican cifras de memoria exactas.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador y Node.js; runtime ONNX (ONNX Runtime Web / onnxruntime-node). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `client-onnx-hub/opus-mt-bnt-en` | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | ONNX para Transformers.js |
| `Helsinki-NLP/opus-mt-bnt-en` (upstream) | no disponible | no disponible | sin benchmarks en la información disponible | Apache 2.0 | PyTorch, Hugging Face |
| Otros modelos OPUS-MT de Helsinki-NLP | no disponible | no disponible | no disponible | Apache 2.0 (según modelo) | PyTorch / algunos con exportaciones ONNX |

La comparativa se limita al modelo upstream y a la familia OPUS-MT, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al tratarse de un modelo entrenado sobre corpus OPUS, es esperable que herede sesgos de esos datos, pero no se detallan.
- Riesgo de alucinación: propio de modelos seq2seq de traducción; puede producir traducciones plausibles pero incorrectas en frases ambiguas o fuera de dominio.
- Limitaciones de contexto o idioma: la longitud máxima de secuencia no está documentada; el soporte se restringe al par bnt-inglés y no se declara cobertura de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación de avisos; conviene revisar el repositorio upstream para los términos completos.
- Caveats para producción: es una réplica ONNX cuantizada, por lo que la calidad puede diferir del modelo PyTorch original; el repositorio tiene 0 descargas y 0 likes, sin evidencia pública de validación en producción; la cuantización `q8` puede degradar la calidad frente a `fp16`; no se documentan métricas de latencia ni de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-bnt-en
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-bnt-en
- Librería Transformers.js: https://github.com/huggingface/transformers.js
