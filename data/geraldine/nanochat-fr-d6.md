# Geraldine/nanochat-fr-d6

## Resumen

nanochat-fr-d6 es un modelo de lenguaje de 73,5 millones de parámetros entrenado desde cero en francés por el usuario de Hugging Face Geraldine, utilizando el framework nanochat de Andrej Karpathy. Se trata de un modelo base (no instruido) orientado a la continuación de texto, entrenado sobre la porción francesa del dataset FineWeb-2.

El modelo tiene una finalidad fundamentalmente pedagógica: documenta paso a paso el proceso de entrenamiento de un transformer tipo GPT desde cero en el notebook `03-nanochat-fr.ipynb` del repositorio AI-models-training. Su arquitectura se aparta de las clases estándar de `transformers` e incorpora mecanismos propios de nanochat como value embeddings, smear, ventanas de atención variables por capa y softcap de logits.

Es relevante como ejemplo reproducible y de bajo coste de entrenamiento desde cero, así como para ilustrar arquitecturas experimentales recientes en modelos pequeños. El checkpoint publicado corresponde al step 3000, con una pérdida de validación de 1,071 bits por byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT de nanochat (transformer decoder-only) con value embeddings, smear, ventanas de atención variables y softcap de logits |
| Parametros totales | 73.531.646 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el script admite bf16 en GPU) |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), con código del modelo en `run_nanochat.py` |

Detalles adicionales de arquitectura: 6 capas, 6 cabezas de consulta, 6 cabezas clave/valor, dimensión de vector 384, vocabulario de 32.768 tokens con tokenizer BPE entrenado con nanochat sobre francés (formato tiktoken).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT con 6 capas, dimensión de modelo 384 y 6 cabezas de atención para consulta y para clave/valor. Incorpora innovaciones tomadas de nanochat (commit `92d63d4`): value embeddings (un segundo embedding inyectado en la atención), una mezcla con el token anterior (smear), ventanas de atención de distinto tamaño según la capa y softcap sobre los logits. Esta combinación hace que la arquitectura no encaje en ninguna clase estándar de `transformers`, por lo que los pesos se distribuyen junto a su código propio.

El entrenamiento se realizó desde cero sobre la parte francesa del dataset FineWeb-2 (licencia ODC-By). El checkpoint publicado corresponde al step 3000 y alcanza 1,071 bits por byte en validación. La model card no proporciona el número total de tokens de entrenamiento ni detalla si hubo fases de RLHF o DPO; el modelo es de tipo base, orientado a continuación de texto y no a seguir instrucciones. La publicación fue verificada frente al código original de nanochat, con una discrepancia máxima de logits de 0,0e+00.

## Capacidades

- Generación de texto en francés mediante continuación de contexto (modelo base).
- Tokenización BPE en francés con vocabulario de 32.768 tokens (formato tiktoken).
- Soporte de contexto de hasta 1024 tokens.
- Ejecución de generación con código propio en un único script (`run_nanochat.py`) mediante `uv` o desde Python.
- Modos de script para entrenamiento continuado y evaluación: `--prompt` (continuación), `--chat` (pensado para modelos SFT) y `--passage` (contexto para modelos RAG).
- No dispone de tool calling, function calling, soporte de agentes ni modo de razonamiento extendido (el autor indica explícitamente que el modelo no está pensado para uso real).
- No es multimodal (solo texto).

## Casos de uso

