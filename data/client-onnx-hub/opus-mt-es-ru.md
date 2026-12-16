# client-onnx-hub/opus-mt-es-ru

## Resumen

`client-onnx-hub/opus-mt-es-ru` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-es-ru`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo resuelve la traducción de texto de español a ruso mediante una arquitectura Marian, un transformer encoder-decoder entrenado sobre corpus paralelos multilingües.

La aportación de este repositorio no es el entrenamiento del modelo, sino su empaquetado para inferencia en el navegador y en el cliente mediante `@huggingface/transformers` (Transformers.js). Incluye los grafos ONNX en dos precisiones (`q8` en INT8 para WASM/CPU y `fp16` para WebGPU) junto con el `tokenizer.json`, lo que permite ejecutar traducción es-ru sin backend Python y con un tamaño de repositorio de aproximadamente 0,4 GB.

Es relevante para desarrolladores que necesitan traducción de bajo coste en aplicaciones web, extensiones o entornos sin GPU dedicada, donde el despliegue de un modelo Marian cuantizado en el cliente evita el coste y la latencia de un servicio de traducción remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8, WASM/CPU) y fp16 (WebGPU) |
| Idiomas soportados | español (origen) y ruso (destino) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/` con `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-es-ru` emplea la arquitectura Marian, un transformer seq2seq con encoder y decoder, orientado a traducción neuronal. El entrenamiento original se realizó sobre corpus paralelos del proyecto OPUS, aunque la información disponible en esta ficha no detalla el número exacto de tokens, la composición del dataset ni si hubo fases de ajuste fino con RLHF o DPO.

La modificación introducida por `client-onnx-hub` consiste en la exportación a ONNX, la fusión y deduplicación de grafos del decoder cuando aplica, y la cuantización a INT8 (`q8`) y FP16 (`fp16`) para inferencia en el cliente. Los pesos PyTorch originales permanecen en el repositorio upstream; este repositorio solo replica los artefactos de runtime ONNX y el tokenizador.

## Capacidades

- Traducción de texto de español a ruso, en modo texto a texto.
- Ejecución en navegador y en entornos JavaScript/TypeScript mediante Transformers.js.
- Inferencia en CPU/WASM con la variante `q8` y en WebGPU con la variante `fp16`.
- Soporte de tokenización incluido (`tokenizer.json`) para pipelines de traducción.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio.
- Capacidad multilingüe limitada al par es-ru; no es un modelo multilingüe general.

## Casos de uso

- Traducción en el navegador de contenido generado por el usuario: la variante `q8` permite traducir mensajes, comentarios o formularios de español a ruso sin enviar datos a un servidor, lo que reduce latencia y mejora la privacidad.
- Extensiones de navegador para lectura bilingüe: el modelo puede traducir párrafos seleccionados en tiempo real usando WebGPU con la variante `fp16` y un tamaño de descarga moderado.
- Aplicaciones web de atención al cliente: integrado en un frontend con Transformers.js, permite mostrar respuestas en ruso a usuarios hispanohablantes o viceversa sin depender de una API externa.
- Procesamiento por lotes en el cliente: utilizable en herramientas de escritorio basadas en Electron o en workers web para traducir documentos cortos de forma local.
- Prototipado y demos educativas: sirve para mostrar pipelines de traducción neuronal en el navegador con un modelo Marian real y cuantizado.
- Entornos con conectividad intermitente: al ejecutarse localmente tras la descarga inicial, permite traducción sin conexión permanente a un servicio remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,4 GB, por lo que la huella en memoria es reducida en comparación con modelos generativos grandes.
- GPU recomendadas: cualquier GPU compatible con WebGPU para la variante `fp16`; la variante `q8` está pensada para CPU/WASM.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU integrada o dedicada con soporte WebGPU, dado el tamaño reducido del modelo.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-es-ru | no disponible | no disponible | apache-2.0 | ONNX (q8, fp16) | Hugging Face, Transformers.js |
| Helsinki-NLP/opus-mt-es-ru | no disponible | no disponible | apache-2.0 | PyTorch/safetensors | Hugging Face, transformers |
| Otros modelos Marian es-ru | no disponible | no disponible | variable | variable | no disponible |

La comparativa se limita al modelo upstream y a variantes del mismo proyecto; no se dispone de datos de benchmarks ni de parámetros exactos para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al tratarse de un modelo entrenado sobre corpus OPUS, puede heredar sesgos de dichos datos.
- Riesgo de alucinación: propio de modelos de traducción neuronal; puede producir traducciones incorrectas o inventadas en textos ambiguos o fuera de dominio.
- Limitaciones de contexto e idioma: solo cubre el par español-ruso; la longitud máxima de contexto no está documentada.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución y cumplimiento de los términos; debe consultarse el repositorio upstream para la atribución completa.
- Caveats para producción: el modelo está orientado a inferencia en cliente; no se han publicado métricas de calidad (BLEU, COMET) ni pruebas de rendimiento en esta ficha, por lo que conviene validarlo en el dominio concreto antes de desplegarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una exportación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-es-ru
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-es-ru
- Transformers.js: https://github.com/huggingface/transformers.js
