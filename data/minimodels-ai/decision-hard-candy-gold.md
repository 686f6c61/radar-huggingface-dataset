# minimodels-ai/decision-hard-candy-gold

## Resumen

minimodels-ai/decision-hard-candy-gold es un modelo de clasificación de texto derivado de google/gemma-4-31B-it, publicado por el colectivo minimodels-ai. No se trata de un modelo generativo de propósito general, sino de un "decision model" calibrado que expone una API nativa (`/v1/systemone`) con tres modos de decisión: `choice`, `score` y `noul`. El modelo se sirve mediante un runtime propio escrito en C++20/CUDA denominado Skyfall 1.1.0, que se distribuye empaquetado dentro del propio repositorio.

Con 31.273.088.876 parámetros (unos 31,3 mil millones) y un tamaño de repositorio de 24,3 GB, el modelo incluye pesos principales en safetensors, pesos de adaptador (`adapter/`), pesos de un modelo borrador para decodificación especulativa (`speculator/`) y configuración de calibración (`configs/gold_v1.json`). Todo el stack está pensado para ejecutarse de forma completamente offline mediante un contenedor Docker con `--network none`.

Su relevancia actual reside en el enfoque: en lugar de ofrecer un LLM conversacional, empaqueta un clasificador de decisiones calibrado con runtime nativo y decodificación especulativa, lo que permite despliegues autocontenidos y deterministas en entornos aislados. La licencia es Apache 2.0 y el pipeline declarado en Hugging Face es text-classification.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-31B-it (detalles internos no disponibles) |
| Parametros totales | 31.273.088.876 (31,3 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (segun tags); calibracion adicional via `configs/gold_v1.json` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos principales, adaptador y speculator) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it como base y se distribuye con un adaptador (`adapter/`) y un modelo borrador para decodificación especulativa (`speculator/`), lo que indica una arquitectura transformer con fine-tuning mediante adaptadores y aceleración por speculative decoding. La calibración se gestiona a través de `configs/gold_v1.json`, un fichero de configuración que fija los parámetros de decisión del modelo (modos `choice`, `score`, `noul`) y que viene preconfigurado por defecto.

El runtime Skyfall 1.1.0, escrito en C++20 y CUDA, es el encargado de servir el modelo con un consumo de VRAM activa declarado de 18,4 GiB. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la innovación técnica del adaptador más allá de su función como capa de decisión calibrada sobre el modelo base.

## Capacidades

- Clasificación de texto y toma de decisiones mediante el endpoint `/v1/systemone`, con tres modos: `choice` (selección entre opciones), `score` (puntuación de candidatos) y `noul` (modo de decisión sin selección explícita).
- Servicio de inferencia autocontenido a través del runtime Skyfall 1.1.0, con endpoints `/health`, `/v1/models` y `/v1/systemone`.
- Decodificación especulativa nativa gracias al modelo borrador incluido en `speculator/`.
- Calibración preconfigurada mediante `configs/gold_v1.json`, sin necesidad de variables de entorno adicionales salvo `JEV_PORT`.
- Despliegue offline completo (`--network none`) en contenedor Docker con soporte GPU.
- Capacidades generativas heredadas de gemma-4-31B-it: no confirmadas ni documentadas en la model card para este derivado.
- Soporte de tool calling, agentes o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de decisiones en pipelines aislados: el modelo expone un endpoint de decisión calibrado que puede integrarse en sistemas con requisitos de aislamiento de red, gracias al despliegue Docker con `--network none`.
- Enrutamiento de consultas en sistemas multiagente: el modo `choice` permite seleccionar entre opciones predefinidas (por ejemplo, qué herramienta o rama de un pipeline activar) con una puntuación calibrada.
- Puntuación y ranking de candidatos: el modo `score` sirve para ordenar respuestas, documentos o hipótesis en tareas de evaluación automática.
- Moderación y filtrado determinista: el modo `noul` puede emplearse para decisiones binarias o de abstención en flujos de control de calidad.
- Despliegue en entornos regulados o air-gapped: el empaquetado completo (pesos, adaptador, speculator, runtime y configuración) permite ejecutar el modelo sin acceso a Internet, útil en banca, sanidad o defensa.
- Sustitución de LLM conversacionales por clasificadores ligeros en producción: al consumir 18,4 GiB de VRAM activa y ofrecer una API fija, reduce la superficie de ataque y la variabilidad frente a un modelo generativo abierto.
- Evaluación de sistemas de decisión: la configuración de calibración versionada (`gold_v1.json`) facilita reproducir y auditar el comportamiento del modelo entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,4 GiB de VRAM activa según la model card (runtime Skyfall 1.1.0).
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU con al menos ~18,4 GiB de VRAM disponible para el runtime activo (por ejemplo, A100, H100 o GPUs consumer de gama alta con 24 GiB, aunque el fabricante no lo confirma).
- Cabe en GPU consumer: no confirmado; el requisito de 18,4 GiB de VRAM activa deja fuera a GPUs con 16 GiB o menos.
- Opciones de despliegue: Docker con soporte GPU (`--gpus all`), runtime nativo Skyfall 1.1.0 (C++20/CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El arranque en frío tarda aproximadamente 45–90 s por el warmup de PTX de CUDA, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| minimodels-ai/decision-hard-candy-gold | 31,3 B | no disponible | Apache 2.0 | Clasificador de decisión calibrado sobre gemma-4-31B-it | Hugging Face + Docker |
| google/gemma-4-31B-it | 31 B (aprox.) | no disponible | Gemma (no confirmada) | LLM generativo instruct | Hugging Face |
| Alternativas de clasificación de texto de ~30 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de clasificación de decisión calibrada con runtime nativo; la comparativa se limita al modelo base declarado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de gemma-4-31B-it, puede heredar sesgos del modelo base, pero no se confirma.
- Riesgo de alucinación: el modelo está orientado a clasificación y decisión, pero no se detalla su comportamiento ante entradas fuera de distribución ni su tasa de error.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse las atribuciones de terceros en `NOTICES.md` y las posibles condiciones heredadas de gemma-4-31B-it.
- Caveats para producción: el runtime es propietario (Skyfall 1.1.0) y se distribuye solo como código fuente C++20/CUDA dentro del repositorio; el arranque en frío de 45–90 s y el requisito de 18,4 GiB de VRAM activa condicionan el despliegue. No hay información sobre latencia, throughput ni soporte a largo plazo.
- La fecha de creación del repositorio (2026-12-04) y el bajo número de descargas (78) y likes (0) sugieren un modelo muy reciente y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/minimodels-ai/decision-hard-candy-gold
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Apache 2.0: https://huggingface.co/minimodels-ai/decision-hard-candy-gold/blob/main/LICENSE
- Atribuciones de terceros: https://huggingface.co/minimodels-ai/decision-hard-candy-gold/blob/main/NOTICES.md
- Configuración de calibración: https://huggingface.co/minimodels-ai/decision-hard-candy-gold/blob/main/configs/gold_v1.json
