# client-onnx-hub/opus-mt-tc-big-en-tr

## Resumen

`client-onnx-hub/opus-mt-tc-big-en-tr` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-en-tr`, desarrollado originalmente por el grupo de investigación de la Universidad de Helsinki (Helsinki-NLP) y empaquetado por el usuario `client-onnx-hub` para su uso con `@huggingface/transformers` (Transformers.js). Se trata de un modelo Marian de traducción neuronal del inglés al turco, pensado para ejecutarse en el navegador o en entornos cliente con ONNX Runtime.

El modelo resuelve la traducción automática en dirección inglés-turco con una arquitectura transformer encoder-decoder de tipo Marian, y su interés principal radica en que ofrece artefactos ONNX cuantizados (INT8 y FP16) listos para inferencia en WASM/CPU y WebGPU, sin necesidad de servidor. El repositorio ocupa 1,1 GB y no incluye los pesos originales en PyTorch, que permanecen en el repositorio upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (q8) y FP16 (fp16) |
| Idiomas soportados | inglés y turco (dirección en→tr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian de la familia `opus-mt-tc-big`, una arquitectura transformer encoder-decoder desarrollada por Helsinki-NLP para traducción automática neuronal. La variante `tc-big` corresponde a modelos de mayor tamaño dentro de la familia OPUS-MT, entrenados sobre corpus paralelos multilingües de OPUS. No se dispone en la información proporcionada de datos concretos sobre número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La aportación de este repositorio concreto es el proceso de exportación: los grafos del decoder se han fusionado y deduplicado donde ha sido aplicable, y se han generado variantes cuantizadas para inferencia en cliente. La variante `q8` está orientada a ejecución en WASM/CPU y la `fp16` a WebGPU, lo que permite desplegar el modelo en navegadores y dispositivos sin GPU dedicada.

## Capacidades

- Traducción automática de texto del inglés al turco.
- Generación de texto condicionada a secuencia fuente (text2text-generation).
- Inferencia en navegador mediante Transformers.js con ONNX Runtime.
- Ejecución en CPU vía WASM con cuantización INT8 y en GPU vía WebGPU con FP16.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del par inglés-turco.

## Casos de uso

- Traducción de contenido web en el navegador: el modelo puede integrarse en una aplicación cliente con Transformers.js para traducir texto inglés a turco localmente, sin enviar datos a un servidor, gracias a los artefactos ONNX cuantizados.
- Traducción de documentación técnica: útil para equipos que mantienen documentación en inglés y necesitan versiones en turco, ejecutando la inferencia en local o en un servicio ligero.
- Procesamiento de formularios y correos: traducción de campos de texto y mensajes de usuario en inglés a turco dentro de un flujo de atención al cliente.
- Prototipado de aplicaciones multilingües: al ejecutarse en el cliente, permite experimentar con traducción en tiempo real en demos y prototipos sin infraestructura de servidor.
- Traducción offline en dispositivos: la variante q8 permite ejecutar traducción en equipos sin GPU y en entornos con conectividad limitada.
- Preprocesado de datasets: traducción por lotes de corpus en inglés a turco para tareas de anotación o generación de datos sintéticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,1 GB e incluye variantes q8 y fp16.
- GPU recomendadas: no disponible; la variante fp16 está pensada para WebGPU y la q8 para WASM/CPU.
- Cabe en GPU de consumo: sí, al ser un modelo de traducción de tamaño moderado con variantes cuantizadas; no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js / `@huggingface/transformers` con ONNX Runtime (WASM y WebGPU).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-tc-big-en-tr | Marian (ONNX) | no disponible | CC-BY-4.0 | Hugging Face (ONNX) |
| Helsinki-NLP/opus-mt-tc-big-en-tr | Marian (PyTorch) | no disponible | CC-BY-4.0 | Hugging Face (upstream) |
| Helsinki-NLP/opus-mt-en-tr | Marian | no disponible | CC-BY-4.0 | Hugging Face |

La diferencia principal frente al modelo upstream es el formato: este repositorio ofrece artefactos ONNX cuantizados para inferencia en cliente, mientras que el upstream proporciona pesos PyTorch. Frente a `opus-mt-en-tr`, la variante `tc-big` corresponde a un modelo de mayor tamaño dentro de la familia OPUS-MT.

## Limitaciones y advertencias

- Solo cubre la dirección inglés→turco; no es un modelo multilingüe general.
- No se dispone de información sobre sesgos, tasas de alucinación ni calidad medida en benchmarks.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario conservar la atribución al modelo upstream y cumplir sus términos.
- El repositorio no incluye los pesos PyTorch originales; para entrenamiento o ajuste fino debe acudirse al repositorio upstream.
- Al ser una exportación cuantizada, la calidad de traducción puede diferir ligeramente respecto a los pesos originales en precisión completa.
- No se documentan limitaciones de longitud de contexto ni de idioma más allá de las indicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-tc-big-en-tr
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-tr
