# client-onnx-hub/opus-mt-en-he

## Resumen

`client-onnx-hub/opus-mt-en-he` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-he`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce texto de inglés a hebreo y está empaquetado específicamente para su uso con Transformers.js (`@huggingface/transformers`), lo que permite ejecutar la inferencia directamente en el navegador o en entornos Node.js sin necesidad de un backend Python.

Se trata de un modelo MarianMT de tipo encoder-decoder (seq2seq) orientado a traducción neuronal, con pesos cuantizados en formato ONNX. El repositorio incluye dos variantes de precisión: `q8` (INT8, pensada para WASM/CPU) y `fp16` (para WebGPU). El tamaño total del repositorio es de aproximadamente 0,4 GB, lo que lo hace adecuado para despliegues ligeros en cliente.

Su relevancia actual radica en que facilita la traducción inglés-hebreo en aplicaciones web sin depender de APIs externas, manteniendo la licencia Apache 2.0 del modelo original y ofreciendo una alternativa de bajo coste para integraciones de traducción en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | ingles, hebreo (direccion en -> he) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/` + `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-he`, un MarianMT de tipo transformer encoder-decoder entrenado para traducción automática neuronal. MarianMT es la implementación de Marian NMT, un framework de traducción seq2seq desarrollado por el grupo de Helsinki, basado en la arquitectura transformer estándar con mecanismos de atención.

Los datos de entrenamiento proceden del corpus OPUS, una colección de textos paralelos multilingües. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La exportación a ONNX realizada por `client-onnx-hub` incluye la fusión y deduplicación de grafos del decoder (cuando aplica) y la cuantización para inferencia en cliente, pero no modifica el entrenamiento del modelo original.

## Capacidades

- Traducción automática de texto de inglés a hebreo.
- Generación de texto secuencial (pipeline `text2text-generation`).
- Ejecución en navegador mediante Transformers.js con backend WASM/CPU (`q8`) o WebGPU (`fp16`).
- Inferencia en cliente sin dependencia de servidor Python.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio).

## Casos de uso

- Traducción de contenido web en tiempo real: el modelo puede integrarse en una aplicación web para traducir textos de interfaz o artículos del inglés al hebreo directamente en el navegador, sin enviar datos a un servidor externo, gracias a su empaquetado ONNX para Transformers.js.
- Procesamiento de documentos en el cliente: aplicaciones de edición o visores de documentos pueden traducir párrafos seleccionados localmente usando la variante `q8` en CPU o `fp16` en WebGPU.
- Extensiones de navegador: una extensión puede cargar el modelo y traducir fragmentos de páginas web bajo demanda, manteniendo la privacidad del usuario al no requerir conexión a una API.
- Traducción en aplicaciones de mensajería o chat: integración en clientes web para traducir mensajes entrantes en inglés a hebreo de forma local.
- Prototipado rápido de pipelines de traducción: investigadores pueden evaluar la calidad de la traducción inglés-hebreo en entornos JavaScript sin montar infraestructura Python.
- Aplicaciones offline o de bajo recurso: el modelo puede ejecutarse en dispositivos con recursos limitados gracias a la cuantización INT8, siendo útil en entornos sin conectividad o con restricciones de privacidad.
- Educación y demos interactivas: permite construir demostraciones de traducción automática directamente en páginas estáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la variante `q8` debería requerir del orden de cientos de MB en memoria y la `fp16` aproximadamente el doble.
- GPU recomendadas: no disponibles en la información proporcionada. La variante `fp16` está pensada para WebGPU; la `q8` para WASM/CPU.
- Compatibilidad con GPU de consumo: no se especifica; al ser un modelo pequeño (repo de 0,4 GB), es plausible que quepa en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-he | no disponible | no disponible | apache-2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-en-he | no disponible | no disponible | apache-2.0 | PyTorch (upstream) |
| Otros MarianMT en->he | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa detallada con alternativas concretas.

## Limitaciones y advertencias

- Solo traduce en la dirección inglés a hebreo; no soporta la dirección inversa ni otros pares de idiomas.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento en dominios especializados.
- Riesgo de alucinación en traducción: como todo modelo seq2seq, puede generar traducciones incorrectas o inventar contenido en textos ambiguos o fuera de dominio.
- Longitud de contexto no documentada; textos muy largos pueden requerir segmentación.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la atribución del modelo upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Es una exportación de terceros (`client-onnx-hub`); la calidad de la cuantización y del grafo ONNX no está verificada en la información disponible.
- No se documentan idiomas soportados en los metadatos de Hugging Face (aparece "no disponibles"), aunque el nombre del modelo indica inglés-hebreo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-he
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-he