- Docencia y formación en entrenamiento de LLM: sirve como ejemplo end-to-end para explicar el preentrenamiento desde cero, la tokenización, la arquitectura GPT y la evaluación mediante bits por byte, con el notebook asociado.
- Experimentación con arquitecturas nanochat: permite estudiar el efecto de value embeddings, smear, ventanas de atención variables y softcap en modelos pequeños sin necesidad de grandes recursos.
- Reproducción de pipelines de publicación: el repositorio incluye el script `publish_pytorch.py`, útil para aprender a empaquetar pesos con safetensors y código propio en Hugging Face.
- Prototipado de generación de texto en francés en entornos muy limitados (CPU o GPU de gama baja), dado el tamaño de 73,5 M de parámetros y el contexto de 1024 tokens.
- Evaluación comparativa de modelos base pequeños: sirve como referencia de pérdida (1,071 bits por byte) para experimentos de preentrenamiento en francés.
- Pruebas de continuación de texto como tarea de evaluación lingüística: permite analizar repeticiones, errores factuales y calidad de fluidez en francés a pequeña escala.
- Base para experimentos de fine-tuning (SFT, instrucciones) en proyectos académicos, ya que la licencia Apache-2.0 permite uso y modificación amplios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de validación en bits por byte: 1,071, correspondiente al step 3000.

## Requisitos de hardware

- VRAM estimada: con 73,5 M de parámetros, en bf16 los pesos ocupan aproximadamente 150 MB; en fp32, unos 300 MB. El repo completo ocupa 0,2 GB.
- Cabe sin problemas en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con al menos 1 GB de memoria disponible.
- También se puede ejecutar en CPU en modo fp32 o bf16, apto para prototipos y pruebas.
- El script oficial `run_nanochat.py` instala dependencias con `uv` (PyTorch, safetensors, tiktoken) y admite `--device cuda --dtype bf16`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) no están soportadas porque la arquitectura usa código propio y no clases de `transformers`.
- Latencia y throughput no se han publicado en la información disponible; por el tamaño del modelo, se espera inferencia muy rápida en GPU, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanochat-fr-d6 (este modelo) | 73,5 M | 1024 tokens | Francés | Apache-2.0 | Hugging Face con código propio |
| nanochat (Karpathy) | Según configuración del repo | Según configuración | Mayoritariamente inglés | MIT | Repositorio GitHub |
| GPT-2 pequeño | 124 M | 1024 tokens | Inglés | MIT | Hugging Face con `transformers` |
| Modelos base pequeños en francés | no disponible | no disponible | Francés | no disponible | no disponible |

No se dispone de resultados de benchmarks del modelo frente a alternativas, por lo que la comparativa se limita a parámetros, contexto, licencia y forma de distribución.

## Limitaciones y advertencias

- Modelo pedagógico: el autor indica explícitamente que no está pensado para uso real y que sus respuestas no son información fiable.
- Sesgos: no disponibles; no se documentan análisis de sesgos.
- Riesgo de alucinación: alto, dado el tamaño reducido y el entrenamiento limitado; el autor advierte de invención de hechos y repeticiones.
- No apto para tareas de instrucción, tool calling ni razonamiento multi-paso; solo genera continuación de texto.
- Ventana de contexto limitada a 1024 tokens.
- Solo francés; no se documenta capacidad multilingüe.
- El modelo base no sigue instrucciones ni mantiene diálogos fiables aunque el script incluya un modo `--chat` (pensado para modelos SFT).
- Al no existir soporte en `transformers`, requiere usar el código del repo o adaptar la arquitectura para frameworks de servicio estándar.
- Restricciones de licencia: Apache-2.0 permite uso comercial amplio, pero el dataset FineWeb-2 (parte francesa) tiene licencia ODC-By; conviene revisar los términos de esa licencia si se redistribuye el modelo o se usan los datos.
- Las advertencias específicas sobre servicios públicos (Service-Public) señalan que las cifras, plazos o condiciones pueden ser erróneos; verificar siempre la fuente oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Geraldine/nanochat-fr-d6
- Repositorio nanochat de Andrej Karpathy: https://github.com/karpathy/nanochat
- Notebook de entrenamiento: https://github.com/gegedenice/AI-models-training/blob/main/decoder-from-scratch/03-nanochat-fr.ipynb
- Repositorio AI-models-training: https://github.com/gegedenice/AI-models-training
- Script de publicación: https://github.com/gegedenice/AI-models-training/blob/main/hub/publish_pytorch.py
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Servicio público francés citado en la model card: https://www.service-public.fr
- Documentación de uv: https://docs.astral.sh/uv/
