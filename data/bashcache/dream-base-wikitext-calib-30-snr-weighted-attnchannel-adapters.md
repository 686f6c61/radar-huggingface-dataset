# BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-adapters

## Resumen

Este repositorio contiene un conjunto de adaptadores LoRA (formato PEFT) asociados al modelo podado `BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel`, que a su vez deriva de `Dream-org/Dream-v0-Base-7B`. Los adaptadores se entrenaron con rango 8, alpha 32 y dropout 0,1 sobre WikiText-2 y C4, y estan pensados para cargarse sobre el modelo base podado al 32 % de los pesos de atencion y MLP.

El modelo base es un transformer de 7 000 millones de parametros del proyecto Dream, del que no se dispone en el repositorio publicado de datos sobre arquitectura interna, contexto o licencia. El calculo de poda se hizo con puntuaciones SNR-weighted K-FAC calibradas con WikiText-2: las filas q/k/v y las columnas o se puntuan de forma individual y la puntuacion por canal del MLP es la suma de gate, up y down.

Es relevante ahora porque documenta una tecnica de compresion (poda estructural por canal con calibracion SNR) aplicada a un LLM de 7B y porque publica adaptadores corregidos para trabajar con los MLPs de anchura variable resultantes. Su utilidad practica queda condicionada a la disponibilidad de los parches de compatibilidad del codigo de poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Dream-v0-Base-7B) con adaptadores LoRA PEFT; MLPs con anchuras por capa (`intermediate_sizes`) tras poda |
| Parametros totales | 7B en el modelo base (Dream-org/Dream-v0-Base-7B); los adaptadores LoRA (r=8, alpha=32) anaden una fraccion pequena no cuantificada |
| Parametros activos | No es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se publican versiones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | No disponibles (el README menciona entrenamiento del adaptador sobre WikiText-2 y C4, ambos en ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT), tamano del repo 1,2 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 8, alpha 32 y dropout 0,1, entrenado sobre WikiText-2 y C4 y montado sobre un checkpoint podado de Dream-v0-Base-7B. La poda se hace con puntuaciones SNR-weighted K-FAC calibradas con WikiText-2, con un objetivo de sparsity del 32 % en los pesos de atencion y MLP. En la atencion, las filas q/k/v y las columnas o se puntuan individualmente; en el MLP, la puntuacion por canal es la suma de las puntuaciones de gate, up y down.

La consecuencia estructural es que los MLPs podados quedan con anchuras por capa (campo `intermediate_sizes` en `config.json`). El codigo oficial de Dream no lee ese campo, por lo que el autor indica que hay que aplicar antes los parches `dream_compat_patches` de `utils/dream_utils.py` del codigo de poda. No se documentan detalles de dataset (numero de tokens, mezcla exacta), refinamiento con RLHF o DPO, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto sobre el modelo base podado, condicionada a la carga correcta del adaptador y de los parches de compatibilidad.
- Adaptacion al dominio ingles de WikiText-2 y C4 mediante LoRA (el README cita ambos corpora).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el entrenamiento documentado es en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- No se documenta ningun modo de thinking ni etiquetas think.

## Casos de uso

- Evaluacion de tecnicas de poda: el repositorio sirve para reproducir el efecto de una poda SNR-weighted K-FAC al 32 % sobre atencion y MLP, comparando el checkpoint podado con y sin adaptadores.
- Investigacion en adaptadores LoRA sobre modelos comprimidos: permite medir si un LoRA de rango 8 recupera calidad tras la poda estructural.
- Integracion en pipelines PEFT: los adaptadores se cargan sobre el modelo base con `peft` y pueden intercambiarse en experimentos de fine-tuning de bajo coste.
- Prototipado experimental en laboratorio sobre WikiText-2 y C4, el dominio documentado del adaptador.
- Desarrollo de utilidades de compatibilidad: los parches `dream_compat_patches` permiten validar carga de MLPs con anchuras por capa en el codigo de Dream.
- Estudio comparado de calibracion: usar WikiText-2 como set de calibracion y evaluar otras calibraciones (C4 u otras) frente a esta referencia.
- No es apto para despliegue en produccion sin verificar licencia, calidad tras la poda y compatibilidad del tokenizador y del codigo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso del repo: 1,2 GB en safetensors, solo los adaptadores; el modelo base Dream-v0-Base-7B debe cargarse aparte.
- Inferencia en precision completa (fp16/bf16) del modelo base de 7B: aproximadamente 14 GB de pesos, mas cache de KV; no cabe en GPUs consumer de 8-12 GB.
- Con cuantizacion de 4 bits (INT4) se puede estimar en torno a 4-5 GB de pesos, aunque este repositorio no publica conversiones cuantizadas y el modelo podado con MLPs de anchura variable exige soporte especifico en el motor de inferencia.
- GPUs recomendadas: A100 40/80 GB u H100 para fp16 y evaluacion a gran escala; una RTX 4090 (24 GB) puede servir en fp16 para el modelo base completo.
- Opciones de despliegue: PEFT con la libreria de Dream mas los parches `dream_compat_patches`; vLLM, llama.cpp, Ollama y TGI no estan confirmados para este checkpoint podado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-adapters | 7B base + LoRA r=8 (poda 32 %) | No disponible | No disponible | Hugging Face, 0 descargas |
| Dream-org/Dream-v0-Base-7B | 7B | No disponible | No disponible | Hugging Face (modelo base de referencia) |
| BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel | 7B podado al 32 % (sin adaptadores) | No disponible | No disponible | Hugging Face (checkpoint base del adaptador) |

No hay datos de rendimiento comparado en la informacion disponible.

## Limitaciones y advertencias

- Requiere aplicar `dream_compat_patches` (de `utils/dream_utils.py` del codigo de poda) antes de cargar, porque el codigo estandar de Dream no lee `intermediate_sizes`; sin los parches la carga falla o da resultados incorrectos.
- Los adaptadores no son autonomos: deben cargarse sobre `BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel`.
- La poda al 32 % puede degradar la calidad respecto al modelo original; no se publican mediciones de esa perdida.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion.
- Idiomas no disponibles; el entrenamiento documentado es sobre corpus en ingles (WikiText-2, C4).
- Contexto maximo no disponible, lo que impide planificar tareas de contexto largo.
- Riesgo de alucinacion y sesgos no evaluados en la informacion disponible.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-26): sin validacion de la comunidad.
- No se publican cuantizaciones ni soporte en motores de inferencia estandar, lo que complica su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-adapters
- Modelo base del adaptador: https://huggingface.co/BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel
- Modelo original de referencia: https://huggingface.co/Dream-org/Dream-v0-Base-7B
