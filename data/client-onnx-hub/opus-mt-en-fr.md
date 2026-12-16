# client-onnx-hub/opus-mt-en-fr

## Resumen

`client-onnx-hub/opus-mt-en-fr` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-fr`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo resuelve la tarea de traducción de inglés a francés mediante una arquitectura Marian (transformer encoder-decoder) entrenada sobre corpus paralelos de OPUS. Este repositorio no entrena un modelo nuevo: empaqueta los pesos originales en formato ONNX y los distribuye con el diseño de carpetas que espera `@huggingface/transformers` (Transformers.js), lo que permite ejecutar la traducción directamente en navegador o en Node.js sin depender de Python.

La relevancia de esta ficha radica en que cubre un caso de uso muy concreto: traducción neuronal de en a fr ejecutada en el cliente con cuantización INT8 (`q8`) para WASM/CPU y FP16 (`fp16`) para WebGPU. El repositorio ocupa aproximadamente 0,4 GB e incluye el `tokenizer.json` necesario para la inferencia. No se han publicado datos de parámetros, contexto ni benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, text2text-generation) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q8 (INT8, para WASM/CPU) y fp16 (para WebGPU) |
| Idiomas soportados | inglés (origen) y francés (destino); no se detallan otros |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`) + `tokenizer.json` |
| Librería | transformers.js |
| Modelo base | Helsinki-NLP/opus-mt-en-fr |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian de traducción, una arquitectura transformer encoder-decoder diseñada específicamente para traducción automática neuronal y entrenada sobre corpus paralelos del proyecto OPUS (de ahí el prefijo `opus-mt`). La model card de este repositorio no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO; esa información corresponde al repositorio upstream `Helsinki-NLP/opus-mt-en-fr`.

La innovación de este repositorio concreto es de empaquetado y despliegue: se han exportado los pesos a ONNX, se han fusionado y deduplicado los grafos del decodificador cuando ha sido aplicable, y se han generado dos variantes de precisión (`q8` para CPU/WASM y `fp16` para WebGPU). Los pesos originales en PyTorch permanecen en el repositorio upstream; aquí solo se replican los artefactos de runtime ONNX y el tokenizador.

## Capacidades

- Traducción de texto de inglés a francés.
- Generación de texto condicionada a la tarea de traducción (pipeline `translation`).
- Inferencia en el cliente mediante Transformers.js, tanto en navegador (WASM/WebGPU) como en Node.js.
- Ejecución con dos niveles de precisión según el backend: `q8` para CPU/WASM y `fp16` para WebGPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al par inglés-francés; no se especifican otros idiomas.

## Casos de uso

- Traducción en el navegador sin backend: integrar el modelo con Transformers.js en una aplicación web para traducir texto de inglés a francés localmente, evitando enviar contenido a un servidor y reduciendo la latencia de red.
- Extensión de navegador para lectura bilingüe: usar la variante `q8` en WASM para traducir párrafos seleccionados en tiempo real en el cliente, con un peso de repositorio de 0,4 GB que puede cargarse bajo demanda.
- Traducción offline en aplicaciones de escritorio basadas en Electron o Node.js: el modelo puede empaquetarse con la aplicación y ejecutarse sin conexión para traducir documentación o interfaces de en a fr.
- Preprocesado de contenidos multilingües en pipelines ligeros: normalizar textos en inglés a francés antes de indexarlos o almacenarlos en un CMS o base de datos, usando la variante `fp16` en WebGPU cuando haya GPU disponible.
- Prototipado de funcionalidades de traducción en demos de Hugging Face Spaces o páginas estáticas: al no requerir Python ni GPU dedicada, permite desplegar una demo de traducción en un sitio estático.
- Traducción de mensajes de interfaz o microcopy en aplicaciones de cliente: procesar cadenas cortas en el propio dispositivo con la variante `q8`, adecuada para cargas de trabajo de baja latencia y bajo consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,4 GB; la variante `q8` (INT8) es la más ligera para CPU/WASM y la `fp16` requiere soporte de WebGPU. No se detalla el consumo exacto por variante.
- GPU recomendadas: no se especifican modelos concretos; la variante `fp16` está pensada para WebGPU, por lo que cualquier GPU con soporte WebGPU en navegador es candidata.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con WebGPU habilitado, dado el tamaño reducido del modelo; no se confirman modelos concretos.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; el formato ONNX también es compatible con runtimes ONNX estándar, aunque la model card solo documenta el uso con Transformers.js.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-fr | no disponible | no disponible | no disponible | apache-2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-en-fr | no disponible | no disponible | no disponible | apache-2.0 | PyTorch (upstream) |
| Otros modelos de traducción en-fr | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo upstream `Helsinki-NLP/opus-mt-en-fr`, del que este repositorio es una exportación ONNX cuantizada. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo traduce de inglés a francés; no es un modelo multilingüe general.
- No se han publicado métricas de calidad (BLEU, chrF u otras) en la información disponible, por lo que el rendimiento real en producción no está verificado aquí.
- Riesgo de alucinación y errores de traducción inherente a los modelos Marian, especialmente en textos largos o dominios especializados; no se documenta mitigación específica.
- La longitud de contexto no está especificada; los modelos Marian suelen tener ventanas limitadas, pero no se confirma el valor concreto.
- La licencia apache-2.0 permite uso comercial, pero la atribución y los términos completos deben consultarse en el repositorio upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria documentada.
- Los pesos originales en PyTorch no se incluyen aquí; solo artefactos ONNX y tokenizador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-fr
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- Transformers.js: https://github.com/huggingface/transformers.js
- Proyecto OPUS (Universidad de Helsinki): https://opus.nlpl.eu/
