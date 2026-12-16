# client-onnx-hub/opus-mt-en-fi

## Resumen

`client-onnx-hub/opus-mt-en-fi` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-fi`, desarrollado originalmente por el grupo de investigación Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce texto de inglés a finés y está empaquetado específicamente para su uso con Transformers.js (`@huggingface/transformers`), lo que permite ejecutar la inferencia directamente en el navegador o en Node.js sin necesidad de un backend Python.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de una redistribución con artefactos de runtime ONNX y tokenizador listos para cliente. Incluye dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). El repositorio ocupa aproximadamente 0,4 GB y mantiene la licencia Apache 2.0 del modelo original.

Al estar basado en la arquitectura Marian (transformer encoder-decoder), el modelo está especializado exclusivamente en traducción en un único par de idiomas (inglés-francés, en este caso inglés-finés), sin capacidades de generación abierta, razonamiento ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | ingles, fines (par en-fi) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-fi`, un sistema de traducción neuronal basado en la arquitectura Marian, que emplea un transformer encoder-decoder con atención estándar. Marian es la arquitectura desarrollada por el equipo de la Universidad de Helsinki para el proyecto OPUS, orientada específicamente a traducción automática de alta calidad en pares de idiomas concretos.

Los datos de entrenamiento, el número de tokens y la composición exacta del corpus no están disponibles en la información proporcionada. Se sabe que el proyecto OPUS entrena sobre corpus paralelos multilingües de acceso abierto, pero no se detalla la composición específica para este par en-fi. Tampoco hay información sobre si se aplicó RLHF, DPO u otras técnicas de ajuste.

La innovación de esta redistribución concreta es la exportación a ONNX con grafos de decodificador fusionados y deduplicados (según la model card), junto con la cuantización a INT8 y FP16 para inferencia en cliente. Esto permite ejecutar el modelo en navegadores mediante Transformers.js, algo que no es posible con los pesos PyTorch originales.

## Capacidades

- Traducción automática de inglés a finés.
- Ejecución en cliente mediante Transformers.js (navegador y Node.js).
- Inferencia con cuantización INT8 sobre WASM/CPU y FP16 sobre WebGPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües más allá del par inglés-finés.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Traducción de contenido web en el navegador: el modelo puede integrarse en una aplicación web que traduzca texto introducido por el usuario de inglés a finés sin enviar datos a un servidor, gracias a la ejecución con Transformers.js y la variante `q8` para CPU.
- Traducción de documentación técnica en pipelines de Node.js: al ejecutarse en Node.js con ONNX Runtime, puede incorporarse a scripts de build que traduzcan ficheros Markdown o JSON de inglés a finés de forma local.
- Extensión de navegador para lectura bilingüe: la variante `fp16` sobre WebGPU permite traducir párrafos seleccionados en tiempo real dentro del navegador con latencia reducida.
- Traducción de mensajes en aplicaciones de mensajería: un cliente que reciba mensajes en inglés puede traducirlos a finés en el dispositivo sin depender de una API externa, útil en entornos con conectividad limitada.
- Preprocesado de datos para investigación: investigadores que necesiten generar corpus paralelos inglés-finés pueden usar el modelo en local para alinear o traducir grandes volúmenes de texto sin coste de API.
- Traducción de interfaces de usuario en aplicaciones offline: aplicaciones de escritorio basadas en Electron o Tauri pueden empaquetar los artefactos ONNX y ofrecer traducción en-fi sin conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,4 GB; la variante `q8` es la más ligera y cabe en memoria de CPU sin GPU dedicada. La variante `fp16` requiere soporte WebGPU en el navegador.
- GPU recomendadas: no se especifican; al ser un modelo pequeño y cuantizado, funciona en cualquier GPU con soporte WebGPU o en CPU mediante WASM.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con WebGPU (integrada o dedicada); también en CPU.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), ONNX Runtime Web, ONNX Runtime para Node.js.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-fi | no disponible | no disponible | apache-2.0 | ONNX (q8, fp16) | Hugging Face |
| Helsinki-NLP/opus-mt-en-fi | no disponible | no disponible | apache-2.0 | PyTorch (safetensors) | Hugging Face |
| Helsinki-NLP/opus-mt-fi-en | no disponible | no disponible | apache-2.0 | PyTorch | Hugging Face |

La diferencia principal frente al modelo original es el formato: el original está en PyTorch y requiere un entorno Python, mientras que esta exportación está pensada para ejecución en cliente con Transformers.js. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: al ser un modelo de traducción encoder-decoder, el riesgo se manifiesta como traducciones incorrectas o inventadas en textos ambiguos o fuera de dominio, no como generación libre.
- Limitaciones de contexto o idioma: el modelo solo cubre el par inglés-finés; no traduce otros idiomas ni realiza otras tareas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución del modelo original en el repositorio upstream.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que sugiere que es una exportación reciente o poco validada; conviene verificar la calidad de las variantes cuantizadas antes de usarlas en producción. La longitud máxima de secuencia no está documentada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-fi
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fi
