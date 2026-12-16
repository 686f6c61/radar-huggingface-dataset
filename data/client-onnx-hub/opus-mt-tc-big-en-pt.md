# client-onnx-hub/opus-mt-tc-big-en-pt

## Resumen

`client-onnx-hub/opus-mt-tc-big-en-pt` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-en-pt`, empaquetada específicamente para su uso con Transformers.js (`@huggingface/transformers`) en entornos de cliente (navegador y Node.js). El modelo subyacente es un transformer Marian de la familia OPUS-MT, entrenado por el grupo Language Technology de la Universidad de Helsinki para traducción neuronal inglés-portugués.

La relevancia de esta ficha radica en que el repositorio no contiene pesos PyTorch originales, sino únicamente artefactos de runtime ONNX y ficheros de tokenizador, con variantes cuantizadas `q8` (INT8 para WASM/CPU) y `fp16` (para WebGPU). Esto permite ejecutar traducción inglés-portugués completamente en el cliente, sin servidor, lo que resulta útil para aplicaciones web con requisitos de privacidad o de funcionamiento offline.

El repositorio ocupa aproximadamente 1,0 GB y se distribuye bajo licencia CC-BY-4.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian / OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`) para WASM/CPU y FP16 (`fp16`) para WebGPU |
| Idiomas soportados | inglés y portugués (dirección en-pt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (layout `onnx/` + `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo base es un MarianMT, una arquitectura transformer encoder-decoder con atención completa, diseñada específicamente para traducción automática neuronal. La variante `tc-big` de OPUS-MT corresponde a un modelo de mayor tamaño dentro de la familia, entrenado sobre corpus paralelos multilingües del proyecto OPUS. El repositorio de `client-onnx-hub` no documenta el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información debe consultarse en la model card del modelo upstream `Helsinki-NLP/opus-mt-tc-big-en-pt`.

Como modificación respecto al original, la exportación a ONNX incluye la fusión y deduplicación de grafos del decoder cuando resulta aplicable, además de la cuantización a INT8 y FP16 para inferencia en cliente. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática neuronal de inglés a portugués.
- Ejecución en navegador mediante Transformers.js (WebAssembly y WebGPU).
- Ejecución en Node.js con el mismo runtime de Transformers.js.
- Inferencia offline una vez descargados los artefactos ONNX y el tokenizador.
- Selección de precisión según el backend: `q8` para CPU/WASM y `fp16` para WebGPU.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al par inglés-portugués.

## Casos de uso

- Traducción en aplicaciones web sin backend: integrar el modelo con Transformers.js en una página para traducir texto introducido por el usuario directamente en el navegador, evitando enviar contenido a un servidor.
- Privacidad de datos en traducción de documentos: al ejecutarse en cliente, el texto no abandona el dispositivo, lo que resulta adecuado para contenido sensible o sujeto a normativa de protección de datos.
- Traducción offline en aplicaciones de escritorio basadas en Electron o en extensiones de navegador, aprovechando los artefactos ONNX empaquetados.
- Localización de interfaces y contenidos dinámicos: traducir cadenas de texto generadas en cliente (notificaciones, mensajes de sistema) sin depender de una API externa.
- Procesamiento por lotes en Node.js: usar el runtime de Transformers.js para traducir ficheros de texto o subtítulos en un pipeline local sin GPU dedicada, empleando la variante `q8`.
- Prototipado y demos educativas de traducción automática neuronal, dado que el repositorio incluye tokenizador y variantes de precisión listas para cargar.
- Traducción asistida en entornos con conectividad intermitente, donde la descarga inicial de los artefactos permite operar sin red posteriormente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,0 GB e incluye las variantes `q8` y `fp16`, por lo que el consumo en memoria será inferior a ese tamaño según la variante cargada.
- GPU recomendadas: no disponibles; el modelo está orientado a inferencia en cliente, no a GPUs de datacenter.
- Compatibilidad con GPU de consumo: la variante `fp16` está pensada para WebGPU, ejecutable en navegadores con soporte WebGPU sobre GPUs de consumo; la variante `q8` está pensada para CPU/WASM.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador y Node.js. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-tc-big-en-pt | no disponible | no disponible | CC-BY-4.0 | ONNX (q8, fp16) | Hugging Face, Transformers.js |
| Helsinki-NLP/opus-mt-tc-big-en-pt | no disponible | no disponible | CC-BY-4.0 | PyTorch (upstream) | Hugging Face |
| Helsinki-NLP/opus-mt-en-pt | no disponible | no disponible | CC-BY-4.0 | PyTorch | Hugging Face |

La diferencia principal entre esta exportación y el modelo upstream es el formato: ONNX cuantizado para cliente frente a pesos PyTorch para servidor. La variante `opus-mt-en-pt` es un modelo OPUS-MT de menor tamaño de la misma familia; no se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre la dirección inglés a portugués; no traduce en sentido inverso ni a otros idiomas.
- No se documentan sesgos específicos, pero al ser un modelo de traducción entrenado sobre corpus OPUS puede heredar sesgos de esos datos.
- Riesgo de alucinación y de traducciones inexactas en dominios especializados o textos largos, dado que no se documenta la longitud máxima de contexto.
- La licencia CC-BY-4.0 exige atribución; es compatible con uso comercial siempre que se respete la atribución al modelo upstream y a la exportación.
- El repositorio no contiene los pesos PyTorch originales; para entrenamiento o ajuste fino debe acudirse al modelo upstream.
- No se documenta el número de parámetros ni la longitud de contexto, lo que dificulta estimar requisitos de memoria con precisión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-tc-big-en-pt
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Librería Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
