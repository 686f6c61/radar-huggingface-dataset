# alphaedge-ai/mbart-large-50-kor-32768

## Resumen

mbart-large-50-kor-32768 es una version recortada (trimmed) del modelo multilingue facebook/mbart-large-50, publicada por alphaedge-ai y optimizada especificamente para coreano. El recorte consiste en reducir el vocabulario del tokenizer original de 250.054 tokens a 32.768, lo que elimina el 86,90 % de las entradas y reduce el numero de parametros del modelo de 611.129.542 a 388.411.392 (un 36,44 % menos). Se trata de un modelo seq2seq basado en la arquitectura mBART (transformer encoder-decoder) orientado a generacion de texto condicionada, con especial utilidad en tareas de traduccion y generacion multilingue donde el coreano es el idioma principal.

La relevancia de este modelo radica en su menor huella de memoria: al conservar los 52 codigos de idioma originales de mBART-50 y el token de mascara, el modelo mantiene el formato de tokenizer `[lang_code] X [eos]` y puede seguir funcionando como modelo multilingue, aunque su rendimiento fuera del coreano puede degradarse porque se han eliminado tokens poco frecuentes en el idioma seleccionado. El modelo se publica bajo licencia MIT y en formato safetensors compatible con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se distribuye en fp32/fp16) |
| Idiomas soportados | coreano (optimizado); conserva los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50 de facebook/mbart-large-50: un transformer encoder-decoder con atencion completa, preentrenado de forma multilingue con denoising (mBART) y afinado para traduccion multilingue extensible. El modelo base fue entrenado sobre datos multilingues y soporta 50 idiomas mediante codigos de idioma explicitos en la entrada. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

La innovacion tecnica de esta version es el metodo de trimming aplicado por el autor: se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para seleccionar los 32.768 tokens mas relevantes para el coreano y se recorto la matriz de embeddings y la cabeza de salida en consecuencia. El resultado es un modelo un 36,44 % mas pequeno en parametros y con un vocabulario un 86,90 % menor, lo que reduce el consumo de memoria y el coste de inferencia. No se indica si hubo reentrenamiento adicional tras el recorte.

## Capacidades

- Generacion de texto condicionada (text2text-generation) con el formato `[lang_code] X [eos]`.
- Traduccion y generacion multilingue, con rendimiento optimizado para coreano.
- Conserva los 52 codigos de idioma de mBART-50, por lo que puede invocarse en otros idiomas, aunque con posible degradacion.
- Soporte de tareas seq2seq clasicas: traduccion, parafraseo, resumen y generacion condicionada.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion coreano a otros idiomas y viceversa: el modelo conserva los codigos de idioma de mBART-50 y un vocabulario optimizado para coreano, lo que lo hace adecuado para pipelines de traduccion donde el coreano es el idioma dominante y se busca menor huella de memoria.
- Generacion de texto en coreano en entornos con recursos limitados: al reducir un 36,44 % los parametros respecto al modelo base, puede desplegarse en GPUs de menor capacidad para tareas de generacion de contenido en coreano.
- Resumen y parafraseo de documentos en coreano: el formato encoder-decoder permite condicionar la salida con el codigo de idioma y procesar textos largos dentro de la ventana del modelo base.
- Sistemas de atencion al cliente en coreano: puede integrarse en pipelines de generacion de respuestas donde el coste de inferencia es critico y el idioma principal es el coreano.
- Procesamiento por lotes de corpus coreanos: su menor tamano de vocabulario y parametros reduce el coste de memoria en servidores de inferencia dedicados a tareas batch.
- Prototipado rapido de aplicaciones multilingues: al mantener los codigos de idioma originales, permite experimentar con traduccion y generacion en varios idiomas antes de decidir si se necesita el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 388,4 millones de parametros, en fp16 el modelo ocupa aproximadamente 0,78 GB de pesos; en fp32, unos 1,55 GB. La memoria total depende del tamaño de batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar el modelo en fp16; GPUs como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y potencialmente vLLM, TGI o llama.cpp si se convierte a formatos compatibles; no se documenta soporte explicito para Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-kor-32768 | 388.411.392 | 32.768 | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible | 250.054 | no disponible | MIT | Hugging Face |

El modelo trimmed ofrece un 36,44 % menos de parametros y un vocabulario un 86,90 % menor que el mBART-50 original, a costa de un posible peor rendimiento en idiomas distintos del coreano. Frente a la variante many-to-many-mmt, orientada a traduccion multilingue, esta version prioriza el coreano y la eficiencia de memoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar del modelo base multilingue puede heredar los sesgos de los datos de entrenamiento originales.
- Riesgo de alucinacion: como todo modelo generativo seq2seq, puede producir contenido incorrecto o inventado, especialmente en tareas abiertas.
- Limitaciones de contexto o idioma: el recorte de vocabulario elimina tokens poco frecuentes en coreano, por lo que el rendimiento en otros idiomas puede degradarse notablemente; el autor lo advierte explicitamente.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: no se documentan benchmarks que validen el rendimiento tras el recorte; conviene evaluar en el caso de uso concreto antes de desplegar. La longitud de contexto no esta documentada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-kor-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
