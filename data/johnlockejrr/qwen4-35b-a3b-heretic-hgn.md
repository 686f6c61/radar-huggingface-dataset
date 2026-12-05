# johnlockejrr/Qwen4-35B-A3B-Heretic-HGN

## Resumen

Qwen4-35B-A3B-Heretic-HGN es una conversión comunitaria de los pesos BF16 del modelo Qwen4-35B-A3B (Alibaba/Qwen), previamente sometido a una abliteración bilingüe por el usuario yanauto, al formato propietario `.hgn` del runtime Halogen. El resultado es un checkpoint cuantizado de aproximadamente 17,5 GiB para el tronco principal, más un sidecar de tabla n-gram de 19,07 GiB y una torre de visión opcional de 0,83 GiB. La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un fine-tuning, sino de un artefacto de despliegue empaquetado para un motor de inferencia específico (halogen-flash-server) que, en el momento de la publicación, todavía no dispone de una build capaz de cargar esta identidad de modelo.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con arquitectura qwen4_moe: 40 capas, dimensión oculta 2048 y 256 expertos, con un total de 35B parámetros de los cuales 3B son activos por token (de ahí el sufijo A3B). Soporta entrada imagen-texto y texto, con capacidades multilingües limitadas a inglés y chino según la model card. La licencia declarada es Apache 2.0, heredada del modelo base original de Qwen.

