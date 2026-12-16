# client-onnx-hub/opus-mt-inc-en

## Resumen

`client-onnx-hub/opus-mt-inc-en` es una exportacion a ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-inc-en`, empaquetada especificamente para su uso con Transformers.js (`@huggingface/transformers`) en entornos de inferencia en el navegador o en el cliente. El modelo original pertenece a la familia Opus-MT de Helsinki-NLP, basada en la arquitectura Marian (transformer encoder-decoder) y entrenada para traducir desde la lengua `inc` (hindi) al ingles.

El repositorio no aporta pesos nuevos: su valor radica en ofrecer los artefactos de runtime ONNX ya convertidos y cuantizados, junto con el `tokenizer.json`, de modo que un desarrollador pueda cargar el modelo directamente en JavaScript o TypeScript sin pasar por PyTorch. Incluye dos variantes de precision: `q8` (INT8, pensada para WASM y CPU) y `fp16` (pensada para WebGPU).

Con un tamano de repositorio de 0,4 GB y licencia Apache-2.0, es una opcion practica para integrar traduccion hindi-ingles en aplicaciones web, extensiones de navegador o pipelines ligeros sin depender de un servidor de inferencia dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`), FP16 (`fp16`) |
| Idiomas soportados | hindi (`inc`) a ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un MarianMT, la arquitectura de traduccion neuronal de código abierto desarrollada en el proyecto Marian NMT y popularizada por la familia Opus-MT de Helsinki-NLP. Se trata de un transformer encoder-decoder clasico, disenado para traduccion secuencia a secuencia, sin mecanismos MoE ni attention lineal.

Los detalles concretos de entrenamiento (numero de tokens, composicion del corpus, uso de tecnicas como destilacion o fine-tuning sobre datos paralelos) no estan disponibles en la informacion proporcionada para este repositorio. El autor de la exportacion indica que se han fusionado y deduplicado los grafos del decoder cuando ha sido aplicable, y que los pesos se han cuantizado para inferencia en cliente. Los pesos originales en PyTorch permanecen en el repositorio upstream `Helsinki-NLP/opus-mt-inc-en`.

## Capacidades

- Traduccion automatica de texto de hindi (`inc`) a ingles (`en`).
- Generacion de texto condicionada a la tarea de traduccion (pipeline `translation` / `text2text-generation`).
- Ejecucion en navegador y en entornos cliente mediante Transformers.js.
- Inferencia en CPU/WASM con la variante `q8` (INT8) y en WebGPU con la variante `fp16`.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al par hindi-ingles; no se documentan otros pares.

## Casos de uso

- Traduccion en el navegador: integrar el modelo en una aplicacion web para traducir texto hindi a ingles localmente, sin enviar datos a un servidor, usando la variante `q8` sobre WASM o `fp16` sobre WebGPU.
- Extensiones de navegador: traducir contenido hindi (articulos, comentarios, formularios) directamente en el cliente, aprovechando el formato ONNX y el tokenizer incluido.
- Procesamiento de documentos en el cliente: normalizar texto hindi a ingles antes de aplicar busquedas o analisis locales en aplicaciones de escritorio basadas en web (Electron, Tauri).
- Prototipado rapido en JavaScript/TypeScript: cargar el modelo con `@huggingface/transformers` para validar flujos de traduccion sin montar infraestructura Python.
- Aplicaciones offline o de baja conectividad: desplegar traduccion hindi-ingles en dispositivos sin acceso a servicios en la nube, con un tamano de repositorio de 0,4 GB.
- Preprocesado en pipelines ligeros: traducir entradas hindi a ingles antes de pasarlas a un modelo posterior de analisis o clasificacion, todo dentro del mismo entorno cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,4 GB, por lo que la huella en memoria depende de la variante (`q8` reduce el peso respecto a `fp16`).
- GPU recomendadas: no se especifican; la variante `fp16` esta pensada para WebGPU y la `q8` para WASM/CPU.
- Compatibilidad con GPU de consumo: si, al estar orientado a navegador y cliente; funciona en CPU via WASM y en GPU via WebGPU.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), runtime ONNX en navegador (WASM/WebGPU); no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `client-onnx-hub/opus-mt-inc-en` | no disponible | no disponible | hindi a ingles | Apache-2.0 | ONNX (Transformers.js) |
| `Helsinki-NLP/opus-mt-inc-en` | no disponible | no disponible | hindi a ingles | Apache-2.0 | PyTorch (upstream) |
| Otros Opus-MT de Helsinki-NLP | no disponible | no disponible | multiples pares | Apache-2.0 | PyTorch / ONNX segun exportacion |

La diferencia principal frente al modelo upstream es el formato: este repositorio ofrece artefactos ONNX cuantizados y listos para Transformers.js, mientras que el upstream aloja los pesos PyTorch originales.

## Limitaciones y advertencias

- Solo cubre el par hindi-ingles; no es un modelo multilingue general.
- No se documentan datos de sesgo, evaluacion de calidad ni metricas de traduccion (BLEU, chrF) en la informacion disponible.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos Marian de menor tamano; conviene validar en dominios especializados.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos y la atribucion del repositorio upstream.
- Al ser una exportacion ONNX cuantizada, puede haber perdida de calidad respecto a los pesos PyTorch originales, especialmente en la variante `q8`.
- No hay soporte de tool calling, agentes ni capacidades multimodales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-inc-en
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-inc-en
