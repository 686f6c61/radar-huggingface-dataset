# client-onnx-hub/opus-mt-da-en

## Resumen

`client-onnx-hub/opus-mt-da-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-da-en`, desarrollado originalmente por el grupo de investigación de la Universidad de Helsinki (Helsinki-NLP) dentro del proyecto OPUS. El modelo traduce texto de danés a inglés y pertenece a la familia Marian, una arquitectura de tipo transformer encoder-decoder entrenada específicamente para traducción neuronal.

El repositorio, mantenido por `client-onnx-hub`, no contiene los pesos originales en PyTorch, sino únicamente artefactos de inferencia en formato ONNX junto con el tokenizador, empaquetados para su uso directo con Transformers.js (`@huggingface/transformers`). Incluye dos variantes de precisión: `q8` (INT8, orientada a WASM y CPU) y `fp16` (orientada a WebGPU).

Su relevancia radica en que permite ejecutar traducción danés-inglés completamente en el navegador o en entornos cliente sin depender de un servidor, con un tamaño de repositorio de 0,4 GB y licencia Apache 2.0, lo que facilita su integración en aplicaciones web y pipelines ligeros de procesamiento de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`) y FP16 (`fp16`) |
| Idiomas soportados | danés (origen) e inglés (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/` con `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-da-en`, un modelo de traducción neuronal de la familia Marian, que emplea una arquitectura transformer estándar con encoder y decoder. Marian fue diseñada por el grupo de Helsinki-NLP para entrenamiento eficiente de modelos de traducción en múltiples pares de idiomas, y esta variante concreta se especializa en el par danés-inglés.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura Marian. La modificación introducida por `client-onnx-hub` consiste en la exportación a ONNX, la fusión y deduplicación de grafos del decoder cuando corresponde, y la cuantización para inferencia en cliente.

## Capacidades

- Traducción de texto de danés a inglés.
- Generación de texto condicionada a la tarea de traducción (`text2text-generation`).
- Ejecución en navegador mediante Transformers.js con backend WASM/CPU (`q8`) o WebGPU (`fp16`).
- Inferencia en cliente sin necesidad de servidor ni conexión a API externa.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documenta soporte multilingüe más allá del par danés-inglés.

## Casos de uso

- Traducción de contenido web en el navegador: el modelo puede integrarse en una aplicación web para traducir dinámicamente textos en danés a inglés sin enviar datos a un servidor, gracias a la variante `q8` ejecutable en WASM.
- Localización de interfaces de usuario: permite traducir cadenas de texto de una aplicación danesa al inglés en tiempo de ejecución en el cliente, reduciendo la necesidad de mantener traducciones pregeneradas.
- Procesamiento de documentos en entornos sin conectividad: al ejecutarse localmente con ONNX, es adecuado para escenarios con requisitos de privacidad o sin acceso a red, como aplicaciones de escritorio o extensiones.
- Traducción de correos o mensajes en aplicaciones de productividad: puede incorporarse a un cliente de correo o mensajería para ofrecer traducción bajo demanda de mensajes en danés.
- Enriquecimiento de datasets multilingües: útil para generar pares danés-inglés en pipelines de preparación de datos donde se requiera una traducción rápida y ligera.
- Prototipado de sistemas de traducción en el edge: sirve como componente base en demostraciones de inferencia en dispositivo con WebGPU, aprovechando la variante `fp16`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la huella en memoria es reducida y compatible con entornos cliente.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU, lo que incluye GPUs integradas y dedicadas compatibles con WebGPU en navegador.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo y las variantes cuantizadas; la variante `q8` está orientada a CPU/WASM.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con runtime ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `client-onnx-hub/opus-mt-da-en` | no disponible | no disponible | Apache 2.0 | ONNX para Transformers.js |
| `Helsinki-NLP/opus-mt-da-en` | no disponible | no disponible | Apache 2.0 | PyTorch (upstream) |
| `Helsinki-NLP/opus-mt-en-da` | no disponible | no disponible | Apache 2.0 | PyTorch (dirección inversa) |

La diferencia principal frente al modelo upstream es el formato: este repositorio ofrece artefactos ONNX cuantizados listos para inferencia en cliente, mientras que el original requiere el stack de PyTorch. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo solo cubre la dirección danés a inglés; no traduce en sentido inverso ni otros pares de idiomas.
- No se han publicado métricas de calidad (BLEU, chrF u otras) en la información disponible, por lo que el rendimiento real no está verificado en esta ficha.
- Riesgo de alucinación y errores de traducción inherente a los modelos Marian, especialmente en textos largos o dominios especializados.
- La longitud de contexto no está documentada; los modelos Marian suelen tener ventanas limitadas, lo que puede truncar entradas largas.
- Aunque la licencia es Apache 2.0, se recomienda revisar el repositorio upstream para la atribución completa y los términos aplicables.
- Al ser una exportación de terceros, la fidelidad respecto a los pesos originales depende del proceso de exportación y cuantización realizado por `client-onnx-hub`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-da-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-da-en
