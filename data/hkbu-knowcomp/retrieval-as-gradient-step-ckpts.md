# HKBU-KnowComp/retrieval-as-gradient-step-ckpts

## Resumen

`retrieval-as-gradient-step-ckpts` es un repositorio de artefactos experimentales publicado por el grupo HKBU-KnowComp para el metodo descrito en el articulo "Retrieval as a Local Gradient Step for Language Models", enviado a ACL ARR. No es propiamente un modelo entrenado de nuevo cuño, sino un conjunto de checkpoints, almacenes de gradientes, adaptadores LoRA y volcados de evaluacion que respaldan los resultados principales del articulo.

El metodo mantiene congelado el modelo base y trata la recuperacion de memoria de gradientes como un paso local de gradiente durante la inferencia. El repositorio incluye los pesos resultantes del preentrenamiento continuado completo en News-2026 y dos adaptadores LoRA sobre Qwen3-1.7B-Base, ademas de almacenes de memoria de gradientes para escalado de tamano sobre Qwen3-0.6B, 4B y 8B, y replicaciones con GPT-2 Large.

Su relevancia es de investigacion: permite reproducir los experimentos y comparar el enfoque frente a metodos de recuperacion clasicos. El tamano del repositorio es de 13,1 GB y la licencia declarada es MIT, aunque los pesos derivados de modelos abiertos de terceros conservan las licencias de origen (Apache-2.0 para los Qwen3 Base y Modified MIT para GPT-2 Large).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelos base congelados de Qwen3 y GPT-2 Large); metodos de recuperacion como paso local de gradiente |
| Parametros totales | No disponible (los modelos base implicados: Qwen3-0.6B, 1.7B, 4B y 8B; GPT-2 Large) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se mencionan almacenes en fp32 para la variante `qwen3_8B_fp32`) |
| Idiomas soportados | No disponible |
| Licencia | MIT para codigo y artefactos; Apache-2.0 para pesos Qwen3 Base; Modified MIT para GPT-2 Large |
| Formato de pesos | safetensors, mas almacenes de gradientes, volcados de evaluacion y adaptadores LoRA |

## Arquitectura y entrenamiento

El repositorio se organiza en cinco directorios principales. `qwen3_1.7B_base/` contiene los almacenes News-2026 principales, los volcados de evaluacion, dos adaptadores LoRA y los pesos completos del preentrenamiento continuado en News-2026. `qwen3_0.6B_base/`, `qwen3_4B_base/` y `qwen3_8B_base/`, junto con `qwen3_8B_fp32/`, contienen los almacenes de memoria de gradientes para analisis de escalado por tamano. `gpt2_large/` incluye los volcados de replicacion con GPT-2 Large.

El entrenamiento propuesto congela el modelo base y almacena gradientes como memoria recuperable, aplicandolos en la inferencia como un paso de gradiente local. No se proporciona el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible (la parte textual de News-2026 no se distribuye en el repositorio). Tampoco hay detalles sobre uso de RLHF o DPO. No se almacenan los modelos base congelados, solo los checkpoints y artefactos especificos del metodo.

## Capacidades

- Generacion de texto y modelado de lenguaje con los modelos base de origen.
- Recuperacion de memoria mediante almacenes de gradientes (gradient-memory stores).
- Ejecucion de inferencia con el modelo base congelado y aplicacion de gradientes como paso local.
- Uso de adaptadores LoRA (dos adaptadores incluidos para Qwen3-1.7B-Base).
- Reproduccion de evaluaciones cuantitativas mediante volcados de evaluacion incluidos.
- Analisis de escalado por tamano con almacenes para 0.6B, 1.7B, 4B y 8B.
- Replicacion con GPT-2 Large.
- No se documenta soporte de tool calling, agentes, modo de razonamiento, vision ni audio.

## Casos de uso

