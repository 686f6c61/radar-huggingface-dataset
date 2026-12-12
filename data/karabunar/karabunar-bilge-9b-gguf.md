# karabunar/karabunar-Bilge-9B-GGUF

## Resumen

karabunar-Bilge-9B-GGUF es una cuantizacion no oficial del modelo base BILGEM-AI/Bilge-9B-base, desarrollado originalmente por TUBITAK BILGEM, el centro de investigacion tecnologico dependiente del estado turco. Esta version, publicada por el usuario independiente karabunar, convierte los pesos originales en BF16 a formato GGUF y los cuantiza con llama.cpp para permitir la inferencia en CPU y GPU de consumo a traves de la propia herramienta llama.cpp y sus derivados.

Se trata de un modelo de tipo base, es decir, no afinado para instrucciones ni para conversacion: no incluye plantilla de chat y debe emplearse para tareas de continuacion de texto. Cuenta con 9.031.693.312 parametros totales (aproximadamente 9B) y el autor lo etiqueta con arquitectura Qwen3, aunque la model card no detalla la configuracion interna ni la longitud de contexto nativa. El repositorio ocupa 12 GB y solo incluye dos cuantizaciones (Q4_K_M y Q5_K_M).

La relevancia de esta ficha es acotada: es un artefacto de cuantizacion de un modelo poco documentado, sin benchmarks de calidad publicados y con licencia restringida. Resulta util para quien necesite ejecutar el modelo Bilge-9B en hardware modesto, pero conviene tener presente que no es una publicacion oficial de TUBITAK BILGEM y que no ha sido validada por el organismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como qwen3 por el autor; detalles no disponibles) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos usan -c 8192, pero no se confirma el maximo nativo) |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M (sin imatrix) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | other (see-license-file); sujeto a LICENSE, NOTICE y TRADEMARK.md del modelo base |
| Formato de pesos | GGUF (origen en safetensors BF16) |

## Arquitectura y entrenamiento

La model card no aporta informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base. El autor de la cuantizacion lo etiqueta con la etiqueta qwen3, lo que sugiere una arquitectura de tipo transformer decoder-only similar a la familia Qwen3, pero no se detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea innovaciones como atencion lineal o decodificacion especulativa. Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste por instrucciones; de hecho, se insiste en que es un modelo base sin plantilla de chat.

El unico proceso documentado es el de cuantizacion: partiendo de los safetensors en BF16 del modelo original, se ejecuto `convert_hf_to_gguf.py --outtype bf16` y posteriormente `llama-quantize` con el commit `a48159c` de llama.cpp. No se utilizo imatrix, lo que implica que las cuantizaciones Q4_K_M y Q5_K_M siguen el esquema estandar de cuantizacion por bloques sin calibracion especifica del dataset.

## Capacidades

- Generacion de texto por continuacion (modelo base, no instruido): completa fragmentos a partir de un prompt sin seguir instrucciones ni mantener formato conversacional.
- Capacidades multilingues limitadas a turco e ingles segun los metadatos del autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento explicito (etiquetas think).
- Compatible con endpoints OpenAI a traves de `llama-server` en la ruta `/v1/completions`.
- No se dispone de informacion sobre capacidades de codigo o matematicas especificas.

## Casos de uso

