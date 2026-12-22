# Account0003/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B (Qwen, Alibaba), realizada por AtomicChat. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura del identificador. La variante "Uncensored" se obtiene mediante tecnicas de abliteration, que eliminan o atenuan las capas de rechazo del modelo original.

El repositorio ofrece cuantizaciones dinamicas (AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M) generadas con imatrix, en dos versiones: v1.8 (original) y v6 (con una Repair LoRA separada). El pipeline declarado es image-text-to-text, por lo que el modelo base parece tener capacidad multimodal.

Su relevancia radica en permitir ejecutar localmente un modelo MoE de gran tamano con llama.cpp en hardware de consumo, sacrificando cierta calidad de cuantizacion a cambio de menor huella de memoria, y en ofrecer una variante sin filtros de contenido para casos de uso que requieren respuestas sin restricciones editoriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), segun el identificador A3B |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B (3.000 millones), segun el identificador A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M; tambien BF16, FP8 y NVFP4 en safetensors (v1.8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La variante Uncensored se ha generado mediante abliteration, una tecnica que identifica y neutraliza las direcciones de activacion asociadas al rechazo en el modelo original. La version v6 incorpora una Repair LoRA separada que, segun el autor, reduce el numero de tokens de salida en un 19,1% y el tiempo total en un 17,1% frente a la v1.8 en 2.400 ejecuciones emparejadas. Las cuantizaciones GGUF se han generado con imatrix (importance matrix) para mejorar la fidelidad en bits bajos.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran tamano con solo ~3B parametros activos por token.
- Capacidad multimodal de tipo image-text-to-text, segun el pipeline declarado en la model card.
- Ejecucion local mediante llama.cpp y Atomic Chat.
- Variante sin filtros de contenido (abliteration), pensada para respuestas sin restricciones editoriales.
- Soporte de cuantizaciones dinamicas de muy baja precision (hasta IQ2_XXS) para hardware con poca memoria.
- No se dispone de informacion sobre tool calling, function calling, agentes, modo thinking ni capacidades multilingues especificas.

## Casos de uso

- Ejecucion local en equipos de consumo: las cuantizaciones IQ2/IQ3 permiten cargar un MoE de 35B en GPUs con 8-12 GB de VRAM o en CPU con RAM suficiente, usando llama.cpp.
- Prototipado de asistentes conversacionales sin filtros editoriales: la variante abliterated evita rechazos en dominios creativos, de ficcion o de investigacion sensible.
- Investigacion sobre abliteration y cuantizacion: el repositorio ofrece comparativas entre v1.8 y v6 con Repair LoRA, util para estudiar el impacto de la cuantizacion y del ajuste posterior.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, los datos no salen del equipo.
- Evaluacion de modelos MoE de bajo coste por token: los ~3B parametros activos permiten throughput alto en hardware modesto.
- Aplicaciones multimodales basicas (image-text-to-text): el pipeline declarado sugiere uso en tareas de descripcion de imagenes o preguntas sobre imagenes, aunque no se documentan detalles.
- Integracion en pipelines de generacion de texto con licencia Apache 2.0, que permite uso comercial sin restricciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comparativa interna entre v1.8 y v6 con Repair LoRA: en 2.400 ejecuciones emparejadas, v6 uso un 19,1% menos de tokens de salida y un 17,1% menos de tiempo. No se ofrecen cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el tamano del repo es de 517,5 GB, lo que incluye todas las cuantizaciones y formatos. Las cuantizaciones IQ2 rondarian los 10-14 GB y las Q4_K_M alrededor de 20-22 GB para 35B, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponibles. Por el perfil MoE (~3B activos), cabria esperar buen rendimiento en RTX 3090/4090 (24 GB) con cuantizaciones Q4, y en A100/H100 para cuantizaciones mayores o BF16.
- Cabe en GPU de consumo: previsiblemente si con cuantizaciones IQ2/IQ3 en GPUs de 12-16 GB, y con Q4 en GPUs de 24 GB; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Atomic Chat; tambien existen safetensors BF16/FP8/NVFP4 y una version MLX 4-bit en otro repositorio.
- Latencia y throughput: no disponibles. El autor reporta una mejora del 17,1% en tiempo para v6 con Repair LoRA frente a v1.8, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors | Variante abliterated, cuantizaciones IQ2-IQ4 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | safetensors | Modelo original con filtros de seguridad |
| Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX 4-bit | Misma familia, orientada a Apple Silicon |
| Otros MoE abliterated de ~30-40B | no disponible | no disponible | variable | GGUF | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina o reduce los filtros de rechazo, lo que puede producir contenido inapropiado, ofensivo o peligroso; no es apta para entornos de produccion sin moderacion adicional.
- Las cuantizaciones de muy baja precision (IQ2_XXS, IQ2_XS) degradan la calidad y aumentan el riesgo de alucinacion.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; el autor no publica evaluaciones de seguridad ni de calidad.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- El pipeline image-text-to-text sugiere multimodalidad, pero la model card no detalla el soporte real de vision ni sus limitaciones.
- El repositorio tiene 517,5 GB, lo que implica descargas muy pesadas si se quieren todas las variantes; conviene descargar solo los shards necesarios.
- El alcance del recuento de parametros no esta verificado por el autor, por lo que las cifras de 35B/3B deben tomarse como indicativas.
- No hay resultados de benchmarks publicados, por lo que el rendimiento real frente a otros modelos no esta validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Account0003/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Cuenta de X: https://x.com/atomic_chat_hq
- Version MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Coleccion Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- API Uncensored: https://aimlapi.com/uncensored-ai-api
