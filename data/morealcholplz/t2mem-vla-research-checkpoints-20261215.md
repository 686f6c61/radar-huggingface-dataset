# morealcholplz/t2mem-vla-research-checkpoints-20261215

## Resumen

Este repositorio, publicado por el usuario morealcholplz, no es un modelo afinado listo para uso, sino un conjunto de 51 checkpoints intermedios y finales procedentes de experimentos de investigación en modelos vision-language-action (VLA) con memoria aumentada, evaluados sobre tareas RoboMME. Los artefactos se denominan T²Mem VLA y cubren experimentos realizados entre octubre y noviembre de 2026.

Los pesos descienden de `pi05_base`, el modelo base liberado junto al proyecto openpi de Physical Intelligence, que a su vez se construye sobre PaliGemma y Gemma. Los checkpoints de la familia VideoUnmask se afinaron a partir de un checkpoint de "Stage 1" entrenado por un colaborador, que no está incluido en el repositorio.

Se trata de artefactos de investigación de experimentos ya finalizados: la model card indica expresamente que no se reclama ningún rendimiento. Su valor es de reproducibilidad y análisis, no de despliegue. El repositorio pesa 388,1 GB y está escrito en el ecosistema JAX (checkpoints Orbax).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA con memoria aumentada basado en pi05_base (PaliGemma / Gemma); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan variantes de fusion en float32) |
| Idiomas soportados | no disponible |
| Licencia | gemma (sujeta a los Gemma Terms of Use) |
| Formato de pesos | Orbax (JAX), con `params/`, `assets/` y `resume/` |

## Arquitectura y entrenamiento

Los checkpoints descienden de `pi05_base` de openpi, que se apoya en PaliGemma y Gemma como base multimodal. Sobre esa base, los experimentos T²Mem incorporan un mecanismo de memoria (memory-augmented) para tareas de control robotico vision-language-action. La model card no detalla la implementacion exacta del modulo de memoria ni el tamano del modelo.

Las familias de experimentos documentadas son:

- **VideoUnmask con distintas configuraciones de memoria**: inicializacion del memory gate a 0,9 o 0,3, reescalado de la lectura de memoria a 0,3 × el RMS de entrada, y variantes de fusion en float32.
- **Stage 1 sin memoria**: checkpoints de la politica base antes de anyadir el entrenamiento con memoria (pasos 19728, 19955 y 20000).
- **Pilot runs y regresiones**: ejecuciones de uno y dos updates, y corridas de regresion de 20 updates.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO. Las tareas de evaluacion pertenecen a RoboMME, un benchmark de tareas roboticas multi-escenario.

## Capacidades

No es un modelo liberado con capacidades verificadas, sino checkpoints de experimentos. Por lo indicado en la model card, los artefactos estan relacionados con:

- Politicas vision-language-action para control robotico sobre tareas RoboMME.
- Mecanismos de memoria (memory gate, lectura de memoria reescalada) integrados en la politica.
- Variantes de fusion numerica en float32 para diagnostico de entrenamiento.

No hay evidencia de capacidades de generacion de texto general, codigo, matematicas, tool calling ni capacidades multilingues: no disponibles.

## Casos de uso

Dado que son artefactos de investigacion y no un modelo afinado, los casos de uso realistas son:

- **Reproduccion de experimentos academicos**: un investigador puede cargar los checkpoints con Orbax para verificar los resultados de los experimentos T²Mem sobre RoboMME.
- **Analisis de mecanismos de memoria en VLA**: comparar las familias de checkpoints (memory gate a 0,9 frente a 0,3, lectura reescalada a 0,3 × RMS) para estudiar el efecto de cada decision de diseno.
- **Continuacion de entrenamiento**: los checkpoints incluyen estado del optimizador (`resume/`), lo que permite retomar el entrenamiento desde un punto intermedio.
- **Investigacion de estabilidad numerica**: la carpeta `vu_stage2_P` contiene variantes de fusion en float32 y corridas de regresion utiles para diagnosticar problemas de precision en el entrenamiento.
- **Fine-tuning derivado**: partir de los checkpoints de Stage 1 (sin memoria) para desarrollar nuevas variantes de politica con o sin memoria.
- **Auditoria de procedencia de pesos**: el `MANIFEST.json` con tamaños y SHA256 de cada fichero facilita verificar la integridad de los artefactos en flujos de trabajo reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ningun rendimiento ("not a tuned model release. No performance is claimed here").

## Requisitos de hardware

- **Tamano del repositorio**: 388,1 GB en total; el tamano por checkpoint no esta desglosado mas alla del MANIFEST.json.
- **VRAM estimada**: no disponible; depende del tamano del modelo base pi05_base/PaliGemma, no especificado.
- **GPU recomendadas**: no disponible.
- **Consumer GPU**: no disponible; dado el ecosistema JAX/Orbax y el tamano del repositorio, se asume hardware de tipo acelerador de datacenter, pero no hay datos confirmados.
- **Despliegue**: no aplicable como modelo de inferencia. El ecosistema esperado es JAX con Orbax para restaurar checkpoints. El codigo del modelo no esta incluido en el repositorio, por lo que seria necesario el codigo de openpi (https://github.com/Physical-Intelligence/openpi) para reconstruir la arquitectura.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Notas |
|---|---|---|---|---|
| morealcholplz/t2mem-vla-research-checkpoints-20261215 | Checkpoints de investigacion VLA con memoria | Orbax (JAX) | gemma | 51 checkpoints, 388,1 GB, sin rendimiento reclamado |
| pi05_base (Physical Intelligence, via openpi) | Modelo base VLA | no disponible | segun openpi | Origen de estos pesos; construible sobre PaliGemma/Gemma |
| openpi-octo / modelos VLA abiertos genericos | no disponible | no disponible | no disponible | no disponible |

No existen datos de rendimiento que permitan una comparativa cuantitativa: no disponible.

## Limitaciones y advertencias

- **No es un modelo afinado**: la model card lo declara explicitamente; no debe usarse como release de produccion ni esperarse rendimiento alguno.
- **Codigo del modelo no incluido**: sin el codigo de openpi, los checkpoints no son directamente utilizables.
- **Checkpoint de Stage 1 ausente**: los checkpoints VideoUnmask descienden de un checkpoint de un colaborador que no esta en el repositorio, lo que limita la trazabilidad completa.
- **Rutas locales eliminadas**: la configuracion (`t2mem_config.json`) tuvo sus rutas locales suprimidas, lo que puede dificultar la reproduccion exacta.
- **Licencia Gemma**: los pesos son modificados de los originales y estan sujetos a los Gemma Terms of Use (https://ai.google.dev/gemma/terms), que imponen restricciones sobre uso, redistribucion y casos prohibidos; revisarlos antes de cualquier uso comercial o derivado.
- **Falta de documentacion de sesgos, alucinaciones o limitaciones de idioma**: no disponible.
- **Descargas y likes en cero**: no hay evidencia de adopcion ni revision comunitaria de estos artefactos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/morealcholplz/t2mem-vla-research-checkpoints-20261215
- openpi (Physical Intelligence), origen de los pesos base: https://github.com/Physical-Intelligence/openpi
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
