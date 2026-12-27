# micklee17/t5gemma-2-100m-cantonese

## Resumen

t5gemma-2-100m-cantonese es un modelo de traduccion y reescritura de texto desarrollado por micklee17, un fine-tuning del modelo base google/t5gemma-2-270m-270m. Su tarea principal es convertir chino estandar escrito (simplificado o tradicional) en cantonés hablado natural, en chino tradicional. Este paso de "written-to-spoken" resulta relevante porque el cantonés oral diverge notablemente del chino escrito estandar, y existen pocos modelos pequenos especializados en esta conversion.

El modelo es solo texto, con 100,7 millones de parametros y una arquitectura encoder-decoder T5Gemma-2 (12 capas de encoder y 4 de decoder) con un vocabulario podado de 18.000 tokens. Se distribuye con pesos PyTorch en BF16 (model.safetensors) y ONNX en FP16 (239,1 MiB), lo que permite inferencia en CPU, escritorio, movil y navegador mediante ONNX Runtime (incluido WASM). Está pensado para frases cortas de uso cotidiano y se publica bajo los Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma-2 encoder-decoder (seq2seq) |
| Parametros totales | 100.730.752 (~100,7M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible; recomendado max_src_tokens=64 |
| Tipos de cuantizacion | BF16 (PyTorch) y FP16 (ONNX) |
| Idiomas soportados | Chino simplificado/tradicional (zh) y cantonés (yue) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | safetensors (PyTorch BF16) y ONNX (FP16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder T5Gemma-2, derivada de google/t5gemma-2-270m-270m y recortada a 12 capas de encoder y 4 de decoder. La capa de vision del modelo base se ha eliminado: el checkpoint es solo texto y no incluye vision tower ni multi-modal projector. El vocabulario se ha podado a 18.000 tokens, lo que reduce el tamano del embedding y el consumo de memoria.

No se han publicado detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni el uso de tecnicas como RLHF o DPO. La model card indica que el modelo se obtiene por fine-tuning del modelo base mencionado, pero no describe el procedimiento completo. En la inferencia ONNX se especifica una cache KV con 12 capas de cross-attention (cross_k_0..11, cross_v_0..11) y 4 capas de self-attention en el decoder (past_self_k_0..3, past_self_v_0..3), con head_dim=256. La decodificacion recomendada es greedy con no_repeat_ngram_size=3, bos=2, eos=1 y pad=0.

## Capacidades

- Reescritura de chino escrito estandar en cantonés hablado natural (escritura a lenguaje oral).
- Traduccion de mandarin a cantonés coloquial.
- Generacion de texto texto-a-texto (seq2seq), orientada a frases cortas.
- Manejo de entrada en chino simplificado y tradicional; se recomienda normalizar de simplificado a tradicional antes de la conversion.
- Inferencia mediante Transformers (PyTorch) y mediante ONNX Runtime (CPU/WASM, con soporte para navegador a traves de onnxruntime-web).
- Soporte para despliegue en dispositivos de borde con pesos FP16 (edge-ai).
- No dispone de capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Subtitulado y transcripcion para producciones en cantonés: a partir de guiones en chino escrito estandar, el modelo genera dialogos cantoneses orales para series, videos o peliculas, con la ventaja de ser ligero y ejecutable en portatil.
- Atencion al cliente en aplicaciones cantonesas: convertir respuestas en texto escrito a lenguaje oral cantonés que resulte mas natural para el usuario, en frases cortas de menos de 64 tokens.
- Generacion de contenido en redes sociales: reescribir publicaciones en chino estandar a cantonés coloquial para audiencias de Hong Kong y Macao.
- Traduccion de menus y avisos: adaptar textos breves de comercios a la variedad oral cantonesa.
- Aplicaciones web sin servidor: gracias a la exportacion ONNX FP16 y al soporte WASM, la traduccion puede ejecutarse en el navegador del usuario sin backend, lo que es util para privacidad y baja latencia.
- Herramientas educativas para aprendizaje de cantonés: mostrar la correspondencia entre chino escrito y pronunciacion oral, ejecutandose en movil o escritorio.
- Despliegue en dispositivos de borde con memoria limitada: con 239,1 MiB en FP16 y arquitectura pequena, cabe en entornos con recursos reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 100,7M de parametros, los pesos en BF16 ocupan aproximadamente 200 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer (RTX 3050/4090) o incluso CPU; tambien puede ejecutarse en Apple Silicon sin uso intensivo de memoria.
- ONNX FP16: 239,1 MiB, adecuado para CPU, movil y navegador mediante ONNX Runtime (WASM).
- Opciones de despliegue: Transformers con PyTorch (T5Gemma2ForConditionalGeneration), ONNX Runtime (CPU/WASM) y onnxruntime-web para navegador. La model card recomienda el execution provider CPU/WASM en lugar de WebGPU.
- Latencia y throughput: no disponibles. Con frases de hasta 64 tokens y decodificacion greedy, se espera baja latencia, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t5gemma-2-100m-cantonese | 100,7M | Recomendado 64 tokens | Sin benchmarks publicados | Gemma Terms of Use | Hugging Face, ONNX |
| t5gemma-2-145m-cantonese | 145,3M | Recomendado 64 tokens | Sin benchmarks publicados | Gemma Terms of Use | Hugging Face, ONNX |
| google/t5gemma-2-270m-270m | 270M | No disponible | No disponible | Gemma Terms of Use | Hugging Face |

El modelo hermano t5gemma-2-145m-cantonese (18 capas de encoder, 6 de decoder, 325,5 MiB en ONNX) ofrece supuestamente mayor precision en frases complejas a costa de mayor tamano. El modelo base google/t5gemma-2-270m-270m no está especializado en cantonés. No se dispone de comparativas frente a otros modelos especificos de traduccion a cantonés.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado; al ser un modelo pequeno y especializado en cantonés, su calidad fuera del dominio de texto cotidiano es limitada.
- Riesgo de alucinacion: no se ha cuantificado, pero la decodificacion greedy y el tamano reducido pueden generar reescrituras imperfectas en frases largas.
- Limitaciones de contexto: el modelo está optimizado para frases cortas (max_src_tokens=64); textos largos pueden degradar la calidad.
- Limitaciones de idioma: las entradas en chino simplificado funcionan mejor tras normalizacion a tradicional; el modelo no cubre otros idiomas.
- Restricciones de licencia: Gemma Terms of Use, con las obligaciones asociadas (incluidas restricciones de uso y requisitos de atribucion); revisar antes de uso comercial.
- Caveat de produccion: el checkpoint es solo texto; en Transformers hay que anular manualmente vision_tower y multi_modal_projector al cargar. En ONNX se recomienda usar el execution provider CPU/WASM en lugar de WebGPU.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/micklee17/t5gemma-2-100m-cantonese)
- [Modelo hermano t5gemma-2-145m-cantonese](https://huggingface.co/micklee17/t5gemma-2-145m-cantonese)
- [Demo en vivo](https://micklee17.github.io/cantonese-transliteration-app/)
- [Coleccion en Hugging Face](https://huggingface.co/collections/micklee17/cantonese-t5gemma-2-6b3107a56393c14d173acf53)
- [Modelo base google/t5gemma-2-270m-270m](https://huggingface.co/google/t5gemma-2-270m-270m)
