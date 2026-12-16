# client-onnx-hub/opus-mt-en-inc

## Resumen

`client-onnx-hub/opus-mt-en-inc` es una exportación a ONNX del modelo de traducción `Helsinki-NLP/opus-mt-en-inc`, empaquetada específicamente para su uso con Transformers.js (`@huggingface/transformers`). Se trata de un modelo de traducción automática neuronal de la familia Marian, que traduce de inglés a una lengua con el código ISO `inc` (familia de lenguas indoarias), y que aquí se distribuye en formato optimizado para inferencia en cliente (navegador o Node.js) en lugar de PyTorch.

El valor de esta publicación no reside en el modelo en sí, sino en el empaquetado: incluye el grafo ONNX con variantes de precisión `q8` (INT8, pensada para WASM/CPU) y `fp16` (para WebGPU), junto con el `tokenizer.json`, lo que permite ejecutar la traducción en entornos sin GPU dedicada y sin servidor. El repositorio ocupa aproximadamente 0,4 GB.

Es relevante para desarrolladores que necesitan traducción multilingüe ligera dentro de aplicaciones web o clientes ligeros, donde no es viable desplegar un modelo de traducción de gran tamaño ni mantener una infraestructura de inferencia dedicada. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | inglés a `inc` (familia de lenguas indoarias); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-inc` pertenece a la familia OPUS-MT, basada en la arquitectura Marian: un transformer encoder-decoder con atención estándar, entrenado sobre corpus paralelos del proyecto OPUS. La model card del repositorio no proporciona detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

Esta versión concreta es una exportación a ONNX realizada por `client-onnx-hub`, con fusión y deduplicación de grafos del decoder (según indica la model card) y cuantización para inferencia en cliente. No se documentan innovaciones técnicas adicionales más allá de la propia conversión a ONNX y la disponibilidad de dos variantes de precisión.

## Capacidades

- Traducción automática de inglés a la lengua o familia `inc`.
- Ejecución en navegador mediante Transformers.js con backend WASM (variante q8) o WebGPU (variante fp16).
- Inferencia en CPU sin GPU dedicada gracias a la cuantización INT8.
- No dispone de soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al par inglés-`inc`; no hay información sobre otros pares.

## Casos de uso

- Traducción en el navegador: integrar el modelo en una aplicación web con Transformers.js para traducir texto de inglés a `inc` sin enviar datos a un servidor, usando la variante q8 en WASM.
- Extensiones de navegador: ofrecer traducción de páginas o fragmentos seleccionados directamente en el cliente, aprovechando que el modelo cabe en ~0,4 GB y no requiere backend.
- Aplicaciones móviles híbridas o PWA: traducir contenido de usuario en tiempo de ejecución sin conexión, con la variante fp16 en dispositivos con WebGPU.
- Procesamiento de contenido editorial: traducir titulares, descripciones o metadatos en pipelines ligeros de Node.js antes de publicarlos.
- Prototipado de funcionalidades multilingües: validar rápidamente la calidad de traducción inglés-`inc` en un producto antes de invertir en un modelo mayor o en una API gestionada.
- Privacidad y cumplimiento: escenarios donde el texto no puede salir del dispositivo del usuario, como documentos internos o comunicaciones sensibles, y se requiere una traducción local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa ~0,4 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; la variante fp16 está orientada a WebGPU, y la q8 a CPU/WASM.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con soporte WebGPU; no hay datos de modelos concretos.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; al ser ONNX, también podría ejecutarse con ONNX Runtime, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-inc | no disponible | no disponible | Apache 2.0 | ONNX (q8, fp16) | Hugging Face |
| Helsinki-NLP/opus-mt-en-inc | no disponible | no disponible | Apache 2.0 | PyTorch | Hugging Face |
| Otros OPUS-MT (p. ej. en-hi) | no disponible | no disponible | Apache 2.0 | PyTorch / ONNX | Hugging Face |

La diferencia principal frente al modelo upstream es el formato: esta versión está lista para Transformers.js y cuantizada, mientras que la original requiere PyTorch. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo ni sobre la calidad de traducción en dominios específicos.
- Riesgo de alucinación y errores de traducción inherente a modelos Marian de tamaño moderado; no se documenta evaluación.
- La cobertura lingüística se limita al par inglés-`inc`; no se especifican variantes ni dialectos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la atribución del modelo upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento activo.
- Al ser una exportación de terceros, la fidelidad respecto al modelo original no está verificada en la información disponible.
- No se documentan límites de longitud de secuencia ni comportamiento con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-inc
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-inc
- Transformers.js: https://github.com/huggingface/transformers.js