- Continuacion de texto en turco: el modelo puede emplearse para autocompletar articulos, descripciones o parrafos en turco, aprovechando que es uno de los dos idiomas declarados y que su naturaleza base encaja con tareas de generacion libre.
- Prototipado de pipelines de generacion en local: al estar en GGUF y ejecutarse con llama.cpp, permite montar un servidor compatible con la API de OpenAI (`/v1/completions`) en una estacion de trabajo sin GPU de gama alta.
- Experimentacion academica con modelos turcos: investigadores que quieran estudiar el comportamiento del modelo Bilge-9B sin depender de infraestructura de gran escala pueden usar las cuantizaciones Q4_K_M o Q5_K_M en una unica GPU de 16 GB.
- Generacion de texto en ingles como tarea secundaria: aunque el foco es el turco, el modelo declara soporte de ingles y puede usarse para continuaciones simples en ese idioma, siempre validando la calidad por la ausencia de benchmarks.
- Fine-tuning posterior sobre la cuantizacion: aunque el formato GGUF no es el ideal para reentrenar, sirve para evaluaciones rapidas de calidad antes de decidir si merece la pena trabajar con los pesos originales en BF16.
- Despliegue en entornos con recursos limitados: con 5,15 GiB (Q4_K_M) o 6,00 GiB (Q5_K_M) de pesos, cabe en GPUs de consumo como una RTX 4060 Ti de 16 GB o una RTX 4090, y puede ejecutarse parcialmente en CPU con `-ngl` ajustado.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de calidad entre Q4_K_M y Q5_K_M en un modelo turco, ya que el autor solo publica datos de velocidad y no de precision.

## Benchmarks y rendimiento

El autor unicamente publica mediciones de velocidad con `llama-bench -ngl 99 -p 512 -n 128 -r 3` sobre una NVIDIA RTX A4000 (16376 MiB, driver 595.112.07). No hay resultados de calidad (MMLU, HumanEval, GSM8K ni similares):

| Modelo | Tamano (GiB) | pp (token/s) | tg (token/s) |
|---|---:|---:|---:|
| karabunar-Bilge-9B-Q4_K_M.gguf | 5,15 | 2575,3 ± 8,4 | 67,3 ± 0,1 |
| karabunar-Bilge-9B-Q5_K_M.gguf | 6,00 | 2442,6 ± 4,4 | 59,5 ± 0,1 |

El propio autor advierte que la tabla solo mide velocidad y que no se ha evaluado la perdida de precision derivada de la cuantizacion. No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,5-6 GB para Q4_K_M y 6,5-7 GB para Q5_K_M, incluyendo overhead de contexto y cache KV con ventanas moderadas (8K tokens en los ejemplos).
- GPU recomendadas: RTX A4000 (medida por el autor), RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para Q4_K_M; para Q5_K_M conviene disponer de 10-12 GB para dejar margen al contexto.
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-server`), y por compatibilidad de formato tambien Ollama, LM Studio o cualquier runtime que acepte GGUF; no se documenta soporte de vLLM ni TGI para este artefacto.
- Latencia y throughput medidos: 67,3 token/s de generacion con Q4_K_M y 59,5 token/s con Q5_K_M en RTX A4000; prefill de 2575,3 y 2442,6 token/s respectivamente.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo base Bilge-9B no cuenta con benchmarks publicos en esta ficha, y no se han facilitado datos de alternativas de tamano similar (por ejemplo, Qwen3-8B, Llama-3.1-8B o Gemma-2-9B) que permitan una comparacion rigurosa. Se indica por tanto "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| karabunar-Bilge-9B-GGUF | 9,03B | no disponible | other (see-license-file) | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato conversacional; usarlo como chatbot produce resultados pobres.
- No es una publicacion oficial de TUBITAK BILGEM: el autor declara explicitamente que es un trabajo independiente no aprobado ni probado por TUBITAK.
- Licencia restrictiva: la licencia es "other" con ficheros LICENSE, NOTICE y TRADEMARK.md; es imprescindible revisarlos antes de cualquier uso comercial, y las marcas de Bilge y TUBITAK pueden estar protegidas.
- Ausencia de benchmarks de calidad: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones humanas, por lo que el rendimiento real es desconocido.
- No se ha medido la perdida de precision por cuantizacion, solo la velocidad.
- Riesgo de alucinacion y sesgos: inherente a cualquier modelo de lenguaje, agravado por la falta de evaluaciones y por el sesgo potencial del corpus turco de entrenamiento.
- Cobertura idiomatica limitada: solo turco e ingles declarados; el rendimiento en castellano no esta garantizado.
- Longitud de contexto nativa no documentada: los ejemplos usan 8192 tokens, pero no se confirma si es el maximo soportado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karabunar/karabunar-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- llama.cpp (herramienta de cuantizacion e inferencia): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
