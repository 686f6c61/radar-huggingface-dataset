# bytecode66/froged_N2_mhy2_model

## Resumen

Froged N2 MHY2 es un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario bytecode66 en Hugging Face bajo licencia Apache 2.0. Se distribuye como un repositorio completo que incluye los pesos en formato safetensors (494.032.768 parametros, 1,4 GB), el tokenizador, scripts de entrenamiento (`train.py`) y dos corpus de datos: `dataset_broad` (contenidos tecnicos de programacion, APIs, bases de datos, Linux, Docker, redes, cloud, Kubernetes, CI/CD, observabilidad, testing y DevOps) y `dataset_full` (corpus tecnico de "Mahjong Ways"). El modelo se presenta como editable y reentrenable, con soporte para inicializar pesos desde cero mediante el flag `--from_scratch`.

El problema que aborda es el de proporcionar una base pequena (0,5B parametros) y ligera para experimentacion con fine-tuning sobre dominios tecnicos, asi como un pipeline reproducible de entrenamiento. Al derivar de Qwen2.5-0.5B-Instruct, hereda la arquitectura transformer decoder-only de Qwen2 con atencion causal estandar y un contexto que, en la familia Qwen2.5, alcanza los 32.768 tokens (aunque la model card no lo explicita para este checkpoint concreto).

La relevancia actual es limitada pero practica: sirve como punto de partida para quien quiera reproducir un fine-tuning de bajo coste en una sola GPU consumer, o como ejemplo de empaquetado de un repositorio "todo en uno" (pesos + datos + scripts + configuracion de privacidad centralizada en `privacy.json`). No obstante, la informacion publicada es escasa y no incluye resultados de evaluacion, idiomas soportados ni detalles del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 494.032.768 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la familia Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (la model card no los declara; el modelo base Qwen2.5 es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 494 millones de parametros, derivado de Qwen2.5-0.5B-Instruct. La model card indica que el repositorio contiene el tokenizador, los pesos y los corpus, y que el modelo puede editarse y ajustarse. El script `train.py` permite dos modos: continuar desde el checkpoint (fine-tuning clasico) o inicializar pesos desde la arquitectura local con `--from_scratch`, lo que sugiere que el autor contempla entrenamiento desde cero sobre los corpus incluidos.

Los datos de entrenamiento documentados son dos directorios: `dataset_broad`, que cubre programacion, APIs, bases de datos, Linux, Docker, redes, cloud, Kubernetes, CI/CD, observabilidad, testing y arquitectura, y `dataset_full`, descrito como el corpus tecnico completo de "Mahjong Ways". La model card advierte que ambos corpus son sinteticos/educativos y deben revisarse antes de un entrenamiento en produccion. No se especifica el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa. Tampoco se detalla la innovacion tecnica mas alla del empaquetado del pipeline de entrenamiento y la centralizacion de la configuracion de privacidad en `privacy.json`.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 0,5B parametros.
- Generacion de codigo y contenidos tecnicos, reforzada por el corpus `dataset_broad` (DevOps, cloud, bases de datos, redes).
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card (el modelo base Qwen2.5-Instruct lo soporta, pero no se confirma para este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no declaradas; dependen del modelo base Qwen2.5, que es multilingue, pero no se confirma para este ajuste.
- Capacidad especial: reentrenamiento desde cero o continuado mediante `train.py`, con dos corpus incluidos y configuracion de privacidad centralizada.

## Casos de uso

- Fine-tuning de bajo coste en una sola GPU: el modelo de 0,5B parametros y 1,4 GB permite ajustar sobre dominios tecnicos concretos (por ejemplo, DevOps o Kubernetes) en una GPU consumer, usando `train.py` con `dataset_broad`.
- Prototipado de asistentes tecnicos: sirve para validar pipelines de generacion de texto con transformers y text-generation-inference antes de escalar a modelos mayores, gracias a su compatibilidad con `endpoints_compatible`.
- Generacion de documentacion tecnica: el corpus de programacion, APIs y bases de datos permite experimentar con la generacion de guias y referencias en esos dominios.
- Educacion y experimentacion reproducible: el repositorio incluye pesos, tokenizador, datos y scripts, lo que facilita reproducir el entrenamiento y comparar resultados en un entorno controlado.
- Pruebas de infraestructura de despliegue: al ser un modelo pequeno y con licencia Apache 2.0, es adecuado para validar configuraciones de vLLM, TGI o llama.cpp (previa conversion a GGUF) sin coste elevado de GPU.
- Base para investigacion sobre entrenamiento desde cero: el flag `--from_scratch` permite estudiar el efecto de inicializar pesos desde la arquitectura local en lugar de continuar desde el checkpoint, con los corpus sinteticos incluidos.
- Filtrado y revision de corpus sinteticos: el modelo y los datos pueden usarse como banco de pruebas para evaluar la calidad de corpus generados sinteticamente antes de incorporarlos a entrenamientos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (494M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 1,5 y 3 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,5 GB de pesos; en 4 bits, alrededor de 0,25 GB (aunque no se distribuyen pesos cuantizados oficialmente).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4); A100 y H100 no son necesarias y estarian sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas (GTX 1060 6 GB en adelante, RTX 20/30/40, Apple Silicon via MPS).
- Opciones de despliegue: transformers (nativo), text-generation-inference (el repo incluye el tag `text-generation-inference`), vLLM (compatible con arquitectura Qwen2), llama.cpp/Ollama (requiere conversion a GGUF, no incluida).
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Froged N2 MHY2 (este) | 494M | no disponible (base Qwen2.5: 32.768) | Apache 2.0 | Hugging Face, 111 descargas |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 362M | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparativa con Qwen2.5-0.5B-Instruct es la mas directa, ya que este modelo deriva de el; la diferencia principal es el ajuste sobre corpus tecnicos y el empaquetado del pipeline de entrenamiento. No se dispone de datos de rendimiento comparativos para Froged N2 MHY2.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-0.5B-Instruct, puede heredar sesgos del modelo base, pero no se han evaluado.
- Riesgo de alucinacion: alto en un modelo de 0,5B parametros, especialmente en dominios tecnicos especializados; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: la model card no declara longitud de contexto ni idiomas soportados; el contexto efectivo depende del modelo base y de la configuracion de entrenamiento, no confirmada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que los corpus incluidos son sinteticos/educativos y deben revisarse antes de un entrenamiento en produccion; el corpus "Mahjong Ways" puede tener implicaciones de propiedad intelectual no aclaradas.
- Caveats para produccion: informacion muy escasa (sin benchmarks, sin idiomas, sin detalles de entrenamiento); 111 descargas y 0 likes indican adopcion minima; no se garantiza la calidad del ajuste ni la reproducibilidad del pipeline.
- La configuracion de privacidad se centraliza en `privacy.json`, pero no se detalla su contenido ni su alcance real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bytecode66/froged_N2_mhy2_model
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio Qwen2.5 (GitHub): https://github.com/QwenLM/Qwen2.5
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Documentacion de text-generation-inference: https://huggingface.co/docs/text-generation-inference
