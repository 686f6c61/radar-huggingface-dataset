# client-onnx-hub/opus-mt-en-uk

## Resumen

`client-onnx-hub/opus-mt-en-uk` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-uk`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce texto de inglés a ucraniano y emplea la arquitectura Marian, una familia de modelos encoder-decoder basados en transformer concebidos específicamente para traducción neuronal.

Este repositorio no contiene los pesos originales en PyTorch, sino únicamente los artefactos de runtime ONNX y los ficheros del tokenizador necesarios para ejecutar el modelo con `@huggingface/transformers` (Transformers.js), lo que permite la inferencia en navegador o en Node.js sin backend Python. Se ofrecen dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). El repositorio ocupa aproximadamente 0,4 GB.

Su relevancia radica en que habilita traducción inglés-ucraniano completamente en el cliente, con licencia Apache 2.0 y sin dependencias de servidor, lo que resulta útil para aplicaciones web multilingües, extensiones de navegador o entornos con requisitos de privacidad donde el texto no debe salir del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8) y fp16 |
| Idiomas soportados | ingles y ucraniano (direccion en a uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-uk`, un modelo Marian de traducción neuronal entrenado por el grupo de la Universidad de Helsinki sobre corpus paralelos del proyecto OPUS. Marian emplea una arquitectura transformer estándar encoder-decoder con mecanismos de atención, optimizada para tareas de traducción y entrenada con datos paralelos multilingües. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La modificación introducida por `client-onnx-hub` consiste en la exportación a formato ONNX, la fusión y deduplicación de grafos del decodificador cuando aplica, y la cuantización para inferencia en cliente. Las variantes `q8` y `fp16` permiten elegir entre ejecución en CPU/WASM (INT8) y aceleración por GPU vía WebGPU (FP16). Los pesos originales en PyTorch permanecen alojados en el repositorio upstream.

## Capacidades

- Traducción de texto de inglés a ucraniano.
- Generación de texto secuencial condicionada a la entrada (text2text-generation).
- Ejecución en navegador y en Node.js mediante Transformers.js con runtime ONNX.
- Inferencia en CPU/WASM con la variante cuantizada `q8`.
- Inferencia acelerada por GPU con WebGPU usando la variante `fp16`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción en el navegador de contenido inglés a ucraniano: el modelo puede cargarse con Transformers.js y ejecutarse íntegramente en el cliente, de modo que el texto del usuario no abandona el dispositivo, algo adecuado para aplicaciones con requisitos de privacidad.
- Extensiones de navegador para lectura bilingüe: una extensión puede traducir párrafos seleccionados de inglés a ucraniano usando la variante `q8` sobre WASM sin depender de una API externa.
- Localización de interfaces web en tiempo de ejecución: cadenas de texto en inglés pueden traducirse dinámicamente a ucraniano en el cliente, reduciendo la necesidad de mantener ficheros de traducción estáticos.
- Procesamiento de documentos ofimáticos en aplicaciones web: un editor online puede ofrecer traducción de párrafos inglés-ucraniano sin enviar el documento a un servidor.
- Atención al cliente en entornos de bajo recurso: chatbots o formularios que reciben consultas en inglés y necesitan mostrarlas en ucraniano pueden invocar el modelo localmente en el navegador del agente.
- Prototipado de pipelines de traducción sin backend Python: investigadores que quieran evaluar Marian en un entorno JavaScript pueden usar este repositorio como punto de partida sin montar infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa aproximadamente 0,4 GB, por lo que la variante `q8` debería caber en menos de 0,5 GB de memoria y la `fp16` en torno a 0,4-0,8 GB.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU en GPUs integradas o dedicadas de navegador.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con soporte WebGPU; también en CPU vía WASM con la variante `q8`.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con runtime ONNX; también puede ejecutarse con ONNX Runtime en otros entornos, aunque el repositorio está empaquetado específicamente para Transformers.js.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-uk | no disponible | no disponible | no disponible | Apache 2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-en-uk | no disponible | no disponible | no disponible | Apache 2.0 | PyTorch (upstream) |
| Helsinki-NLP/opus-mt-en-ru | no disponible | no disponible | no disponible | Apache 2.0 | PyTorch |
| Helsinki-NLP/opus-mt-en-mul | no disponible | no disponible | no disponible | Apache 2.0 | PyTorch |

No se dispone de datos de benchmarks ni de recuentos de parámetros en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo cubre la dirección inglés a ucraniano; no traduce en sentido inverso ni entre otros pares de idiomas.
- Al ser un modelo Marian de tamaño moderado, es esperable una calidad inferior a la de modelos de traducción de mayor escala, especialmente en dominios especializados y textos largos.
- Riesgo de alucinación y de traducciones erróneas en entradas ambiguas, nombres propios o terminología técnica; no se han publicado evaluaciones que cuantifiquen este riesgo.
- La longitud máxima de contexto no está documentada en la información disponible, por lo que textos largos pueden requerir segmentación previa.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución y los términos del repositorio upstream `Helsinki-NLP/opus-mt-en-uk`.
- Este repositorio es una exportación de terceros (`client-onnx-hub`) y no está mantenido por el autor original; la variante `q8` introduce cuantización que puede degradar ligeramente la calidad frente a los pesos originales.
- No se documentan sesgos específicos ni evaluaciones de robustez.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-uk
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-uk
- Proyecto OPUS (Universidad de Helsinki): https://opus.nlpl.eu/
- Transformers.js: https://github.com/huggingface/transformers.js