El interés práctico de este repositorio radica en su formato: emplea la política de cuantización v2 de Halogen (I4R para expertos enrutados, HT4 para matrices densas, Q6G64 para mezcladores de hiperconexión, Q4C-P para embeddings y Q8G64 para las matrices del cabezal MTP), lo que reduce el peso del tronco de un BF16 de ~70 GB a ~17,5 GiB. Sin embargo, los pesos no son cargables en Transformers, vLLM ni llama.cpp, lo que limita severamente su aplicabilidad fuera del ecosistema Halogen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas, hidden 2048, 256 expertos |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Halogen v2: I4R (expertos), HT4 (matrices densas/LM head), Q6G64 (mezcladores), Q4C-P (embeddings), Q8G64 (MTP), FP8G (tabla n-gram), BF16 (visión) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.hgn` (Halogen), sidecar n-gram `.hgn`, sidecar visión `.hgn`; tokenizer y config.json en el repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 40 capas, dimensión oculta 2048 y 256 expertos, del que se activan aproximadamente 3B parámetros por token sobre un total de 35B. El modelo incorpora un cabezal MTP (multi-token prediction) embebido en el tronco principal, una torre de visión para entrada imagen-texto y una tabla n-gram/PLE separada que el runtime requiere mantener junto al checkpoint. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card no los detalla.

El proceso de creación de este artefacto concreto es una conversión de formato, no un entrenamiento. Se parte de los safetensors BF16 de yanauto/Qwen4-35B-A3B-Heretic (abliteración bilingüe de rango 3 sobre el Qwen4-35B-A3B original, en 33 shards) y se aplica la herramienta bf16-to-hgn 0.1.0 con perfil v2 y política `bf16-hgn-v2-rtn-nf4-signed-rms-trellis-v1`, especificación HGN 1.1.0. La conversión se ejecutó con backend CUDA (arquitectura 86, RTX 3090) y la verificación posterior completó con código de salida 0; los tensores de visión copiados en crudo coinciden exactamente con BF16, mientras que los tensores cuantizados presentan el error de reconstrucción esperado de trellis/Q4C-P/I4R, que el autor advierte explícitamente que no constituye una medida de calidad de inferencia.

## Capacidades

- Generación de texto y razonamiento: heredadas del Qwen4-35B-A3B base, con modo MoE de 3B parámetros activos.
- Procesamiento de imagen-texto: la torre de visión se incluye como sidecar opcional (0,83 GiB) y se activa con `HALOGEN_VISION_TOWER=1`.
- Predicción multi-token (MTP): cabezal de draft embebido en `model.hgn`, pensado para decodificación especulativa dentro del runtime Halogen.
- Tabla n-gram/PLE: sidecar de 19,07 GiB requerido por el motor, orientado a decodificación asistida por n-gramas.
- Multilingüismo: limitado a inglés y chino según la model card.
- Comportamiento sin rechazos: la abliteración de rango 3 del modelo padre busca eliminar respuestas de rechazo, aunque el autor no remide esas métricas en el formato Halogen.
- Tool calling y razonamiento agéntico multi-paso: no disponible en la información proporcionada para esta conversión concreta.

## Casos de uso

- Despliegue en halogen-flash-server: el caso de uso principal y prácticamente único documentado. El checkpoint se monta en un contenedor del servidor Halogen una vez exista una build que acepte la identidad `qwen4-35b-a3b-v2`; hasta entonces el motor rechaza el modelo por nombre.
- Investigación sobre formatos de cuantización: el artefacto sirve para estudiar la política v2 de Halogen (I4R, HT4, Q6G64, Q4C-P) y comparar el error de reconstrucción frente al BF16 de origen mediante la herramienta `bf16-to-hgn verify`.
- Evaluación de abliteración en formato cuantizado: permite comprobar si el comportamiento sin rechazos del padre Heretic se preserva tras la conversión, aunque el autor advierte que no lo ha medido.
- Procesamiento multimodal en inglés y chino: con la torre de visión activada, el modelo puede abordar tareas imagen-texto en esos dos idiomas dentro del runtime Halogen.
- Decodificación especulativa con MTP: el cabezal embebido permite experimentar con generación acelerada por draft multi-token en el motor Halogen.
- Reproducción de pipelines de conversión: los scripts y el manifiesto de procedencia (`conversion-manifest.json`, `sha256.txt`) permiten replicar el proceso de conversión BF16 a HGN con CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta que la verificación de conversión completó con éxito y que los tensores cuantizados presentan el error de reconstrucción esperado frente a BF16, sin ofrecer métricas de calidad (MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el tronco principal pesa 17,46 GiB y el sidecar n-gram 19,07 GiB, por lo que la suma de payloads ronda los 37,4 GiB y requiere holgura adicional para activaciones y caché KV.
- GPU recomendadas: la conversión se realizó en una RTX 3090 (arquitectura CUDA 86); el runtime Halogen está orientado a aceleradores AMD ROCm según los flags de ejemplo (`/dev/kfd`, `/dev/dri`, `--group-add keep-groups`), aunque también se documenta el equivalente en Docker.
- ¿Cabe en GPU de consumo? El tronco de 17,46 GiB podría residir en GPUs de 24 GB, pero el sidecar n-gram de 19,07 GiB hace inviable el conjunto completo en una sola GPU de consumo.
- Opciones de despliegue: exclusivamente halogen-flash-server (contenedor `ghcr.io/peonist-ai/halogen-flash-server`). No es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-HGN (este) | 35B totales / 3B activos | no disponible | `.hgn` (Halogen) | Apache 2.0 | Solo halogen-flash-server, pendiente de build compatible |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Transformers, vLLM y ecosistema estándar |
| yanauto/Qwen4-35B-A3B-Heretic | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Ecosistema estándar, con abliteración bilingüe |

La comparación se limita a la línea de procedencia del propio modelo, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto que permitan contrastarlo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Incompatibilidad de runtime: los pesos `.hgn` no cargan en Transformers, vLLM, llama.cpp ni herramientas equivalentes; solo funcionan en halogen-flash-server y, en el momento de la publicación, ninguna build acepta la identidad `qwen4-35b-a3b-v2`.
- Dependencia de un sidecar obligatorio: el fichero `qwen4-35b-a3b-ngram.hgn` (19,07 GiB) debe mantenerse junto al checkpoint o el motor no arranca.
- Sin benchmarks: no hay métricas de calidad publicadas para esta conversión; el error de reconstrucción de la cuantización no equivale a una evaluación de rendimiento.
- Abliteración no remedida: el comportamiento sin rechazos del padre Heretic no se ha verificado en el formato Halogen, por lo que puede diferir del original.
- Idiomas limitados: solo inglés y chino; no hay soporte declarado de castellano.
- Riesgo de alucinación: inherente al modelo base y no cuantificado en esta conversión.
- Sesgos: no documentados en la información proporcionada; se heredan los del Qwen4-35B-A3B original.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el artefacto convertido y lo describe como conversión comunitaria no oficial.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que refleja un artefacto recién publicado y sin validación por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Heretic-HGN
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Padre abliterado: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Runtime Halogen: https://github.com/peonist-ai/halogen-flash-server
- Issue de soporte A3B en Halogen: https://github.com/peonist-ai/halogen-flash-server/issues/296
- Conversor bf16-to-hgn: https://github.com/Quat3rnion/bf16-to-hgn
- Perfil del autor de la abliteración: https://huggingface.co/yanauto
