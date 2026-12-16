# client-onnx-hub/opus-mt-mul-en

## Resumen

`client-onnx-hub/opus-mt-mul-en` es una exportación a ONNX del modelo de traducción `Helsinki-NLP/opus-mt-mul-en` de la familia OPUS-MT, empaquetada específicamente para su uso con `@huggingface/transformers` (Transformers.js) en entornos cliente (navegador, Node.js, Electron). El modelo traduce desde múltiples idiomas de origen hacia inglés y está pensado para ejecutarse íntegramente en el dispositivo sin depender de una API externa.

El repositorio no contiene los pesos originales en PyTorch, sino únicamente los artefactos de runtime ONNX y los ficheros del tokenizador, con dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). El tamaño total del repositorio es de aproximadamente 0,4 GB.

Su relevancia radica en que permite integrar traducción multilingüe a inglés en aplicaciones web y de escritorio con inferencia local, sin coste de servidor y con privacidad de datos, usando el mismo pipeline de Transformers.js que el resto de modelos compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT / OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`) y FP16 (`fp16`) |
| Idiomas soportados | multilingüe a inglés (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/` layout) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es MarianMT, una arquitectura transformer encoder-decoder desarrollada en el marco del proyecto OPUS de la Universidad de Helsinki. La variante `mul-en` está entrenada para traducir desde múltiples idiomas de origen hacia inglés, siguiendo el enfoque de traducción multilingüe de la familia OPUS-MT.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Esta exportación concreta no modifica el entrenamiento del modelo original: se limita a convertir los pesos a ONNX, fusionar y deduplicar grafos del decodificador cuando corresponde, y cuantizar para inferencia en cliente. No se documentan innovaciones técnicas adicionales más allá de la propia cuantización y el empaquetado para Transformers.js.

## Capacidades

- Traducción de texto desde múltiples idiomas de origen hacia inglés.
- Generación de texto seq2seq (pipeline `translation`).
- Ejecución local en navegador y Node.js mediante Transformers.js.
- Inferencia en CPU/WASM con la variante `q8` y en GPU vía WebGPU con `fp16`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidades multilingües limitadas a la dirección mul→en (no se documenta traducción inversa).

## Casos de uso

- Traducción en aplicaciones web sin backend: integración directa en una SPA con Transformers.js para traducir contenido de usuario al inglés en el navegador, evitando enviar texto a servidores externos.
- Privacidad en documentos sensibles: traducción local de correos, notas o formularios que no deben salir del dispositivo del usuario.
- Extensiones de navegador: traducción bajo demanda de fragmentos de página con la variante `q8` en WASM para minimizar el consumo de recursos.
- Herramientas de escritorio con Electron: normalización de entradas multilingües a inglés antes de pasarlas a otros módulos de la aplicación.
- Preprocesado en pipelines de datos: conversión de corpus multilingües a inglés en entornos sin GPU ni acceso a red, usando el runtime ONNX.
- Prototipado offline: pruebas de concepto de traducción en entornos air-gapped o con conectividad limitada, aprovechando el tamaño reducido del repositorio (0,4 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la huella en memoria es del orden de cientos de MB según la variante (`q8` menor que `fp16`).
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU, por lo que cualquier GPU compatible con WebGPU en navegador es candidata.
- Compatibilidad con GPU de consumo: sí, al estar orientado a ejecución cliente; la variante `q8` funciona en CPU/WASM sin GPU.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador y Node.js; runtime ONNX para entornos compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-mul-en | no disponible | no disponible | Apache 2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-mul-en | no disponible | no disponible | Apache 2.0 | PyTorch (upstream) |
| Otros modelos OPUS-MT mul→en | no disponible | no disponible | Apache 2.0 | PyTorch / ONNX según repositorio |

La alternativa directa es el modelo original `Helsinki-NLP/opus-mt-mul-en` en PyTorch; esta exportación añade las variantes cuantizadas y el layout ONNX para cliente. No se dispone de datos de rendimiento para comparar numéricamente con otras alternativas.

## Limitaciones y advertencias

- Solo traduce hacia inglés; no cubre la dirección inversa ni otros pares de idiomas.
- No se documenta la lista exacta de idiomas de origen soportados.
- Riesgo de alucinación y errores de traducción inherente a modelos seq2seq; no se han publicado evaluaciones en esta ficha.
- No se especifica la longitud máxima de secuencia ni el comportamiento con textos largos.
- Licencia Apache 2.0: permite uso comercial con atribución al modelo upstream.
- Al ser una exportación cuantizada, puede haber pérdida de calidad respecto a los pesos originales en PyTorch, especialmente en `q8`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-mul-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-mul-en
