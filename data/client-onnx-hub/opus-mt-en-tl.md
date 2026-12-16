# client-onnx-hub/opus-mt-en-tl

## Resumen

`client-onnx-hub/opus-mt-en-tl` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-tl`, desarrollado originalmente por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS. El modelo traduce texto de inglés a tagalo (filipino) y se redistribuye empaquetado para su uso con `@huggingface/transformers` y Transformers.js, con el objetivo de ejecutar la traducción directamente en el navegador o en entornos cliente sin servidor.

La arquitectura subyacente es Marian, un transformer encoder-decoder seq2seq entrenado para traducción neuronal. Este repositorio no aporta pesos nuevos: replica los artefactos de inferencia ONNX y el tokenizador del modelo original, e incorpora variantes cuantizadas (`q8` en INT8 para WASM/CPU y `fp16` para WebGPU), lo que reduce el tamaño del repositorio a unos 0,4 GB.

Su relevancia actual radica en la inferencia en el cliente: al estar empaquetado con el layout `onnx/` y `tokenizer.json`, permite traducciones privadas y sin coste de servidor en aplicaciones web, extensiones y prototipos. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`, para WASM/CPU) y FP16 (`fp16`, para WebGPU) |
| Idiomas soportados | inglés a tagalo (filipino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/`), con `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-tl` pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian: un transformer encoder-decoder con atención multi-cabeza, diseñado específicamente para traducción neuronal. Los modelos OPUS-MT se entrenan sobre corpus paralelos del proyecto OPUS, que agrega datos de múltiples fuentes públicas.

Este repositorio concreto es una exportación de inferencia: se han convertido los pesos a ONNX, se han fusionado y deduplicado los grafos del decodificador cuando ha sido aplicable, y se han generado variantes cuantizadas. No se ha realizado entrenamiento adicional ni ajuste fino; los pesos provienen íntegramente del modelo upstream. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Traducción de texto de inglés a tagalo (filipino) en modo texto a texto.
- Inferencia en el cliente mediante Transformers.js, tanto en CPU/WASM (`q8`) como en WebGPU (`fp16`).
- Ejecución sin servidor y sin conexión una vez descargado el modelo en el navegador.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada a un único par de idiomas (en a tl).
- No dispone de modo de razonamiento ni de capacidades de visión o audio.

## Casos de uso

- Traducción en el navegador: una aplicación web puede traducir contenido de inglés a tagalo directamente en el cliente con Transformers.js, evitando enviar texto a un servidor y reduciendo la latencia percibida.
- Extensiones de navegador: una extensión puede traducir páginas o formularios en inglés a tagalo sin depender de una API externa, gracias a la variante `q8` ejecutable en WASM.
- Privacidad en el procesamiento de texto: al ejecutarse localmente, el modelo es adecuado para traducir documentos o mensajes sensibles que no deben salir del dispositivo.
- Prototipos y demos sin backend: permite demostraciones de traducción en entornos estáticos (por ejemplo, páginas alojadas en CDN) sin infraestructura de servidor.
- Anotación y preprocesado local: útil para traducir corpus o etiquetas de inglés a tagalo en pipelines de datos que se ejecutan en la máquina del usuario.
- Integración en aplicaciones de escritorio basadas en web (Electron, Tauri): el modelo puede empaquetarse para ofrecer traducción offline en herramientas de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa unos 0,4 GB, por lo que la inferencia requiere del orden de cientos de MB de memoria según la variante (`q8` o `fp16`).
- GPU recomendadas: no disponible. La variante `fp16` está pensada para WebGPU, ejecutable en GPU integradas y discretas compatibles con WebGPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU compatible con WebGPU; la variante `q8` está pensada para CPU/WASM.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; al ser un modelo ONNX, es compatible con runtimes ONNX en general.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-tl | no disponible | no disponible | en a tl | Apache 2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-en-tl | no disponible | no disponible | en a tl | Apache 2.0 | PyTorch (upstream) |
| Helsinki-NLP/opus-mt-tl-en | no disponible | no disponible | tl a en | Apache 2.0 | PyTorch |
| Otros modelos OPUS-MT ONNX | no disponible | no disponible | varios pares | Apache 2.0 | ONNX para Transformers.js |

La diferencia principal frente al modelo upstream es el formato: este repositorio ofrece artefactos ONNX cuantizados listos para inferencia en el cliente, mientras que el upstream proporciona pesos PyTorch pensados para servidor.

## Limitaciones y advertencias

- El modelo solo cubre la dirección inglés a tagalo; no traduce en sentido inverso ni otros idiomas.
- Al ser una exportación cuantizada, puede existir una pérdida de calidad respecto a los pesos originales en PyTorch, especialmente en la variante `q8`.
- Riesgo de alucinación y de traducciones inexactas inherente a los modelos de traducción neuronal, agravado en dominios especializados o textos con jerga.
- No se dispone de información sobre sesgos del modelo ni sobre la composición del corpus de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución y los términos del repositorio upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se han publicado benchmarks ni métricas de calidad (BLEU, chrF) en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-tl
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-tl
- Transformers.js: https://github.com/huggingface/transformers.js
