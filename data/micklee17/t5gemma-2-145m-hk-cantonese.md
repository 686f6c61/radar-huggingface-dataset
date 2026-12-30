# micklee17/t5gemma-2-145m-hk-cantonese

## Resumen

`t5gemma-2-145m-cantonese` es un modelo seq2seq de 145,3 millones de parametros derivado mediante fine-tuning de `google/t5gemma-2-270m-270m` y publicado por el usuario micklee17 en Hugging Face. Su tarea principal es reescribir chino escrito estandar (mandarin formal) a cantonés hablado en chino tradicional, una conversión conocida como written-to-spoken que va mas alla de la traduccion convencional porque implica cambios de vocabulario, gramatica y particulas coloquiales.

El modelo emplea la arquitectura T5Gemma-2 con 18 capas de encoder y 6 de decoder, y se distribuye tanto en pesos PyTorch BF16 (safetensors) como en ONNX FP16, lo que facilita su ejecucion en entornos de escritorio, servidores y, mediante ONNX Runtime, incluso en navegador con WASM. Con 145,3 millones de parametros, esta pensado para oraciones complejas y cargas de trabajo de escritorio o servidor, en contraste con la variante de 100 millones del mismo autor orientada a un equilibrio de tamano y rendimiento.

Su relevancia radica en cubrir una necesidad linguistica poco atendida por los modelos generativos generales: producir cantonés coloquial natural en escritura tradicional para aplicaciones de traduccion y localizacion. La ficha se publica con licencia Gemma y con la model card del autor como unica fuente tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma-2 (seq2seq transformer encoder-decoder, 18 encoder / 6 decoder) |
| Parametros totales | 145.319.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (PyTorch), FP16 (ONNX) |
| Idiomas soportados | zh, yue (chino tradicional y cantonés) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5Gemma-2, un transformer encoder-decoder de tipo seq2seq orientado a text2text-generation. El autor indica una configuracion de 18 capas de encoder y 6 de decoder con 145,3 millones de parametros totales, y detalla en la model card que el grafo ONNX expone 18 capas cross-K/V en el encoder, 6 capas self-K/V en el decoder (`past_self_{k,v}_0..5`) y `head_dim=256`.

El punto de partida es `google/t5gemma-2-270m-270m`, sobre el que se ha realizado un fine-tuning especifico para la tarea de conversion de chino escrito a cantonés hablado. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles. Tampoco se informa de innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto mediante reescritura seq2seq de chino escrito a cantonés hablado en chino tradicional.
- Traduccion mandarin-to-cantonese y conversion written-to-spoken.
- Produccion de cantonés coloquial con vocabulario, particulas y gramatica propios de la lengua hablada.
- Generacion determinista: la model card recomienda decodificacion greedy (`num_beams=1`, `do_sample=False`) con `no_repeat_ngram_size=3`.
- Inferencia en PyTorch (BF16) y en ONNX Runtime (FP16), incluida la ruta via WASM para edge-ai.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues limitadas a los idiomas declarados: zh y yue.

## Casos de uso

- Localizacion de productos para Hong Kong: convertir textos de interfaz y documentacion escritos en mandarin estandar a cantonés hablado, de modo que suenen naturales para usuarios locales en lugar de una traduccion literal.
- Subtitulacion y doblaje de contenido en cantonés: reescribir guiones o subtitulos formales a registro coloquial antes de la locucion.
- Atencion al cliente en Hong Kong: adaptar respuestas automaticas genericas a un tono mas cercano y natural en cantonés hablado.
- Chatbots y asistentes conversacionales: preprocesar las respuestas de un sistema para que el usuario reciba cantonés coloquial en chino tradicional.
- Aplicaciones web sin servidor: al distribuir ONNX FP16 con un total de 325,5 MiB y soporte de ONNX Runtime y WASM, el modelo puede desplegarse en navegador o en dispositivos de borde para traduccion bajo demanda.
- Aplicaciones de escritorio y servidores: por su tamano de 145,3 millones de parametros esta orientado a frases complejas con recursos de escritorio o servidor, integrindose en pipelines de traduccion por lotes.
- Procesos editoriales y periodisticos: convertir articulos o notas en chino escrito a versiones en cantonés hablado para medios regionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos PyTorch BF16 de 145,3 millones de parametros: aproximadamente 0,3 GB de VRAM solo para pesos, con margen adicional para activaciones y KV cache.
- Pesos ONNX FP16: 325,5 MiB para el conjunto encoder y decoder.
- Cabe con holgura en GPU de consumo; el autor orienta el modelo a escritorio y servidor sin especificar modelos de GPU concretos.
- Opciones de despliegue documentadas: `transformers` con `T5Gemma2ForConditionalGeneration` y ONNX Runtime (incluido WASM).
- Integracion con frameworks como vLLM, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles. En CPU es esperable una inferencia aceptable dado el tamano, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `micklee17/t5gemma-2-145m-cantonese` | 145,3 M (18E/6D) | no disponible | sin benchmarks publicados | gemma | Hugging Face, ONNX |
| `micklee17/t5gemma-2-100m-cantonese` | aprox. 100 M (variante del mismo autor) | no disponible | sin benchmarks publicados | gemma (derivado) | Hugging Face |
| `google/t5gemma-2-270m-270m` | 270 M | no disponible | no disponible | gemma | Hugging Face |

La variante de 100 millones esta orientada por el autor a un equilibrio de tamano y rendimiento, mientras que el modelo de 145,3 M se recomienda para frases complejas y cargas de escritorio o servidor. No se dispone de benchmarks que permitan comparar la calidad de salida entre las tres.

## Limitaciones y advertencias

- Riesgo de alucinacion y de reescrituras inexactas en frases ambiguas o con contenido cultural especifico de Hong Kong.
- La model card no documenta sesgos, datos de entrenamiento ni evaluacion; no es posible valorar su comportamiento en registros formales o dominios tecnicos.
- La ventana de contexto no se indica, por lo que no se puede asumir su manejo de textos largos.
- Los idiomas declarados son zh y yue; el uso fuera del chino tradicional y el cantonés no esta garantizado.
- La licencia Gemma Terms of Use impone obligaciones y restricciones que deben revisarse antes de un uso comercial o de servicios derivados.
- La model card indica eliminar manualmente `vision_tower` y `multi_modal_projector` tras la carga en PyTorch; conviene seguir esa practica si se integra en produccion.
- Con 63 descargas y sin likes en el momento de la ficha, el modelo tiene muy poca validacion comunitaria: conviene evaluarlo con datos propios antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/micklee17/t5gemma-2-145m-hk-cantonese
- Variante de 100 M (overview y familia): https://huggingface.co/micklee17/t5gemma-2-100m-cantonese
- Demo en vivo: https://micklee17.github.io/cantonese-transliteration-app/
- Modelo base: https://huggingface.co/google/t5gemma-2-270m-270m
