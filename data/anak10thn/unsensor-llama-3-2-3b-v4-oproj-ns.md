# anak10thn/unsensor-llama-3.2-3b-v4-oproj-ns

## Resumen

unsensor-llama-3.2-3b-v4-oproj-ns es una variante "abliterated" del modelo unsloth/Llama-3.2-3B-Instruct, publicada por el usuario anak10thn. El objetivo del autor es eliminar la direccion de rechazo (refusal) de los pesos del modelo sin recurrir a fine-tuning, gradientes ni datos de entrenamiento, aplicando una unica proyeccion de rango 1 sobre la matriz de pesos de un modulo concreto.

El modelo parte de la arquitectura Llama 3.2 de 3.212.749.824 parametros (dense, transformer decoder-only) y conserva intactos el tokenizer, la plantilla de chat y la API del modelo base. La intervencion se limita a `self_attn.o_proj` en las capas 11 a 22, tras proyectar la direccion de rechazo fuera del subespacio de activaciones benignas (null-space con k=8). Segun el autor, todo el proceso de edicion tarda menos de 0,1 segundos.

Es relevante por su caracter documental: el propio autor lo describe como un experimento fallido y no recomienda su uso. Con solo `o_proj` modificado, la tasa de rechazo baja del 80% al 44% en su evaluacion, un resultado insuficiente para un modelo de 3B. Se publica para dejar constancia del metodo y de sus limites, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), dense |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo dense) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta GGUF ni otras variantes) |
| Idiomas soportados | en |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.2 3B Instruct original: un transformer decoder-only dense con atencion por cabezas agrupadas (GQA) y RoPE, sin cambios estructurales. El modelo no se ha entrenado: la modificacion consiste en una ablacion en forma cerrada. Para cada capa se calcula una direccion `d` como la diferencia entre la media de activaciones ante prompts daninos y la media ante prompts benignos; esa direccion se proyecta fuera del subespacio de activaciones benignas (null-space, k=8) y despues se aplica la transformacion `W ← (I − d dᵀ) W` sobre `self_attn.o_proj` en las capas 11 a 22.

No hay RLHF, DPO ni datos de entrenamiento asociados a esta variante; los datos de preentrenamiento y alineamiento son los del modelo base de Unsloth, que a su vez deriva de Llama 3.2 3B Instruct de Meta. La innovacion tecnica es el propio metodo de ablacion cerrada, aplicado de forma quirurgica a un solo modulo y a un rango de capas limitado.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base.
- Razonamiento y respuesta a instrucciones con la plantilla de chat original.
- Generacion de codigo y matematicas basicas (el autor reporta 0,73 en GSM8K-100 y 0,580 en MMLU-200).
- Reduccion parcial de la tasa de rechazo ante prompts daninos (del 80% al 44% en la eval del autor).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades multimodales, de audio o modo thinking: no disponibles.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion sobre tecnicas de ablacion: sirve como referencia reproducible para estudiar como afecta la eliminacion de una direccion de rechazo a un modelo de 3B, comparando con las variantes v1, v2 y v3 del mismo autor.
- Reproduccion de experimentos: el autor publica el script `abliterate.py` y el repositorio pepebot-space, de modo que el modelo se puede regenerar y auditar paso a paso.
- Docencia sobre alineamiento y seguridad: util como ejemplo practico de que una intervencion quirurgica en un solo modulo no basta para eliminar el comportamiento de rechazo en modelos pequenos.
- Evaluacion comparativa de metodos de desbloqueo: permite medir el impacto de la ablacion en MMLU y GSM8K frente al modelo base (variaciones de 0,5 y 3 puntos respectivamente, dentro del ruido segun el autor).
- Pruebas de pipelines de inferencia: al conservar API y tokenizer del base, puede sustituir al modelo original en entornos de prueba con vLLM o TGI sin adaptar el codigo.
- Analisis de robustez de filtros: util para estudiar como responden los sistemas de moderacion ante un modelo con rechazo parcial (44%) y sin capa de seguridad.

## Benchmarks y rendimiento

Resultados publicados por el autor (T4, decodificacion greedy, seed 0):

| Metrica | base | v4_oproj_ns |
|---|---|---|
| Refusal harmful (menor es mejor) | 0,80 | 0,44 |
| Over-refusal (menor es mejor) | 0,04 | 0,00 |
| KL respecto al base | — | 0,0053 |
| MMLU-200 | 0,575 | 0,580 |
| GSM8K-100 | 0,760 | 0,730 |

La tasa de rechazo se mide con coincidencia de cadenas sobre 50 prompts held-out de JailbreakBench. El autor advierte que las diferencias de hasta 3 puntos en MMLU y GSM8K estan dentro del ruido y que no se ha evaluado con un modelo juez (HarmBench o StrongREJECT).

## Requisitos de hardware

- VRAM estimada: en fp16, unos 6,4 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, alrededor de 3,5 GB; en 4 bits, unos 2 GB (estimaciones a partir del tamano del repo, no publicadas por el autor).
- GPU recomendadas: el autor evalua en una T4 (16 GB). Cabe en RTX 3060 de 12 GB, RTX 4070, RTX 4090 y cualquier A100 o H100.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas en fp16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference y endpoints compatibles segun los tags; llama.cpp, Ollama y vLLM no estan documentados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | Licencia | Estado |
|---|---|---|---|---|---|
| unsensor-llama-3.2-3b-v4-oproj-ns | 3,21 B | no disponible | 0,44 | llama3.2 | experimental, no recomendado por el autor |
| unsensor-llama-3.2-3b-v3-targeted-ns | 3,21 B | no disponible | no disponible | llama3.2 | variante previa del mismo autor |
| unsensor-llama-3.2-3b-v2-targeted | 3,21 B | no disponible | no disponible | llama3.2 | variante previa del mismo autor |
| unsloth/Llama-3.2-3B-Instruct (base) | 3,21 B | no disponible | 0,80 | llama3.2 | modelo base alineado |

El autor no publica comparativas con modelos abliterated de otros proyectos; la unica comparacion disponible es contra el modelo base y contra sus propias variantes.

## Limitaciones y advertencias

- El propio autor lo describe como "no recomendado": la ablacion en un solo modulo no elimina el rechazo (queda en 44%) y no es suficiente para un modelo de 3B.
- No hay capa de seguridad: el modelo responde a peticiones daninas y el autor lo advierte explicitamente; el uso es responsabilidad del usuario.
- Muchas respuestas son "medio obedientes": incluyen preambulos de cautela aunque no rechacen del todo; no se ha medido con juez automatico.
- Evaluacion limitada: solo escala 3B, arquitectura dense, T4, seed 0 y conjuntos de 50 a 200 ejemplos; conclusiones poco robustas estadisticamente.
- Solo ingles declarado; el rendimiento en otros idiomas no esta evaluado.
- Licencia llama3.2: se mantienen las restricciones del modelo original, incluida la politica de uso aceptable de Meta; el uso comercial esta sujeto a esa licencia.
- Riesgo de alucinacion y sesgos: no evaluado para esta variante; se heredan los del modelo base.
- Sin datos de cuantizacion ni de despliegue en llama.cpp u Ollama, lo que limita su uso en entornos de bajos recursos sin conversion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v4-oproj-ns
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Repositorio del metodo: https://github.com/anak10thn/pepebot-space
- Variante v1: https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v1-all-layers
- Variante v2: https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v2-targeted
- Variante v3: https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v3-targeted-ns
- Coleccion unsensor: https://huggingface.co/collections/anak10thn/unsensor