- Reproduccion de resultados academicos: descargar el repositorio como `runs/` con `hf download` y reejecutar los pipelines de evaluacion del articulo para verificar las cifras publicadas.
- Estudio de memoria de gradientes en LLMs: analizar los almacenes de gradientes de los distintos tamanos para entender como escala el metodo con el numero de parametros.
- Comparacion de tecnicas de recuperacion: usar los volcados de evaluacion y los almacenes como linea base frente a metodos de RAG o retrievers clasicos en tareas de modelado de lenguaje.
- Replicacion independiente en GPT-2 Large: emplear `gpt2_large/` como entorno ligero para validar el metodo antes de pasar a modelos Qwen3.
- Investigacion en preentrenamiento continuado: inspeccionar los pesos guardados del preentrenamiento continuado en News-2026 para estudiar deriva de distribucion y actualizaciones de memoria.
- Desarrollo de metodologia: extenderse sobre el codigo MIT y los adaptadores LoRA para probar variantes (ablations, cambios de magnitud de gradiente) en entornos de laboratorio.
- Ensenanza y docencia: ilustrar en cursos de ML el concepto de actualizacion de parametros como paso de gradiente aplicado en inferencia, con checkpoints listos para reproducir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 13,1 GB en disco; se requiere al menos ese espacio mas espacio temporal de descarga.
- Los modelos base implicados van de 0,6B a 8B parametros; el almacenamiento en fp32 (`qwen3_8B_fp32`) y los almacenes de gradientes incrementan notablemente el consumo de VRAM durante la ejecucion.
- No se especifican requisitos exactos de VRAM, GPU recomendadas ni latencias en la informacion disponible.
- El metodo congela el base model, por lo que el pico de memoria depende del tamano del base model, de los almacenes recuperados y de la precision usada; para las variantes de 0.6B y 1.7B cabria esperar ejecucion en GPU de consumo (por ejemplo, RTX 4090 o superiores) siempre que se gestione el almacen externo en RAM/CPU; no hay datos confirmados.
- Opciones de despliegue: el flujo documentado es descargar con `hf download` e integrar como carpeta `runs/` en el repositorio de codigo (GitHub). No se documentan integraciones con vLLM, Ollama, TGI ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / enfoque | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Retrieval as a Local Gradient Step (este repo) | Base de 0.6B a 8B (Qwen3) + adaptadores LoRA | No disponible | No disponible | MIT para codigo y artefactos; licencias de origen para pesos base | Hugging Face y GitHub |
| RAG clasico con base congelado | Base de 0.6B a 8B | No disponible | No disponible | Depende del modelo base y del retriever | Amplia |
| Memoria de gradientes / fine-tuning continuo | Base de 0.6B a 8B | No disponible | No disponible | Depende del modelo base | Variable |

## Limitaciones y advertencias

- No es un modelo desplegable de produccion: es un conjunto de artefactos de investigacion (checkpoints, almacenes de gradientes, volcados de evaluacion y LoRA).
- Los modelos base congelados no estan incluidos; hay que descargarlos aparte de sus repositorios originales.
- No se incluyen los checkpoints de ablations mas grandes, pesos antiguos de escalado GPT-2 ni ejecuciones sinteticas de CFG.
- No se incluyen el texto bruto de News-2026, texto bruto de preguntas y respuestas, logs de Slurm ni volcados de generacion con preguntas de benchmark o respuestas del modelo; por tanto, la reproduccion completa de ciertos resultados puede requerir acceso a datos no publicados.
- Los pesos derivados de Qwen3-1.7B-Base, 0.6B, 4B y 8B estan bajo Apache-2.0, y los de GPT-2 Large bajo Modified MIT: hay que respetar esas licencias en cualquier uso derivado, no solo la MIT del repositorio.
- No hay informacion sobre sesgos, riesgos de alucinacion, cobertura idiomatica ni longitudes de contexto; no se pueden descartar en uso productivo.
- El codigo de entrenamiento y evaluacion es MIT, pero su uso en produccion sin validacion adicional no esta documentadamente probado.
- El articulo fue enviado a ACL ARR, por lo que los resultados son de revision, no necesariamente definitivos.

## Enlaces

- Hugging Face: https://huggingface.co/HKBU-KnowComp/retrieval-as-gradient-step-ckpts
- Shows de codigo: https://github.com/HKBU-KnowComp/retrieval-as-gradient-step
- Dataset con token-ids: https://huggingface.co/datasets/HKBU-KnowComp/retrieval-as-gradient-step-data
