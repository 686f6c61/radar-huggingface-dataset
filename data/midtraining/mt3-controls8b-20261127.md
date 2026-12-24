# midtraining/mt3-controls8b-20261127

## Resumen

`mt3-controls8b-20261127` es un repositorio de artefactos de investigación publicado por el usuario `midtraining`, no un modelo entrenado listo para inferencia. Contiene scripts, jobs y datos auxiliares para ejecutar controles y ablaciones dentro de un "ladder bundle" de experimentos de preentrenamiento (referenciado como `midtraining/mt3-ladder-20261113`), junto con un add-on de lectura de resultados. El nombre del repositorio sugiere una escala de 8B parámetros para los modelos implicados, pero el contenido descrito son herramientas de orquestación, no pesos de un modelo.

El repositorio organiza tres bloques: (1) controles que sustituyen la descripción de un documento SCI por el nombre de la fuente o por un resumen de tres frases; (2) ablaciones a 8B (cooldown, dropout, combinaciones de líneas de descripción y un cluster de registro); y (3) un add-on de inferencia para cuatro tipos de descripción adicionales sobre modelos de un read-out R1v2. La relevancia es metodológica: documenta cómo aislar el efecto de distintas representaciones de descripción en el entrenamiento, con costes estimados en GPU-días.

El tamaño del repositorio es de 50,0 GB, coherente con la inclusión de datos auxiliares y posiblemente artefactos derivados. No hay información sobre arquitectura del modelo subyacente, contexto, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene scripts y datos de experimentos, no una model card de arquitectura) |
| Parametros totales | no disponible (el nombre sugiere 8B para los modelos de las ablaciones, sin confirmación técnica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (según tags del repositorio); el contenido descrito son scripts Python, shell y JSONL |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de ningún modelo. Describe un conjunto de jobs experimentales que se ejecutan dentro de un bundle externo (`midtraining/mt3-ladder-20261113`) junto a los jobs SCI de `midtraining/mt3-sci-20261120`. Los experimentos se organizan en tres partes: controles (sustitución de la descripción SCI por el nombre de fuente o por un resumen de tres frases generado con `Qwen/Qwen3-4B` mediante vLLM), ablaciones a 8B (cooldown final, dropout de descripción, SCI con dos de las tres líneas de descripción —Field+Tenor, Field+Mode, Tenor+Mode— y SCI con el cluster de registro en lugar de la descripción) y un add-on de lectura de resultados con cuatro tipos de descripción adicionales, solo inferencia.

Los costes estimados en la model card son: cada control 32,5 GPU-días en A100-80G; cooldown y dropout unos 24 GPU-días cada uno; cada job de dos líneas y el de cluster de registro 32,5 GPU-días. La anotación de resúmenes para 13,1M documentos del stream requiere unas 230 GPU-horas. El add-on de inferencia se estima en aproximadamente 1 hora sobre ocho tarjetas. No se indica número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Orquestación de jobs experimentales mediante `jobs/priority.tsv` y `tools/run_queue.py`.
- Construcción de una base de datos de fuentes (`build_source_sidecar.py`) y verificación de controles (`check_controls.py`).
- Anotación automática de resúmenes de tres frases sobre 13,1M documentos usando `Qwen/Qwen3-4B` con vLLM (`run_annotation.sh`).
- Generación de jobs de ablación parametrizados por tipo (`add_ablation_jobs.py --which cooldown,dropout` y `--which ft,fm,tm,cluster --form <alternating|ri>`).
- Retirada de jobs obsoletos (`hold_form_jobs.py`).
- Lectura de resultados de controles (`read_controls.sh`) y empaquetado en `results_controls8b.tar.gz`.
- Add-on de inferencia para cuatro tipos de descripción sobre modelos del read-out R1v2 (`run_addon.sh`), con reanudación por tipos ya completados.
- Verificación de integridad mediante `SHA256.json`.
- Documentación en chino (`controls8b/README_CN.md`) y en inglés (`ladder_types_addon/README_addon.md`).

## Casos de uso

- Reproducción de experimentos de ablación: un equipo de investigación puede descargar el repositorio e integrarlo en el ladder bundle para ejecutar los controles de nombre de fuente y de resumen, aislando el efecto de la representación de descripción frente a la línea base SCI.
- Evaluación de sesgo de descripción en preentrenamiento: los controles con nombre de fuente y resumen de tres frases permiten medir cuánto del rendimiento atribuido a SCI proviene de la información semántica frente a la mera identidad del documento.
- Estudio de regularización: los jobs de cooldown y dropout a 8B sirven para comparar el efecto de estas técnicas sobre el mismo presupuesto de cómputo (unos 24 GPU-días cada uno en A100-80G).
- Análisis de componentes de la descripción: los jobs Field+Tenor, Field+Mode y Tenor+Mode permiten determinar qué líneas de la descripción aportan más señal, condicionados a la forma final de SCI (`alternating` o `ri`).
- Extensión de un read-out existente: el add-on `ladder_types_addon` añade cuatro tipos de descripción al read-out R1v2 sin reentrenar, con un coste de aproximadamente 1 hora en ocho GPU.
- Auditoría de resultados: el script `read_controls.sh` y el empaquetado en `results_controls8b.tar.gz` facilitan la comparación sistemática de los 18 benchmarks de los modelos fine-tuned con el mismo `run_bench.sh` usado en otras filas del proyecto.
- Integración en pipelines de CI experimental: los checksums (`SHA256.json`) y los scripts de verificación (`check_controls.py`) permiten validar artefactos antes de encolar jobs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que los resultados deben enviarse como `controls8b/results_controls8b.tar.gz` y que se evaluarán "los 18 benchmarks de los modelos fine-tuned con el mismo `run_bench.sh`", pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para un modelo concreto; el add-on de inferencia se estima en aproximadamente 1 hora sobre ocho tarjetas (modelo de las tarjetas no especificado).
- GPU recomendadas: A100-80G para los jobs de entrenamiento (costes estimados en GPU-días sobre A100-80G); ocho tarjetas para el add-on de inferencia.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: vLLM (usado para la anotación con `Qwen/Qwen3-4B`); el resto de jobs se ejecutan mediante `tools/run_queue.py` del ladder bundle.
- Latencia y throughput: no disponibles; solo se indican costes agregados (32,5 GPU-días por control, ~24 GPU-días por cooldown/dropout, ~230 GPU-horas para la anotación de 13,1M documentos).

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo sino un conjunto de artefactos experimentales, por lo que no hay una categoría de modelo comparable directa. Como referencia del ecosistema, los jobs SCI relacionados se publican en `midtraining/mt3-sci-20261120` y el bundle base en `midtraining/mt3-ladder-20261113`, pero no se dispone de especificaciones para comparar.

## Limitaciones y advertencias

- El repositorio no contiene una model card de un modelo: no hay información sobre arquitectura, contexto, idiomas, licencia ni cuantizaciones. No debe tratarse como un modelo listo para usar en producción.
- La licencia no está declarada, lo que impide determinar si el uso comercial de los scripts o datos derivados está permitido.
- Los jobs dependen de un bundle externo (`midtraining/mt3-ladder-20261113`) y de rutas y herramientas específicas (`tools/run_queue.py`, `run_bench.sh`); no son autocontenidos.
- La anotación de resúmenes requiere descargar `Qwen/Qwen3-4B` y disponer de un entorno con vLLM.
- Los costes estimados (32,5 GPU-días por control en A100-80G) implican un presupuesto de cómputo significativo; no es un experimento ligero.
- La documentación principal está en chino (`README_CN.md`), lo que puede dificultar la adopción por parte de equipos no chino-hablantes.
- El orden de ejecución de las partes y la forma final de SCI (`alternating` o `ri`) los decide el líder del proyecto; ejecutar los jobs en orden incorrecto puede invalidar los resultados.
- Riesgo de alucinación y sesgos: no aplica directamente al repositorio, pero los resúmenes generados por `Qwen/Qwen3-4B` para 13,1M documentos pueden introducir errores o sesgos que afecten a los controles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/midtraining/mt3-controls8b-20261127
- Bundle base referenciado: `midtraining/mt3-ladder-20261113` (no se proporciona URL directa en la información disponible)
- Jobs SCI referenciados: `midtraining/mt3-sci-20261120` (no se proporciona URL directa en la información disponible)
- Modelo usado para anotación: `Qwen/Qwen3-4B` (no se proporciona URL directa en la información disponible)
- Documentación interna: `controls8b/README_CN.md` y `ladder_types_addon/README_addon.md` (dentro del repositorio)
- Checksums: `SHA256.json` (dentro del repositorio)
