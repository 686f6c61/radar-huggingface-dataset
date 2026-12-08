# hanbin5/ptc-mech-runs

## Resumen

`hanbin5/ptc-mech-runs` no es un modelo generativo al uso, sino un repositorio de artefactos de investigación: recopila ejecuciones de entrenamiento del experimento denominado mecanismo PT-C, realizadas por distintos colaboradores en GPUs con más de 24 GB de VRAM. Cada carpeta del repositorio corresponde a una ejecución concreta (`runs/<row>_<card>_<id>/`) e incluye checkpoints, registros de entrenamiento, comandos completos, listas de datos y comprobaciones de configuración, además de un fichero `SHA256SUMS` con la huella de cada archivo.

El contenido está vinculado a un world model basado en DINOv2 (etiquetas `world-model` y `dino-wm` en el repositorio), entrenado sobre el dataset `hanbin5/cloth-sim`, que por el nombre y los artefactos (`train_cloth_sim_...`) parece orientado a simulación de tejidos o telas. Los checkpoints citados en la model card corresponden a los pasos 57.750 y 61.875 de un entrenamiento E5, con nombres como `train_cloth_sim_h1f5_mid4h4_s0_ep14.pt` y `..._ep15.pt`.

Su relevancia es puramente de reproducibilidad y colaboración interna: el repositorio sirve para agregar resultados de entrenamiento distribuido entre tarjetas y verificar que las ejecuciones cumplen los criterios del documento de diseño antes de incorporarlas al experimento. No se trata de un modelo listo para inferencia ni de un artefacto pensado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model basado en DINOv2 (etiqueta `dino-wm`); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | sin licencia elegida ("No license has been chosen for these files") |
| Formato de pesos | checkpoints PyTorch (`.pt`); también `.jsonl`, `.json`, `.npz`, `.txt` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo más allá de la etiqueta `dino-wm` y de la dependencia explícita de DINOv2, importado desde `facebookresearch/dinov2` en el commit `85a24602099d397264d5b30461ad7f3bfd726ca1`. Los artefactos sugieren un entrenamiento sobre tokens de DINOv2 extraídos de fotogramas de vídeo o simulación: el repositorio incluye `token_sample.npz` y `token_sample.json` con los tokens DINOv2 de 8 fotogramas de entrenamiento, generados por el propio entrenador.

Los nombres de los checkpoints (`h1f5_mid4h4_s0`) apuntan a una configuración concreta de hiperparámetros, pero su significado no se detalla en la información disponible. El entrenamiento se ejecuta mediante el script `results/ptc_mech/run_pm_e5_outside.sh` de la rama `hanbin5/ptc-cloth` del repositorio `jongmin-s-multicore/thread0`, y los datos provienen del dataset `hanbin5/cloth-sim`. No se especifican número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Entrenamiento de world models sobre representaciones DINOv2: el repositorio almacena checkpoints y artefactos de este proceso, no un modelo con capacidades de inferencia documentadas.
- Extracción y muestreo de tokens DINOv2 de fotogramas de entrenamiento (`token_sample.npz`, `token_sample.json`).
- Reproducibilidad de ejecuciones: cada carpeta incluye comando completo (`cmd.json`), lista de entrenamiento (`..._split.json`), comprobaciones de configuración (`slim_h4.json`, `windows.json`, `params.json`, `v_list.json`), hash de pesos iniciales (`init.json`), tiempo y memoria pico (`run.json`), entorno software y tarjeta (`env.txt`) y paso de cada checkpoint (`steps.json`).
- Verificación de integridad mediante `SHA256SUMS`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de world modeling: un colaborador puede descargar una ejecución concreta y comparar sus checkpoints, tiempos y memoria pico con los de otra tarjeta gracias a `run.json` y `env.txt`.
- Auditoría de entrenamientos distribuidos: `SHA256SUMS` y `init.json` permiten verificar que los pesos iniciales y los artefactos no han sido alterados entre máquinas.
- Depuración de configuraciones: los ficheros `slim_h4.json`, `windows.json`, `params.json` y `v_list.json` documentan las comprobaciones que el script realiza sobre configuración, comando y lista de datos, útiles para detectar desviaciones.
- Incorporación de nuevas GPUs al experimento: el flujo de pull request descrito permite que compañeros con tarjetas de más de 24 GB suban sus ejecuciones siguiendo el mismo esquema de carpetas.
- Análisis de consumo de memoria: `run.json` registra memoria pico por ejecución, lo que permite comparar el coste de distintas tarjetas sobre la misma fila del diseño experimental.
- Reutilización de tokens DINOv2: `token_sample.npz` sirve como muestra de referencia para validar pipelines de extracción de características antes de lanzar entrenamientos completos.
- Trazabilidad de artefactos en publicaciones: al conservar comandos, listas y hashes, el repositorio facilita anexar evidencia reproducible a un artículo o informe técnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio está pensado para ejecuciones en GPUs con más de 24 GB de VRAM, según indica la propia model card.
- VRAM estimada para inferencia: no disponible (no se documenta inferencia).
- GPU recomendadas: no se enumeran modelos concretos; el criterio es superar los 24 GB de VRAM (por ejemplo, tarjetas de gama profesional o de centro de datos de esa franja o superior).
- ¿Cabe en GPU de consumo? El umbral de más de 24 GB excluye la mayoría de tarjetas de consumo; no se confirma compatibilidad con ninguna.
- Opciones de despliegue: no aplica; no se documentan vLLM, llama.cpp, Ollama ni TGI. El artefacto es un conjunto de checkpoints PyTorch y registros de entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (world models basados en DINOv2 con artefactos de entrenamiento publicados de forma similar), ni se aportan parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo para inferencia: es un repositorio de ejecuciones de entrenamiento; no debe tratarse como un modelo desplegable.
- Sin licencia: la model card indica explícitamente que no se ha elegido licencia, lo que impide asumir derechos de uso comercial o redistribución.
- Riesgo de fuga de información: la propia model card advierte de revisar que ningún archivo contenga tokens, direcciones de correo o rutas personales antes de subir una ejecución.
- Rutas sustituidas: en los ficheros de texto las carpetas aparecen como `$DINO_WORK`, `$DATASET_DIR` y `$HOME`, por lo que la reproducibilidad exacta requiere reconstruir esas rutas.
- Validación externa: una ejecución solo se incorpora al experimento tras pasar las comprobaciones de la sección 20.3 del documento de diseño, lo que implica que los artefactos subidos pueden no ser válidos todavía.
- Documentación incompleta: no hay información sobre arquitectura interna, parámetros, contexto, idiomas, sesgos ni alucinación, por lo que no es posible evaluar riesgos de modelo.
- Fechas de creación y actualización (2026-12-08) y ausencia de descargas o likes: repositorio reciente y sin validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanbin5/ptc-mech-runs
- Dataset de entrenamiento: https://huggingface.co/datasets/hanbin5/cloth-sim
- Otros pesos PT-C: https://huggingface.co/hanbin5/ptc-cloth
- Rama del código: https://github.com/jongmin-s-multicore/thread0/tree/hanbin5/ptc-cloth
- Instrucciones de ejecuciones externas: https://github.com/jongmin-s-multicore/thread0/blob/hanbin5/ptc-cloth/ptc_cloth/OUTSIDE_RUNS.md
- Documento de diseño: https://github.com/jongmin-s-multicore/thread0/blob/hanbin5/ptc-cloth/ptc_cloth/docs/20261208_ptc_mechanism/design.md
- DINOv2 (commit referenciado): https://github.com/facebookresearch/dinov2/commit/85a24602099d397264d5b30461ad7f3bfd726ca1
