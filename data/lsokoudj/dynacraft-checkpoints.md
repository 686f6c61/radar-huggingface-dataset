# lsokoudj/DynaCraft-checkpoints

## Resumen

DynaCraft-checkpoints es un repositorio de checkpoints ajustados (fine-tuned) del proyecto academico DynaCraft, desarrollado en el curso CSCE 689 de Texas A&M durante el otono de 2026. No se trata de un modelo de lenguaje, sino de un conjunto de pesos para modelos generativos de mundos (world models) con estetica Minecraft, orientados al seguimiento de agentes dinamicos en entornos 3D geometricamente fundamentados. El autor es lsokoudj (SOKOUDJOU-LEOPOLD).

El repositorio contiene dos familias de checkpoints: por un lado, adaptadores LoRA de PERSIST (un denoiser de vóxeles de escala XL, un modelo de camara y un denoiser de pixeles) y, por otro, un ajuste completo de Oasis, un modelo de 500M de parametros. Todos ellos se han entrenado sobre el dataset seg10k (`Subarna2026/seg10k`), que aporta segmentacion de agentes dinamicos.

Su relevancia es acotada y experimental: se trata de material de investigacion para reproducir experimentos de generacion de rollouts y evaluacion de world models interactivos, no de un modelo listo para produccion. El repositorio ocupa 8,0 GB y se publica bajo licencia MIT, sin descargas ni interacciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusion para generacion de mundos: PERSIST (denoiser de vóxeles XL, modelo de camara, denoiser de pixeles) y Oasis (500M) |
| Parametros totales | Oasis: 500M; PERSIST: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision/video, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (LoRA de PERSIST) y .pt (Oasis) |

## Arquitectura y entrenamiento

Los checkpoints pertenecen a dos lineas de modelos generativos de mundos. PERSIST se compone de tres modulos: un denoiser de vóxeles de escala XL, un modelo de camara y un denoiser de pixeles. Sobre estos se han entrenado adaptadores LoRA de rango 32 (vóxeles y camara) y rango 64 (pixeles), partiendo de un checkpoint LoRA estatico entrenado previamente sobre el dataset full29k. Oasis es un modelo de 500M de parametros ajustado de forma completa desde el checkpoint estatico hudnav-1000ep, empleando el layout de acciones nativo de Oasis de 25 dimensiones.

El entrenamiento se ha realizado sobre seg10k, un dataset de segmentacion orientado al seguimiento de agentes dinamicos. La model card remite al archivo `finetune_persist_oasis/DYNACRAFT.md` del repositorio de codigo para consultar los scripts de lanzamiento e hiperparametros exactos. No se especifican en la informacion disponible el numero de tokens o frames de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio). Tampoco se documentan innovaciones como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de rollouts de mundos interactivos con estetica Minecraft.
- Seguimiento de agentes dinamicos en entornos 3D geometricamente fundamentados.
- Modelado de camara y denoising de vóxeles y pixeles (PERSIST).
- Control mediante acciones en el layout nativo de 25 dimensiones de Oasis.
- Evaluacion de world models mediante los checkpoints ajustados.
- No dispone de capacidades de texto, razonamiento, codigo ni tool calling.
- No se documentan capacidades multilingues ni modos especiales de pensamiento.

## Casos de uso

- Investigacion en world models: servir de base reproducible para experimentar con generacion de entornos 3D interactivos a partir de los checkpoints publicados.
- Seguimiento de agentes: evaluar como los modelos ajustados sobre seg10k mantienen la coherencia de agentes dinamicos en rollouts generados.
- Reproduccion de experimentos academicos: el repositorio de codigo y el dataset permiten replicar los ajustes de PERSIST y Oasis con los hiperparametros documentados.
- Generacion de video sintetico tipo Minecraft: emplear Oasis ajustado para producir secuencias de entorno controladas por acciones.
- Benchmarking de world models: comparar el comportamiento de PERSIST (LoRA) frente a Oasis (ajuste completo) en tareas de denoising y prediccion.
- Docencia y formacion: material de partida para cursos sobre difusion aplicada a entornos 3D y agentes dinamicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 8,0 GB en disco, lo que da una cota inferior del espacio necesario para cargar los pesos.
- Oasis (500M) es el componente mas ligero y probablemente pueda cargarse en GPU de consumo (RTX 3090, RTX 4090) segun el framework empleado, aunque no se confirma en la documentacion.
- PERSIST (denoiser XL) requiere mas memoria; se recomienda GPU de datacenter (A100, H100) para entrenamiento y evaluacion, sin cifras confirmadas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelos); el despliegue se realiza mediante el codigo del repositorio DynaCraft.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DynaCraft-checkpoints (Oasis) | 500M | no disponible | World model Minecraft | MIT | Hugging Face |
| Matrix-Game 3.5 | no disponible | no disponible | World model interactivo | no disponible | Checkpoint alojado aparte |
| PERSIST (base estatica) | no disponible | no disponible | Denoising de vóxeles/pixeles | no disponible | Checkpoint base del proyecto |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Proyecto academico (CSCE 689, otono de 2026); no hay evidencia de validacion en produccion.
- Cero descargas y cero likes en el momento de redactar la ficha, lo que indica ausencia de uso comunitario verificado.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de contexto.
- El ajuste se limita al dataset seg10k; el rendimiento fuera de ese dominio es desconocido.
- La licencia MIT permite uso comercial, pero la falta de documentacion tecnica y de benchmarks desaconseja su uso en produccion sin evaluacion previa.
- El checkpoint de Matrix-Game 3.5 no esta incluido en este repositorio y se aloja por separado.
- El formato mixto (safetensors y .pt) exige verificar la integridad y compatibilidad con el codigo antes de cargar los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lsokoudj/DynaCraft-checkpoints
- Codigo: https://github.com/SOKOUDJOU-LEOPOLD/DynaCraft
- Dataset seg10k: https://huggingface.co/datasets/Subarna2026/seg10k
- Pagina del proyecto: https://dynacraft-webpage.leopoldgatsing.workers.dev/
